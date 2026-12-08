# kowanietz/Qwen3-4B-RepeatedSFT-LoRA-1e-4-Seed43

## Resumen

Qwen3-4B-RepeatedSFT-LoRA-1e-4-Seed43 es un adaptador LoRA entrenado por el usuario kowanietz sobre el modelo base Qwen/Qwen3-4B-Base. No se trata de un modelo completo, sino de un conjunto de checkpoints de un estudio en curso sobre fine-tuning supervisado repetido (SFT) aplicado de forma iterativa sobre un subconjunto fijo de 3.198 trazas de razonamiento extraidas del dataset allenai/Dolci-Think-SFT-7B. El objetivo del experimento es observar el comportamiento del modelo al repetir el mismo conjunto de datos durante multiples epocas con un orden fijo.

El adaptador se publica con cinco revisiones correspondientes a las epocas 1, 2, 4, 8 y 16, siendo la epoca 8 la revision por defecto. El entrenamiento usa un learning rate de 1e-4, rango LoRA 32, alpha 32 y tamano de batch efectivo 4, con semilla 43 tanto para el orden de datos como para la inicializacion. Ademas de los parametros LoRA, se entrenan cuatro filas de embeddings de tokens estructurales.

La relevancia de esta publicacion es fundamentalmente experimental: forma parte de un estudio sobre sobreentrenamiento y repeticion de datos en modelos de razonamiento, y el autor anuncia que el informe tecnico y el codigo de reproduccion se publicaran junto con el articulo. El computo fue proporcionado por el John von Neumann Institute for Computing en el supercomputador JURECA del Jülich Supercomputing Centre. Al no existir aun publicacion asociada, la informacion disponible sobre resultados y metodologia completa es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Base) con adaptador LoRA (PEFT) |
| Parametros totales | 4B en el modelo base; el adaptador LoRA anade un subconjunto no especificado (rango 32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B-Base) |
| Tipos de cuantizacion | no disponible (adaptadores en FP32; el modelo base admite las cuantizaciones habituales de Qwen3) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |
| Tamano del repositorio | 1,3 GB |
| Libreria | peft |
| Modelo base | Qwen/Qwen3-4B-Base |
| Rango LoRA / alpha | 32 / 32 |
| Learning rate | 1e-4 |
| Batch efectivo | 4 |
| Semilla | 43 |
| Dataset | allenai/Dolci-Think-SFT-7B (subconjunto de 3.198 trazas) y dakopi/dolci_think__train_3200 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Base, un transformer denso de 4.000 millones de parametros. El entrenamiento consiste en SFT con LoRA de rango 32 y alpha 32 sobre un subconjunto fijo de 3.198 trazas de razonamiento del dataset Dolci-Think-SFT-7B, con un orden de datos fijado por una permutacion con semilla 43 que se repite en cada epoca. El learning rate es 1e-4 y el batch efectivo es 4. Ademas de los parametros LoRA, se entrenan cuatro filas de embeddings correspondientes a tokens estructurales.

La innovacion metodologica del experimento es precisamente la repeticion controlada: el mismo conjunto de datos se reutiliza durante hasta 16 epocas con el mismo orden, lo que permite estudiar el efecto del sobreentrenamiento y de la repeticion de datos en la capacidad de razonamiento. Se publican checkpoints intermedios (epocas 1, 2, 4, 8 y 16) para facilitar el analisis comparativo. Los adaptadores conservan su precision original en FP32. No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron fases de RLHF o DPO posteriores.

## Capacidades

