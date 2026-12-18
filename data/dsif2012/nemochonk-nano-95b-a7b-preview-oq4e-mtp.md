# dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp es una cuantizacion nativa en formato oMLX oQ4e del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview (perteneciente a la familia Mistral Large 5), realizada por el usuario dsif2012. El checkpoint conserva el codificador de vision Pixtral de 30 capas y la cabeza nativa de decodificacion especulativa Lightning MTP de profundidad 3, y esta orientado a la ejecucion local en Apple Silicon mediante la libreria oMLX.

El modelo base es un MoE multimodal de 95B parametros totales con 7B activos, segun indica el propio nombre del checkpoint. La cuantizacion oQ4e combina expertos enrutados en OCP MXFP4 sin perdida con un tronco calibrado capa por capa con el conjunto oqe_code_multilingual (128 x 512 muestras) sobre los pesos originales. El resultado ocupa 54,5 GiB en disco y unos 58,44 GB de RAM activa, con un objetivo de Mac de 96 o 128 GB.

Su relevancia radica en que permite ejecutar un modelo multimodal de 95B parametros con vision y decodificacion especulativa en hardware de consumo Apple Silicon, algo que los formatos cuantizados convencionales no cubren de forma nativa para esta arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (model_type: mistral_large5) con codificador de vision Pixtral de 30 capas y cabeza MTP Lightning de profundidad 3 |
| Parametros totales | 95B (segun el nombre del checkpoint; recuento no verificado) |
| Parametros activos | 7B (segun el nombre del checkpoint; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (4 bits): expertos enrutados en OCP MXFP4 sin perdida y tronco calibrado con oQe; variantes de la familia en oQ3e y oQ2e |
| Idiomas soportados | no disponible |
| Licencia | mistral-research (hereda la Mistral Research License del modelo base) |
| Formato de pesos | safetensors en formato nativo oMLX (libreria omlx) |
| Tamano en disco | 54,5 GiB |
| RAM activa / pico | 58,44 GB / 58,74 GB (medido en Apple M5 Max, 128 GB) |
| Tiempo de carga en frio | 6,18 s |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de tipo mistral_large5 con 95B parametros totales y 7B activos, que integra un codificador de vision Pixtral de 30 capas para tareas de image-text-to-text. Incorpora una cabeza nativa de decodificacion especulativa Lightning MTP de profundidad 3 (prefijo mtp.*), que acelera la generacion sin necesidad de un modelo borrador externo. Los prompts puramente textuales omiten el torre de vision, por lo que no incurren en coste de computo adicional.

Esta ficha concreta no es un entrenamiento nuevo, sino una cuantizacion: los expertos enrutados se almacenan en OCP MXFP4 sin perdida y el tronco se calibra capa por capa con oqe_code_multilingual (128 x 512 muestras) sobre los pesos originales de mistralai/NemoChonk-Nano-95B-A7B-Preview. Se construyo con la rama main de jundot/omlx (PR #6567) y requiere mlx 0.32.5 o superior. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en modo multi-turno.
- Razonamiento paso a paso mediante etiquetas think, verificado en la model card con una comprobacion aritmetica (37 * 43 + 19 = 1610).
- Comprension de imagenes y texto (pipeline image-text-to-text) gracias al codificador de vision Pixtral de 30 capas.
- Decodificacion especulativa nativa mediante la cabeza Lightning MTP de profundidad 3, que acelera la generacion.
- Procesamiento de prompts de solo texto con omision del torre de vision, sin coste adicional.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac de gama alta: el checkpoint cabe en 58,44 GB de RAM activa, por lo que puede ejecutarse en equipos Apple Silicon de 96 o 128 GB (por ejemplo, M5 Max) sin GPU dedicada ni servicios en la nube, usando omlx serve.
- Analisis de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o paginas escaneadas combinando el codificador Pixtral con el tronco MoE.
- Asistente conversacional con razonamiento: el modo think verificado permite resolver problemas aritmeticos y de logica paso a paso en conversaciones multi-turno.
- Generacion acelerada en produccion local: la cabeza MTP de profundidad 3 reduce la latencia de decodificacion sin necesidad de configurar un modelo borrador, lo que simplifica el despliegue en un unico proceso.
- Prototipado de aplicaciones multimodales en investigacion: al estar bajo licencia mistral-research, es adecuado para experimentacion academica y evaluacion de arquitecturas MoE con vision en Apple Silicon.
- Evaluacion comparativa de cuantizaciones: la familia incluye variantes oQ4e, oQ3e y oQ2e con objetivos de 128, 64 y 48 GB de RAM, lo que permite medir el compromiso entre calidad y memoria en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medicion objetiva de la model card es una comprobacion de cordura aritmetica (37 * 43 + 19 = 1610, math_ok=True) y las metricas de carga: 54,5 GiB en disco, 6,18 s de carga en frio y 58,44 GB de RAM activa en un Apple M5 Max de 128 GB.

## Requisitos de hardware

- RAM: 58,44 GB activos y 58,74 GB de pico con torre de vision y MTP completos; objetivo de Mac de 96 o 128 GB.
- GPU recomendadas: Apple Silicon de gama alta (medido en Apple M5 Max, 128 GB). No hay datos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: no aplica en el sentido habitual; el checkpoint esta disenado para memoria unificada de Apple Silicon, no para VRAM de GPU dedicada.
- Opciones de despliegue: oMLX (jundot/omlx, rama main con commit 89611ae o PR #6567, mlx 0.32.5 o superior) mediante omlx serve. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo menciona que la cabeza MTP acelera la decodificacion.
- Variantes de menor huella: oQ3e orientada a Mac de 64 GB y oQ2e orientada a 48 o 64 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato / hardware |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp (esta ficha) | 95B totales / 7B activos (no verificado) | no disponible | Si (Pixtral, 30 capas) | mistral-research | oMLX oQ4e, Apple Silicon 96/128 GB |
| NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp | 95B / 7B (no verificado) | no disponible | Si | mistral-research | oMLX oQ3e, Mac 64 GB |
| NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp | 95B / 7B (no verificado) | no disponible | Si | mistral-research | oMLX oQ2e, Mac 48/64 GB |
| NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-MXFP8-MTP | 95B / 7B (no verificado) | no disponible | No (solo texto) | mistral-research | MLX MXFP4/MXFP8, mlx-lm |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de otros autores.

## Limitaciones y advertencias

- Licencia mistral-research: hereda la Mistral Research License del modelo base, lo que restringe el uso comercial; es necesario revisar LICENSE.md antes de cualquier despliegue productivo.
- El recuento de parametros (95B totales / 7B activos) procede del nombre del checkpoint y no esta verificado; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de el.
- La cuantizacion oQ4e introduce perdida potencial en el tronco respecto a los pesos originales, aunque los expertos enrutados se conservan en MXFP4 sin perdida.
- Requiere una version concreta de oMLX (rama main, commit 89611ae o PR #6567) y mlx 0.32.5 o superior; versiones anteriores no soportan model_type mistral_large5.
- No hay datos publicados sobre sesgos, tasa de alucinacion, idiomas soportados ni longitud de contexto, por lo que no pueden evaluarse riesgos especificos en esos ambitos.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 18 de diciembre de 2026, por lo que no existe validacion comunitaria.
- El despliegue esta limitado a Apple Silicon; no se documenta soporte para CUDA, ROCm ni otras plataformas.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio oMLX: https://github.com/jundot/omlx
- Variante oQ3e: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp
- Variante oQ2e: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp
- Variante Uncensored oQ4e: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ4e-mtp
- Variante Uncensored oQ3e: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ3e-mtp
- Variante Uncensored oQ2e: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ2e-mtp
- Checkpoint MLX solo texto: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-MXFP8-MTP
- Pull request de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2203
