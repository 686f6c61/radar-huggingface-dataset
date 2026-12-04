# Katega/soko-ai-tz-v1

## Resumen

SOKO-AI-TZ-v1 es un modelo de generacion de texto bilingue (kiswahili e ingles) desarrollado por Katega, orientado a la economia digital y al crecimiento de vendedores en Tanzania. Se presenta como un sistema de inteligencia para el comercio electronico tanzano construido sobre datos de mercado autenticos, con cero datos sinteticos, y acompanado de un sistema RAG fundamentado y un gateway de enrutamiento entre distintos niveles de modelos.

El modelo se distribuye como un adaptador LoRA afinado mediante QLoRA sobre un modelo base de pesos abiertos (no se especifica cual en la informacion disponible). El autor lo acompana de un dataset de verificacion (Katega/deos-tanzania-seller-evidence-v1) con 1.991 pares de instrucciones bilingues autenticos, y de un sistema completo open source que incluye un gateway LLM multinivel, integracion con WhatsApp Business y un fallback local sin dependencias.

Su relevancia radica en el enfoque de dominio muy especifico: en lugar de competir en capacidades generales, se centra en tareas de venta, atencion al comprador y generacion de contenido comercial para el mercado tanzano, con trazabilidad criptografica de los datos (manifiesto SHA-256) y cumplimiento de cero PII. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (QLoRA); modelo base no especificado |
| Parametros totales | no disponible (depende del modelo base; el autor menciona niveles de 8B y 70B/72B en su gateway) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el sistema incluye un fallback local AVX-512 con Modelfile) |
| Idiomas soportados | kiswahili (sw), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (adaptador LoRA; el sistema incluye un Modelfile para despliegue local) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante QLoRA (cuantizacion de bajo rango) sobre un modelo base de pesos abiertos no identificado en la informacion disponible. El entrenamiento se realiza con el script `train_soko_ai_tz_lora.py` sobre el dataset `Katega/deos-tanzania-seller-evidence-v1`, compuesto por 1.991 pares de instrucciones bilingues autenticos. El autor insiste en que no se emplearon datos sinteticos: el corpus procede de 69.730 registros comerciales verificados, 40.042 precios en TZS auditados, 26.012 observaciones longitudinales de precios (2008-2026) y 15.406 comentarios reales de compradores y vendedores tanzanos.

La innovacion principal no esta en la arquitectura del modelo sino en el sistema que lo rodea: un gateway LLM multinivel que enruta el razonamiento complejo a inferencia de 70B/72B, usa un nivel rapido de 8B para copywriting y dispone de un fallback local soberano con instrucciones AVX-512. El sistema incorpora cache semantico de respuestas, tool calling en tiempo real sobre mercados tanzanos (Bing RSS, Kupatana Live, dominios .co.tz) y una base PostgreSQL como fuente de axiomas. Cada registro incluye procedencia criptografica con URL publica, marca temporal y manifiesto SHA-256.

## Capacidades

- Generacion de texto bilingue kiswahili-ingles para contextos comerciales.
- Generacion de contenido de marketing: pies de foto para Instagram, guiones para TikTok, respuestas automaticas de WhatsApp Business y fichas de producto para Jiji y Kupatana.
- Tool calling y function calling sobre fuentes de datos en vivo (mercados, dominios .co.tz, RSS).
- Razonamiento fundamentado (RAG) apoyado en una base de datos PostgreSQL y en un corpus de 15.406 comentarios reales de compradores.
- Clasificacion y respuesta a objeciones de compradores en categorias como consulta de precio, confianza en la entrega, alerta de fraude y consulta de ubicacion.
- Integracion con webhooks de WhatsApp Business y embebido en sitios de comercio electronico.
- Capacidades multilingues limitadas a kiswahili e ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Atencion al cliente en WhatsApp Business: el modelo gestiona conversaciones de compradores tanzanos y responde a objeciones frecuentes (precio, entrega, fraude) apoyandose en el corpus de comentarios reales y en el tool calling sobre mercados en vivo.
- Generacion de fichas de producto para Jiji y Kupatana: produce descripciones bilingues calibradas con precios reales en TZS auditados, reduciendo el riesgo de fijar precios fuera de mercado.
- Creacion de contenido para redes sociales: genera pies de foto de Instagram y guiones de TikTok en kiswahili e ingles adaptados al publico tanzano, listos para publicar.
- Analisis de precios para vendedores y analistas: utiliza las 26.012 observaciones longitudinales para contextualizar tendencias de precios entre 2008 y 2026 en categorias concretas.
- Deteccion de fraude en marketplaces: clasifica comentarios de compradores en la categoria de alerta de fraude y ayuda a los vendedores a responder con mensajes de confianza.
- Integracion en sitios .co.tz: se embebe mediante webhook o API para automatizar respuestas y catalogos en tiendas online tanzanas.
- Enrutamiento coste-optimo en produccion: el gateway del sistema permite enviar consultas simples al nivel de 8B y reservar el de 70B/72B para razonamiento complejo, con cache semantico para reducir costes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador LoRA aislado; depende del modelo base. El sistema del autor contempla niveles de 8B (aproximadamente 16 GB en FP16, menos con cuantizacion de 4 bits) y de 70B/72B (varios GPU o cuantizacion agresiva).
- GPU recomendadas: no especificadas por el autor. Para el nivel de 70B/72B se requeririan A100 o H100; para el nivel de 8B bastaria una RTX 4090 o similar.
- Cabe en GPU de consumo: previsiblemente el nivel de 8B si, en cuantizacion de 4 bits; el nivel de 70B/72B no en una sola GPU de consumo.
- Opciones de despliegue: el sistema incluye un Modelfile para despliegue local (compatible con Ollama), un gateway LLM propio y un fallback local AVX-512 sin dependencias. No se documenta soporte explicito de vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LLM bilingue kiswahili-ingles para comercio electronico), y no se dispone de datos de rendimiento para establecer una comparacion fundamentada.

## Limitaciones y advertencias

- El modelo esta especializado en el dominio del comercio electronico tanzano; su rendimiento en tareas generales fuera de ese ambito probablemente sea limitado.
- Solo cubre kiswahili e ingles; no se documenta soporte de otros idiomas.
- No se especifica el modelo base ni la longitud de contexto, lo que dificulta evaluar su comportamiento en conversaciones largas.
- Riesgo de alucinacion en precios y datos de mercado si el tool calling o el RAG no estan activos; el valor del sistema depende de la conexion a las fuentes en vivo.
- El dataset y los datos proceden de una unica region y mercado, con posible sesgo hacia las categorias y plataformas cubiertas (Jiji, Kupatana, WhatsApp Business).
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la exactitud de los datos de mercado ni sobre el cumplimiento normativo local.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.
- La fecha de creacion indicada (diciembre de 2026) es posterior a la fecha habitual de publicacion; conviene verificar la vigencia del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Katega/soko-ai-tz-v1
- Dataset de verificacion: https://huggingface.co/datasets/Katega/deos-tanzania-seller-evidence-v1
- Repositorio del sistema completo (DEOS + LLM Gateway + WhatsApp): https://github.com/jo-katega2001/DIGITAL-ECONOMY-OVERSIGHT-SYSTEM
- Aplicacion publica de demostracion: https://16-192-91-172.sslip.io/soko-ai
