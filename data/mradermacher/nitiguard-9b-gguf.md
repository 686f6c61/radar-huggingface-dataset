# mradermacher/NitiGuard-9B-GGUF

## Resumen

NitiGuard-9B-GGUF es la version cuantizada en formato GGUF del modelo NitiGuard-9B, desarrollado originalmente por akhilvarsh y convertido a GGUF por mradermacher. Se trata de un modelo especializado en seguridad y guardarrailes (guardrails), disenado para detectar inyeccion de prompts, verificar cumplimiento normativo y actuar como filtro de seguridad en pipelines de IA generativa. El modelo parte de una base de aproximadamente 8.950 millones de parametros (8,95B) y se distribuye bajo licencia Apache 2.0.

La relevancia de este modelo radica en su enfoque vertical: no es un modelo de proposito general, sino una herramienta de moderacion y seguridad multilingue que cubre mas de 50 idiomas, incluyendo espanol, catalan, euskera (no confirmado), arabe, chino, hindi y la mayoria de lenguas europeas. Su entrenamiento combina SFT (supervised fine-tuning) y DPO (direct preference optimization) sobre el corpus propietario NitiCorpus y se evalua con NitiBench-50.

Esta version GGUF, publicada por mradermacher, facilita el despliegue local en hardware de consumo mediante llama.cpp y Ollama, con cuantizaciones que van desde Q2_K (4,0 GB) hasta f16 (18,0 GB). El repositorio ocupa 81,9 GB en total e incluye 12 variantes de cuantizacion estaticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada del modelo base akhilvarsh/NitiGuard-9B; detalles especificos no disponibles) |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | 50 idiomas: am, ar, bg, bn, ca, cs, da, de, el, en, es, fa, fi, fil, fr, gu, ha, hi, hr, hu, id, it, ja, kn, ko, ml, mr, ms, my, nl, no, pa, pl, pt, ro, ru, si, sk, sl, sv, sw, ta, te, th, tr, uk, ur, vi, yo, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo original esta en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna exacta del modelo base akhilvarsh/NitiGuard-9B mas alla de que es un transformer de ~9B parametros. La model card del repositorio GGUF no incluye la arquitectura original, el numero de capas, la dimension oculta ni el mecanismo de atencion. Tampoco se especifica la longitud de contexto nativa.

El entrenamiento se realizo en dos fases segun las etiquetas del repositorio: SFT (supervised fine-tuning) seguido de DPO (direct preference optimization). Los datos provienen de dos conjuntos: NitiCorpus (corpus de entrenamiento) y NitiBench-50 (conjunto de evaluacion). No se dispone de informacion sobre el volumen de tokens, la composicion del dataset ni los detalles del proceso de alineacion. La especializacion declarada es safety, guardrail, prompt-injection y regulatory-compliance, lo que sugiere un entrenamiento orientado a clasificacion y moderacion de contenido mas que a generacion abierta.

La cuantizacion ha sido realizada por mradermacher mediante conversion a formato GGUF con cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se han generado cuantizaciones ponderadas/imatrix para este modelo segun la model card.

## Capacidades

