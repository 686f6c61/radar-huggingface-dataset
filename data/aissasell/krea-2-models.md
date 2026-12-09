# aissasell/Krea-2-Models

## Resumen

Krea-2-Models es un repositorio de checkpoints derivados de Krea-2-Turbo, un modelo de difusion para generacion de imagenes. El repositorio lo publica el usuario aissasell en Hugging Face y no contiene un modelo entrenado desde cero, sino una recopilacion de variantes afinadas (fine-tunes) y cuantizadas del modelo base krea/Krea-2-Turbo, empaquetadas para su uso en un Space de Hugging Face.

El contenido declarado son dos checkpoints en formato safetensors: uno orientado a estetica general (Muse By Stable Yogi Krea2, version v25 EXTENDED TURBO) y otro de contenido explicito (PornMaster Krea2, version v2 Turbo Int8). El repositorio esta etiquetado como `not-for-all-audiences` por la naturaleza de uno de sus componentes. El peso total del repositorio es de 221,2 GB, lo que sugiere la presencia de multiples archivos ademas de los dos enlazados en la model card.

El dato de parametros reportado por safetensors es de 12.820.073.036 (aproximadamente 12,8 mil millones), aunque no hay informacion que confirme a que archivo corresponde esa cifra ni si el modelo base comparte esa magnitud. No se dispone de informacion sobre arquitectura, contexto, licencia ni idiomas en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion segun el nombre y el pipeline de imagenes; no confirmado en la informacion) |
| Parametros totales | 12.820.073.036 (reportado por safetensors) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; uno de los archivos se denomina "Int8" |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors; el repositorio incluye la etiqueta `gguf` |
| Modelo base | krea/Krea-2-Turbo |
| Tamano del repositorio | 221,2 GB |
| Descargas | 23 |
| Likes | 1 |

## Arquitectura y entrenamiento

No hay informacion en la documentacion proporcionada sobre la arquitectura interna del modelo base Krea-2-Turbo ni sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Por el nombre "Turbo" y por el contexto de checkpoints de difusion con variantes "EXTENDED TURBO", es plausible que se trate de un modelo de difusion con destilacion para pocos pasos de muestreo, pero esto no se confirma en la informacion disponible.

Los dos checkpoints listados son derivados del modelo base: uno con estetica general y otro de contenido explicito, este ultimo con cuantizacion a 8 bits segun el nombre del archivo. No se documentan detalles de los datasets de ajuste fino, hiperparametros ni metodologia de merge o entrenamiento.

## Capacidades

- Generacion de imagenes a partir de prompts de texto, segun la naturaleza de los checkpoints de difusion.
- Variante orientada a estetica general (Muse By Stable Yogi Krea2 v25 EXTENDED TURBO).
- Variante de contenido para adultos (PornMaster Krea2 v2 Turbo Int8), etiquetada como no apta para todas las audiencias.
- Muestreo en pocos pasos probablemente habilitado por la denominacion "Turbo"; no confirmado en la informacion.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible.

## Casos de uso

- Generacion de ilustraciones para prototipado de producto: usar el checkpoint Muse By Stable Yogi para producir variaciones visuales rapidas de conceptos antes de encargar arte final.
- Creacion de assets para videojuegos indie: generar bocetos de personajes y entornos con el checkpoint de estetica general y refinarlos manualmente.
- Exploracion de estilos artisticos: comparar resultados entre el checkpoint base y el fine-tune para evaluar el efecto del ajuste estetico.
- Pruebas de pipelines de difusion en un Space de Hugging Face: el repositorio esta declarado explicitamente para ese fin, por lo que sirve como banco de pruebas de carga de checkpoints y cuantizaciones.
- Investigacion sobre contenido explicito y seguridad: el checkpoint PornMaster permite estudiar el comportamiento de filtros y clasificadores sobre salidas de contenido adulto en un entorno controlado.
- Evaluacion de cuantizacion Int8 en difusion: comparar el checkpoint PornMaster v2 Turbo Int8 con su equivalente en precision completa para medir perdida de calidad y ahorro de memoria.
- Demostraciones de generacion de imagenes en local: cargar los safetensors en un runtime con GPU y medir tiempos de inferencia por paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. Con 12,8 mil millones de parametros reportados y pesos en fp16, el modelo ocuparia del orden de 25 GB solo en pesos; en Int8, alrededor de 13 GB. Estas cifras son estimaciones a partir del recuento de parametros y no estan confirmadas para este repositorio.
- GPU recomendadas: no disponibles en la documentacion. Por el volumen de pesos, una GPU de 24 GB o mas (RTX 4090, A100 40 GB, H100) seria el punto de partida razonable para fp16.
- GPU de consumo: posible en RTX 4090 con cuantizacion Int8 o inferior; en tarjetas de 8-12 GB requeriria cuantizaciones mas agresivas no documentadas.
- Opciones de despliegue: el repositorio incluye la etiqueta `gguf`, lo que sugiere compatibilidad con llama.cpp o herramientas equivalentes para GGUF, aunque no se detallan los archivos. Para safetensors, el despliegue tipico seria mediante Diffusers o ComfyUI, no confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El repositorio incluye contenido explicito y esta marcado como `not-for-all-audiences`; no es adecuado para entornos sin control de acceso o para audiencias generales.
- La licencia no esta declarada, lo que impide determinar si el uso comercial esta permitido. Conviene verificar la licencia del modelo base krea/Krea-2-Turbo antes de cualquier despliegue en produccion.
- No hay informacion sobre sesgos del modelo base ni de los fine-tunes; los modelos de difusion suelen reproducir sesgos de representacion de sus datos de entrenamiento.
- Riesgo de generacion de contenido no deseado o de reproduccion de estilos protegidos; no se documentan filtros de seguridad.
- El dato de parametros (12,8 mil millones) no esta vinculado a un archivo concreto y podria no corresponder al modelo base ni a los checkpoints enlazados.
- El repositorio pesa 221,2 GB, muy por encima de lo que sugieren dos checkpoints de 12,8 mil millones de parametros; puede contener archivos adicionales no documentados.
- La model card enlaza archivos bajo la ruta `mpasila/Krea-2-Models`, distinta del ID del repositorio (`aissasell/Krea-2-Models`), lo que puede indicar una migracion o un error en los enlaces.
- No se documentan requisitos de hardware, versiones de librerias ni pasos de inferencia; la integracion en produccion requerira validacion propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aissasell/Krea-2-Models
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Checkpoint Muse By Stable Yogi Krea2 (CivitAI): https://civitai.red/models/2741166/muse-by-stable-yogi-krea2?modelVersionId=3149126
- Checkpoint PornMaster Krea2 (CivitAI): https://civitai.red/models/2735032/pornmaster-krea2?modelVersionId=3119653
- Archivo museByStableYogi_v25EXTENDEDTURBO.safetensors: https://huggingface.co/mpasila/Krea-2-Models/resolve/main/museByStableYogi_v25EXTENDEDTURBO.safetensors?download=true
- Archivo pornmasterKrea2_v2TurboInt8.safetensors: https://huggingface.co/mpasila/Krea-2-Models/resolve/main/pornmasterKrea2_v2TurboInt8.safetensors?download=true
