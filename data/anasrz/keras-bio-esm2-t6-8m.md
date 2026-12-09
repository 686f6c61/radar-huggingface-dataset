# anasrz/keras-bio-esm2-t6-8m

## Resumen

ESM-2 8M es un modelo de lenguaje enmascarado (masked language model) para secuencias de proteinas, originalmente desarrollado por Meta AI (Facebook) y convertido aqui por el usuario anasrz a Keras 3 nativo con soporte multi-backend (TensorFlow, PyTorch y JAX). El repositorio `anasrz/keras-bio-esm2-t6-8m` es una reimplementacion del checkpoint `facebook/esm2_t6_8M_UR50D`, orientada a su uso dentro del ecosistema `keras-bio` en lugar de la libreria original de Hugging Face Transformers.

El modelo pertenece a la familia ESM-2 (Evolutionary Scale Modeling), entrenada sobre secuencias de aminoacidos para capturar representaciones estructurales y funcionales de proteinas. Con solo 8 millones de parametros y 6 capas (de ahi el sufijo "t6"), es la variante mas pequena de la familia y esta pensada para tareas de prototipado, extraccion de embeddings y fine-tuning ligero en entornos con recursos limitados.

Su relevancia actual radica en la portabilidad: al estar implementado en Keras 3, permite ejecutar el mismo modelo sobre tres frameworks de deep learning distintos sin cambiar el codigo, lo que facilita la integracion en pipelines biologicos existentes y la experimentacion academica. La licencia MIT anade flexibilidad para uso comercial, aunque el repositorio no incluye informacion adicional sobre datos de entrenamiento ni evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-style) para masked language modeling |
| Parametros totales | 8 millones (aproximado, variante t6) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo original ESM-2 t6 admite hasta 1024 residuos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo sobre secuencias de proteinas, no lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | no disponible (pesos nativos Keras 3; el repositorio reporta 0.0 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder con 6 capas y aproximadamente 8 millones de parametros, entrenado con el objetivo de masked language modeling sobre secuencias de proteinas (vocabulario UR50D, correspondiente a los 20 aminoacidos estandar y simbolos especiales). La version original de Meta AI se entreno sobre UniRef50, un conjunto curado de secuencias proteicas; sin embargo, la model card de este repositorio no detalla el proceso de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO (lo cual es poco habitual en modelos de proteinas).

La innovacion tecnica de esta version concreta no reside en el entrenamiento sino en la conversion: se ha reimplementado en Keras 3 nativo con soporte multi-backend, lo que permite cargar los mismos pesos en TensorFlow, PyTorch o JAX mediante la abstraccion de Keras. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia.

## Capacidades

- Generacion de representaciones contextuales de proteinas a partir de secuencias de aminoacidos.
- Prediccion de tokens enmascarados (masked language modeling), util para inferir residuos faltantes o mutaciones probables.
- Extraccion de embeddings por residuo o por secuencia para tareas downstream (clasificacion, regresion, clustering).
- Fine-tuning sobre tareas especificas de biologia computacional (prediccion de estructura secundaria, solubilidad, estabilidad, etc.).
- Ejecucion multi-backend: mismo codigo sobre TensorFlow, PyTorch o JAX a traves de Keras 3.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues en el sentido de lenguaje natural.
- No incluye modo thinking, vision ni audio.

## Casos de uso

- Extraccion de embeddings para busqueda de proteinas similares: el modelo genera vectores por secuencia que pueden indexarse en bases vectoriales para recuperar homologos o proteinas funcionalmente relacionadas, aprovechando su tamano reducido para procesar grandes catalogos.
- Prediccion de residuos enmascarados en pipelines de anotacion: dado un alineamiento con posiciones desconocidas, el modelo puede rellenar aminoacidos probables y ayudar a priorizar hipotesis experimentales.
- Clasificacion de familias proteicas con fine-tuning ligero: al tener solo 8M de parametros, se puede ajustar sobre datasets pequenos en una unica GPU consumer, lo que lo hace adecuado para laboratorios con recursos limitados.
- Prototipado rapido en entornos academicos: sirve como modelo base para validar pipelines de experimentacion antes de escalar a variantes mayores de ESM-2 (650M, 3B, 15B).
- Integracion en aplicaciones Keras existentes: al ser nativo de Keras 3, puede insertarse como capa o modulo dentro de modelos mayores ya escritos en TensorFlow o JAX sin necesidad de adaptadores.
- Educacion y divulgacion: su tamano y licencia MIT lo hacen apropiado para cursos y tutoriales sobre modelos de lenguaje aplicados a biologia sin requerir infraestructura especializada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32, dado el tamano de 8M de parametros (32 MB de pesos mas activaciones y overhead del framework).
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una GTX 1650, RTX 3060 o incluso CPU es viable para inferencia.
- Cabe holgadamente en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: al ser Keras 3, se puede ejecutar con TensorFlow, PyTorch o JAX como backends. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLMs de lenguaje natural).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por secuencia en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| anasrz/keras-bio-esm2-t6-8m | 8M | no disponible | MIT | Hugging Face (keras-bio) | Conversion Keras 3 multi-backend |
| facebook/esm2_t6_8M_UR50D | 8M | 1024 residuos | MIT | Hugging Face (transformers) | Modelo original de Meta AI |
| facebook/esm2_t12_35M_UR50D | 35M | 1024 residuos | MIT | Hugging Face (transformers) | Variante mayor de la misma familia |
| facebook/esm2_t33_650M_UR50D | 650M | 1024 residuos | MIT | Hugging Face (transformers) | Variante grande, requiere GPU dedicada |

## Limitaciones y advertencias

- El repositorio reporta 0 descargas y 0 likes, y un tamano de 0.0 GB, lo que sugiere que los pesos podrian no estar efectivamente subidos o que el repositorio esta vacio en el momento de la consulta.
- No se documentan datos de entrenamiento, composicion del dataset ni proceso de conversion; la trazabilidad respecto al checkpoint original es limitada.
- Al ser un modelo de masked language modeling sobre proteinas, no es adecuado para generacion autoregresiva de texto ni para tareas de lenguaje natural.
- Riesgo de alucinacion en el sentido de predicciones biologicas plausibles pero incorrectas: cualquier uso en investigacion debe validarse experimentalmente.
- No se especifican sesgos; en el dominio proteico los sesgos provienen del dataset de entrenamiento original (UniRef50), que sobrerrepresenta organismos bien estudiados.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No hay informacion sobre cuantizacion, por lo que no se puede confirmar compatibilidad con formatos GGUF u ONNX.
- El pipeline de Hugging Face no esta definido, lo que puede dificultar la integracion con herramientas automaticas del hub.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anasrz/keras-bio-esm2-t6-8m
- Modelo original de Meta AI: https://huggingface.co/facebook/esm2_t6_8M_UR50D
- Paper ESM-2 (Lin et al., 2022): https://www.biorxiv.org/content/10.1101/2022.07.20.500902v1
- Repositorio oficial ESM de Meta AI: https://github.com/facebookresearch/esm
- Documentacion de Keras 3: https://keras.io/keras_3/
