# mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp es una cuantizacion mixta en formato MLX del modelo Mistral 5 Nano Preview (mistralai/NemoChonk-Nano-95B-A7B-Preview), publicada por la comunidad mlx-community. El modelo base es un mixture-of-experts (MoE) de 95,2B parametros totales y 6,7B activos que combina capas de atencion lineal con compuertas (gated linear attention) y atencion multi-query dispersa, con 512 expertos por capa MoE. Acepta texto e imagenes, e incluye el modelo de lenguaje, el codificador de vision y una cabeza de prediccion multi-token (MTP).

Esta variante emplea la cuantizacion de precision mixta oQ3e, que reduce los expertos enrutados a 3 bits y ajusta el resto de proyecciones segun la sensibilidad medida de cada capa, con un promedio efectivo de 3,992 bits por peso. El checkpoint completo ocupa aproximadamente 46,55 GiB (49,98 GB) frente a los pesos logicos de 100,16B, lo que facilita ejecutar un modelo de casi 100B en hardware Apple Silicon. Es relevante porque demuestra que un MoE grande con vision y MTP puede llevarse a un regimen de 3-4 bits manteniendo el formato nativo MLX, aunque requiere oMLX main hasta la version v0.8.6 para cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con gated linear attention y sparse multi-query attention; incluye vision encoder y cabeza MTP |
| Parametros totales | 95,2B (modelo base); 100,162B de pesos logicos en el checkpoint cuantizado (incluye vision y MTP) |
| Parametros activos | 6,7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ3e mixta: affine 3-bit grupo 64, MXFP4 grupo 32, affine 8-bit grupo 64, BF16 y FP32; promedio efectivo 3,992 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 512 expertos enrutados por capa MoE. Alterna capas de atencion lineal con compuertas y capas de atencion multi-query dispersa, una combinacion orientada a reducir el coste de atencion en contextos largos. El checkpoint incluye tres componentes: el modelo de lenguaje (95,192B de pesos logicos, 41,748 GiB), el codificador de vision (1,670B, 3,110 GiB) y la cabeza de prediccion multi-token (3,300B, 1,690 GiB), que permite decodificacion especulativa nativa.

La cuantizacion oQ3e se aplica directamente desde el checkpoint original de Mistral. Los expertos enrutados se cuantizan a 3 bits con grupo de 64 (90,048% de los pesos logicos, 3,50 bits/peso efectivos); las demas proyecciones se asignan a MXFP4, affine 8-bit o BF16 segun la sensibilidad medida por capa. Cada grupo se redondea con una matriz de importancia calculada sobre 128 muestras, y los codigos de los expertos enrutados se refinan contra activaciones de calibracion. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional (pipeline image-text-to-text).
- Comprension de imagenes mediante el codificador de vision integrado.
- Razonamiento multimodal: entrada combinada de texto e imagen.
- Prediccion multi-token (MTP) para decodificacion especulativa, orientada a reducir la latencia de generacion.
- Arquitectura MoE con 6,7B parametros activos, lo que reduce el coste computacional por token frente a un denso de 95B.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en local sobre Apple Silicon: el checkpoint de 46,55 GiB cabe en equipos con 64 GB o mas de memoria unificada, permitiendo conversaciones texto-imagen sin depender de la nube.
- Analisis de documentos con imagenes: el modelo puede recibir capturas, diagramas o paginas escaneadas junto con texto y responder preguntas sobre su contenido, aprovechando el codificador de vision integrado.
- Prototipado de aplicaciones de vision-lenguaje: util para desarrolladores que quieran evaluar un MoE de 95B con vision en Mac antes de desplegar la version completa en servidores.
- Generacion de texto de baja latencia: la cabeza MTP y los 6,7B parametros activos permiten decodificacion especulativa y un coste por token mucho menor que un modelo denso equivalente.
- Investigacion sobre cuantizacion de precision mixta: el checkpoint sirve como referencia reproducible de oQ3e con distribucion de bits documentada por componente y por tipo de almacenamiento.
- Evaluacion comparativa de cuantizaciones: al estar construido desde el checkpoint original de Mistral, permite medir la degradacion de calidad de 3,992 bits/peso frente a BF16 en tareas de texto e imagen.
- Despliegue en entornos sin GPU dedicada: al usar MLX, se ejecuta en hardware Apple con memoria unificada, útil para equipos de desarrollo con Mac Studio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 46,55 GiB (49,98 GB) en disco; la inferencia requiere al menos esa cantidad de memoria unificada o VRAM, mas overhead de contexto y activaciones.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (MLX no soporta CUDA); no se especifican modelos concretos en la informacion disponible.
- Cabe en consumer GPU: no en GPUs NVIDIA/AMD convencionales por el formato MLX; en Apple Silicon requiere configuraciones de 64 GB o superiores.
- Opciones de despliegue: oMLX main en el commit 89611ae o posterior (v0.8.6rc2 y anteriores no pueden cargarlo); la libreria es mlx. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp | 95,2B totales / 6,7B activos | no disponible | mistral-5-ecosystem-open-weight-license | MLX safetensors (oQ3e) | Cuantizacion 3,992 bits/peso, 46,55 GiB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | no disponible | mistral-5-ecosystem-open-weight-license | safetensors (original) | Modelo base sin cuantizar; mayor huella de memoria |
| Otros MoE de ~95B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Requiere oMLX main en el commit 89611ae o posterior; las versiones v0.8.6rc2 y anteriores no cargan el modelo.
- La cuantizacion a 3 bits en los expertos enrutados puede introducir degradacion de calidad frente al modelo base en BF16; no hay benchmarks publicados que la cuantifiquen.
- El modelo base es una version Preview, por lo que su comportamiento puede cambiar en versiones estables.
- Licencia mistral-5-ecosystem-open-weight-license: es necesario revisar LICENSE.md para conocer las restricciones de uso comercial.
- Solo funciona con MLX (hardware Apple); no hay pesos GGUF ni safetensors estandar para CUDA.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados y longitud de contexto: no disponibles, lo que limita la planificacion de despliegues multilingues o con contextos largos.
- El alcance del recuento de parametros no esta verificado; no debe inferirse el tamano de los pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- PR de soporte Mistral 5: https://github.com/jundot/omlx/pull/6567
- Commit de oMLX main: https://github.com/jundot/omlx/commit/89611ae6
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
