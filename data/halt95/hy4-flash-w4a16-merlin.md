# halt95/Hy4-flash-W4A16-Merlin

## Resumen

Hy4-flash-W4A16-Merlin es una cuantización de pesos y activaciones del modelo Hy4 Flash de Tencent, un transformer de mezcla de expertos (MoE) de 220.000 millones de parámetros orientado exclusivamente a texto. La ficha corresponde al checkpoint publicado por el usuario halt95, que reduce los expertos enrutados a INT4 (W4A16) y mantiene en FP8 o BF16 el resto de componentes, con el objetivo de hacer viable el modelo completo en hardware de consumo profesional.

El resultado ocupa aproximadamente 142 GiB en disco y permite servir la ventana de contexto completa de 262.144 tokens sobre cuatro GPU RTX 3090 de 24 GB, algo imposible con los pesos en BF16. El checkpoint está pensado para ejecutarse con el motor de inferencia Merlin 3.0.2.5, que aporta decodificación especulativa con un drafter DFly2, caché KV en FP8 y gestión de las tablas Engram en memoria del host.

Su relevancia actual radica en que demuestra que un MoE de 220B con contexto largo puede desplegarse en un nodo de cuatro GPU Ampere de gama alta de consumo, con un rendimiento medido de 112 tok/s en decodificación de una sola secuencia y 254 tok/s agregados con ocho peticiones concurrentes. El modelo base es de Tencent y la licencia es la Tencent Hy License 1.0, que no es de código abierto pleno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención latente, tablas Engram y decodificación especulativa (drafter DFly2) |
| Parametros totales | 89.558.262.182 (según safetensors del checkpoint cuantizado); el modelo base se describe como MoE de 220B |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | W4A16: expertos enrutados INT4 g128 simétrico; atención q_b_proj, o_proj y linear_gate en FP8 block-128; tablas Engram en FP8 con una escala por fila; drafter mixto INT4/BF16; resto en BF16 con algunos tensores en F32; caché KV en FP8 (fp8_ds_mla) |
| Idiomas soportados | en |
| Licencia | Tencent Hy License 1.0 (license: other) |
| Formato de pesos | safetensors (compressed-tensors), servido con vLLM/Merlin |

## Arquitectura y entrenamiento

El modelo base Hy4 Flash es un transformer de mezcla de expertos con 512 expertos enrutados por capa en las capas 1 a 41, atención con proyecciones latentes y un mecanismo denominado Engram que consiste en tablas de 4.660 millones de filas de 96 dimensiones. La cuantización conserva la estructura del modelo original e introduce un drafter DFly2 de cinco capas para decodificación especulativa, con cabecera de confianza y proyecciones de corrección oculta y fusión.

El checkpoint no documenta el proceso de entrenamiento del modelo base: no se indican número de tokens, composición del dataset ni si hubo RLHF o DPO. La información disponible se limita a la receta de cuantización: cuantización por redondeo al más cercano (RTN) sin calibración para los expertos enrutados, reutilización de los bytes FP8 publicados por Tencent para determinadas proyecciones de atención y mantenimiento en BF16 de capas sensibles como la capa 0, routers, indexers, normas, embeddings y lm_head. Las tablas Engram se mantienen en FP8 con una escala por fila y residen en memoria del host fijada (unos 60 GiB) durante el servicio.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento con modo de pensamiento activado por defecto y nivel de esfuerzo alto, según la model card.
- Procesamiento de contextos largos de hasta 262.144 tokens, con soporte de dos sesiones simultáneas a contexto completo o cuatro a 128K en el hardware de referencia.
- Decodificación especulativa integrada mediante el drafter DFly2, que acelera la generación sin cambiar la distribución objetivo.
- Inferencia con caché KV en FP8 para reducir la huella de memoria en contexto largo.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Análisis de documentación técnica extensa: con 262K tokens de contexto, el modelo puede ingerir manuales, especificaciones o bases de código completas en una sola pasada y responder preguntas sobre ellos sin trocear el material.
- Asistentes de investigación sobre corpus largos: dos sesiones simultáneas a contexto completo permiten mantener conversaciones independientes sobre colecciones de papers o informes sin reiniciar el contexto.
- Generación de resúmenes y extracción de información en pipelines por lotes: el rendimiento agregado de 254 tok/s con ocho peticiones concurrentes lo hace adecuado para procesar lotes de documentos en un nodo de cuatro RTX 3090.
- Despliegue en laboratorios con hardware de consumo: al caber en cuatro RTX 3090, permite experimentar con un MoE de gran tamaño sin acceso a A100 u H100, útil para evaluación de modelos y prototipado.
- Servicio de chat interno con OpenAI API compatible: el motor Merlin expone un servidor compatible en el puerto 8000, lo que facilita integrarlo en aplicaciones existentes que ya consumen la API de OpenAI.
- Investigación sobre cuantización: el checkpoint sirve como referencia reproducible de una receta W4A16 con mezcla de precisión (INT4, FP8, BF16, F32) para estudiar el impacto en calidad y latencia.
- Evaluación de decodificación especulativa: el drafter DFly2 incluido permite medir la ganancia de throughput frente a decodificación autoregresiva estándar en un modelo MoE grande.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas de serving del autor, no benchmarks de calidad:

