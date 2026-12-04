# d9beuD/Qwen4-35B-A3B-oQ3h-mtp

## Resumen

Qwen4-35B-A3B-oQ3h-mtp es una cuantizacion MLX del modelo multimodal Qwen4-35B-A3B desarrollado por Qwen (Alibaba). El autor de la cuantizacion es d9beuD, que la ha generado con la herramienta oQh (oMLX v0.8.5) aplicando una cuantizacion de precision mixta calibrada con imatrix y rotacion de Hadamard sobre las proyecciones de los expertos enrutados. El objetivo es ofrecer una version de aproximadamente 31 GB que pueda ejecutarse en Macs con memoria unificada de 48 GB o mas, manteniendo el codificador de vision, la tabla de embeddings N-gram y la cabeza de prediccion multi-token (MTP).

El modelo base es un MoE multimodal con arquitectura qwen4_moe, disenado para tareas image-text-to-text. La cuantizacion resultante tiene un tamano efectivo de aproximadamente 4,34 bits por peso, con un 65,5% de los parametros a 4 bits, un 29,5% a 3 bits y el resto repartido entre 5, 6 y 8 bits. Los pesos del repositorio suman 28.149.086.867 parametros reales segun safetensors, aunque el nombre comercial del modelo base indica 35B totales con 3B activos.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de gran tamano en hardware Apple Silicon mediante el motor oMLX, que soporta la arquitectura qwen4_moe con decodificacion especulativa MTP. No obstante, requiere un runtime especifico (oMLX v0.8.5 o superior) y no es compatible con mlx-lm ni mlx-vlm estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (transformer MoE multimodal con vision encoder y MTP) |
| Parametros totales | 28.149.086.867 (segun safetensors); el modelo base se denomina 35B-A3B |
| Parametros activos | no disponible (el nombre del modelo base sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX safetensors con precision mixta: 8-bit (2,3%), 6-bit (1,7%), 5-bit (0,9%), 4-bit (65,5%), 3-bit (29,5%); tamano efectivo ~4,34 bits por peso; group size 64 por defecto (algunos modulos usan 32 o 128) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (con tensores oQh `.oqh_scales` y `.oqh_signs`), dtype bfloat16 en pesos no cuantizados |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de la familia Qwen4, con atencion estandar y expertos enrutados tipo switch_mlp en cada capa del decodificador. Incluye un codificador de vision, una tabla de embeddings N-gram y una cabeza de prediccion multi-token (MTP) con `mtp_num_hidden_layers: 1`, que permite decodificacion especulativa. La cuantizacion preserva estos componentes: el codificador de vision, la tabla N-gram y la cabeza MTP no se cuantizan con el plan oQh sino con el plan afín estandar.

El proceso de cuantizacion oQh aplica una rotacion de Walsh-Hadamard con signos aleatorios fijos sobre bloques de 256 canales de entrada a las 120 proyecciones de expertos enrutados (gate/up/down de cada capa). Las activaciones se rotan al vuelo mediante los kernels de oMLX, de modo que el modelo calcula la misma funcion. Los codigos son uniformes de 3 y 4 bits con una escala por fila de salida; los bytes ahorrados en las escalas se reinvierten en bits adicionales para las proyecciones con mayor error, igualando el tamano del build oQe. El error ponderado por Hessiana es un 24,7% inferior al redondeo simple sobre los tensores rotados.

La calibracion imatrix se realizo con el conjunto `oqe_code_multilingual` (1.024 muestras de 512 tokens, adaptativo entre 128 y 1.024 muestras en 8 rondas), transmitiendo una capa del decodificador a la vez desde el checkpoint bf16, sin modelo proxy. Se activaron 31.476 de 31.488 expertos enrutados (99,96%); 12 expertos no recibieron tokens de calibracion. El mapa de sensibilidad por capa se midio directamente sobre el checkpoint bf16.

## Capacidades

- Generacion de texto y razonamiento en el modelo base (capacidades heredadas, no verificadas de forma independiente en esta cuantizacion).
- Entrada de imagen: pipeline image-text-to-text con codificador de vision incluido.
- Prediccion multi-token (MTP) para decodificacion especulativa, que acelera la generacion en oMLX.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles; el conjunto de calibracion `oqe_code_multilingual` sugiere cobertura de codigo y varios idiomas, pero no se detalla.
- Tokenizer oficial de chat Qwen4 (`tokenization_qwen4.py`, `encoding_qwen4.py`, `tiktoken.model`) que requiere `trust_remote_code=True`.
- Plantilla de chat Jinja y tokenizer fast en `tokenizer-compat/` para herramientas que no ejecutan el encoder Python.

## Casos de uso

- Inferencia local multimodal en Mac: ejecutar el modelo en un Mac con 48 GB o mas de memoria unificada para tareas de imagen y texto sin depender de la nube, usando oMLX v0.8.5 o superior como servidor.
- Prototipado de asistentes sobre documentos con imagenes: el codificador de vision integrado permite procesar capturas, diagramas o formularios junto con texto en un mismo prompt.
- Generacion de codigo asistida en local: el conjunto de calibracion orientado a codigo multilingue sugiere buen comportamiento en tareas de programacion, adecuado para entornos de desarrollo con requisitos de privacidad.
- Decodificacion especulativa con MTP: usar la cabeza MTP para acelerar la generacion en oMLX en cargas de trabajo interactivas donde la latencia importa.
- Evaluacion de tecnicas de cuantizacion: comparar este build oQh (con rotacion Hadamard) frente al build oQe (sin rotacion) del mismo autor para medir el impacto de la rotacion en calidad y velocidad.
- Despliegue en estaciones de trabajo Apple Silicon para investigacion: servir el modelo mediante oMLX en un equipo de sobremesa para experimentos de vision-lenguaje sin GPU dedicada.
- Integracion en pipelines que requieren plantilla Jinja: usar `tokenizer-compat/` para conectar el modelo con frameworks que no soportan el encoder Python nativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 31 GB de pesos; se recomienda un Mac con mas de 31 GB de memoria unificada (el autor sugiere 48 GB).
- GPU recomendadas: no aplica GPU dedicada; el modelo es MLX y esta pensado para Apple Silicon. No se indica compatibilidad con CUDA.
- Cabe en consumer GPU: no, es un formato MLX para memoria unificada de Apple Silicon; no se distribuye en GGUF ni en formato para GPUs NVIDIA/AMD.
- Opciones de despliegue: exclusivamente oMLX v0.8.5 o superior, que sirve qwen4_moe a traves de su motor Qwen4 (texto, imagen y decodificacion especulativa MTP). mlx-lm y mlx-vlm estandar no soportan esta arquitectura. Los tensores oQh requieren los kernels oQh de oMLX; otros cargadores los rechazan por diseno.
- Latencia y throughput: no disponibles. El autor advierte que en oMLX v0.8.5 los tensores oQh aun no usan los kernels fusionados de decodificacion MoE, por lo que la decodificacion puede ser algo mas lenta que en el build oQe del mismo nivel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| d9beuD/Qwen4-35B-A3B-oQ3h-mtp (este) | 28,1B reales | no disponible | ~4,34 bits efectivos, oQh con rotacion Hadamard | Apache 2.0 | oMLX v0.8.5+ |
| d9beuD/Qwen4-35B-A3B-oQ3e-mtp | mismo tamano | no disponible | ~4,34 bits, sin rotacion | Apache 2.0 | oMLX v0.8.5+ |
| d9beuD/Qwen4-35B-A3B-oQ3-mtp | mismo tamano | no disponible | oQ estandar | Apache 2.0 | oMLX v0.8.5+ |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales | no disponible | bf16 | Apache 2.0 | oMLX (motor Qwen4) |

Los tres builds cuantizados del mismo autor comparten tamano y licencia; la diferencia principal es la tecnica de cuantizacion (oQh con rotacion, oQe sin rotacion y oQ estandar). El build oQh reduce el error ponderado por Hessiana un 24,7% frente al redondeo simple en los tensores rotados, pero puede ser mas lento en decodificacion por la falta de kernels fusionados en oMLX v0.8.5.

## Limitaciones y advertencias

- Requiere oMLX v0.8.5 o superior; no funciona en mlx-lm, mlx-vlm ni en otros cargadores que no implementen los kernels oQh.
- Los tensores `.oqh_scales` y `.oqh_signs` son rechazados por otros cargadores por diseno, lo que limita la portabilidad.
- La decodificacion puede ser mas lenta que en el build oQe del mismo nivel debido a la ausencia de kernels fusionados de decodificacion MoE para oQh en oMLX v0.8.5.
- 12 expertos enrutados no recibieron tokens de calibracion, por lo que su cuantizacion puede ser menos precisa en dominios no cubiertos por `oqe_code_multilingual`.
- El tokenizer requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python del repositorio.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion disponible.
- Idiomas soportados no especificados; el conjunto de calibracion sugiere cobertura de codigo multilingue, pero no se garantiza un rendimiento uniforme entre idiomas.
- Licencia Apache 2.0 heredada del modelo base, permisiva para uso comercial, pero sujeta a los terminos del modelo base Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la calidad de la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version oQe (sin rotacion): https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3e-mtp
- Version oQ estandar: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3-mtp
- Herramienta oQh (oMLX): https://github.com/jundot/omlx
- Informe de imatrix: `oq_imatrix_report.json` (en el repositorio)
- Documentacion del tokenizer: `README-tokenizer.md` (en el repositorio)
- Plantilla de chat y tokenizer fast: `tokenizer-compat/` (en el repositorio)
