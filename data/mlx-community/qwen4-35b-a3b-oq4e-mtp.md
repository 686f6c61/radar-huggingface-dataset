# mlx-community/Qwen4-35B-A3B-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-mtp es una cuantización de precisión mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje y visión de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. El checkpoint lo publica la comunidad mlx-community, especializada en adaptar modelos a Apple Silicon mediante el framework MLX. El modelo base activa 3.000 millones de parámetros de un total de 35.000 millones, combinando Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuertas (Gated Residual).

La particularidad de esta variante es que incorpora dos componentes adicionales sobre el backbone: una tabla de embeddings n-gram de 20.480 millones de parámetros (12,8 GB) y un módulo de predicción multi-token (MTP) de 859 millones de parámetros. El conjunto alcanza 56.823 millones de parámetros lógicos almacenados en 32,8 GiB. La cuantización oQ4e distribuye bits según la sensibilidad medida de cada capa, con un promedio efectivo de 4,958 bits por peso en el checkpoint completo y 4,797 en el backbone.

Es relevante para desarrolladores que trabajan en Mac con Apple Silicon y necesitan ejecutar localmente un modelo MoE multimodal con capacidades de razonamiento y predicción especulativa, sin renunciar a la licencia Apache 2.0 del modelo original. El repo se publicó el 4 de diciembre de 2026 y, en el momento de la consulta, no registra descargas ni valoraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con Gated DeltaNet, Qwen Sparse Attention (QSA) y Gated Residual; encoder de visión y cabecera MTP |
| Parametros totales | 56.823.261.843 (35.038B backbone + 20.480B n-gram + 0.447B vision + 0.859B MTP) |
| Parametros activos | 3B (según el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e de precisión mixta: affine 4-bit grupo 64, 6-bit grupo 64, 8-bit grupo 64 y 128, BF16; n-gram en affine 4-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantización oQ |
| Bits efectivos por peso | 4,958 (checkpoint completo); 4,797 (backbone) |
| Tamaño del repositorio | 35,2 GB |
| Requiere Trust Remote Code | Sí (tokenizador y render de chat ejecutan código Python del repo) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 35.000 millones de parámetros totales y 3.000 millones activos por token. La arquitectura combina Gated DeltaNet (una variante de atención lineal con estado recurrente) con Qwen Sparse Attention, y utiliza flujos residuales con compuertas. Incluye un encoder de visión de 447 millones de parámetros, lo que habilita la entrada image-text-to-text. Sobre el backbone se añaden dos módulos: una tabla de embeddings n-gram de 20.480 millones de parámetros que actúa como memoria de n-gramas y una cabecera MTP de 859 millones para decodificación especulativa multi-token.

La cuantización oQ4e, aplicada con oMLX v0.8.5, asigna bits por sensibilidad de capa medida y redondea cada grupo con una matriz de importancia (1024 muestras × 512 tokens) y un reajuste de escala y sesgo por mínimos cuadrados ponderados. Las escalas, sesgos y tensores no cuantizados (incluido el encoder de visión) se guardan en BF16. La tabla n-gram tiene su propia política de cuantización, con un mínimo de 4 bits y fuera del presupuesto de bits de los pesos residentes. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno sobre el backbone MoE de 35B con 3B activos.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el encoder de visión de 447M.
- Predicción multi-token (MTP) para decodificación especulativa y aceleración de la generación.
- Memoria de n-gramas de 20.480M parámetros que puede mantenerse en memoria o descargarse a SSD.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking: no confirmado en la información disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint MLX está pensado para ejecutarse con oMLX; con la opción SSD N-gram Offload el consumo de pesos baja a 20,9 GiB, lo que permite desplegarlo en equipos con memoria unificada de 32 GB o superior.
- Asistentes multimodales de escritorio: al aceptar entrada de imagen y texto, sirve para prototipos de análisis de capturas, documentos escaneados o interfaces gráficas sin enviar datos a la nube.
- Generación de texto con latencia reducida: la cabecera MTP añade predicción especulativa multi-token, útil en aplicaciones interactivas donde importa el throughput de decodificación.
- Experimentación con arquitecturas híbridas: Gated DeltaNet más QSA y Gated Residual lo convierten en banco de pruebas para investigar atención lineal frente a atención dispersa en entornos MLX.
- Sustitución de modelos densos en pipelines de investigación: con 3B activos por token, el coste computacional por paso es menor que el de un denso de 35B, lo que facilita barridos de hiperparámetros y evaluaciones repetidas.
- Prototipado de sistemas de recuperación aumentada con memoria n-gram: la tabla n-gram de 20.480M parámetros puede explorarse como mecanismo de memoria léxica complementaria al contexto.
- Docencia y demostraciones: licencia Apache 2.0 y formato MLX permiten distribuir el modelo en cursos y talleres sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos en memoria con tabla n-gram en memoria (modo por defecto): 35,2 GB / 32,8 GiB, más caché KV y buffers de ejecución.
- Pesos en memoria con SSD N-gram Offload activado: 22,4 GB / 20,9 GiB, más caché KV y buffers; la tabla de 12,8 GB permanece en SSD y se leen solo las filas necesarias por token.
- Hardware objetivo: Apple Silicon con MLX y oMLX v0.8.5 o superior. El modo por defecto requiere memoria unificada por encima de 32 GiB; el modo con offload a SSD puede caber en equipos de 32 GB.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas de forma nativa por este checkpoint MLX; para CUDA habría que recurrir a otras cuantizaciones del modelo base.
- Despliegue: oMLX con Trust Remote Code activado (obligatorio por el tokenizador y el render de chat). vLLM, llama.cpp, Ollama y TGI no son compatibles con este formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-mtp (este) | 56,8B (35B backbone) | 3B | no disponible | Apache 2.0 | MLX safetensors oQ4e | Hugging Face, requiere oMLX |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 | safetensors BF16 | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | 3B | no disponible | Apache 2.0 | no disponible | no disponible |

No se dispone de datos de rendimiento comparado ni de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizador y el render de chat ejecutan código Python incluido en el repositorio, lo que implica un riesgo de seguridad si no se audita el código antes de cargarlo.
- Solo compatible con MLX y oMLX; no funciona en vLLM, llama.cpp, Ollama ni TGI, lo que limita su uso a entornos Apple Silicon.
- El consumo de memoria por defecto (32,8 GiB solo en pesos) más caché KV puede superar la memoria unificada de muchos equipos; el modo con offload a SSD añade latencia de lectura.
- La cuantización a ~5 bits por peso puede degradar la calidad frente al modelo base en BF16, especialmente en tareas de precisión numérica o razonamiento largo.
- Sesgos conocidos: no disponibles en la información proporcionada; al heredar del modelo base, es previsible que arrastre los sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: no cuantificado en la información disponible; presente en cualquier modelo generativo de esta escala.
- Idiomas soportados y longitud de contexto: no disponibles, lo que impide garantizar cobertura multilingüe o ventanas largas en producción.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes de terceros incluidos en el repositorio.
- Repositorio sin descargas ni valoraciones en el momento de la consulta: no hay evidencia comunitaria de estabilidad o calidad de la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- Pull request de mejora oQe: https://github.com/jundot/omlx/pull/4930
- Pull request de refinamiento de redondeo oQe: https://github.com/jundot/omlx/pull/5292