| Métrica | Hardware | Resultado |
|---|---|---|
| Decodificación, una secuencia (4K) | 4× RTX 3090 | 112 tok/s |
| Decodificación, una secuencia (262K) | 4× RTX 3090 | 109 tok/s |
| Decodificación agregada, 8 peticiones concurrentes (8 conversaciones de 16K) | 4× RTX 3090 | 254 tok/s |
| Prefill con prompt de 100K | 4× RTX 3090 | 1.749 tok/s |
| Contexto máximo | 4× RTX 3090 | 262K |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: el checkpoint ocupa unos 142 GiB, distribuidos en cuatro GPU de 24 GB (96 GB de VRAM total) gracias a la cuantización W4A16 y a la caché KV en FP8.
- GPU validadas: 4× RTX 3090 (Ampere, sm86) según la model card; el autor remite a una matriz de hardware en el repositorio de Merlin para otras tarjetas.
- Memoria del host: 140 GiB disponibles antes del arranque, de los cuales unos 60 GiB se fijan para las tablas Engram.
- Disco: aproximadamente 142 GiB para los pesos, más el motor y las cachés.
- No cabe en una sola GPU de consumo; requiere un nodo multi-GPU.
- Despliegue: motor Merlin 3.0.2.5 (repositorio halt95/merlin-engine), con servidor compatible con la API de OpenAI; la librería declarada es vLLM y el formato compressed-tensors.
- Throughput y latencia: 112 tok/s en decodificación de una secuencia, 254 tok/s agregados con ocho peticiones y 1.749 tok/s de prefill con 100K de prompt, todo medido en 4× RTX 3090 con pensamiento activado y esfuerzo alto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware de referencia |
|---|---|---|---|---|---|
| Hy4-flash-W4A16-Merlin | 89,5B en safetensors (base MoE 220B) | 262.144 | W4A16 mixta con FP8 y BF16 | Tencent Hy License 1.0 | 4× RTX 3090 |
| tencent/Hy4-flash (base) | MoE 220B | 262.144 (según checkpoint derivado) | BF16/FP8 según variante | Tencent Hy License 1.0 | No disponible |
| tencent/Hy4-flash-FP8 | MoE 220B | No disponible | FP8 block-128 | Tencent Hy License 1.0 | No disponible |

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones completas de modelos alternativos de otros fabricantes para una comparación cuantitativa.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no se documenta cobertura multilingüe.
- No se documentan capacidades de tool calling, agentes ni visión; no deben asumirse.
- El estado del checkpoint es "testing" según el autor, por lo que no es una versión estable para producción crítica.
- La cuantización INT4 de los expertos enrutados con RTN sin calibración puede degradar la calidad frente al modelo base en BF16; no se han publicado evaluaciones de calidad que lo cuantifiquen.
- La licencia Tencent Hy License 1.0 no es de código abierto pleno; es necesario revisar sus términos antes de cualquier uso comercial.
- Requiere un nodo de cuatro GPU y 140 GiB de RAM de host, lo que limita su despliegue a infraestructura específica.
- Depende del motor Merlin 3.0.2.5 y de su rama concreta; no se garantiza compatibilidad con otras versiones o con vLLM estándar pese a la etiqueta de librería.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de fidelidad ni de sesgos.
- El repositorio tiene un volumen de descargas bajo (790) y pocas interacciones, lo que reduce la validación comunitaria del checkpoint.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/halt95/Hy4-flash-W4A16-Merlin
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Variante FP8 del base: https://huggingface.co/tencent/Hy4-flash-FP8
- Motor Merlin: https://github.com/halt95/merlin-engine
- Bench card: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.5/benchmarks/2026-11-27/Hy4-Flash-BENCH-CARD.md
- Changelog de Merlin: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.5/docs/CHANGELOG.md
- Matriz de hardware: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.5/docs/merlin/hardware-matrix.md
- Licencia: https://huggingface.co/halt95/Hy4-flash-W4A16-Merlin/blob/main/LICENSE
