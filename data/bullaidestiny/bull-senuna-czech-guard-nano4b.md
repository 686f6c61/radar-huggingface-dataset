# BullAIDestiny/bull-senuna-czech-guard-nano4b

## Resumen

Bull Senuna Czech Guard Nano 4B es un modelo de generacion de texto afinado por BullAIDestiny a partir de nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, orientado a tareas de seguridad, guardrail y moderacion de contenido en checo y eslovaco. Se distribuye en formato transformers con pesos safetensors y requiere codigo personalizado (custom_code), lo que implica que la arquitectura nemotron_h debe cargarse con confianza en el codigo remoto del repositorio.

El modelo cuenta con aproximadamente 3.973.556.832 parametros de pesos segun los metadatos del Hub y un tamano de repositorio de 8,0 GB. Su proposito declarado es actuar como filtro conversacional de seguridad para contenido en lenguas eslavas occidentales, un nicho poco cubierto por los guardrails comerciales habituales, que suelen centrarse en ingles. El acceso esta restringido (gated) y sujeto a la NVIDIA Nemotron Open Model License.

Su relevancia actual radica en la combinacion de un modelo base compacto (categoria 4B, desplegable en GPU de consumo) con un ajuste especifico para moderacion en checo y eslovaco, dos idiomas con recursos limitados en el ecosistema de safety classifiers open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (transformer, segun tag de arquitectura del Hub) |
| Parametros totales | 3.973.556.832 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | cs (checo), sk (eslovaco) |
| Licencia | nvidia-nemotron-open-model-license (tag: other) |
| Formato de pesos | safetensors |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 |
| Tamano del repositorio | 8,0 GB |
| Acceso | restringido (gated) en Hugging Face |
| Libreria | transformers (requiere custom_code) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es nemotron_h, correspondiente a la familia NVIDIA Nemotron 3 Nano, de la que este modelo es un ajuste fino sobre la variante 4B en BF16. El tag custom_code indica que la implementacion de la arquitectura no esta incluida en la version estandar de transformers y debe cargarse desde el codigo del repositorio, algo habitual en arquitecturas hibridas o con capas de atencion modificadas de la familia Nemotron. No se dispone de informacion publicada sobre el numero de capas, dimensiones de atencion, tipo de atencion (lineal, hibrida o estandar) ni mecanismos de decodificacion especulativa en la informacion proporcionada.

Tampoco se han publicado detalles sobre el proceso de ajuste: numero de tokens de entrenamiento, composicion del dataset de moderacion, uso de RLHF, DPO u otras tecnicas de alineacion, ni si el ajuste se realizo con datos sinteticos o anotados manualmente en checo y eslovaco. La unica informacion disponible es que el modelo base es la version BF16 de Nemotron 3 Nano 4B y que el ajuste se orienta a safety, guardrail y content-moderation, con etiquetas conversacionales.

## Capacidades

- Generacion de texto conversacional en checo y eslovaco.
- Clasificacion y filtrado de contenido como guardrail o moderador (tags safety, guardrail, content-moderation).
- Evaluacion de conversaciones multi-turno en el contexto de moderacion.
- Integracion como endpoint compatible (tag endpoints_compatible).
- No se documentan capacidades de vision, audio, tool calling, function calling, agentes, modo de razonamiento ni etiquetas think en la informacion disponible.
- No se documenta soporte multilingue fuera de cs y sk.

## Casos de uso

- Moderacion de comentarios en plataformas checas y eslovacas: el modelo puede clasificar texto generado por usuarios y decidir si cumple las politicas de la comunidad, aprovechando su ajuste especifico en estos dos idiomas frente a guardrails entrenados solo en ingles.
- Filtrado de salidas de chatbots: colocado como segunda capa detras de un LLM generativo, evalua respuestas antes de mostrarlas al usuario para detectar contenido danino o fuera de politica.
- Proteccion de comunidades infantiles o educativas: revision automatica de mensajes en foros y chats escolares en checo y eslovaco, donde los clasificadores multilingues genericos tienen menor precision.
- Pre-moderacion en pipelines de atencion al cliente: deteccion de mensajes abusivos o fraudulentos antes de que lleguen a un agente humano, reduciendo carga operativa en centros de soporte de la region.
- Auditoria de contenido en redes sociales regionales: procesamiento por lotes de publicaciones para etiquetar contenido sensible y priorizar revisiones humanas.
- Filtro de entrada en APIs de generacion: validacion de prompts de usuario para bloquear intentos de jailbreak o solicitudes prohibidas en aplicaciones desplegadas para mercados checo y eslovaco.
- Evaluacion de datasets: uso como anotador automatico de seguridad para construir o depurar corpus de entrenamiento en estas lenguas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos (3.973.556.832 parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda reservar entre 10 y 16 GB segun longitud de contexto.
- En cuantizacion de 8 bits (si se genera con herramientas externas): en torno a 4-5 GB de pesos, con overhead adicional.
- En cuantizacion de 4 bits (si se genera con herramientas externas): en torno a 2,5-3 GB de pesos.
- GPU recomendadas: A100, H100, L40S o similares para produccion; RTX 4090, RTX 4080 o RTX 3090 para inferencia en BF16 de forma holgada; GPUs de 8-12 GB (RTX 3060 Ti, RTX 4070) solo con cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores en BF16, y en tarjetas de 8-12 GB con cuantizacion.
- Opciones de despliegue: transformers con custom_code (unico formato publicado); vLLM, TGI, llama.cpp u Ollama no estan confirmados para esta arquitectura y requeririan conversion o soporte especifico de nemotron_h.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| Bull Senuna Czech Guard Nano 4B | 3.973.556.832 | no disponible | cs, sk | nvidia-nemotron-open-model-license | gated |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 (base) | ~4B | no disponible | no disponible | nvidia-nemotron-open-model-license | no disponible |
| Guardrails de proposito general (p. ej. Llama Guard) | no disponible en esta ficha | no disponible | mayoritariamente ingles | no disponible en esta ficha | no disponible |

Datos adicionales sobre alternativas especificas de moderacion en checo y eslovaco: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar pesos, lo que puede bloquear pipelines automatizados de CI/CD.
- Licencia NVIDIA Nemotron Open Model License: no es una licencia permisiva estandar (Apache 2.0 o MIT); es obligatorio revisar las clausulas de uso comercial, redistribucion y atribucion antes de desplegar en produccion.
- Requiere custom_code: la carga con transformers necesita confiar en codigo remoto del repositorio, lo que introduce un riesgo de seguridad en entornos controlados.
- Cobertura linguistica limitada a checo y eslovaco: no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion y falsos positivos/negativos en moderacion: al ser un ajuste de un modelo generativo de 4B, la precision como clasificador de seguridad no esta documentada con metricas publicas.
- Sesgos conocidos: no disponible.
- Longitud de contexto no documentada: limita el diseno de casos de uso con conversaciones largas.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su uso en flujos agenticos sin validacion previa.
- Modelo con muy baja adopcion (35 descargas, 1 like en el momento de la consulta): sin validacion comunitaria ni pruebas independientes conocidas.

## Enlaces

- Hugging Face: https://huggingface.co/BullAIDestiny/bull-senuna-czech-guard-nano4b
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
