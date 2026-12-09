# anasrz/keras-bio-progen2-medium

## Resumen

ProGen2-medium es un modelo de lenguaje de proteinas autorregresivo con 764 millones de parametros, originalmente desarrollado por Salesforce Research y convertido en este repositorio a Keras 3 nativo por el usuario anasrz. El modelo genera secuencias de aminoacidos token a token, lo que permite tareas de generacion condicionada, completado de secuencias y modelado de la distribucion de proteinas naturales.

La relevancia de esta ficha concreta no esta en el modelo en si, sino en su reimplementacion multi-backend: los pesos originales de `hugohrban/progen2-medium` se han portado a Keras 3, lo que permite ejecutar el mismo modelo sobre TensorFlow, PyTorch o JAX sin cambiar el codigo de carga. Esto facilita la integracion en pipelines existentes de cualquiera de los tres frameworks.

El repositorio ocupa 3,1 GB y se distribuye bajo licencia BSD-3-Clause. No se han publicado en la informacion disponible datos sobre el contexto maximo, los idiomas (en este caso, alfabeto de aminoacidos), la composicion del dataset de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (decoder-only), reimplementado en Keras 3 |
| Parametros totales | 764 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: secuencias de proteinas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | no disponible (repo de 3,1 GB, compatible con Keras 3) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de ProGen2-medium, un transformer decoder-only autorregresivo disenado para modelar secuencias de proteinas como lenguaje. El modelo original fue entrenado por Salesforce Research sobre grandes bases de datos de secuencias proteicas (UniProtKB, entre otras) y aprende la distribucion condicional de aminoacidos dada la secuencia previa. Esta version concreta no reentrena el modelo: convierte los pesos originales a capas nativas de Keras 3.

La innovacion tecnica del repositorio es el soporte multi-backend de Keras 3: la misma definicion del modelo puede ejecutarse sobre TensorFlow, PyTorch o JAX seleccionando el backend en tiempo de ejecucion. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o fine-tuning por preferencias.

## Capacidades

- Generacion autorregresiva de secuencias de proteinas (aminoacidos) token a token.
- Modelado de la probabilidad de secuencias proteicas (scoring de proteinas naturales o disenadas).
- Completado y extension de secuencias parciales.
- Generacion condicionada por familia o por prefijo de secuencia.
- Ejecucion sobre TensorFlow, PyTorch o JAX mediante el mismo codigo Keras 3.
- Carga directa mediante `ProGen2ForCausalLM.from_pretrained` o `keras_bio.hub.pull`.
- Soporte de tool calling, agentes, vision, audio y modo thinking: no disponible (fuera del alcance del modelo).

## Casos de uso

- Diseno de proteinas de novo: el modelo genera candidatos aminoacidicos partiendo de un prefijo o de una familia conocida, que despues se filtran con predictores estructurales como AlphaFold.
- Scoring de variantes: calcular la verosimilitud de una secuencia mutada frente a la natural permite priorizar variantes con posible impacto funcional.
- Completado de secuencias parciales: dado un fragmento N-terminal, generar extensiones plausibles para explorar el espacio de secuencias.
- Generacion condicionada por familia: fijar un contexto de familia proteica y muestrear secuencias coherentes con ese contexto para cribados in silico.
- Integracion en pipelines Keras/TensorFlow: al ser Keras 3 nativo, el modelo se puede insertar como capa o modulo dentro de un grafo mayor de TensorFlow o JAX sin salir del ecosistema.
- Prototipado rapido en JAX: investigadores que trabajan en JAX pueden cargar el modelo sin reescribir la implementacion, aprovechando JIT y vectorizacion.
- Educacion y experimentacion: el repositorio sirve como ejemplo de port de un modelo biologico a Keras 3 multi-backend para cursos o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3 GB solo para pesos (764 M x 4 bytes), mas activaciones y cache KV.
- VRAM estimada en fp16/bf16: aproximadamente 1,5 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 con margen; A100 o H100 para lotes grandes o secuencias largas.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB y similares.
- Opciones de despliegue: Keras 3 sobre TensorFlow, PyTorch o JAX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ProGen2-medium (este repo) | 764 M | no disponible | BSD-3-Clause | Hugging Face (Keras 3) |
| ProGen2-small | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| ProGen2-large | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| ESM-2 (familia) | 8 M a 15 B (segun variante) | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de dominio especifico: solo genera secuencias de aminoacidos; no es un modelo de lenguaje natural ni soporta instrucciones en lenguaje humano.
- Riesgo de generar secuencias no viables o no funcionales: la generacion debe validarse con herramientas estructurales y funcionales antes de cualquier uso experimental.
- Sesgos derivados del dataset de entrenamiento original (UniProtKB y similares): sobrerrepresentacion de proteinas bien estudiadas y sesgo hacia familias conocidas.
- No se documentan la longitud de contexto ni el vocabulario exacto en la informacion disponible.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin endorsement; conviene revisar las condiciones del modelo original de Salesforce antes de desplegar en produccion.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion por parte de la comunidad.
- La fecha de creacion del repositorio (2026-12-09) es posterior a la fecha actual en muchos entornos; verificar la integridad de los pesos antes de usarlos.
- No se documentan cuantizaciones oficiales ni formatos GGUF/ONNX.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anasrz/keras-bio-progen2-medium
- Modelo original convertido: https://huggingface.co/hugohrban/progen2-medium
- Paper de ProGen2 (Salesforce Research): no disponible en la informacion proporcionada
- Repositorio keras-bio: no disponible en la informacion proporcionada
- Documentacion de Keras 3: no disponible en la informacion proporcionada
