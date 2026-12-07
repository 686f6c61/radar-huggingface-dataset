# cyankiwi/K2-Horizon-3.7B-AWQ-INT4

## Resumen

K2-Horizon-3.7B es el miembro denso de menor tamano de la familia K2-Horizon, desarrollada por IFM. Se trata de un modelo decoder-only de aproximadamente 3,7 mil millones de parametros (1.887.951.864 parametros reales segun los pesos en safetensors) con una ventana de contexto nativa de 512K tokens (524.288), mantenida desde las etapas de midtraining. El modelo se distribuye con licencia Apache 2.0 y pesos abiertos, junto con el recetario de entrenamiento, los datos y el codigo de evaluacion.

La ficha que nos ocupa, `cyankiwi/K2-Horizon-3.7B-AWQ-INT4`, no es el modelo original sino una cuantizacion AWQ de 4 bits publicada por cyankiwi (version 26.05.01), calibrada con un dataset de contenido STEM y agentico. El repositorio ocupa 4,8 GB y esta pensado para inferencia con transformers y compressed-tensors, reduciendo los requisitos de memoria frente al checkpoint en precision completa.

Su relevancia actual reside en la combinacion de contexto muy largo (512K) con un tamano contenido que permite desplegarlo en hardware de gama media-alta, ademas de la publicacion de checkpoints intermedios que facilitan el estudio de la evolucion de capacidades durante el entrenamiento. Es un modelo unicamente en ingles segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (custom_code, `k2_horizon`) |
| Parametros totales | 1.887.951.864 (etiquetado comercial como 3.7B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 524.288 tokens (512K) nativo desde midtraining |
| Tipos de cuantizacion | AWQ INT4 (esta ficha); el modelo base se distribuye en precision completa |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (repo de 4,8 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso, sin mezcla de expertos, identificado con la arquitectura personalizada `k2_horizon` y que requiere `trust_remote_code` en transformers. La model card destaca que la ventana de 512K tokens es nativa a partir de las etapas de midtraining, no un extension posterior mediante tecnicas de interpolacion posicional. Se publican checkpoints intermedios para permitir el estudio de la progresion de capacidades a lo largo del entrenamiento.

El entrenamiento utiliza dos conjuntos de datos publicos: `IFM/K2-Horizon-Pretrain-Data` y `IFM/K2-Horizon-Midtrain-Data`, y el autor declara que tanto los datos como la receta y el codigo de entrenamiento son abiertos. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. La cuantizacion AWQ de esta ficha fue calibrada con datos de dominios STEM y agentico.

## Capacidades

- Generacion de texto conversacional en ingles, con etiqueta `conversational` en el repositorio.
- Razonamiento y tareas agenticas: la model card indica evaluacion en benchmarks agenticos, de codigo y de razonamiento.
- Procesamiento de contextos muy largos de hasta 524.288 tokens, util para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades de codigo y matematicas evaluadas por el autor en la misma bateria que el resto de la familia (resultados no reproducidos en esta ficha).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el pipeline es exclusivamente text-generation.
- Multilingue: limitado a ingles segun la model card.

## Casos de uso

- Analisis de repositorios y documentacion extensa: con 512K tokens de contexto puede ingerir bases de codigo o manuales completos en una sola pasada sin troceado, lo que simplifica pipelines de resumen y busqueda semantica.
- Asistentes conversacionales de dominio tecnico: su etiqueta conversacional y el calibrado AWQ sobre datos STEM lo hacen adecuado para soporte en entornos de ingenieria donde el historial de conversacion es largo.
- Procesamiento de contratos y expedientes legales: la ventana de contexto permite cargar documentos completos con anexos y mantener trazabilidad sobre referencias cruzadas dentro de la misma ventana.
- Generacion y revision de codigo en local: al ser un modelo de 3,7B cuantizado a 4 bits, puede ejecutarse en una unica GPU de consumo para tareas de autocompletado, revision de parches y generacion de tests en entornos con requisitos de privacidad.
- Investigacion sobre dinamica de entrenamiento: los checkpoints intermedios publicados permiten estudiar como emergen capacidades (contexto largo, codigo, razonamiento) a lo largo del preentrenamiento y midtraining.
- Despliegue en edge o entornos con VRAM limitada: la version INT4 de 4,75 GB encaja en GPUs de 8 GB, habilitando inferencia local para clasificacion, extraccion de entidades y resumen sobre corpus largos.
- Evaluacion comparativa de cuantizaciones: sirve como caso de estudio para medir la perdida de calidad de AWQ INT4 frente al checkpoint original en tareas agenticas y STEM.

## Benchmarks y rendimiento

La model card original incluye una tabla comparativa frente a Qwen3.5-4B, G9v3-3B, Granite 4.2-3B y Nemotron 3 Nano-4B, pero los valores numericos de las metricas no estan recogidos en la informacion proporcionada (la tabla aparece truncada). No se han publicado resultados de benchmarks en la informacion disponible para esta cuantizacion AWQ INT4 en concreto.

| Modelo | Parametros | Contexto | Licencia |
|---|---|---|---|
| K2-Horizon-3.7B | 3,7B | 512K | Apache 2.0 |
| Qwen3.5-4B | 4B | no disponible | no disponible |
| G9v3-3B | 3B | no disponible | no disponible |
| Granite 4.2-3B | 3B | no disponible | no disponible |
| Nemotron 3 Nano-4B | 4B | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para esta cuantizacion AWQ INT4: en torno a 2,5-3 GB de pesos (repo de 4,75 GB con overhead) mas cache KV; el contexto de 512K exige planificacion cuidadosa de memoria.
- GPU recomendadas para produccion: A100 40/80 GB o H100 para explotar el contexto completo; L40S como alternativa de coste medio.
- GPU de consumo: cabe en RTX 4090 (24 GB) y en tarjetas de 8-12 GB si se limita la longitud de contexto; con contexto completo se necesita offloading o GPUs de mayor memoria.
- Opciones de despliegue: transformers con `trust_remote_code` y compressed-tensors; vLLM y TGI para serving con soporte de cuantizacion AWQ; llama.cpp/Ollama solo si existe conversion GGUF, no confirmada en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| K2-Horizon-3.7B (esta ficha, AWQ INT4) | 3,7B | 512K | Apache 2.0 | Hugging Face, pesos abiertos |
| Qwen3.5-4B | 4B | no disponible | no disponible | referenciado en la model card |
| Granite 4.2-3B | 3B | no disponible | no disponible | referenciado en la model card |
| Nemotron 3 Nano-4B | 4B | no disponible | no disponible | referenciado en la model card |

La ventaja diferencial de K2-Horizon-3.7B frente a sus comparables es la ventana de 512K tokens nativa en un modelo de menos de 4B parametros, junto con la publicacion de datos, receta y checkpoints intermedios. Los datos de rendimiento comparado no estan disponibles con detalle numerico.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para produccion en castellano u otros idiomas sin evaluacion adicional.
- La cuantizacion AWQ INT4 puede degradar el rendimiento en tareas de razonamiento y codigo respecto al checkpoint original; no hay datos publicados de esa perdida para esta ficha.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en tareas de conocimiento factual y contextos muy largos donde la atencion se diluye.
- El contexto de 512K no garantiza recuperacion fiable de informacion en posiciones intermedias; conviene validar con pruebas de aguja en pajar.
- Requiere `trust_remote_code` por la arquitectura `k2_horizon`, lo que implica ejecutar codigo del repositorio; auditar antes de desplegar en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo derivado debe conservar los avisos correspondientes.
- El repositorio de la cuantizacion tiene pocas descargas (57) y ningun like en el momento de la consulta; no hay validacion comunitaria amplia.
- No se han publicado datos sobre sesgos, filtrado de contenido ni alineacion de seguridad en la informacion disponible.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/cyankiwi/K2-Horizon-3.7B-AWQ-INT4
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- Dataset de preentrenamiento: https://huggingface.co/datasets/IFM/K2-Horizon-Pretrain-Data
- Dataset de midtraining: https://huggingface.co/datasets/IFM/K2-Horizon-Midtrain-Data
- Dataset de calibracion AWQ: https://huggingface.co/datasets/cyankiwi/calibration
- Web del autor de la cuantizacion: https://cyan.kiwi/
- Perfil en Hugging Face: https://huggingface.co/cyankiwi
- Perfil en ModelScope: https://www.modelscope.ai/organization/cyankiwi
- X: https://x.com/cyankiwi_ai
- Reddit: https://www.reddit.com/r/cyankiwi/
