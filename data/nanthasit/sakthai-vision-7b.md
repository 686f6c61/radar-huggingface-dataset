# Nanthasit/sakthai-vision-7b

## Resumen

SakThai Vision 7B es un empaquetado en formato GGUF de LLaVA-1.5-7B, un modelo vision-language desarrollado por los autores de LLaVA y construido sobre Llama 2. El repositorio, publicado por el usuario Nanthasit dentro de la coleccion SakThai Model Family, no es un fine-tune propio: contiene los pesos cuantizados de LLaVA-1.5-7B junto con el encoder de imagen y el proyector necesarios para ejecutar inferencia multimodal con llama.cpp en CPU, sin conexion a internet.

El modelo resuelve la tarea image-text-to-text: responde preguntas en lenguaje natural sobre imagenes. Su relevancia practica reside en que permite desplegar un VLM de 7.000 millones de parametros en equipos sin GPU mediante cuantizacion Q4_K_M (4,1 GB para el modelo de lenguaje y 624 MB para el encoder visual), con una ventana de contexto de 4.096 tokens heredada de LLaVA-1.5.

La model card advierte de una correccion importante: versiones anteriores describian un fine-tune de Qwen2-VL-2B-Instruct con cuatro puntuaciones "verificadas" que no estaban respaldadas por ningun archivo de resultados. Los archivos actuales son LLaVA-1.5-7B y el modelo GGUF no ha sido evaluado end-to-end.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LLaVA-1.5 sobre Llama 2, con encoder visual CLIP y proyector MLP de 2 capas) |
| Parametros totales | 6.738.939.904 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (LLaVA-1.5 usa 4.096 tokens) |
| Tipos de cuantizacion | Q4_K_M para el modelo de lenguaje; F16 para el encoder visual y proyector |
| Idiomas soportados | en, th, zh (segun metadatos del Hub; la model card solo declara en y aclara que el tailandes no se ha probado) |
| Licencia | Llama 2 Community License |
| Formato de pesos | GGUF (llama.cpp); no compatible con transformers |

## Arquitectura y entrenamiento

La arquitectura corresponde a LLaVA-1.5-7B: un modelo de lenguaje Llama 2 de 7.000 millones de parametros combinado con un encoder visual CLIP y un proyector MLP de dos capas (`mm.0`, GELU, `mm.2`). El repositorio distribuye dos artefactos: `llava-1.5-7b-hf-q4_k_m.gguf` (4,1 GB, modelo de lenguaje cuantizado) y `mmproj-model-f16.gguf` (624 MB, encoder y proyector en F16). Se incluye ademas `mmproj-model-f16-fixed.gguf`, identico en pesos pero con la clave `clip.projector_type = "mlp"` insertada en los metadatos, necesaria para builds de llama.cpp de 2025 en adelante.

No se proporciona informacion sobre el dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO: esos datos corresponden al trabajo original de LLaVA y no aparecen en la model card de este repositorio. El unico cambio tecnico introducido por el autor es la conversion a GGUF y la correccion de metadatos mencionada. La model card indica que la correccion del mmproj no se ha verificado end-to-end: el archivo supera la comprobacion de metadatos, pero no se ha generado una respuesta completa sobre imagen porque la maquina de prueba tenia 3,6 GB de memoria y el cargador fue terminado antes de la generacion.

## Capacidades

- Generacion de texto a partir de imagenes: descripcion de escenas, objetos y atributos visuales (pipeline image-text-to-text).
- Respuesta a preguntas visuales (VQA) en conversaciones de un turno o multi-turno mediante plantilla de chat vicuna.
- Inferencia offline en CPU con llama.cpp (`llama-mtmd-cli`), sin dependencia de servicios en la nube.
- Conversacional: el repositorio esta etiquetado como `conversational` y `endpoints_compatible`.
- Multilingue segun metadatos del Hub (en, th, zh), aunque la model card solo declara ingles y advierte de que el tailandes no se ha probado.
- No se documenta soporte de tool calling, function calling, modo thinking, audio ni capacidades de agente.

