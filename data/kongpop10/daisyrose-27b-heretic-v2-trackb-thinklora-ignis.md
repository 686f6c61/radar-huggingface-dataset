# Kongpop10/DaisyRose-27B-Heretic-v2-TrackB-ThinkLoRA-Ignis

## Resumen

DaisyRose-27B-Heretic-v2-TrackB-ThinkLoRA-Ignis es un micro-LoRA de 5,77 MB en formato `.iwsp` (BF16) publicado por Kongpop10 que se acopla como rama lateral al modelo base `kelsey1337/DaisyRose-27B-Heretic-v2` (27B parámetros, linaje Qwen3.8) cuando se ejecuta sobre el motor Ignis con empaquetado Trellis a 3 bpw. Su función es acotar el razonamiento interno: los pesos del adaptador solo se activan dentro del bloque de razonamiento (etiquetas think) y se desactivan al cerrarlo, de modo que las respuestas finales, el modo sin razonamiento, el contexto de 256K, la decodificación especulativa DFlash2 y la visión permanecen idénticos al modelo original.

El adaptador nace de un problema práctico de eficiencia: el modelo base consume muchos tokens dentro del bloque de razonamiento sin que la calidad de la respuesta final crezca en la misma proporción. Según la model card, el adaptador reduce los tokens de razonamiento un 39 % y la latencia en un factor de 1,59× sobre una GPU de 16 GB (RTX 5060 Ti, SM120a), con un coste de 5,8 MB de VRAM adicionales y sin perder tokens de caché KV. Es relevante porque demuestra una vía de optimización en tiempo de ejecución que sobrevive a la cuantización agresiva a 3 bpw, donde las ediciones estáticas de pesos se diluían.

