# MahmutCanBoran/mbart-audi-diagnosis-agent

## Resumen

mbart-audi-diagnosis-agent es un ajuste fino del modelo facebook/mbart-large-50-many-to-many-mmt publicado por el usuario MahmutCanBoran. Se trata de un modelo seq2seq basado en la arquitectura mBART-50 de 611,1 millones de parametros, entrenado para convertir descripciones en lenguaje natural de sintomas de vehiculos Audi en diagnosticos tecnicos probables. El problema que aborda es el diagnostico asistido de averias cronicas tanto en motores de combustion como en vehiculos electricos.

El autor indica que el ajuste se realizo sobre aproximadamente 4.900 pares sinteticos de sintoma y explicacion, generados de forma sintetica (no se especifica la procedencia ni el metodo de generacion de dichos pares). El modelo se distribuye bajo licencia MIT con pesos en formato safetensors y se acompaña de una demo en Streamlit publicada en Hugging Face Spaces que realiza inferencia en tiempo real con Transformers.

Su relevancia es limitada pero concreta: demuestra un caso de uso vertical de un modelo seq2seq multilingue de base para una tarea de dominio muy restringido (diagnostico automotriz de marca), con un pipeline de despliegue sencillo. Con 47 descargas y 4 likes en el Hub, se trata de un modelo de nicho, probablemente experimental o de portafolio, sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50), seq2seq para generacion texto-a-texto |
| Parametros totales | 611.129.542 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base mBART-50 soporta secuencias de hasta 1024 tokens, aunque la model card no lo explicita) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en fp32/bf16 sin variantes GGUF, AWQ ni GPTQ publicadas) |
| Idiomas soportados | en (segun metadatos del Hub, aunque el modelo base mBART-50 es multilingue en 50 idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | facebook/mbart-large-50-many-to-many-mmt |
| Tamano del repositorio | 17,1 GB |
| Descargas / likes | 47 / 4 |
| Fecha de creacion | 2025-06-14 |
| Ultima actualizacion | 2026-12-24 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mBART-50 de Facebook AI: un transformer encoder-decoder con atencion completa, tokenizador SentencePiece y un vocabulario compartido entre idiomas de 250.027 tokens. El ajuste parte de los pesos de facebook/mbart-large-50-many-to-many-mmt, que fue entrenado por denoising con texto multilingue en 50 idiomas. El autor no documenta la estrategia de ajuste (hiperparametros, numero de epocas, tasas de aprendizaje) ni si se congelaron capas.

Los datos de entrenamiento declarados consisten en aproximadamente 4.900 pares sinteticos de sintoma y explicacion, cubriendo averias de motores de combustion y de vehiculos electricos. No se especifica el metodo de generacion de esos pares (si fueron creados por LLM, plantillas o reglas), ni la composicion exacta del dataset, ni si hubo evaluacion con datos retenidos. No hay mencion a RLHF, DPO ni a tecnicas como decodificacion especulativa o atencion lineal: es un ajuste supervisado convencional de seq2seq.

## Capacidades

- Generacion de texto texto-a-texto: recibe una descripcion de sintoma en lenguaje natural y devuelve una explicacion del diagnostico probable.
- Dominio especifico Audi: el ajuste esta orientado a frases y problemas asociados a vehiculos de la marca Audi.
- Cobertura de motores de combustion y vehiculos electricos en los datos de entrenamiento.
- Respuesta en lenguaje tecnico natural en ingles.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think) ni capacidades multimodales (vision, audio).
- Aunque el modelo base es multilingue en 50 idiomas, los metadatos del ajuste solo declaran ingles.

## Casos de uso

