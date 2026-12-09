# anasrz/keras-bio-esm2-t30-150m

## Resumen

anasrz/keras-bio-esm2-t30-150m es una conversion del modelo de lenguaje enmascarado de proteinas ESM-2 de 150 millones de parametros (facebook/esm2_t30_150M_UR50D) a Keras 3 nativo, con soporte multi-backend (TensorFlow, PyTorch y JAX). Lo publica el usuario anasrz bajo licencia MIT y esta disenado para integrarse en el ecosistema keras-bio, una libreria que empaqueta modelos biologicos en Keras 3.

El modelo original ESM-2 (Evolutionary Scale Modeling 2) es un transformer entrenado sobre secuencias de proteinas con el objetivo de masked language modeling, desarrollado por Meta AI. Esta version mantiene la arquitectura y los pesos del modelo original (30 capas, 150M parametros, 640 dimensiones de embedding) pero cambia el formato de pesos de safetensors/PyTorch a un formato consumible directamente por Keras 3, lo que permite ejecutarlo indistintamente sobre TensorFlow, PyTorch o JAX sin reescribir codigo.

Su relevancia es practica: facilita el despliegue de ESM-2 en pipelines de Keras, permite cambiar de backend sin tocar la logica del modelo y abre la puerta a entrenamiento y fine-tuning dentro del ecosistema Keras. Al ser una conversion 1:1, no introduce mejoras de rendimiento respecto al original; su valor esta en la portabilidad y la integracion con keras-bio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-like) para masked language modeling de proteinas |
| Parametros totales | 150 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ESM-2 original soporta hasta 1024 residuos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de secuencias de proteinas, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | formato nativo Keras 3 (compatible con TensorFlow, PyTorch y JAX); repo de 0.6 GB |

## Arquitectura y entrenamiento

El modelo es una conversion directa de facebook/esm2_t30_150M_UR50D, un transformer encoder de 30 capas con 150M parametros y embeddings de 640 dimensiones. El entrenamiento original de ESM-2 se realizo sobre UniRef50 con masked language modeling, enmascarando residuos de aminoacidos y prediciendolos a partir del contexto. No se ha realizado ningun reentrenamiento ni ajuste adicional en esta version: los pesos se han convertido al formato de Keras 3 conservando la semantica del modelo original.

La innovacion tecnica de esta ficha no esta en el modelo sino en el empaquetado: la conversion a Keras 3 multi-backend permite ejecutar el mismo modelo sobre TensorFlow, PyTorch o JAX con la misma API (ESM2ForMaskedLM.from_pretrained o keras_bio.hub.pull). No se dispone de informacion sobre el proceso exacto de conversion, el numero de tokens de entrenamiento original ni detalles de RLHF/DPO (no aplicables a un modelo de masked language modeling).

## Capacidades

- Masked language modeling sobre secuencias de proteinas: predice residuos enmascarados a partir del contexto.
- Generacion de embeddings de proteinas: representaciones vectoriales utiles para tareas downstream (prediccion de estructura, function prediction, etc.).
- Extraccion de caracteristicas por capa: acceso a representaciones intermedias del encoder.
- Ejecucion multi-backend: mismo codigo sobre TensorFlow, PyTorch o JAX gracias a Keras 3.
- Integracion con keras-bio: carga mediante ESM2ForMaskedLM o keras_bio.hub.pull.
- Soporte de fine-tuning dentro del ecosistema Keras (no confirmado explicitamente en la model card).
- No soporta tool calling, agentes, vision ni audio (es un modelo biologico, no conversacional).

## Casos de uso

- Anotacion funcional de proteinas: usar los embeddings del encoder para entrenar clasificadores de funcion proteica o localizacion subcelular sobre un dataset propio, aprovechando que el modelo ya captura informacion evolutiva.
- Prediccion de efectos de mutaciones: enmascarar un residuo y comparar la probabilidad asignada al aminoacido original frente a la variante mutante para estimar el impacto de la mutacion.
- Busqueda de proteinas por similitud: generar embeddings de secuencias y calcular similitud coseno para agrupar proteinas homologas o detectar familias.
- Preentrenamiento y fine-tuning en Keras: al estar en formato Keras 3 nativo, se puede integrar en pipelines de entrenamiento existentes sin salir del ecosistema Keras.
- Despliegue multi-backend en produccion: elegir TensorFlow, PyTorch o JAX segun la infraestructura disponible sin reescribir el codigo de inferencia.
- Investigacion en biologia computacional: usar el modelo como baseline reproducible en experimentos que ya dependen de Keras, evitando la dependencia de PyTorch/Hugging Face Transformers.
- Prototipado rapido: cargar el modelo con keras_bio.hub.pull en un notebook para explorar secuencias sin gestionar manualmente pesos y tokenizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.6 GB en precision completa (FP32) para los pesos; en FP16 alrededor de 0.3 GB. El consumo real depende del tamano de lote y la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en precision completa; A100, H100 o RTX 4090 para entrenamiento y lotes grandes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1060 6GB, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: Keras 3 sobre TensorFlow, PyTorch o JAX; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anasrz/keras-bio-esm2-t30-150m | 150M | no disponible (original: 1024) | Keras 3 multi-backend | MIT | Hugging Face (0 descargas) |
| facebook/esm2_t30_150M_UR50D | 150M | 1024 residuos | safetensors / PyTorch | MIT | Hugging Face (modelo original) |
| facebook/esm2_t33_650M_UR50D | 650M | 1024 residuos | safetensors / PyTorch | MIT | Hugging Face |
| Rostlab/prot_bert_bfd | 420M | 512 residuos | PyTorch | Academic (no comercial) | Hugging Face |

La comparativa se limita a modelos de la misma familia o categoria (protein language models). El modelo de esta ficha es funcionalmente identico a facebook/esm2_t30_150M_UR50D; la diferencia es el formato Keras 3 y la integracion con keras-bio.

## Limitaciones y advertencias

- Es una conversion 1:1: hereda todos los sesgos y limitaciones del ESM-2 original, incluido el sesgo hacia proteinas bien representadas en UniRef50.
- Riesgo de alucinacion: como modelo de masked language modeling, puede asignar alta probabilidad a residuos incorrectos en contextos poco representados; no debe usarse como unica fuente para validacion experimental.
- Contexto limitado: el ESM-2 original soporta hasta 1024 residuos; proteinas mas largas requieren truncamiento o estrategias de segmentacion.
- No es un modelo de lenguaje natural: no procesa texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks como MMLU o HumanEval.
- Licencia MIT: permite uso comercial, pero conviene revisar la licencia del modelo original (facebook/esm2_t30_150M_UR50D, tambien MIT) para confirmar compatibilidad.
- Modelo con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad; conviene verificar la fidelidad de la conversion frente al original antes de usarlo en produccion.
- No se dispone de informacion sobre cuantizacion, latencia ni throughput, lo que dificulta planificar despliegues a gran escala.
- La libreria keras-bio es poco conocida; el soporte y la documentacion pueden ser limitados.

## Enlaces

- Hugging Face: https://huggingface.co/anasrz/keras-bio-esm2-t30-150m
- Modelo original: https://huggingface.co/facebook/esm2_t30_150M_UR50D
- Libreria keras-bio (referencia en la model card): no se proporciona URL directa en la informacion disponible.
- Paper ESM-2 (Lin et al., 2022): https://www.biorxiv.org/content/10.1101/2022.07.20.500902v1 (referencia del modelo original, no incluida en la informacion proporcionada).
