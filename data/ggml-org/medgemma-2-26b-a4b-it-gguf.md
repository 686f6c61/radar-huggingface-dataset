# ggml-org/medgemma-2-26B-A4B-it-GGUF

## Resumen

MedGemma 2 26B-A4B-it es un modelo multimodal de tipo image-text-to-text especializado en dominio sanitario, desarrollado originalmente por Google y distribuido aqui en formato GGUF por ggml-org. Se trata de un modelo de mezcla de expertos (MoE) con 25.233.142.046 parametros totales y aproximadamente 4.000 millones de parametros activos por token, construido sobre la arquitectura Gemma 4. Su proposito es procesar entradas que combinan imagenes (radiografias, imagenes dermatologicas, documentos clinicos escaneados) con texto, y generar respuestas conversacionales en el ambito medico.

La relevancia de esta publicacion radica en que ggml-org ofrece una conversion cuantizada y calibrada con imatrix especificamente para datos biomedicos, lo que permite ejecutar un modelo de 26B parametros con contexto de 256K en hardware de consumo. Las cuantizaciones Q4_K_M (17,5 GB) y Q6_K (23,0 GB) mantienen las capas de atencion y el FFN denso compartido en Q8_0, una decision de ingenieria que preserva la calidad en las partes mas sensibles del modelo.

El modelo esta sujeto a la licencia Health AI Developer Foundations de Google, que impone restricciones especificas para uso comercial y clinico. No se dispone de informacion sobre los idiomas soportados en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), 30 capas, 128 expertos enrutados con 8 activos por token mas un FFN denso compartido |
| Parametros totales | 25.233.142.046 (~26B) |
| Parametros activos | ~4B por token |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M (mas mmproj BF16 y Q8_0 para el codificador visual) |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (other) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos sobre la familia Gemma 4: 30 capas con 128 expertos enrutados, de los cuales 8 se activan por token, complementados por un FFN denso compartido. El tamano intermedio de los expertos (`moe_intermediate_size`) es de 704. Incorpora un codificador visual que procesa imagenes de entrada, lo que habilita la modalidad image-text-to-text. El contexto alcanza los 256K tokens.

La informacion disponible no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La conversion a GGUF realizada por ggml-org emplea calibracion imatrix calculada sobre el modelo BF16, usando una mezcla intercalada 70/30 de los datos de calibracion v6 de bartowski (con conversaciones renderizadas mediante la plantilla de chat de MedGemma) y datos de Q&A biomedica (PubMedQA y MedQA-USMLE). En las cuantizaciones Q6_K y Q4_K_M se mantienen en Q8_0 la atencion y el FFN denso compartido; dado que `moe_intermediate_size = 704` no es divisible por 256, `ffn_down_exps` cae automaticamente a Q8_0 en Q6_K y a Q5_0/Q8_0 en Q4_K_M.

## Capacidades

- Generacion de texto conversacional en dominio sanitario.
- Comprension de imagenes combinadas con texto (image-text-to-text): interpretacion de entradas visuales clinicas junto a consultas en lenguaje natural.
- Razonamiento sobre preguntas biomedicas y medicas (el calibrado imatrix usa PubMedQA y MedQA-USMLE como referencia de dominio).
- Procesamiento de contexto largo gracias a su ventana de 256K tokens.
- Soporte de conversaciones multi-turno mediante plantilla de chat propia.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, audio: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de imagenes medicas asistido: el modelo puede recibir una radiografia o imagen dermatologica junto a una consulta textual y generar una descripcion o interpretacion preliminar, aprovechando su codificador visual y su entrenamiento en dominio sanitario.
- Soporte a la documentacion clinica: procesar documentos escaneados o capturas junto con texto para resumir o extraer informacion, beneficiandose de la ventana de 256K tokens para historiales extensos.
- Formacion medica y simulacion de casos: generar respuestas razonadas a preguntas de tipo USMLE o PubMedQA en entornos educativos, dado el calibrado especifico sobre esos conjuntos.
- Asistente de triaje conversacional: gestionar conversaciones multi-turno con contexto amplio para recoger sintomas y antecedentes, con la salvedad de que no sustituye el juicio clinico.
- Investigacion biomedica: exploracion y resumen de literatura o Q&A sobre corpus extensos gracias al contexto largo.
- Despliegue local en entornos con requisitos de privacidad: al ejecutarse en formato GGUF con llama.cpp u Ollama, permite inferencia on-premise sin enviar datos clinicos a servicios externos.
- Prototipado rapido de aplicaciones sanitarias multimodales: la cuantizacion Q4_K_M (17,5 GB) facilita pruebas en estaciones de trabajo con una sola GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta metricas de divergencia KL de las cuantizaciones frente al modelo BF16 (40 x 512 tokens):

