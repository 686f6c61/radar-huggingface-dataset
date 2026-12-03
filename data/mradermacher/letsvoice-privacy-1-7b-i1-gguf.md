# mradermacher/LetsVoice-Privacy-1.7B-i1-GGUF

## Resumen

LetsVoice-Privacy-1.7B-i1-GGUF es la versión cuantizada en formato GGUF del modelo alpha-ai/LetsVoice-Privacy-1.7B, un modelo de lenguaje pequeno (SLM) de 1.720.574.976 parámetros disenado especificamente para tareas de privacidad: deteccion y enmascaramiento de informacion personal identificable (PII) en flujos conversacionales y de voz. La cuantizacion la firma mradermacher, un publicador habitual de versiones GGUF de modelos open source, y emplea el esquema de cuantizacion con imatrix (i1) para preservar la calidad en tamanos reducidos.

El modelo base se apoya, segun las etiquetas de la model card, en la arquitectura Qwen3, lo que lo situa en la familia de transformers densos con buen rendimiento en razonamiento y conversacion a escala reducida. Su enfoque "on-device" y su ventana de contexto (no especificada en la informacion disponible) lo orientan a despliegues locales donde la privacidad es critica: asistentes de voz, atencion al cliente o procesamiento de transcripciones sin enviar datos a la nube.

La relevancia actual radica en la creciente demanda de procesamiento de datos sensibles en el propio dispositivo, donde modelos de ~1.7B cuantizados a 4 bits ocupan apenas 1,2 GB y pueden ejecutarse en hardware consumer. El repo incluye un amplio abanico de cuantizaciones (desde IQ1_S de 0,6 GB hasta Q6_K de 1,5 GB), lo que facilita su integracion en pipelines de llama.cpp, Ollama y entornos embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, segun etiquetas de la model card) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (con imatrix) |
| Idiomas soportados | en, hi, es, fr, de |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer densa de la familia Qwen3, segun las etiquetas declaradas en la model card (tag "qwen3"). Con 1.720.574.976 parametros, se trata de un modelo compacto orientado a inferencia en dispositivo. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; la model card del repositorio cuantizado no incluye esos datos y el autor original (alpha-ai) no los expone en la informacion proporcionada.

La innovacion principal de esta publicacion es la cuantizacion con imatrix (importance matrix), que ajusta la perdida de precision segun la importancia de cada peso, permitiendo cuantizaciones agresivas (IQ2, IQ3) con mejor calidad que los esquemas estaticos equivalentes. El repositorio incluye el fichero imatrix para que terceros puedan generar sus propias cuantizaciones. Ademas, existe una version con cuantizaciones estaticas en mradermacher/LetsVoice-Privacy-1.7B-GGUF.

## Capacidades

- Deteccion y enmascaramiento de informacion personal identificable (PII) en texto conversacional.
- Procesamiento de flujos de voz y transcripciones para privacidad (tags "voice", "privacy", "masking").
- Generacion de texto y razonamiento conversacional multi-turno (tag "conversational").
- Capacidades multilingues en ingles, hindi, espanol, frances y aleman.
- Orientacion a despliegue on-device (tag "on-device").
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Enmascaramiento de PII en transcripciones de voz: el modelo puede procesar el texto resultante de un sistema ASR y sustituir nombres, direcciones o numeros de telefono por etiquetas antes de almacenar o enviar la transcripcion, gracias a su enfoque especifico en privacidad.
- Atencion al cliente con datos sensibles: integrado en un pipeline local, filtra y anonimiza la conversacion antes de que esta llegue a un backend en la nube, reduciendo el riesgo de fuga de datos personales.
- Asistentes de voz en dispositivo: al ocupar entre 0,6 y 1,5 GB segun cuantizacion, puede ejecutarse en moviles o dispositivos embebidos para tareas de redaccion y privacidad sin conexion.
- Cumplimiento normativo (RGPD): como capa de preprocesamiento que detecta y marca PII en logs y registros antes de su almacenamiento, facilitando la minimizacion de datos exigida por la normativa europea.
- Procesamiento de documentos multilingues: con soporte para cinco idiomas, puede anonimizar formularios o correos en espanol, frances, aleman, ingles e hindi en flujos de back-office.
- Filtrado de datos para entrenamiento: limpieza de datasets conversacionales eliminando PII antes de reutilizarlos en el entrenamiento de otros modelos.
- Despliegue en entornos con recursos limitados: mediante llama.cpp u Ollama en CPU o GPU de gama baja, sirviendo como microservicio de privacidad en arquitecturas de microservicios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-0,8 GB con cuantizaciones IQ1/IQ2; 1,0-1,2 GB con IQ3/Q4; 1,3-1,5 GB con Q5/Q6 (el fichero GGUF ocupa ese tamano y la VRAM necesaria es similar mas overhead de contexto).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor velocidad y contexto.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas (incluidas GTX 1650, RTX 3050 y superiores), asi como en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con APIs de inferencia estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (1.7B) se espera alta velocidad en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LetsVoice-Privacy-1.7B-i1-GGUF | 1,72B | no disponible | apache-2.0 | GGUF | Especializado en PII y privacidad, multilingue (5 idiomas) |
| Qwen3-1.7B (referencia de familia) | 1,7B | no disponible | apache-2.0 | safetensors/GGUF | Modelo generalista base de la misma familia; no especializado en privacidad |
| Modelos PII dedicados (p. ej. variantes de Presidio/NER) | variable | no disponible | variable | variable | Enfoques basados en reglas o NER clasico; el SLM aporta contexto conversacional |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo; al ser un SLM de 1.7B, es probable que presente sesgos inheritidos de sus datos de entrenamiento, no documentados aqui.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar entidades o enmascaramientos incorrectos; en tareas de privacidad conviene validar la salida con reglas deterministicas complementarias.
- La longitud de contexto no esta documentada, lo que dificulta planificar su uso en conversaciones o documentos largos.
- El soporte de los cinco idiomas declarados no implica calidad uniforme; no hay evaluacion publicada por idioma.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base (alpha-ai/LetsVoice-Privacy-1.7B) por si anaden restricciones adicionales.
- Las cuantizaciones IQ1 e IQ2 estan marcadas por el propio autor como de calidad muy baja ("for the desperate", "mostly desperate"); para produccion se recomienda IQ4_XS, Q4_K_M o superiores.
- El modelo es una cuantizacion de terceros: la responsabilidad sobre el comportamiento final recae en el modelo base, no en mradermacher.

## Enlaces

- Repositorio Hugging Face (cuantizado): https://huggingface.co/mradermacher/LetsVoice-Privacy-1.7B-i1-GGUF
- Modelo base: https://huggingface.co/alpha-ai/LetsVoice-Privacy-1.7B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/LetsVoice-Privacy-1.7B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#LetsVoice-Privacy-1.7B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
