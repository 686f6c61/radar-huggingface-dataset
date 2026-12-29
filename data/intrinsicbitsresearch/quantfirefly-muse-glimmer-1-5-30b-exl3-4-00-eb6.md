# IntrinsicBitsResearch/QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.00-eb6

## Resumen

QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.00-eb6 (Q30S) es una cuantización EXL3 en 4,00 bits por parámetro del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por Intrinsic Bits Research (IBR) el 24 de diciembre de 2026. El objetivo es hacer viable la inferencia local de un modelo multimodal de 30.000 millones de parámetros en una única GPU de consumo de 24 GB (RTX 4090), reduciendo el tronco de lenguaje a 13,62 GiB y el conjunto de pesos safetensors a 14,97 GiB (16,08 GB).

La cuantización usa ExLlamaV3 1.7.0 con 4,00 bpw en el tronco de lenguaje y 6 bpw en `embed_tokens`, `lm_head` y el codificador visual incluido. Con una ventana reservada de 128K tokens y decodificación especulativa DFlash-2 activada, el modelo procesa 16 peticiones cortas en 38,47 segundos con un pico de VRAM de 18,79 GiB en una RTX 4090. Es relevante porque demuestra que un modelo de 30B con contexto largo y capacidades agénticas puede servirse en hardware de consumo sin degradar de forma apreciable las métricas de razonamiento y código respecto al modelo nativo en BF16.

El repositorio declara el pipeline `image-text-to-text`, aunque todas las evaluaciones publicadas son de solo texto y la modalidad multimodal no está verificada. Se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tronco de lenguaje + codificador visual), cuantizado en EXL3; arquitectura detallada del modelo base no disponible |
| Parametros totales | 8.038.337.536 (metadatos del Hub para el checkpoint cuantizado); el modelo base se denomina 30B, desglose de parametros no disponible |
| Parametros activos | No aplica segun la informacion disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K tokens (verificado con prueba de aguja en pajar y ventana reservada de 128K) |
| Tipos de cuantizacion | EXL3 4,00 bpw en el tronco de lenguaje; 6 bpw en `embed_tokens`, `lm_head` y codificador visual; KV cache en 4 y 8 bits (tambien probado FP16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 / ExLlamaV3), 2 shards |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion de solo post-entrenamiento: no se ha reentrenado el modelo, sino que se han comprimido los pesos del modelo base meta-models/Muse-Glimmer-1.5-30B con ExLlamaV3 1.7.0. El tronco de lenguaje se cuantiza a 4,00 bits por peso, mientras que los 1.345B parametros de `embed_tokens` se comprimen de BF16 (16 bits) a 6 bits, lo que libera 1,566 GiB. Esa ganancia se emplea aqui para reducir la huella total (variante 4.00-eb6) en lugar de subir el presupuesto del tronco a 4,50 bpw (variante hermana 4.50-eb6). El codificador visual se incluye tambien a 6 bpw.

No se dispone de datos sobre la composicion del dataset de entrenamiento, el numero de tokens, ni si el modelo base uso RLHF o DPO. La innovacion tecnica destacable es la combinacion de cuantizacion EXL3 de bajo bit con decodificacion especulativa DFlash-2 y soporte de KV cache en 4 y 8 bits, que permite contexto de 128K en GPUs de 16 y 24 GB. El modelo base declara soporte para razonamiento, codigo, contexto largo y uso agéntico, y el checkpoint conserva esas capacidades segun las evaluaciones publicadas.

## Capacidades