| Cuantizacion | Evaluacion biomedica (PubMedQA + MedQA-USMLE) | wikitext-2 |
|---|---|---|
| Q8_0 | KL 0,0748 (93,3% mismo top token) | KL 0,1749 (88,2% mismo top token) |
| Q6_K | KL 0,1031 (92,0% mismo top token) | KL 0,1760 (87,3% mismo top token) |
| Q4_K_M | KL 0,1742 (88,7% mismo top token) | KL 0,2919 (83,0% mismo top token) |
| Q4_K_M estandar (referencia) | KL 0,6025 (77,2% mismo top token) | KL 0,9882 (65,3% mismo top token) |

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 ~50,5 GB; Q8_0 ~26,9 GB; Q6_K ~23,0 GB; Q4_K_M ~17,5 GB. Anadir ~1,19 GB (mmproj BF16) o ~806 MB (mmproj Q8_0) para el codificador visual.
- GPU recomendadas: A100 80 GB o H100 para BF16; A100 40 GB, L40S o RTX 6000 Ada para Q8_0/Q6_K; RTX 4090 (24 GB) para Q6_K y Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090, RTX 4090) usando Q4_K_M o Q6_K; Q4_K_M puede caber en GPUs de 20 GB con margen ajustado.
- Opciones de despliegue: llama.cpp y llama.app (`llama serve -hf ggml-org/medgemma-2-26B-A4B-it-GGUF:Q4_K_M`), Ollama y otros runners compatibles con GGUF. vLLM y TGI no se mencionan en la informacion disponible para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MedGemma 2 26B-A4B-it (este) | ~26B | ~4B | 256K | health-ai-developer-foundations | GGUF |
| Modelo base google/medgemma-2-26B-A4B-it | ~26B | ~4B | 256K | health-ai-developer-foundations | safetensors |
| Alternativas de dominio medico comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: la licencia health-ai-developer-foundations impone condiciones especificas para uso comercial y sanitario; es necesario revisar los terminos de Google antes de cualquier despliegue en produccion.
- Riesgo de alucinacion: como modelo generativo en dominio clinico, puede producir afirmaciones incorrectas; no debe usarse como sustituto del juicio de un profesional sanitario.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas: no se especifican los idiomas soportados en los metadatos, lo que limita la planificacion de despliegues multilingues.
- La cuantizacion Q4_K_M introduce divergencia respecto al BF16 (KL 0,1742 en evaluacion biomedica); para tareas sensibles conviene usar Q6_K o Q8_0.
- El contexto de 256K es el maximo del modelo base; el consumo de memoria crece con la longitud de contexto y puede exceder la VRAM disponible en GPUs de consumo.
- La conversion GGUF es automatica mediante ggml-org/convert; no se garantiza paridad exacta con el modelo original de Google.
- No hay informacion sobre tool calling ni capacidades de agente, por lo que no debe asumirse su disponibilidad en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggml-org/medgemma-2-26B-A4B-it-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Herramienta de conversion: https://github.com/ggml-org/convert
- Runner llama.app: https://llama.app
- Datos de calibracion imatrix: https://huggingface.co/pcuenq/medgemma-26b-imatrix
- Datos de calibracion v6 de bartowski: https://gist.github.com/bartowski1182/e26453c0404e24eb317543ec5360f87a
