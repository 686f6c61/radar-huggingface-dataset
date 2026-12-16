# Duckets/NVIDIA-Nemotron-3.5-Decision-8B-MLX-8bit

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B-MLX-8bit es una conversion no oficial al formato MLX (8 bits) del modelo NVIDIA Nemotron 3.5 Decision 8B, publicada por el usuario Duckets. El modelo original lo desarrolla NVIDIA y esta orientado a tareas de toma de decisiones ("decision"), con una plantilla de chat especifica que el autor de la conversion advierte que debe parsearse. Esta version esta pensada para ejecutarse en Apple Silicon y en LM Studio.

La relevancia de esta ficha es practica: permite ejecutar un modelo de 8B parametros en hardware Apple con cuantizacion de 8 bits, manteniendo la licencia OpenMDW-1.1 del modelo original. La conversion se realizo con mlx-lm 0.32.2 a partir del release oficial en BF16, y el autor indica que se verifico la carga y la generacion en LM Studio sobre Apple Silicon.

No se dispone de informacion detallada sobre arquitectura, datos de entrenamiento ni benchmarks en la informacion proporcionada; los campos correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de modelo base: ministral3 / nemotron) |
| Parametros totales | no disponible (el nombre indica 8B, dato no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

No se ha proporcionado informacion sobre la arquitectura interna del modelo original (tipo de transformer, atencion, capas, etc.). Las etiquetas del repo apuntan a `ministral3` y `nemotron` como familia de arquitectura, pero no se detalla su configuracion. Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La unica innovacion tecnica documentada en esta ficha es la propia conversion: se genero con mlx-lm 0.32.2 a partir del release oficial en BF16 de NVIDIA, cuantizada a 8 bits para MLX. El autor indica que la carga y la generacion se verificaron en LM Studio sobre Apple Silicon. Existe tambien una build MLX en precision completa en otro repositorio del mismo autor.

## Capacidades

- Generacion de texto y tareas de toma de decisiones (segun el nombre y la orientacion del modelo).
- Estilo de plantilla de decision: la salida en chat crudo puede incluir una etiqueta think suelta y repetir la eleccion dos veces, por lo que conviene parsear la decision o usar la plantilla `decision_template.jinja` incluida.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni agentes en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento: la model card menciona etiquetas think en la salida cruda, pero no se detalla un modo de pensamiento configurable.

## Casos de uso

- Ejecucion local en Apple Silicon: el modelo puede cargarse en LM Studio o con mlx-lm en equipos Mac con chip Apple, aprovechando la cuantizacion de 8 bits para reducir el uso de memoria frente al BF16 original.
- Clasificacion y seleccion de opciones: por su orientacion a "decision", puede emplearse para elegir entre alternativas en flujos automatizados, parseando la eleccion con la plantilla incluida.
- Prototipado de pipelines de decision en local: util para desarrolladores que quieran evaluar el modelo original de NVIDIA sin depender de infraestructura GPU en la nube.
- Integracion en aplicaciones de escritorio para macOS: al estar en formato MLX y verificarse en LM Studio, encaja en herramientas locales de asistencia o enrutado de decisiones.
- Evaluacion comparativa de cuantizaciones: permite comparar la build de 8 bits frente a la build MLX en precision completa del mismo autor para medir impacto en calidad y memoria.
- Investigacion reproducible: al mantener la licencia OpenMDW-1.1 y documentar el proceso de conversion (mlx-lm 0.32.2), sirve como referencia para reproducir conversiones MLX de modelos NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible de forma verificada. El tamano del repo es de 9.0 GB, lo que da una referencia aproximada del espacio en disco de los pesos en 8 bits; el autor no indica requisitos de memoria en ejecucion.
- GPU recomendadas: no disponible. El modelo esta orientado a Apple Silicon (MLX), no a GPU NVIDIA/AMD.
- Cabe en consumer GPU: no aplica directamente; esta pensado para Mac con chip Apple y LM Studio.
- Opciones de despliegue: mlx-lm y LM Studio (verificado por el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Decision-8B-MLX-8bit (esta ficha) | no disponible (nombre indica 8B) | no disponible | MLX 8-bit | openmdw-1.1 | Hugging Face (autor Duckets) |
| NVIDIA-Nemotron-3.5-Decision-8B-BF16 (original) | no disponible (nombre indica 8B) | no disponible | BF16 | openmdw-1.1 | Hugging Face (NVIDIA) |
| Duckets/NVIDIA-Nemotron-3.5-Decision-8B-MLX (precision completa) | no disponible (nombre indica 8B) | no disponible | MLX | openmdw-1.1 | Hugging Face (autor Duckets) |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de otras familias.

## Limitaciones y advertencias

- Conversion no oficial: el autor indica que todo el credito del modelo es de NVIDIA y que este repo es una conversion de formato no oficial bajo la misma licencia OpenMDW-1.1.
- Salida de chat cruda sucia: puede incluir una etiqueta think suelta y repetir la eleccion dos veces. No debe tratarse el texto crudo como salida limpia; hay que parsear la decision o usar `decision_template.jinja`.
- Requiere `custom_code`: el repo incluye codigo personalizado, lo que implica revisar la confianza del codigo antes de ejecutarlo en produccion.
- Sin datos de benchmarks, contexto ni idiomas: no se puede garantizar calidad ni cobertura multilingue a partir de la informacion disponible.
- Licencia OpenMDW-1.1: conviene revisar los terminos del modelo original de NVIDIA para uso comercial antes de desplegarlo.
- Orientado a Apple Silicon: no es directamente desplegable en infraestructura GPU convencional sin reconvertir el formato.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face (esta conversion): https://huggingface.co/Duckets/NVIDIA-Nemotron-3.5-Decision-8B-MLX-8bit
- Modelo base oficial (NVIDIA, BF16): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Build MLX en precision completa del mismo autor: https://huggingface.co/Duckets/NVIDIA-Nemotron-3.5-Decision-8B-MLX
