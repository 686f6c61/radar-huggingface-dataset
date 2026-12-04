# mradermacher/Lugha-Llama-8B-wura-GGUF

## Resumen

Lugha-Llama-8B-wura-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo base Lugha-Models/Lugha-Llama-8B-wura, publicada por el usuario mradermacher. El modelo original es un ajuste fino de Llama 3.1 8B orientado al idioma suajili (wura), aunque la model card del repositorio cuantizado unicamente declara soporte para ingles. Esta version cuantizada no introduce cambios arquitectonicos: se limita a ofrecer los pesos del modelo base en distintos niveles de compresion para facilitar su despliegue en hardware de consumo.

El modelo cuenta con 8.030.261.312 parametros totales (segun los safetensors del modelo base) y hereda la arquitectura transformer densa de Llama 3.1, junto con su ventana de contexto y su licencia Llama 3.1. La relevancia de esta publicacion radica en que permite ejecutar el modelo mediante llama.cpp, Ollama u otros runners compatibles con GGUF sin necesidad de GPU de gama alta, algo especialmente util para investigadores que trabajan con lenguas de bajos recursos como el suajili.

El repositorio tiene un tamano de 71,8 GB porque incluye todas las variantes de cuantizacion (desde Q2_K hasta f16). El autor mantiene ademas una version con cuantizacion ponderada/imatrix en un repositorio separado, orientada a obtener mejor calidad por bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (derivada de Llama 3.1 8B) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.1: 128.000 tokens) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (segun la model card del repositorio cuantizado) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Lugha-Llama-8B-wura es un ajuste fino de Llama 3.1 8B, por lo que conserva la arquitectura transformer densa con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm y activacion SwiGLU propias de la familia Llama 3.1. No se dispone de informacion en la documentacion proporcionada sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el ajuste fino.

Esta publicacion concreta no entrena ni modifica el modelo: mradermacher aplica cuantizacion estatica sobre los pesos del modelo base y los exporta a GGUF. La model card indica que las cuantizaciones ponderadas/imatrix estan disponibles en un repositorio aparte (Lugha-Llama-8B-wura-i1-GGUF), lo que sugiere que este repositorio contiene exclusivamente cuantizaciones estaticas sin calibracion por importancia.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado en la model card del repositorio cuantizado).
- Razonamiento y respuesta a instrucciones heredados del ajuste fino del modelo base.
- Generacion de codigo y matematicas basicas, como corresponde a un derivado de Llama 3.1 8B.
- Despliegue local mediante runners compatibles con GGUF (llama.cpp, Ollama, LM Studio, entre otros).
- Compatibilidad con endpoints (tag endpoints_compatible en Hugging Face).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en procesamiento del suajili: el modelo base esta orientado a esta lengua, por lo que las cuantizaciones permiten experimentar con traduccion, generacion y analisis de texto en suajili en equipos sin GPU dedicada.
- Prototipado rapido en portatiles: con la variante Q4_K_M (5,0 GB) el modelo cabe en la memoria unificada de un portatil moderno o en una GPU de consumo con 8 GB de VRAM, lo que permite iterar sobre prompts sin infraestructura cloud.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece doce variantes de cuantizacion, lo que facilita medir la degradacion de perplejidad entre Q2_K y f16 en un mismo modelo.
- Despliegue en entornos con recursos limitados: la variante Q2_K (3,3 GB) permite ejecutar el modelo en dispositivos con poca memoria, util para demos o pruebas de concepto.
- Fine-tuning posterior sobre datos propios: al ser un modelo de 8B, puede servir como punto de partida para ajustes especificos de dominio en lenguas africanas, usando la version f16 o Q8_0 como base.
- Servicio de inferencia local en Ollama: la integracion directa de GGUF con Ollama permite montar un endpoint local para pruebas de integracion en aplicaciones sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~3,3 GB; Q4_K_M ~5,0 GB; Q6_K ~6,7 GB; Q8_0 ~8,6 GB; f16 ~16,2 GB (los tamanos indicados son de fichero; la VRAM real necesaria es algo superior por el contexto y los buffers de inferencia).
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M y Q5_K_M; RTX 4090 o A100 para Q8_0 y f16.
- Cabe en GPU de consumo: si, desde una GTX 1660 6 GB para Q2_K/Q3_K hasta una RTX 4070 12 GB para Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runner compatible con GGUF; el modelo base tambien puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lugha-Llama-8B-wura (GGUF, este repo) | 8,03B | no disponible | Llama 3.1 | GGUF | Ajuste orientado a suajili, 12 cuantizaciones |
| Llama 3.1 8B Instruct | 8,03B | 128.000 tokens | Llama 3.1 | safetensors, GGUF | Modelo generalista original de Meta |
| Mistral 7B Instruct | 7,24B | 32.000 tokens | Apache 2.0 | safetensors, GGUF | Alternativa de licencia permisiva y menor tamano |
| Qwen2.5 7B Instruct | 7,62B | 128.000 tokens | Apache 2.0 | safetensors, GGUF | Multilingue con licencia permisiva |

## Limitaciones y advertencias

- La model card del repositorio cuantizado declara unicamente ingles, aunque el modelo base esta orientado al suajili; conviene verificar el comportamiento real antes de usarlo en produccion con esa lengua.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad del modelo base en la documentacion proporcionada.
- Riesgo de alucinacion inherente a los modelos de 8B, especialmente en tareas de conocimiento factual y en lenguas de bajos recursos.
- La licencia Llama 3.1 impone restricciones de uso comercial (politica de uso aceptable de Meta) y requiere atribucion; revisar los terminos antes de desplegar en produccion.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan notablemente la calidad; para uso serio se recomienda Q4_K_M o superior.
- El repositorio pesa 71,8 GB por incluir todas las variantes; descargar solo el fichero GGUF necesario.
- No hay informacion sobre tool calling, agentes ni modo de razonamiento en la documentacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Lugha-Llama-8B-wura-GGUF
- Modelo base: https://huggingface.co/Lugha-Models/Lugha-Llama-8B-wura
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/Lugha-Llama-8B-wura-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Lugha-Llama-8B-wura-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
