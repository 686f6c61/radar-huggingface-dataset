# Hanvitha-51/lsa-lora-qwen2-audio

## Resumen

LSA-LoRA es un conjunto de adaptadores PEFT (LoRA) publicados por Hanvitha-51 sobre el modelo base Qwen2-Audio-7B de Alibaba Qwen. No se trata de un modelo completo, sino de doce adaptadores especificos (tres acentos por cuatro folds de validacion cruzada por hablante) entrenados para mejorar el reconocimiento automatico del habla (ASR) en ingles hablado con acento no nativo. El proyecto se denomina "Phonetic Analysis and Linguistically-Aware Activation Steering for Accent-Robust ASR" y su objetivo es reducir la tasa de error de palabra (WER) en hablantes L2 (no nativos) sin reentrenar el modelo completo.

La innovacion principal es la asignacion no uniforme de rangos LoRA a lo largo de los bloques del codificador de audio: rangos 8, 12, 40, 12 y 8 distribuidos en cinco tramos de bloques (1-8, 9-15, 16-21, 22-28, 29-32), con una suma total de rango de 504 frente a los 512 de un LoRA uniforme de rango 16. Segun la model card, esta asignacion reduce el WER del 8,309 % al 7,823 % en el conjunto estricto de 3.762 enunciados de L2-ARCTIC.

El modelo es relevante para investigadores que trabajan en robustez de ASR frente a acentos, ya que demuestra que una distribucion no uniforme de la capacidad LoRA en el codificador de audio puede superar a un ajuste uniforme con un presupuesto de parametros similar. La licencia Apache 2.0 y el formato PEFT facilitan su reutilizacion sobre Qwen2-Audio-7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2-Audio-7B (transformer multimodal audio-texto) |
| Parametros totales | no disponible (adaptadores LoRA; el modelo base tiene 7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2-Audio-7B) |
| Tipos de cuantizacion | no disponible (adaptadores en safetensors; el base admite FP16/BF16) |
| Idiomas soportados | ingles con acentos no nativos (arabe, hindi, espanol como L1) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT) |
| Tamano del repo | 0,1 GB |
| Libreria | peft |
| Modelo base | Qwen/Qwen2-Audio-7B |
| Rango LoRA | 8 / 12 / 40 / 12 / 8 por tramos de bloques (suma 504) |
| Modulos adaptados | q_proj y v_proj del codificador de audio |

## Arquitectura y entrenamiento

Los adaptadores se aplican exclusivamente sobre las proyecciones `q_proj` y `v_proj` del codificador de audio del modelo Qwen2-Audio-7B, dejando intacto el resto de la red. La asignacion de rangos es no uniforme: bloques 1-8 con rango 8, bloques 9-15 con rango 12, bloques 16-21 con rango 40, bloques 22-28 con rango 12 y bloques 29-32 con rango 8. Esta distribucion concentra la capacidad de adaptacion en las capas intermedias del codificador, con una suma total de rango de 504, ligeramente inferior a los 512 de un LoRA uniforme de rango 16.

El entrenamiento se realizo durante cinco epocas con tasa de aprendizaje coseno y pico de 4e-5, tamano de lote efectivo 16, precision FP16, gradient checkpointing y semilla 1234, seleccionando el checkpoint con mejor perdida de validacion. El conjunto de datos es L2-ARCTIC, un corpus de habla inglesa de hablantes no nativos con acentos arabe, hindi y espanol como lengua materna. Se generaron doce adaptadores correspondientes a cuatro folds de validacion cruzada por hablante para cada uno de los tres acentos. No se especifica en la informacion disponible el numero total de tokens de audio ni la composicion exacta del dataset mas alla de la referencia a L2-ARCTIC.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles con acentos no nativos (L1 arabe, hindi y espanol).
- Transcripcion de audio a texto heredada del modelo base Qwen2-Audio-7B.
- Mejora de robustez frente a variacion fonetica y de pronunciacion en hablantes L2.
- Adaptacion especifica por acento y por fold de hablante (doce adaptadores seleccionables).
- Capacidades multimodales del modelo base (audio y texto) potencialmente disponibles, aunque no evaluadas en la model card.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.
- No se documentan capacidades de vision, audio generativo ni modo thinking.

## Casos de uso

