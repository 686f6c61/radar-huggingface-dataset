# mradermacher/Ta7ki-Tounsi-31B-GGUF

## Resumen

Ta7ki-Tounsi-31B es un modelo de lenguaje conversacional especializado en tunecino (derja), arabe estandar, arabizi, frances e ingles. Lo desarrolla el grupo ESPRIT-Group y la version aqui descrita es una cuantizacion GGUF estatica publicada por mradermacher, un conocido generador de cuantizaciones para llama.cpp y ecosistemas compatibles. El modelo parte de una base Gemma-4 de aproximadamente 30.700 millones de parametros y ha sido ajustado con ORPO (odds ratio preference optimization) para alineamiento conversacional.

El problema que resuelve es la escasez de modelos abiertos con competencia real en dialectos arabes magrebies, en particular el tunecino, que rara vez aparece en los corpus de preentrenamiento de los grandes modelos multilingues. Al cubrir tanto la escritura arabe como el arabizi (transliteracion latina con digitos), el modelo resulta util para aplicaciones de atencion al cliente, moderacion de contenido y asistentes locales en Tunez y su diaspora.

La relevancia actual radica en que combina un tamano de 30B con cuantizaciones que van desde 12 GB (Q2_K) hasta 32,7 GB (Q8_0), lo que permite desplegarlo en estaciones de trabajo con GPU de consumo alta o en servidores con una sola GPU profesional. La licencia CC BY-NC-SA 4.0 restringe el uso comercial, un punto critico a evaluar antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma-4), ajuste ORPO |
| Parametros totales | 30.697.345.596 (30,7B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | aeb (arabe tunecino), ar (arabe estandar), fr (frances), en (ingles); arabizi como variante de escritura |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Gemma-4, una familia de transformers decoder-only de Google con atencion multi-cabeza estandar y mecanismos de RoPE. Sobre esa base, ESPRIT-Group aplico un ajuste supervisado y posteriormente ORPO, una variante de optimizacion por preferencias que combina la perdida de instruccion con la de rechazo en un solo paso, sin necesidad de un modelo de recompensa separado. Los tags de la model card indican explicitamente `gemma-4`, `orpo` y `chat`, lo que confirma el pipeline de alineamiento.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases adicionales de RLHF o DPO. Tampoco consta el uso de decodificacion especulativa ni tecnicas de atencion lineal. La cuantizacion de mradermacher es estatica (sin imatrix), y el propio autor advierte de que las cuantizaciones ponderadas por imatrix no estan disponibles en el momento de publicacion.

## Capacidades

- Generacion de texto conversacional multi-turno en tunecino, arabe estandar, frances e ingles.
- Comprension y generacion en arabizi, la transliteracion latina del arabe tunecino con digitos (por ejemplo, "3" para ain, "7" para ha).
- Razonamiento y respuesta a instrucciones gracias al ajuste ORPO.
- Capacidades multimodales: el repositorio incluye ficheros `mmproj` (Q8_0 y f16), lo que sugiere soporte de entrada de imagen en el modelo base, aunque no se detalla en la model card.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues limitadas a los cuatro idiomas declarados; no se garantiza cobertura de otros dialectos arabes.

## Casos de uso

- Atencion al cliente en Tunez: el modelo puede gestionar conversaciones multi-turno en derja y arabizi, lo que permite desplegar chatbots que entiendan al usuario en su registro real sin necesidad de traduccion intermedia.
- Moderacion de contenido en redes sociales tunecinas: clasificacion y respuesta a comentarios escritos en arabizi, un formato que los modelos multilingues genericos suelen procesar mal.
- Asistentes de voz para comercio local: integracion en pipelines de ASR + LLM + TTS para reservas, pedidos o consultas de horarios en tunecino.
- Traduccion asistida tunecino-frances: util para administraciones publicas y ONG que operan en un contexto bilingue y necesitan normalizar documentos.
- Generacion de material educativo: creacion de dialogos y ejercicios en derja para cursos de lengua o integracion.
- Analisis de opiniones y encuestas: procesamiento de respuestas abiertas en arabizi y arabe tunecino para estudios de mercado o sociales.
- Prototipado de agentes conversacionales con vision: si se confirma el soporte multimodal via mmproj, permitiria responder a capturas o documentos escaneados en contextos de atencion al ciudadano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~12,0 GB
  - Q3_K_M: ~15,4 GB
  - IQ4_XS: ~17,0 GB
  - Q4_K_M: ~18,8 GB
  - Q5_K_M: ~21,9 GB
  - Q6_K: ~25,3 GB
  - Q8_0: ~32,7 GB
- Sumar aproximadamente 1-3 GB adicionales para la cache KV segun la longitud de contexto configurada.
- GPU recomendadas: A100 40 GB o H100 para Q8_0 con contexto largo; RTX 4090 (24 GB) o RTX 3090 para Q4_K_M y Q5_K_M; RTX 4080/4070 Ti Super (16 GB) para Q3_K_M o IQ4_XS con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M o Q5_K_M; en GPUs de 16 GB con Q3_K_M o IQ4_XS; en GPUs de 12 GB solo con Q2_K y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, ktransformers; el formato GGUF es compatible con endpoints compatibles con OpenAI segun los tags del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Ta7ki-Tounsi-31B (este) | 30,7B | no disponible | aeb, ar, fr, en | CC BY-NC-SA 4.0 | GGUF, safetensors |
| Qwen3-30B-A3B | 30B (MoE, 3B activos) | no disponible en la informacion | multilingue amplio | Apache 2.0 (base Qwen) | GGUF, safetensors |
| Gemma-4 base | no disponible | no disponible | multilingue | Gemma license | safetensors |

La comparativa directa es limitada porque no se dispone de benchmarks del modelo. Frente a Qwen3-30B-A3B, la diferencia clave es la especializacion dialectal: Qwen3 cubre mas idiomas pero no esta ajustado para derja ni arabizi. Frente al Gemma-4 base, Ta7ki-Tounsi anade el ajuste ORPO y el vocabulario/corpus tunecino, a costa de una licencia mas restrictiva.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial sin autorizacion expresa; obliga a compartir bajo la misma licencia las obras derivadas.
- Riesgo de alucinacion inherente a los modelos de 30B, especialmente en consultas factuales fuera del dominio tunecino.
- Sesgos potenciales derivados del corpus de ajuste, que probablemente sobrerrepresenta ciertos registros y regiones de Tunez.
- Cobertura limitada a cuatro idiomas; no se garantiza un rendimiento aceptable en otros dialectos arabes (marroqui, egipcio, levantino).
- La model card no documenta la longitud de contexto, lo que obliga a probarla empiricamente antes de desplegar en produccion.
- Las cuantizaciones estaticas de mradermacher no usan imatrix, por lo que la perdida de calidad en Q2_K y Q3_K_S puede ser notable frente a cuantizaciones ponderadas.
- El tag `endpoints_compatible` sugiere compatibilidad con APIs tipo OpenAI, pero no se detalla la version ni las limitaciones.
- No hay informacion sobre tool calling ni agentes; no asumir su soporte sin validacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Ta7ki-Tounsi-31B-GGUF
- Modelo base: https://huggingface.co/ESPRIT-Group/Ta7ki-Tounsi-31B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Ta7ki-Tounsi-31B-GGUF
- Repositorio de peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub del cuantizador: https://github.com/mradermacher
- Grafico de perplejidad por tipo de cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