El repositorio no contiene el modelo base ni el pack cuantizado de 13,4 GB: incluye el adaptador, un control aleatorio con norma emparejada, un dataset de preferencias on-policy de 152 pares, parches de kernel CUDA para Ignis v0.11.2 y v0.9.6, un notebook de entrenamiento para Colab y los JSON brutos de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Micro-LoRA (rama lateral WSP, Weight-Space Programming) sobre transformer del modelo base; rango 4, oculta 5120, intermedia 17408, 32 capas (28..62, excluyendo taps DFlash2 33, 47, 61 y capa 63) |
| Parametros totales | 5.767.832 bytes en BF16 (adaptador); el modelo base es de 27B |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (heredada del modelo base en Ignis) |
| Tipos de cuantizacion | Adaptador en BF16; el modelo base se ejecuta en pack Trellis a 3,00 bpw (`.ninfer`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.iwsp` (binario propio de Ignis); modelo base en safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

El adaptador es una rama lateral de rango 4 entrenada en BF16 que se suma a los pesos congelados del modelo base únicamente durante la fase de razonamiento. La inferencia usa dos fases con compuertas configurables: las compuertas de fase 1 (`IGNIS_WSP_GATES=1,1,1,1`) se activan solo dentro del bloque de razonamiento y las de fase 2 (`IGNIS_WSP_PHASE2_GATES=0,0,0,0`) están a cero, por lo que la salida posterior al cierre del razonamiento y el modo sin razonamiento usan los pesos originales. El formato `.iwsp` se carga exclusivamente en Ignis parcheado (v0.11.2 o v0.9.6) y no es un adaptador PEFT/transformers estándar; el entrenamiento parte de pesos PEFT y se convierte con `scripts/peft_to_iwsp.py`.

El entrenamiento se realizó sobre 152 pares de preferencias on-policy (`artifacts/pairs.jsonl`) y la evaluación emplea bootstrap pareado de 10.000 réplicas sobre 30 tareas estrictamente no vistas (10 de matemáticas, 10 de código y 10 de seguimiento de instrucciones). La model card documenta resultados negativos en `results/`: las ediciones estáticas de pesos no sobrevivían a la cuantización a 3 bpw y una variante sin gradiente falló en pruebas no vistas, lo que motivó el diseño de rama lateral en tiempo de ejecución. El modelo base procede de `RadixArk/DaisyRose-27B` y su variante Heretic (abliterada) corresponde al ensayo #91, con KL 0,0715 y 0/100 de rechazos en palabras clave recortadas.

## Capacidades

- Generación de texto y razonamiento con modo de razonamiento explícito (etiquetas think), acotado por el adaptador.
- Generación de código y matemáticas, evaluadas en tareas held-out de ambas categorías.
- Seguimiento de instrucciones en conversaciones multi-turno.
- Capacidades de visión heredadas del modelo base (no modificadas por el adaptador).
- Contexto largo de hasta 256K tokens con caché KV `hq-e8-2b`.
- Decodificación especulativa DFlash2 con 7 tokens de borrador y 2 carriles.
- Conmutación instantánea a comportamiento stock desactivando `IGNIS_WSP_ADAPTER`.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Servicio de razonamiento en GPU de 16 GB: desplegar DaisyRose-27B en una RTX 5060 Ti con el pack Trellis de 3 bpw y el adaptador para reducir un 39 % los tokens de razonamiento y 1,59× la latencia, manteniendo la calidad de la respuesta final.
- Asistentes de código con presupuesto de latencia ajustado: el recorte del bloque de razonamiento es útil en pipelines que generan parches o explicaciones donde el tiempo de respuesta importa más que la cadena de razonamiento completa.
- Evaluación de matemáticas y seguimiento de instrucciones: las 30 tareas held-out (10/10/10) sirven como referencia reproducible para validar despliegues propios con el mismo bootstrap pareado.
- Investigación sobre cuantización extrema: el repositorio documenta qué ediciones sobreviven a 3 bpw y cuáles no, útil para diseñar técnicas de adaptación en modelos cuantizados.
- Despliegue con conmutación A/B: activar y desactivar `IGNIS_WSP_ADAPTER` permite comparar tokens de razonamiento y latencia con el mismo prompt y el mismo hardware.
- Entrenamiento de adaptadores similares: el notebook de Colab, el script `peft_to_iwsp.py` y el control aleatorio con norma emparejada permiten reproducir el método WSP sobre otros modelos empaquetados en Ignis.
- Auditoría de seguridad de modelos abliterados: el adaptador no altera las respuestas finales, por lo que puede usarse para medir el comportamiento del modelo base sin interferir en la evaluación.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Reduccion de tokens de razonamiento | 39 % | RTX 5060 Ti 16 GB, Ignis v0.9.6, pack 3,00 bpw |
| Mejora de latencia | 1,59× | Mismas condiciones |
| HumanEval | 159/164 con adaptador vs 161/164 stock | Diferencia no significativa |
| VRAM adicional | 5,8 MB | Sin pérdida de tokens KV |
| Protocolo estadístico | Bootstrap pareado de 10.000 réplicas | 30 tareas no vistas (10 math / 10 code / 10 IF) |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el pack Trellis a 3 bpw ocupa 13,4 GB; el adaptador añade 5,8 MB. La configuración de referencia cabe en 16 GB.
- GPU de referencia: RTX 5060 Ti 16 GB (SM120a), conectada por eGPU TB3 PCIe Gen3 x4.
- Perfil de servidor: `--profile rtx50-16gb` en Ignis.
- Cabe en GPU de consumo de 16 GB; no hay datos para GPUs de 8 GB o menos.
- Despliegue: exclusivamente Ignis parcheado (v0.11.2 o v0.9.6) con `./ignis-server`; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Decodificación especulativa DFlash2 con `draft_tokens=7` y `lanes=2`; contexto máximo 262.144.
- Latencia y throughput: mejora de 1,59× en latencia respecto al modelo stock en la configuración de referencia; no se publican tokens por segundo absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DaisyRose-27B-Heretic-v2-TrackB-ThinkLoRA-Ignis | 5,77 MB de adaptador sobre 27B | 262.144 | Micro-LoRA en tiempo de ejecución sobre Ignis | Apache 2.0 | Hugging Face y GitHub |
| kelsey1337/DaisyRose-27B-Heretic-v2 (stock) | 27B | 262.144 | Modelo base abliterado sin adaptador | No disponible | Hugging Face (BF16 y GGUF) |
| RadixArk/DaisyRose-27B | 27B | No disponible | Modelo original sin decensurar | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Requiere Ignis parcheado y un pack `.ninfer` Trellis a 3 bpw; no se carga en transformers, PEFT, vLLM, llama.cpp ni Ollama.
- La geometría está fijada: rango 4, oculta 5120, intermedia 17408 y 32 capas concretas; no es portable a otros modelos sin reentrenar.
- El modelo base es abliterado (decensurado): no debe alimentarse con entradas no confiables que incluyan credenciales activas ni acceso a shell sin sandbox.
- El adaptador no altera las respuestas finales por diseño; no debe esperarse mejora de calidad, solo de eficiencia.
- La evaluación se limita a 30 tareas held-out y una GPU concreta; no hay datos de generalización a otros dominios.
- Idiomas soportados no disponibles.
- Los resultados negativos documentados indican que las ediciones estáticas de pesos no sobreviven a la cuantización a 3 bpw.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Kongpop10/DaisyRose-27B-Heretic-v2-TrackB-ThinkLoRA-Ignis
- GitHub: https://github.com/kongpop10/daisyrose-ignis-trackb-wsp
- Modelo base BF16: https://huggingface.co/kelsey1337/DaisyRose-27B-Heretic-v2
- Modelo base GGUF: https://huggingface.co/kelsey1337/DaisyRose-27B-Heretic-v2-GGUF
- Modelo original: https://huggingface.co/RadixArk/DaisyRose-27B