- Generacion de texto y razonamiento: evaluado en MMLU-Pro con 8.192 tokens de generacion maxima, con resultados practicamente identicos al modelo nativo en BF16 (1.140/1.400 frente a 1.141/1.400).
- Generacion y resolucion de codigo: evaluado en LiveCodeBench con 32.768 tokens maximos (105/182, por encima del BF16 nativo con 99/182) y en un subconjunto de SWE-bench Verified de 50 tareas (36/50 frente a 32/50 en BF16).
- Contexto largo: prueba de aguja en pajar sintetica de 128K tokens superada en RTX 5060 Ti (16 GB) con KV cache en 4 y 8 bits; con KV en FP16 pasa a 64K y falla a 128K.
- Decodificacion especulativa: soporte de DFlash-2, con mejora de tiempos en todas las ventanas reservadas entre 8K y 128K.
- Razonamiento agéntico y multi-paso: el modelo base declara tags de agentic y reasoning; no se detalla el soporte de tool calling o function calling en la informacion disponible.
- Capacidad multimodal: el pipeline es `image-text-to-text` y se incluye el codificador visual a 6 bpw, pero la modalidad de imagen no ha sido probada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo en local: con 128K de contexto y buen rendimiento en LiveCodeBench y SWE-bench Verified, el modelo puede resolver incidencias sobre repositorios completos en una unica GPU RTX 4090 sin enviar codigo a la nube.
- Revision y refactorizacion de repositorios: la ventana de 128K permite cargar varios ficheros y dependencias en el prompt para detectar errores de integracion o proponer refactorizaciones coherentes.
- Agente de automatizacion con contexto largo: el modelo base declara capacidades agénticas; un flujo de varios pasos con historial extenso cabe en 128K y se sirve en 24 GB con DFlash-2 para reducir latencia.
- Servicio de atencion al cliente con historial persistente: la ventana de 128K permite mantener conversaciones multi-turno muy largas o inyectar base de conocimiento extensa; el pico de 18,79 GiB en RTX 4090 deja margen para concurrencia moderada (16 peticiones cortas en 38,47 s).
- Evaluacion de razonamiento y conocimiento en entornos de investigacion: los resultados en MMLU-Pro (1.140/1.400) son casi identicos al BF16 nativo, por lo que sirve para experimentar con modelos de 30B en laboratorios con GPUs de consumo.
- Despliegue en estaciones de trabajo con GPU de 16 GB: en una RTX 5060 Ti el modelo pasa la prueba de recuperacion de 128K con KV cache en 4 u 8 bits (picos de 14.378 y 14.818 MiB), habilitando contexto largo en hardware mas modesto.
- Generacion asistida de codigo en pipelines de CI/CD: la decodificacion especulativa DFlash-2 reduce los tiempos de completado asistido en todas las ventanas probadas (8K a 128K), lo que lo hace apto para tareas por lotes con presupuesto de tiempo acotado.

## Benchmarks y rendimiento

| Prueba | BF16 nativo | Q30S (4.00-eb6) | Q30 | aktor 4.0 |
|---|---:|---:|---:|---:|
| MMLU-Pro (max. 8.192 tokens) | 1.141/1.400 | 1.140/1.400 | 1.138/1.400 | 1.117/1.400 |
| LiveCodeBench (max. 32.768 tokens) | 99/182 | 105/182 | 100/182 | 96/182 |
| SWE-bench Verified (subconjunto de 50) | 32/50 | 36/50 | 33/50 | solo 5 tareas piloto |

| Metrica de despliegue (RTX 4090 24 GB, 128K reservado, DFlash-2 activado) | Q30S (4.00-eb6) | 4.50-eb6 |
|---|---:|---:|
| Peso del tronco de lenguaje | 13,62 GiB | 15,08 GiB |
| Total safetensors (con vision) | 14,97 GiB (16,08 GB) | 16,44 GiB (17,65 GB) |
| Shards | 2 | 3 |
| Pico de VRAM a 128K | 18,79 GiB | 20,09 GiB |
| Tiempo, 16 peticiones cortas | 38,47 s | 40,99 s |

Notas del autor: la diferencia en codigo frente a aktor tiene un intervalo pareado del 95% de -0,55 a +10,99 puntos porcentuales; el subconjunto de SWE-bench usa un intento por tarea con timeouts incluidos; el nativo usa vLLM y los EXL3 usan ExLlamaV3. En RTX 5060 Ti (16 GB), Q30S completo una aguja de 128K con KV en 4 bits (14.378 MiB) y en 8 bits (14.818 MiB); con KV en FP16 paso a 64K y fallo a 128K (lote 1, DFlash-2 desactivado, 64 tokens nuevos maximo).

## Requisitos de hardware

