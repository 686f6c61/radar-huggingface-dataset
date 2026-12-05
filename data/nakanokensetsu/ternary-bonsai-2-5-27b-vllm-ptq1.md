# nakanokensetsu/Ternary-Bonsai-2.5-27B-vllm-PTQ1

## Resumen

Ternary-Bonsai-2.5-27B-vllm-PTQ1 es un empaquetado alternativo de pesos ternarios del modelo Bonsai 2.5 de PrismML, publicado por el usuario nakanokensetsu. El modelo base es una variante ternaria (valores -1, 0, +1) derivada de Qwen3.8-27B, y este repositorio concreto no modifica los valores de los pesos ni las escalas de grupo en FP16, sino unicamente su empaquetado binario: pasa de codigos de 2 bits (16 por int32, 2,125 bits por peso) a PTQ1_0, el formato de 5 trits por byte de llama.cpp (1,75 bits por peso).

La relevancia es practica: al reducir el tamano de los pesos ternarios de 5,96 GiB a 4,84 GiB (-18,8%) sin alterar las salidas (bit-identicas al modelo de 2 bits), se libera memoria de GPU que se traduce en una mayor reserva de cache KV y una decodificacion mas rapida. Segun las mediciones del autor en 2x RTX 5070 de 12 GB con TP=2, la reserva de KV crece un 21% (de 450K a 543K tokens) y la decodificacion mejora un 10% con una peticion y un 2-3% con 8-16 peticiones.

El repositorio esta pensado exclusivamente para vLLM con un plugin especifico (`prism_ternary` con soporte `"packing": "ptq1_0"`). No es un modelo nuevo ni un fine-tuning: es una reempaquetado de inferencia. La licencia es Apache-2.0, heredada del modelo original, y el credito corresponde a PrismML (Bonsai) y Qwen (Qwen3.8-27B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida con atencion hibrida (hybrid-attention) y cabeza MTP; derivada de Qwen3.8-27B |
| Parametros totales | 7.582.720.752 (segun safetensors del repo); el nombre comercial indica 27B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la cache KV medida alcanza 543K tokens en 2x RTX 5070) |
| Tipos de cuantizacion | Ternaria (valores -1, 0, +1) con escalas de grupo en FP16; empaquetado PTQ1_0 a 1,75 bits por peso; MTP en BF16; vision tower en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (uint8 `[out, groups, 26]` para tensores ternarios) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-27B: un transformer con atencion hibrida y una cabeza MTP (multi-token prediction) para decodificacion especulativa. Los pesos del modelo de lenguaje, embeddings y lm_head provienen del GGUF de Bonsai 2.5 (empaquetado PQ2_0), mientras que la cabeza MTP se mantiene en BF16 y la torre de vision corresponde a Qwen3.8-27B en BF16. La cuantizacion ternaria se aplica sobre los pesos del transformer, con escalas de grupo de 128 elementos almacenadas en FP16.

Este repositorio no incluye informacion sobre el proceso de entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO). La innovacion tecnica destacable es el reempaquetado PTQ1_0: cada grupo de 128 pesos se almacena en 26 bytes (24 bytes de `qs` + 2 bytes de `qh`), con 5 trits por byte, en el mismo orden que llama.cpp. El script `convert_ptq1.py` decodifica y verifica los 401 tensores ternarios contra el origen, confirmando coincidencia exacta. El unico cambio en la configuracion es la adicion de `"packing": "ptq1_0"` a `quantization_config`.

## Capacidades

- Generacion de texto y razonamiento, heredados de la base Qwen3.8-27B.
- Procesamiento de vision mediante la torre de vision Qwen3.8-27B en BF16.
- Decodificacion especulativa gracias a la cabeza MTP en BF16 (multi-token prediction).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking (etiquetas think): no confirmado en la informacion disponible.

## Casos de uso

- Despliegue en vLLM con plugin `prism_ternary`: el repositorio esta disenado para servirse con el plugin `Nakanokensetsu/bonsai-vllm` (rama `bonsai-tp2-wsl`), que lee el empaquetado PTQ1_0. Es el caso de uso principal y el unico soportado de forma nativa.
- Inferencia en GPUs de consumo con TP=2: el autor valida el despliegue en 2x RTX 5070 de 12 GB con tensor parallelism, un escenario de bajo presupuesto que seria inviable con el modelo en BF16.
- Maximizar la ventana efectiva de contexto: la reduccion de pesos libera memoria para cache KV, permitiendo hasta 543K tokens de reserva frente a 450K del empaquetado de 2 bits, util para conversaciones largas o procesamiento de documentos extensos.
- Servicio de chat con vision: al incluir la torre de vision en BF16, puede emplearse para tareas de descripcion de imagenes o preguntas sobre documentos visuales, siempre que el plugin y la configuracion lo habiliten.
- Experimentacion con cuantizacion ternaria: sirve como referencia para investigadores que estudian el impacto del empaquetado (bits por peso) en latencia y memoria sin cambiar la precision numerica del modelo.
- Reproduccion de benchmarks de eficiencia: el repositorio documenta mediciones de prefill y decode con 1, 8 y 16 peticiones, util para comparar configuraciones de hardware y empaquetados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de eficiencia comparando PTQ1_0 con el empaquetado de 2 bits, medidas en 2x RTX 5070 12 GB (TP=2, WSL2, vLLM 0.34):

