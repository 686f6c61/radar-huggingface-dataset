# meta-models/Muse-Glimmer-1.5-30B-ExecuTorch

## Resumen

Muse Glimmer 1.5 30B ExecuTorch es una distribucion cuantizada en formato ExecuTorch del modelo multimodal Muse Glimmer 1.5 30B, publicado por meta-models bajo licencia Apache 2.0. El checkpoint esta pensado para ejecucion en dispositivo mediante el runtime ExecuTorch y la libreria muse-inference, que selecciona automaticamente la variante adecuada segun el hardware disponible. El modelo base tiene 30.000 millones de parametros y una pipeline de tipo image-text-to-text, es decir, acepta entradas de texto e imagen y genera texto conversacional.

La relevancia de esta distribucion radica en que ofrece variantes precompiladas y cuantizadas para Apple silicon (Metal), GPU NVIDIA (CUDA), GPU NVIDIA Blackwell con NVFP4 y GPU AMD (ROCm), incluyendo una ruta `native-int4/` que tambien funciona en CPU x86-64 de Linux. El repositorio ocupa 107,7 GB, lo que refleja el conjunto de checkpoints empaquetados para distintas plataformas. No se dispone de informacion publica sobre la arquitectura interna, la longitud de contexto ni los datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 30B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4, NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch (checkpoints cuantizados INT4 y NVFP4) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base Muse Glimmer 1.5 30B en la documentacion disponible. La model card de esta distribucion se limita a describir el empaquetado en ExecuTorch y las variantes por hardware, sin detallar si se trata de un transformer denso, un modelo de mezcla de expertos o una arquitectura hibrida, ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta distribucion es el empaquetado multiplataforma: se ofrecen checkpoints especificos para Apple silicon con cuantizacion INT4 (con y sin soporte de vision), NVIDIA GPU con INT4, NVIDIA Blackwell con NVFP4, AMD GPU con INT4 y una variante `native-int4/` compatible con CPU x86-64 de Linux. La libreria muse-inference se encarga de seleccionar y descargar el checkpoint adecuado segun el hardware detectado.

## Capacidades

- Generacion de texto conversacional de tipo image-text-to-text.
- Procesamiento de imagenes combinadas con texto (soporte de vision en las variantes `-text-vision/`).
- Modo solo texto disponible en las variantes `-text/`, sin necesidad de cargar el componente de vision.
- Ejecucion en dispositivo mediante el runtime ExecuTorch.
- Soporte de cuantizacion INT4 y NVFP4 para reducir el consumo de memoria.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, audio u otras capacidades especiales.

## Casos de uso

- Inferencia local en portatiles Apple silicon: las variantes `metal-int4-text/` y `metal-int4-text-vision/` permiten ejecutar el modelo en Mac con GPU Metal sin depender de servicios en la nube, usando cuantizacion INT4 para ajustar la memoria.
- Procesamiento de documentos con imagenes en equipos de escritorio con GPU NVIDIA: la variante `cuda-int4-text-vision/` permite tareas de comprension imagen-texto, como extraccion de informacion de capturas o documentos escaneados, en hardware consumer o profesional.
- Despliegue en GPU NVIDIA Blackwell (RTX 5090): la variante `cuda-nvfp4-text-vision/` aprovecha el formato NVFP4 para reducir el uso de memoria y aumentar el rendimiento en esa generacion de GPU.
- Ejecucion en GPU AMD: la variante `native-int4/` con el wheel ROCm de muse-inference permite usar el modelo en entornos AMD sin CUDA.
- Inferencia en CPU x86-64 de Linux: la misma variante `native-int4/` funciona sin GPU, lo que facilita pruebas, desarrollo y despliegues en servidores sin acelerador.
- Aplicaciones conversacionales multimodales en dispositivo: el modelo puede integrarse en asistentes locales que reciben texto e imagen y generan respuestas, manteniendo los datos en el propio equipo.
- Evaluacion y prototipado rapido: gracias a la seleccion automatica de checkpoint por hardware en muse-inference, un desarrollador puede probar el modelo en distintas plataformas sin reconfigurar manualmente el formato de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con cuantizacion INT4 un modelo de 30B requiere aproximadamente 15-18 GB de memoria para los pesos, y con NVFP4 un valor inferior, pero no se confirma en la documentacion.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090) para NVFP4; GPU NVIDIA con CUDA para INT4; GPU AMD con ROCm para `native-int4/`; Apple silicon con Metal para INT4.
- Compatibilidad con GPU consumer: si, segun las variantes documentadas (Apple silicon, RTX 5090, GPU NVIDIA y AMD).
- Opciones de despliegue: runtime ExecuTorch con la libreria muse-inference; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni especificaciones detalladas de modelos comparables en la misma categoria.

## Limitaciones y advertencias

- La model card advierte de que el soporte nativo de Muse Glimmer 1.5 aun no esta integrado en los motores upstream y que existe una guia temporal de inicio (GETTING_STARTED.md) para configurar y ejecutar el modelo.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion, limitaciones de contexto o cobertura idiomatica.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base y de las dependencias de ExecuTorch y muse-inference.
- El tamano del repositorio (107,7 GB) implica requisitos significativos de almacenamiento y ancho de banda para la descarga.
- Al tratarse de checkpoints cuantizados (INT4, NVFP4), puede haber perdida de precision frente al modelo base; no se documenta la magnitud de esa degradacion.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-ExecuTorch
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Variante NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Variante GGUF: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Repositorio muse-inference: https://github.com/meta-models/muse-inference#readme