- Deteccion de inyeccion de prompts (prompt injection): el modelo esta entrenado especificamente para identificar intentos de manipulacion de instrucciones en entradas de usuario.
- Verificacion de cumplimiento normativo (regulatory compliance): orientado a comprobar si el contenido generado o las peticiones cumplen con politicas y regulaciones.
- Funcion de guardarrail (guardrail): actua como filtro de seguridad en pipelines de IA, clasificando entradas y salidas como seguras o no seguras.
- Capacidades multilingues: cobertura declarada de 50 idiomas, incluyendo espanol, catalan, portugues, frances, aleman, arabe, chino, hindi, japones y coreano, entre otros.
- Conversacional: el tag `conversational` indica soporte para interacciones multi-turno, aunque no se detalla el formato de prompt recomendado.
- Compatibilidad con vLLM: el tag `vllm` sugiere que el modelo original puede servirse con vLLM; la version GGUF esta pensada para llama.cpp y derivados.
- No se ha confirmado soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Filtrado de entrada en aplicaciones de chat: el modelo se situa delante de un LLM generativo para clasificar los mensajes del usuario y bloquear intentos de inyeccion de prompts antes de que lleguen al modelo principal. Su especializacion en prompt-injection lo hace adecuado para esta capa de preprocesamiento.
- Moderacion de salidas en produccion: se puede usar como segundo filtro tras la generacion para verificar que las respuestas cumplen las politicas de contenido y la normativa aplicable (por ejemplo, RGPD o normativa sectorial), gracias a su entrenamiento en regulatory-compliance.
- Cumplimiento normativo en entornos regulados: en banca, seguros o sanidad, el modelo puede auditar conversaciones automatizadas para detectar contenido que infrinja requisitos regulatorios antes de su publicacion o registro.
- Guardarrail multilingue en plataformas globales: con 50 idiomas declarados, permite aplicar una unica capa de seguridad en productos que atienden a usuarios en espanol, catalan, arabe, chino o hindi sin desplegar un modelo distinto por idioma.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (5,8 GB) y Q4_K_S (5,5 GB) caben en GPUs consumer de 8 GB de VRAM, lo que permite ejecutar el guardarrail en estaciones de trabajo o en el borde (edge) sin depender de la nube.
- Evaluacion de seguridad en pipelines de CI/CD: el modelo puede integrarse en pruebas automatizadas que verifiquen que los prompts de un sistema no disparan respuestas inseguras, usando NitiBench-50 como referencia de evaluacion.
- Investigacion en alineacion y seguridad: util como baseline para estudiar tecnicas de deteccion de inyeccion de prompts y para comparar estrategias de SFT + DPO en tareas de moderacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de NitiBench-50 ni comparaciones con otros modelos de guardarrail.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K (4,0 GB): ~4-5 GB de VRAM.
  - Q3_K_S (4,4 GB) / Q3_K_M (4,8 GB) / Q3_K_L (5,1 GB): ~5-6 GB.
  - IQ4_XS (5,4 GB) / Q4_K_S (5,5 GB) / Q4_K_M (5,8 GB): ~6-7 GB.
  - Q5_K_S (6,4 GB) / Q5_K_M (6,6 GB): ~7-8 GB.
  - Q6_K (7,5 GB): ~8-9 GB.
  - Q8_0 (9,6 GB): ~10-11 GB.
  - f16 (18,0 GB): ~19-20 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 para cuantizaciones altas; A100 o H100 para f16 y despliegues de alta concurrencia.
- Cabe en GPU consumer: si, desde Q2_K hasta Q6_K en GPUs de 8-12 GB; Q8_0 requiere 12 GB o mas; f16 requiere 24 GB (RTX 3090/4090) o GPUs de datacenter.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo original en safetensors, vLLM y TGI segun los tags.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos de guardarrail comparables (por ejemplo, Llama Guard, ShieldGemma o WildGuard), ya que no se han publicado benchmarks de NitiGuard-9B en la informacion proporcionada. Los datos de parametros y contexto de esos modelos no se incluyen en el material disponible, por lo que una tabla comparativa seria especulativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NitiGuard-9B-GGUF | 8,95B | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| Alternativas de guardarrail | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real en deteccion de inyeccion de prompts y cumplimiento normativo no esta cuantificado.
- La longitud de contexto no esta documentada; no se recomienda asumir ventanas largas para auditar conversaciones extensas.
- Aunque se declaran 50 idiomas, no se especifica el nivel de calidad por idioma; el rendimiento en lenguas de bajos recursos (por ejemplo, yoruba, hausa o birmano) puede ser inferior al de ingles o espanol.
- Riesgo de alucinacion y de falsos positivos/negativos en la clasificacion de seguridad: al ser un modelo generativo, puede producir justificaciones incorrectas o clasificar erróneamente contenido ambiguo.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre un corpus propietario (NitiCorpus) sin publicar su composicion, no se puede evaluar el sesgo de los datos.
- Licencia Apache 2.0: permite uso comercial, pero el autor original no ofrece garantias ni asume responsabilidad sobre el uso como guardarrail en produccion.
- El repositorio GGUF no incluye cuantizaciones ponderadas/imatrix, que suelen ofrecer mejor calidad por tamano en cuantizaciones bajas (Q2-Q3).
- No se detalla el formato de prompt ni las etiquetas de salida esperadas, lo que dificulta la integracion directa sin consultar el modelo base original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/NitiGuard-9B-GGUF
- Modelo base original: https://huggingface.co/akhilvarsh/NitiGuard-9B
- Dataset NitiCorpus: https://huggingface.co/datasets/akhilvarsh/NitiCorpus
- Dataset NitiBench-50: https://huggingface.co/datasets/akhilvarsh/NitiBench-50
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#NitiGuard-9B-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- GitHub de mradermacher: https://github.com/mradermacher