- VRAM estimada: 13,62 GiB de pesos de lenguaje y 14,97 GiB totales con vision; pico medido de 18,79 GiB en RTX 4090 con ventana de 128K y DFlash-2 activado.
- GPU recomendadas: RTX 4090 de 24 GB para uso rutinario; RTX 5060 Ti de 16 GB validada para una aguja de 128K con KV cache en 4 u 8 bits.
- Cabida en GPU de consumo: si, en RTX 4090 (24 GB) y en RTX 5060 Ti (16 GB) con KV cache cuantizado. No se recomienda KV en FP16 para 128K en 16 GB.
- Opciones de despliegue: ExLlamaV3 (medido en las evaluaciones), QuantAll Runtime preview (paquetes para Linux con comandos `quantall doctor`, `pull`, `recommend` y `serve`; presupuesto maximo de 2.048 tokens por peticion en el preview, por lo que el contexto largo requiere la configuracion separada de ExLlamaV3). El modelo nativo se evaluo con vLLM.
- Latencia y throughput: 38,47 s para 16 peticiones cortas en RTX 4090 con 128K reservado y DFlash-2 activo (2,4 s por peticion en promedio), pico de 18,79 GiB. El autor indica 1,856x de mejora de tiempo frente al modelo nativo en ese escenario.

## Comparativa con modelos similares

| Modelo | Tipo | Peso de lenguaje | Contexto | MMLU-Pro | LiveCodeBench | SWE-bench (50) | Licencia |
|---|---|---:|---:|---:|---:|---:|---|
| Q30S (4.00-eb6, este repo) | EXL3 4,00 bpw | 13,62 GiB | 128K | 1.140/1.400 | 105/182 | 36/50 | Apache 2.0 |
| Q30S (4.50-eb6, variante hermana) | EXL3 4,50 bpw | 15,08 GiB | 128K | no disponible | 58,79% en LCB182 a 16K | no disponible | Apache 2.0 |
| Q30 | EXL3 4,00 bpw | no disponible | 128K | 1.138/1.400 | 100/182 | 33/50 | Apache 2.0 |
| aktor 4.0 | cuantizado 4,00 | no disponible | no disponible | 1.117/1.400 | 96/182 | solo 5 tareas piloto | no disponible |
| Muse-Glimmer-1.5-30B nativo | BF16 | no disponible | 128K | 1.141/1.400 | 99/182 | 32/50 | Apache 2.0 (segun este repo) |

La variante 4.00-eb6 prioriza huella menor (1,56 GiB menos que aktor 4.00) y tiempos mas cortos en todas las ventanas de 8K a 128K; la 4.50-eb6 prioriza fidelidad frente a BF16 (menor desplazamiento KL/P95/P99 y CE) y mayor precision en LiveCodeBench a 16K (58,79%).

## Limitaciones y advertencias

- Evaluaciones solo de texto: la modalidad multimodal (pipeline `image-text-to-text` con codificador visual incluido) no ha sido probada; no se debe asumir que funciona correctamente con imagenes.
- Idiomas soportados no declarados: no se garantiza calidad mas alla de los idiomas que no se especifican en la model card.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no se publican mediciones especificas; como cualquier modelo de lenguaje, existe riesgo en dominios no evaluados.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial y modificaciones, con las obligaciones de atribucion y aviso de licencia.
- Datos de evaluacion parciales: el SWE-bench usa un subconjunto de 50 tareas con un intento por tarea y timeouts incluidos; aktor 4.0 solo tiene 5 tareas piloto, por lo que la comparativa con el es debil.
- Diferencia estadistica: la ventaja de codigo frente a aktor (9 tareas) tiene un intervalo pareado del 95% que incluye el cero (-0,55 a +10,99 pp), por lo que no es concluyente.
- Limitacion del runtime preview: QuantAll Runtime acepta hasta 2.048 tokens por peticion (prompt mas salida); para contexto largo hay que usar ExLlamaV3 directamente.
- Contexto largo dependiente de KV cache cuantizado: en 16 GB el 128K solo es viable con KV en 4 u 8 bits; con FP16 falla a 128K.
- Tamano de repo: 16,1 GB y 2 shards; la descarga y el almacenamiento deben contemplarse en infraestructura local.
- Trazabilidad de parametros: los metadatos del Hub indican 8.038.337.536 parametros para el checkpoint cuantizado, mientras que el nombre del modelo base es 30B; el desglose exacto no esta documentado.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.00-eb6
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante 4.50-eb6: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.50-eb6
- Pagina del proyecto QuantFirefly: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/#q30
- Informe bilingue (PDF): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/QuantFirefly-Report.pdf?v=1228c
- QuantAll Runtime (inicio rapido, EN): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantAll-Runtime/?lang=en#quickstart
- QuantAll Runtime (inicio rapido, ZH): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantAll-Runtime/?lang=zh#quickstart