- Generacion de texto conversacional y continuacion de texto, heredadas del modelo base Qwen3-4B-Base.
- Razonamiento de tipo "thinking": el entrenamiento se realiza sobre trazas de razonamiento de Dolci-Think-SFT-7B, por lo que el adaptador esta orientado a producir cadenas de razonamiento (etiquetas think).
- Fine-tuning supervisado (SFT) sobre datos de razonamiento, con cinco checkpoints que permiten comparar el efecto de distintas epocas.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada; depende de las capacidades del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para este adaptador.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre repeticion de datos en SFT: el adaptador sirve como material de estudio para analizar como evoluciona el rendimiento al repetir el mismo dataset durante 1, 2, 4, 8 y 16 epocas, comparando los checkpoints publicados.
- Estudio de sobreentrenamiento y olvido catastrofico: al disponer de checkpoints intermedios con el mismo orden de datos, se puede medir la degradacion o mejora de capacidades a lo largo de las epocas.
- Reproduccion de experimentos de razonamiento: la semilla fija (43) y la permutacion fija permiten reproducir exactamente el orden de entrenamiento, util para validar resultados de estudios sobre SFT.
- Base para fine-tuning posterior: el adaptador de la epoca 8 puede servir como punto de partida para experimentos adicionales de ajuste sobre tareas de razonamiento especificas.
- Analisis de adaptadores LoRA de bajo rango: con rango 32 y alpha 32, es un caso practico para estudiar el impacto del rango en tareas de razonamiento sobre un modelo de 4B.
- Evaluacion comparativa de checkpoints: util para pipelines de evaluacion que comparen la calidad de las respuestas de razonamiento entre epocas y detecten el punto de rendimiento optimo antes del sobreentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el informe tecnico y el codigo de reproduccion se publicaran junto con el articulo, por lo que los datos de evaluacion aun no estan accesibles.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador LoRA sobre Qwen3-4B-Base, la VRAM depende del modelo base. En FP16 se estiman aproximadamente 8-9 GB; en cuantizacion de 8 bits, unos 5-6 GB; en 4 bits, unos 3-4 GB. Estas cifras son estimaciones a partir del tamano del modelo base y no estan confirmadas en la informacion proporcionada.
- GPU recomendadas: A100, H100 o L40S para inferencia en FP16 con throughput alto; RTX 4090, RTX 3090 o RTX 4080 para uso en consumer con cuantizacion.
- Cabe en GPU de consumo: si, con cuantizacion en 4 u 8 bits en GPUs de 8 GB o mas; en FP16 requiere al menos 12 GB.
- Opciones de despliegue: el adaptador es compatible con el ecosistema PEFT; se puede cargar con transformers + PEFT y servir con vLLM, TGI o llama.cpp tras fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-RepeatedSFT-LoRA-1e-4-Seed43 | 4B (base) + LoRA r32 | no disponible | Adaptador LoRA sobre Qwen3-4B-Base | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Base | 4B | no disponible en la informacion | Modelo base denso | apache-2.0 | Hugging Face |
| Adaptadores SFT comparables sobre Qwen3-4B | 4B (base) + LoRA | no disponible | Adaptador LoRA | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, contexto y licencia; el resto de metricas no esta disponible.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar Qwen/Qwen3-4B-Base y aplicar el adaptador con PEFT para su uso.
- El entrenamiento se realiza sobre un subconjunto pequeno (3.198 trazas) y repetido hasta 16 epocas, lo que puede provocar sobreajuste y degradacion de capacidades generales en las epocas mas altas.
- No se han publicado resultados de benchmarks ni evaluaciones independientes, por lo que no se puede verificar la calidad de las respuestas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documenta mitigacion especifica en este adaptador.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del modelo base y los del dataset Dolci-Think-SFT-7B.
- Limitaciones de contexto e idioma: no disponibles; dependen del modelo base Qwen3-4B-Base.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de entrenamiento.
- Estado experimental: el autor describe el trabajo como un estudio en curso y el informe tecnico aun no se ha publicado, por lo que la metodologia completa no es verificable.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kowanietz/Qwen3-4B-RepeatedSFT-LoRA-1e-4-Seed43
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset principal: https://huggingface.co/datasets/allenai/Dolci-Think-SFT-7B
- Dataset secundario: https://huggingface.co/datasets/dakopi/dolci_think__train_3200
- John von Neumann Institute for Computing: https://www.john-von-neumann-institut.de/
- Jülich Supercomputing Centre: https://www.fz-juelich.de/en/jsc
