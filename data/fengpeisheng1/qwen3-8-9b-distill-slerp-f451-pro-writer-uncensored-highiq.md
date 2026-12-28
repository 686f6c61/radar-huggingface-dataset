# fengpeisheng1/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored-HighIQ

## Resumen

Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored-HighIQ es un modelo de lenguaje multimodal de aproximadamente 9.400 millones de parametros obtenido mediante la fusion de dos modelos derivados de la familia Qwen: DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-INSTRUCT-HERETIC-UNCENSORED y nuofang/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored. Lo publica el usuario fengpeisheng1 en el Hub de Hugging Face el 28 de diciembre de 2026, con un historial de descargas y favoritos practicamente nulo en el momento de la publicacion.

El modelo resuelve un problema muy concreto: combinar el sesgo conversacional y de razonamiento "HighIQ" del primer componente con el estilo de escritura creativa y el caracter "uncensored" del segundo, manteniendo intacta la torre de vision heredada del modelo base. La fusion se realiza con mergekit y el metodo SLERP (interpolacion esferica), con un coeficiente t que varia por capa y por tipo de modulo (self_attn y mlp) en 32 capas de lenguaje y 27 bloques visuales.

Su relevancia es limitada pero legitima dentro del ecosistema de modelos ajustados por la comunidad: sirve como ejemplo de fusion selectiva con preservacion de capacidades multimodales (pipeline image-text-to-text) y como alternativa de 9B ejecutable en GPU de consumo para tareas de redaccion sin filtros editoriales. No dispone de model card descriptiva, benchmarks ni ficha de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de lenguaje con 32 capas y torre visual con 27 bloques), fusion tipo SLERP |
| Parametros totales | 9.409.813.744 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion publicada; el repo contiene pesos en bfloat16 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

El modelo es una fusion (merge) generada con mergekit y el algoritmo SLERP sobre dos pesos Qwen de la misma familia. El componente base declarado para la interpolacion es nuofang/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored, y el segundo componente es DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-INSTRUCT-HERETIC-UNCENSORED. La fusion se aplico en tres ambitos: las 32 capas del modulo `model.language_model.layers`, los 27 bloques de `model.visual.blocks` y un bloque `default` para el resto de tensores.

El coeficiente de interpolacion t no es constante: para los filtros `self_attn` sigue la secuencia [0.0, 0.2, 0.3, 0.35, 0.4] y para `mlp` la secuencia inversa [0.4, 0.35, 0.3, 0.2, 0.0], con un valor por defecto de 0.3. Esto implica que las capas mas superficiales de atencion reciben mayor peso del segundo modelo (DavidAU) y los MLP superficiales mayor peso del primero, invirtiendose el patron en profundidad. El tipo de dato de la fusion es bfloat16.

No hay informacion sobre datos de entrenamiento, tokens consumidos, composicion del dataset ni procesos de RLHF o DPO: el autor no publica model card ni documenta el origen de los ajustes de los modelos fusionados. No se declara ninguna innovacion tecnica adicional mas alla de la propia estrategia de fusion selectiva y la preservacion de la torre visual.

## Capacidades