## Casos de uso

- Descripcion de imagenes en local: ejecutar `llama-mtmd-cli` con el modelo Q4_K_M y el mmproj para obtener descripciones de fotografias en equipos sin GPU, aprovechando que el paquete completo ocupa unos 4,7 GB.
- Asistencia de accesibilidad: generar descripciones textuales de imagenes para personas con discapacidad visual en entornos air-gapped donde no se permite enviar datos a la nube.
- Clasificacion y etiquetado visual de bajo volumen: preguntas especificas sobre imagenes (por ejemplo, "que objeto aparece en la imagen") para tareas internas de catalogo o archivo, aceptando la tasa de error propia de un VLM de 7B.
- Prototipado de pipelines multimodales: validar flujos image-text-to-text con llama.cpp antes de migrar a `llava-hf/llava-1.5-7b-hf` en transformers o a un despliegue con GPU.
- Analisis de capturas y documentos simples: extraer contenido de imagenes con texto grande; la model card advierte de que el texto pequeno y los documentos densos son dificiles para el modelo.
- Educacion y demos offline: montar una demo local de VQA en portatiles o servidores CPU para ensenar conceptos de vision-language sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que este build GGUF no ha sido evaluado y remite a los resultados del modelo original en el proyecto LLaVA. Las puntuaciones "verificadas" de versiones anteriores de la tarjeta fueron retiradas por carecer de archivos de resultados que las respaldaran.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 4,7 GB en disco para el modelo Q4_K_M (4,1 GB) mas el mmproj F16 (624 MB). La model card reporta que una maquina con 3,6 GB de memoria fue insuficiente para cargar y generar.
- GPU recomendadas: no disponible en la informacion proporcionada; el repositorio esta orientado a CPU.
- GPU de consumo: no disponible; el enfoque declarado es `cpu-inference` con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server`); no es compatible con transformers ni con vLLM/TGI segun la informacion disponible. Hugging Face serverless no soportaba el repositorio en julio de 2026.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nanthasit/sakthai-vision-7b | 6.738.939.904 | no disponible | GGUF | Llama 2 Community License | Cuantizacion Q4_K_M de LLaVA-1.5-7B para llama.cpp |
| llava-hf/llava-1.5-7b-hf | 7B (aprox.) | no disponible | safetensors (transformers) | Llama 2 Community License | Modelo base original; requiere transformers |
| Qwen2-VL-2B-Instruct | 2B | no disponible | safetensors | no disponible | Mencionado en la model card como descripcion erronea de versiones previas; no es el contenido actual del repo |

## Limitaciones y advertencias

- Riesgo de alucinacion visual: la model card advierte de que el modelo puede describir cosas que no estan en la imagen; hay que verificar cualquier dato importante.
- Texto pequeno y documentos densos: el modelo tiene dificultades reconocidas en estas tareas.
- El tailandes no se ha probado, pese a que los metadatos del Hub listan th entre los idiomas; tampoco se ha probado en tareas de tool calling de SakThai.
- La correccion del mmproj (`mmproj-model-f16-fixed.gguf`) no se ha verificado end-to-end; el archivo original provoca errores en builds recientes de llama.cpp (por ejemplo, build 13499 de diciembre de 2026).
- Los archivos no cargan con transformers; para ese entorno debe usarse `llava-hf/llava-1.5-7b-hf`.
- Restricciones de licencia: Llama 2 Community License impone condiciones de uso comercial, politicas aceptables y obligaciones de atribucion; no es una licencia permisiva tipo Apache o MIT.
- No es un producto de Meta; la model card lo declara explicitamente.
- El repositorio no ha sido evaluado; no hay cifras de rendimiento propias que respalden su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-vision-7b
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-7b-hf
- Proyecto LLaVA: https://llava-vl.github.io/
- Licencia Llama 2: https://github.com/meta-llama/llama/blob/main/LICENSE
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
