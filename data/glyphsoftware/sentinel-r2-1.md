# glyphsoftware/sentinel-r2.1

## Resumen

Sentinel-R2.1 es un modelo de lenguaje de 9.653 millones de parametros desarrollado por Glyph Software, especializado en ciberseguridad ofensiva, pruebas de penetracion y operaciones de red team. Se trata de un fine-tuning mediante SFT (supervised fine-tuning) sobre el modelo base Empero AI Qwythos-9B-v2, un modelo de la familia Qwen3.5 con capacidad de procesamiento image-text-to-text, entrenado con TRL y Unsloth sobre un dataset propio denominado `sentinel-exploit-db`.

El modelo esta disenado como agente autonomo con soporte de tool calling y razonamiento multi-paso, orientado a tareas que requieren planificacion secuencial en entornos de seguridad: enumeracion de superficies de ataque, analisis de vulnerabilidades, generacion de payloads y documentacion de hallazgos. Su relevancia actual radica en la creciente demanda de asistentes especializados que automaticen fases del ciclo de pentesting sin depender de modelos generalistas que rechazan contenido ofensivo.

El acceso al modelo es restringido (gated): requiere aceptar las condiciones de uso en Hugging Face antes de descargar los pesos. La licencia es propietaria (`glyph-proprietary-1.0`), lo que condiciona su uso en produccion y su redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, image-text-to-text) |
| Parametros totales | 9.653.104.368 (aproximadamente 9,65 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | glyph-proprietary-1.0 (propietaria, acceso restringido) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Empero AI Qwythos-9B-v2, un transformer de la familia Qwen3.5 con capacidad multimodal image-text-to-text. El entrenamiento posterior se realizo mediante SFT (supervised fine-tuning) usando las librerias TRL y Unsloth, lo que indica un proceso de ajuste supervisado sobre pares instruccion-respuesta, sin evidencia publicada de fases posteriores de RLHF o DPO.

El dataset de entrenamiento es `glyphsoftware/sentinel-exploit-db`, un corpus propio orientado a contenido de seguridad ofensiva. No se han publicado detalles sobre el numero de tokens, la composicion exacta del dataset, la mezcla de dominios ni la metodologia de filtrado. La etiqueta `reasoning` en los metadatos sugiere que el modelo puede emplear modo de razonamiento extendido con etiquetas think, aunque no se especifica el mecanismo exacto ni si se entreno explicitamente con datos de cadena de pensamiento.

## Capacidades

- Generacion de texto en ingles con foco en dominios de ciberseguridad ofensiva.
- Razonamiento multi-paso y planificacion de tareas de pentesting.
- Soporte de tool calling y function calling para integracion con frameworks de agentes.
- Capacidad multimodal image-text-to-text heredada del modelo base (procesamiento de imagenes junto a texto).
- Modo de razonamiento (etiquetas think) segun los metadatos del modelo.
- Generacion de codigo y scripts orientados a explotacion, enumeracion y analisis.
- Capacidades de agente autonomo para ejecucion de cadenas de acciones en entornos controlados.
- Soporte conversacional multi-turno.

## Casos de uso

- Automatizacion de fases de reconocimiento en pentesting: el modelo puede orquestar llamadas a herramientas de enumeracion (escaneo de puertos, descubrimiento de subdominios, fingerprinting) mediante tool calling y sintetizar los resultados en un informe estructurado.
- Asistente de red team en entornos de laboratorio: genera hipotesis de explotacion y planes de ataque multi-paso contra rangos de laboratorio, justificando cada paso con el contexto acumulado de la sesion.
- Analisis de vulnerabilidades y priorizacion: dado un listado de CVE y hallazgos de escaneo, el modelo razona sobre vectores de ataque aplicables y propone orden de explotacion.
- Generacion y adaptacion de payloads: produce y modifica scripts de prueba de concepto para validacion de vulnerabilidades en entornos autorizados, con soporte de iteracion conversacional.
- Documentacion de hallazgos y redaccion de informes tecnicos: transforma notas de sesion y salidas de herramientas en informes con severidad, evidencia y recomendaciones de remediacion.
- Integracion en pipelines de CI/CD de seguridad: como agente dentro de un flujo de analisis estatico o dinamico que interpreta resultados de herramientas SAST/DAST y propone acciones de verificacion.
- Formacion y simulacion de equipos defensivos: genera escenarios de ataque realistas y explica la cadena de kill chain para ejercicios de purple team.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo incluye la etiqueta `eval-results` en los metadatos del Hub, pero no se han proporcionado cifras concretas de MMLU, HumanEval, GSM8K ni de evaluaciones especificas de ciberseguridad (como CyberSecEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 19-20 GB solo para pesos, mas overhead de KV cache y activaciones; en la practica se recomienda al menos 24 GB.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 10-11 GB.
- VRAM estimada con cuantizacion de 4 bits: aproximadamente 6-7 GB (no se han publicado cuantizaciones oficiales GGUF/AWQ/GPTQ).
- GPU recomendadas para produccion: NVIDIA A100 40GB/80GB, H100, L40S o A6000 para despliegue en BF16 con contexto largo.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con contexto moderado, y en RTX 3090/4080 en cuantizacion de 8 bits; en GPUs de 8-12 GB requeriria cuantizacion de 4 bits no oficial.
- Opciones de despliegue: transformers (libreria declarada en el Hub); vLLM, TGI, llama.cpp u Ollama son compatibles en teoria con la arquitectura Qwen3.5, pero no hay configuraciones oficiales publicadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentinel-R2.1 (Glyph Software) | 9,65B | No disponible | Ciberseguridad ofensiva, agente | glyph-proprietary-1.0 | Gated en Hugging Face |
| Empero AI Qwythos-9B-v2 (base) | ~9B | No disponible | Generalista multimodal | No disponible | Hugging Face |
| Modelos generalistas de ~9B (p. ej. familia Qwen3) | ~8-9B | Variable | Proposito general | Apache 2.0 o similar | Publicos |

No se dispone de datos de rendimiento comparativo entre Sentinel-R2.1 y alternativas especializadas en ciberseguridad (como modelos de la familia WhiteRabbitNeo o similares) en la informacion proporcionada, por lo que la comparativa se limita a parametros, enfoque y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado sobre un dataset de explotacion propio (`sentinel-exploit-db`), el modelo puede presentar sesgos hacia tecnicas ofensivas concretas y una cobertura desigual de dominios de seguridad.
- Riesgo de alucinacion: en tareas de ciberseguridad, la generacion de CVE, rutas de explotacion o comandos inexistentes puede inducir a error en entornos reales; se requiere validacion humana.
- Limitaciones de idioma: solo soporta ingles; no hay evidencia de rendimiento en castellano u otros idiomas.
- Restricciones de licencia: licencia propietaria `glyph-proprietary-1.0` con acceso restringido (gated); el uso comercial, la redistribucion y el despliegue en produccion estan sujetos a las condiciones que deben aceptarse en Hugging Face, no disponibles en detalle en la informacion proporcionada.
- Uso dual: el modelo esta orientado a seguridad ofensiva; su uso debe restringirse a entornos autorizados y puede estar sujeto a regulacion legal segun jurisdiccion.
- Longitud de contexto no publicada: impide planificar despliegues que dependan de ventanas largas.
- Sin cuantizaciones oficiales: la ausencia de pesos GGUF/AWQ publicados limita el despliegue en hardware de consumo sin conversion manual.
- Sin benchmarks publicados: no es posible evaluar su rendimiento frente a alternativas con datos objetivos.

## Enlaces

- Hugging Face: https://huggingface.co/glyphsoftware/sentinel-r2.1
- Modelo base: https://huggingface.co/empero-ai/Qwythos-9B-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/glyphsoftware/sentinel-exploit-db
