# keras/pythia_410m_en

## Resumen

Pythia 410M es un modelo de lenguaje de la familia Pythia, desarrollada por EleutherAI, y esta ficha corresponde a su version empaquetada para Keras Hub bajo el identificador `keras/pythia_410m_en`. El modelo original es un transformer decoder-only de 410 millones de parametros, entrenado sobre el corpus Pile, y forma parte de una suite de modelos disenada especificamente para facilitar la investigacion sobre el comportamiento de los LLM durante el entrenamiento (checkpoints intermedios, analisis de sesgos, mecanismos de interpretabilidad).

La version de Keras Hub es una conversion del modelo original a la libreria Keras, lo que permite cargarlo y ejecutarlo dentro del ecosistema Keras/TensorFlow/JAX sin depender de PyTorch. El sufijo `_en` indica que se trata de la variante entrenada principalmente en ingles. Su relevancia actual es acotada: no es un modelo competitivo para produccion, sino una pieza de infraestructura de investigacion y un ejemplo de portabilidad entre frameworks.

La model card disponible en el repositorio es practicamente vacia (solo incluye `library_name` y `pipeline_tag`), por lo que gran parte de los datos tecnicos de esta ficha se derivan del modelo original de EleutherAI y de la convencion de la familia Pythia, no de documentacion especifica del autor de la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-NeoX-style) |
| Parametros totales | 410 millones (modelo original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (modelo original) |
| Tipos de cuantizacion | no disponible en el repo de Keras Hub; el original admite fp16, int8 e int4 via herramientas externas |
| Idiomas soportados | ingles (sufijo `_en`); no disponible detalle oficial |
| Licencia | no disponible en el repo de Keras Hub (el original Pythia se publica bajo Apache 2.0) |
| Formato de pesos | Keras Hub (no safetensors ni GGUF en este repo) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia Pythia: transformer decoder-only con atencion causal, normalizacion tipo rotary embeddings, y una configuracion estandar de 24 capas, 16 cabezas de atencion y dimension oculta de 1024 para la variante de 410M. El entrenamiento original se realizo sobre el dataset Pile (aproximadamente 300.000 millones de tokens en total para la suite completa), con checkpoints publicados cada pocos miles de pasos para permitir estudios de evolucion del aprendizaje. No se aplico RLHF ni DPO de forma nativa; el modelo es un base model, no un modelo alineado.

La innovacion principal de Pythia no es arquitectonica sino metodologica: la publicacion de 154 checkpoints intermedios y la reproducibilidad completa del pipeline de entrenamiento. La version de Keras Hub simplemente reempaqueta los pesos en el formato de Keras para su uso con `keras_hub.models`, sin cambios en el entrenamiento ni en los datos.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento basico y continuacion de texto; no esta optimizado para tareas de razonamiento complejo.
- Generacion de codigo limitada (no es un modelo especializado).
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso estructurado.
- Capacidades multilingues muy limitadas: entrenado principalmente en ingles.
- No dispone de modo thinking ni de vision ni audio.
- Util como base model para fine-tuning e investigacion de interpretabilidad.

## Casos de uso

- Investigacion de interpretabilidad: al ser un modelo pequeno con checkpoints publicados, permite analizar como evolucionan las representaciones internas durante el entrenamiento sin coste elevado.
- Fine-tuning academico: sirve como punto de partida para experimentos de ajuste supervisado en tareas de clasificacion o generacion acotada en ingles.
- Educacion y docencia: su tamano (410M) permite ejecutarlo en portatiles y explicar el funcionamiento de un transformer decoder-only en clase.
- Pruebas de pipelines Keras: util para validar integraciones con Keras Hub, TensorFlow o JAX antes de escalar a modelos mayores.
- Generacion de texto de baja latencia en entornos con recursos limitados: adecuado para prototipos de chatbots simples en ingles.
- Estudio de sesgos: la familia Pythia se ha usado ampliamente para medir sesgos de genero y raza en modelos base; esta variante permite replicar esos analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio de Keras Hub no incluye metricas, y no se han proporcionado datos del modelo original en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,8-1 GB.
- VRAM estimada en int8: aproximadamente 0,4-0,5 GB.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, GTX 1660) e incluso en CPU para inferencia por lotes pequenos.
- Despliegue recomendado via Keras Hub (`keras_hub.models.GPTNeoXLMHead` o similar) sobre TensorFlow o JAX.
- Tambien es posible exportar los pesos a otros formatos (GGUF, safetensors) mediante conversion manual, aunque no se ofrece en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera alta velocidad en GPU consumer, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pythia 410M (Keras Hub) | 410M | 2048 | no disponible | Keras Hub |
| Pythia 410M (original) | 410M | 2048 | Apache 2.0 | Hugging Face (EleutherAI) |
| GPT-2 small | 124M | 1024 | MIT | Hugging Face |
| OPT-350M | 350M | 2048 | OPT-175B license | Hugging Face |

La comparativa se limita a modelos de tamano similar; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay documentacion oficial sobre sesgos, datos de entrenamiento ni evaluacion en este repositorio.
- Riesgo alto de alucinacion: es un modelo base sin alineacion, entrenado para continuar texto, no para responder con veracidad.
- Sesgos conocidos de la familia Pythia: se han documentado sesgos de genero, raza y religion en el corpus Pile.
- Contexto limitado a 2048 tokens, insuficiente para documentos largos.
- Soporte unicamente en ingles; el rendimiento en castellano sera pobre.
- Licencia no indicada en el repo de Keras Hub: verificar la licencia del modelo original (Apache 2.0) antes de uso comercial.
- No apto para produccion en tareas de alta precision sin fine-tuning y evaluacion adicional.
- El identificador `_en` sugiere una variante solo-ingles; no se garantiza ningun otro idioma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keras/pythia_410m_en
- Modelo original Pythia 410M: https://huggingface.co/EleutherAI/pythia-410m
- Paper de Pythia (EleutherAI): https://arxiv.org/abs/2304.01373
- Documentacion de Keras Hub: https://keras.io/keras_hub/
- Dataset Pile: https://huggingface.co/datasets/EleutherAI/pile