- Asistente de diagnostico preliminar en taller: el propietario o mecanico describe un sintoma ("ruido de cascabeleo al acelerar en un A4 40 TDI") y el modelo sugiere una causa probable. Es adecuado porque el ajuste se hizo precisamente sobre ese esquema sintoma-explicacion y el pipeline de generacion es directo con transformers.
- Triaje de incidencias en servicio posventa: un sistema clasifica las descripciones textuales de averias recibidas en un formulario y ofrece una primera explicacion antes de que un tecnico revise el caso.
- Demo interactiva o chatbot web: la model card proporciona un `app.py` de Streamlit que carga el modelo con transformers y ejecuta `model.generate` con `max_new_tokens=96`, listo para desplegar en Spaces o localmente.
- Generacion de borradores de explicacion para base de conocimiento: el modelo puede producir descripciones iniciales que un tecnico edita y valida antes de publicar en una wiki interna de averias.
- Prototipado de clasificadores de averia por dominio: los pares generados y el ajuste sirven como base para construir un clasificador o un sistema de recuperacion sobre sintomas automotrices.
- Educacion tecnica: explicar sintomas comunes de motores de combustion y electricos a usuarios no expertos, con salida redactada en tono tecnico.
- Investigacion sobre ajuste seq2seq vertical: ejemplo reproducible de ajuste de mBART-50 sobre datos sinteticos pequenos y su evaluacion cualitativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe cualitativamente la capacidad del modelo y no reporta metricas como MMLU, BLEU, ROUGE, exact match ni HumanEval, ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: el modelo tiene 611,1 M de parametros, por lo que la inferencia completa en fp32 necesita aproximadamente 2,5-3 GB de VRAM (pesos mas buffers de atencion y KV cache). En bf16/fp16, aproximadamente 1,3-1,8 GB. Con cuantizacion de 8 bits (si se aplica manualmente) estaria alrededor de 0,7-1 GB, aunque el repositorio no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona bien en RTX 3090, RTX 4090, A10, L4, A100 o H100, aunque el modelo es pequeno y no requiere GPUs de datacenter.
- SI cabe en GPU de consumo: cabe holgadamente en RTX 3060 6 GB, RTX 3070 8 GB, RTX 4060 8 GB, y tambien en GPU integradas o en CPU para uso puntual.
- Opciones de despliegue: transformers (`AutoModelForSeq2SeqLM`), Streamlit (incluido en la model card), tambien puede cargarse con accelerate (`device_map="auto"`). No hay variantes GGUF publicadas, por lo que llama.cpp u Ollama no estan disponibles sin conversion manual; TGI y vLLM son soportados tecnicamente por la arquitectura mBART-50, aunque no se documenta su uso con este modelo.
- Latencia y throughput: no se dan cifras. Para un modelo seq2seq de 611 M en una GPU consumer, la generacion de hasta 96 tokens suele ser del orden de decenas a cientos de milisegundos, aunque no hay mediciones publicadas.
- Tamano del repositorio: 17,1 GB, lo que sugiere que se almacenan varios checkpoints o artefactos adicionales ademas del archivo de pesos del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Idiomas |
|---|---|---|---|---|---|
| mbart-audi-diagnosis-agent | 611,1 M | no disponible | Ajuste seq2seq para diagnostico Audi | MIT | en (metadatos) |
| facebook/mbart-large-50-many-to-many-mmt | ~611 M | 1024 tokens (documentado en el paper) | Traduccion multilingue generica | MIT | 50 idiomas |
| mt5-base (Google) | ~580 M | 512-1024 tokens | Seq2seq multilingue generico | Apache 2.0 (mt5) | ~100 idiomas |
| T5-base (Google) | ~220 M | 512 tokens | Seq2seq generico en ingles | Apache 2.0 | en |

La comparativa mas util es contra el modelo base: mbart-audi-diagnosis-agent es un ajuste especializado de un modelo generico, con un vocabulario de dominio restringido y sin benchmarks. Frente T5 y mt5, el modelo de Audi ofrece un ajuste especifico pero sin cuantizacion publicada ni datos de rendimiento numéricos. Los datos de contexto del propio modelo no estan documentados.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evaluacion cuantitativa publicada, por lo que su utilidad real en produccion es incierta.
- Entrenamiento sobre ~4.900 pares sinteticos: los datos sinteticos pueden introducir patrones artificiosos y no reflejar la distribucion real de sintomas de clientes.
- Riesgo de alucinacion: como modelo generativo seq2seq entrenado sobre pares sinteticos, puede inventar causas plausibles pero incorrectas. Cualquier diagnostico debe validarlo un tecnico cualificado.
- Sesgo de marca: el ajuste esta limitado a Audi; no se ha verificado su comportamiento fuera de esa marca o dominio.
- Idioma: los metadatos solo declaran ingles; aunque el base es multilingue en 50 idiomas, el ajuste no documenta comportamiento en castellano u otros idiomas, y el tokenizador mBART puede degradarse en frases cortas en otros idiomas.
- Licencia MIT: permite uso comercial sin restricciones explicitas. No obstante, el uso en produccion debe acompanarse de avisos legales y de responsabilidad sobre diagnosticos generados automaticamente.
- Contexto: no se declara el maximo de tokens de entrada soportado por este ajuste; el pipeline de ejemplo usa textos cortos y `max_new_tokens=96`. Para descripciones largas conviene comprobar empiricamente el comportamiento.
- Repositorio con 17,1 GB: el peso del repo sugiere archivos adicionales (probablemente checkpoints intermedios o logs de TensorBoard), lo que puede complicar el despliegue y descarga en entornos limitados.
- Ausencia de cuantizaciones publicadas: no hay GGUF, AWQ ni GPTQ listas para usar, por lo que no se puede desplegar directamente en llama.cpp u Ollama sin conversion manual.
- El modelo no se ha validado con evaluaciones de robustez (jailbreaks, prompts adversarios) ni de sesgo. Uso recomendado solo como propotipo o asistente con supervision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MahmutCanBoran/mbart-audi-diagnosis-agent
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/MahmutCanBoran/audi-insight-ai-space
- Modelo base facebook/mbart-large-50-many-to-many-mmt: https://huggingface.co/facebook/mbart-large-50-many-to-many-mmt
- Paper mBART: https://arxiv.org/abs/2001.08210
- Streamlit: https://streamlit.io/
- Documentacion de Transformers (mBART): https://huggingface.co/docs/transformers