- Transcripcion de entrevistas o grabaciones con hablantes no nativos: el adaptador correspondiente al acento del hablante reduce el WER frente al modelo base, util en entornos de investigacion sociolinguistica o atencion al cliente multilingue.
- Evaluacion de sistemas ASR en corpus academicos: los doce adaptadores permiten reproducir la Validacion cruzada por hablante de L2-ARCTIC y comparar metodologias de ajuste LoRA.
- Preprocesamiento de audio para pipelines de subtitulado: la reduccion de WER y CER (4,353 %) mejora la calidad de subtitulos automaticos en contenido con acento marcado.
- Investigacion en adaptacion eficiente de parametros: el esquema de rangos no uniformes sirve como referencia para estudiar la asignacion de capacidad LoRA en codificadores de audio.
- Sistemas de dictado o transcripcion para usuarios con acento no nativo: el adaptador especifico por acento puede integrarse en aplicaciones de accesibilidad o productividad.
- Benchmarking de robustez acentual: el conjunto de adaptadores permite medir la degradacion de ASR entre acentos y folds, informando decisiones de despliegue.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto estricto de 3.762 enunciados de L2-ARCTIC (union de los tres acentos):

| Sistema | WER | CER | PER derivado del texto | Exactos |
|---|---:|---:|---:|---:|
| LoRA uniforme rango 16 | 8,309 % | 4,625 % | 8,849 % | 2.227 |
| LSA-LoRA | 7,823 % | 4,353 % | 8,508 % | 2.293 |

El cambio pareado de WER es de -0,486 puntos porcentuales, con intervalo de confianza del 95 % de [-0,684, -0,305]. No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ya que el modelo es un adaptador ASR y no un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada: los adaptadores ocupan 0,1 GB; el modelo base Qwen2-Audio-7B requiere aproximadamente 14-16 GB en FP16 para inferencia.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para el modelo base en FP16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con FP16; en GPUs de 16 GB puede requerir cuantizacion del base o descarga parcial de capas.
- Opciones de despliegue: transformers + peft (receta oficial de la model card), vLLM con soporte de adaptadores LoRA, TGI con adaptadores PEFT; llama.cpp y Ollama no soportan Qwen2-Audio de forma nativa segun la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LSA-LoRA (este) | Adaptadores sobre 7B | no disponible | LoRA no uniforme en codificador de audio | Apache 2.0 | Hugging Face (PEFT) |
| LoRA uniforme rango 16 sobre Qwen2-Audio-7B | Adaptadores sobre 7B | no disponible | LoRA uniforme | Apache 2.0 | Referencia interna del paper |
| Whisper large-v3 | 1,55B | 30 s por ventana | Transformer encoder-decoder ASR | MIT | OpenAI / Hugging Face |
| Qwen2-Audio-7B (base) | 7B | no disponible | Multimodal audio-texto sin ajuste | Apache 2.0 | Hugging Face |

La comparacion con Whisper large-v3 es orientativa: Whisper es un modelo ASR dedicado con licencia MIT y amplia adopcion, mientras que LSA-LoRA es un adaptador de investigacion sobre un modelo multimodal. No se dispone de comparaciones directas de WER entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- El alcance linguistico se limita al ingles hablado con acentos arabe, hindi y espanol como L1; no se documenta soporte para otros idiomas o acentos.
- Los adaptadores deben seleccionarse segun el acento y el fold de hablante; un uso cruzado puede degradar el rendimiento respecto al modelo base.
- El conjunto de evaluacion es L2-ARCTIC (3.762 enunciados), de dominio y tamano acotados; la generalizacion a otros corpus no esta validada en la informacion disponible.
- Riesgo de alucinacion y errores de transcripcion inherentes al modelo base Qwen2-Audio-7B, no cuantificados en la model card.
- No se documentan sesgos demograficos o foneticos especificos mas alla del sesgo de los corpus de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2-Audio-7B tiene sus propios terminos que deben verificarse.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion externa de la comunidad.
- No se proporcionan datos de latencia, throughput ni consumo energetico para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hanvitha-51/lsa-lora-qwen2-audio
- Modelo base: https://huggingface.co/Qwen/Qwen2-Audio-7B
- Codigo fuente: https://github.com/Hanvitha-23/Accent-Robust-ASR
- Conjunto de test: https://github.com/Hanvitha-23/Accent-Robust-ASR/blob/main/TEST_SET.md