- Generacion de texto en modo conversacional, heredada de los componentes base (etiqueta `conversational`).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`), gracias a la torre visual fusionada con 27 bloques.
- Redaccion creativa y estilo “Pro-Writer” procedente de nuofang/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored.
- Modo instructivo y razonamiento de mayor profundidad procedente de DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-INSTRUCT-HERETIC-UNCENSORED.
- Generacion con censura editorial reducida (“uncensored”), limitada por los propios modelos fusionados.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- No se documenta soporte explicito de tool calling, function calling, agentes ni modo thinking en la informacion disponible.

## Casos de uso

- Redaccion creativa sin filtros editoriales: el coeficiente t reduce el peso del modelo “uncensored” en las primeras capas de atencion, lo que permite generar texto narrativo sin rechazos automaticos mantenidos en la profundidad de la red; util para guiones, ficcion y copy publicitario de tono libre.
- Asistencia conversacional multimodal: con pipeline image-text-to-text y torre visual de 27 bloques, se puede emplear para describir imagenes, extraer informacion de capturas o responder preguntas sobre diagramas en un chat multi-turno.
- Analisis de documentos con imagenes adjuntas: el modelo combina texto e imagen sin necesitar un pipeline OCR separado, adecuado para revisiones de contratos escaneados o informes graficos.
- Prototipado de asistentes con sesgo instructivo “HighIQ”: apropiado para pruebas internas de razonamiento paso a paso donde se prioriza el estilo instructivo del modelo DavidAU.
- Generacion de descripciones de producto a partir de fotos: el modelo puede recibir una imagen de catalogo y producir descripciones con el tono “Pro-Writer”, integrable en un CMS mediante la API de transformers.
- Evaluacion de fusiones de modelos en investigacion: sirve como caso de estudio reproducible del uso de SLERP con t variable por modulo y capa para analizar el impacto en la calidad generativa y multimodal.
- Fine-tuning posterior sobre corpus propio: al ser un modelo denso de 9.400 millones de parametros en bfloat16, se puede reentrenar con LoRA sobre dominios especificos (legal, marketing, editorial) manteniendo la torre visual congelada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 19 GB en bfloat16 (los metadatos indican 18,8 GB de tamano de repo y 9.409.813.744 parametros). En cuantizacion de 8 bits se estima un rango aproximado de 10-11 GB y en 4 bits de 5-6 GB, aunque no se han publicado cuantizaciones GGUF oficiales.
- GPU recomendadas para precision completa: A100 40/80 GB, H100 80 GB o una configuracion de dos GPU de 24 GB con sharding.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en bfloat16 con margen de contexto amplio; si cabe en cuantizaciones de 8 bits y 4 bits, ambas no publicadas. En GPUs de 16 GB como la RTX 4080 se requiere cuantizacion de 4 bits.
- Opciones de despliegue: transformers (biblioteca declarada), vLLM y TGI para servidores; llama.cpp y Ollama solo si se generan conversiones GGUF (no disponibles oficialmente). Docker/endpoints de Hugging Face compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fengpeisheng1/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored-HighIQ | ~9,4 B | No disponible | Imagen y texto | No disponible | Hugging Face (0 descargas) |
| nuofang/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored | ~9 B (9,4 B segun base) | No disponible | Texto (base del merge) | No disponible | Hugging Face |
| DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-INSTRUCT-HERETIC-UNCENSORED | ~9 B | No disponible | Texto (segundo componente) | No disponible | Hugging Face |

No se dispone de datos publicados de contexto, rendimiento comparado ni licencia para ninguno de los tres modelos, por lo que la comparativa se limita a parametros y modalidad.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre datos de entrenamiento, sesgos, idiomas ni proposito previsto; cualquier uso en produccion exige evaluacion propia.
- Licencia no declarada: la falta de licencia explicita impide asumir permisos de uso comercial y puede generar riesgo legal al desplegar el modelo en entornos de negocio.
- Riesgo de alucinacion no cuantificado: al ser una fusion de modelos ajustados sin evaluacion publica, se desconocen las tasas de error en tareas factuales.
- La etiqueta “uncensored” implica que el modelo puede generar contenido sensible; no se ha publicado ninguna evaluacion de seguridad ni filtros integrados.
- Trazabilidad limitada de los componentes base: los modelos fusionados a su vez son derivados ajustados por la comunidad sin informacion completa sobre su origen, lo que complica auditar el comportamiento.
- Fusion SLERP con t variable por capa: el efecto de la interpolacion sobre la torre visual no esta validado en benchmarks, por lo que la calidad multimodal podria degradarse respecto a los modelos base.
- Cero adopcion observada (0 descargas, 0 favoritos en la fecha de consulta): no existe evidencia de uso ni de retroalimentacion de la comunidad.
- Cualquier cuantizacion o despliegue en llama.cpp/Ollama requiere ser generada por el usuario; no hay artefactos oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/fengpeisheng1/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored-HighIQ
- Componente base 1: https://huggingface.co/DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-INSTRUCT-HERETIC-UNCENSORED
- Componente base 2: https://huggingface.co/nuofang/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored
- Herramienta de fusion: https://github.com/cg123/mergekit
- Referencia metodologica SLERP: https://en.wikipedia.org/wiki/Slerp