| Metrica | 2 bits | PTQ1_0 | Variacion |
|---|---|---|---|
| Pesos ternarios | 5,96 GiB | 4,84 GiB | -18,8% |
| Archivos de pesos (total) | 11,17 GB | 9,97 GB | -10,7% |
| Reserva de cache KV | 450K tokens | 543K tokens | +21% |
| Decodificacion (1 peticion) | referencia | +10% | mejora |
| Decodificacion (8-16 peticiones) | referencia | +2-3% | mejora |
| Prefill | referencia | sin cambios | 0% |

## Requisitos de hardware

- VRAM estimada: los pesos ternarios ocupan 4,84 GiB y el total del repo es de 9,97 GB; con cache KV y overhead de vLLM, el autor lo ejecuta en 2x RTX 5070 de 12 GB (24 GB totales con TP=2).
- GPUs recomendadas: el autor valida 2x RTX 5070 12 GB; no hay datos publicados para A100, H100 u otras GPUs.
- Cabe en GPU de consumo: si, en configuracion multi-GPU de 2x 12 GB con tensor parallelism.
- Opciones de despliegue: vLLM 0.34 con el plugin `prism_ternary` (rama `bonsai-tp2-wsl`). Otros plugins `prism_ternary` no leen PTQ1_0; para ellos debe usarse el repo de 2 bits. No se menciona soporte para llama.cpp, Ollama o TGI.
- Latencia y throughput: no se publican valores absolutos de latencia o tokens por segundo; solo mejoras relativas frente al empaquetado de 2 bits (+10% decode a 1 peticion, +2-3% a 8-16 peticiones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-vllm-PTQ1 (este) | 7,58B en safetensors (nombre 27B) | no disponible | Ternaria 1,75 bpw (PTQ1_0) | Apache-2.0 | safetensors para vLLM |
| Ternary-Bonsai-2.5-27B-vllm (2 bits) | mismo modelo | no disponible | Ternaria 2,125 bpw | Apache-2.0 | safetensors para vLLM |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF (base) | mismo modelo | no disponible | Ternaria en GGUF | Apache-2.0 | GGUF |

No se dispone de datos de rendimiento de calidad para comparar con alternativas de la misma categoria; la comparacion disponible es exclusivamente de empaquetado y eficiencia de memoria.

## Limitaciones y advertencias

- Dependencia estricta de un plugin no oficial: solo funciona con la rama `bonsai-tp2-wsl` del plugin `Nakanokensetsu/bonsai-vllm`; otros plugins `prism_ternary` no leen PTQ1_0 y fallaran al cargar.
- No es un modelo nuevo: es un reempaquetado del modelo de 2 bits; las salidas son bit-identicas, por lo que hereda todos los sesgos y limitaciones del Bonsai 2.5 original.
- Sin datos de evaluacion de calidad: no hay benchmarks de MMLU, HumanEval u otros publicados en la informacion disponible, lo que impide valorar su precision real.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplica el riesgo habitual de los modelos de lenguaje.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Longitud de contexto oficial: no disponible; las cifras de 543K tokens corresponden a la reserva de cache KV en un hardware concreto, no al contexto maximo del modelo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor remite a la licencia del modelo original; conviene verificar las condiciones de PrismML y Qwen.
- Madurez: repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia; no hay evidencia de uso en produccion ni validacion independiente.
- Mediciones limitadas a un unico entorno (WSL2, 2x RTX 5070, vLLM 0.34); el rendimiento en otros hardware o versiones de vLLM puede diferir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nakanokensetsu/Ternary-Bonsai-2.5-27B-vllm-PTQ1
- Repositorio de 2 bits: https://huggingface.co/nakanokensetsu/Ternary-Bonsai-2.5-27B-vllm
- Modelo base GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Plugin vLLM (rama `bonsai-tp2-wsl`): https://github.com/Nakanokensetsu/bonsai-vllm/tree/bonsai-tp2-wsl
- Configuracion de despliegue TP=2: https://github.com/Nakanokensetsu/bonsai-27b-wsl-tp2
