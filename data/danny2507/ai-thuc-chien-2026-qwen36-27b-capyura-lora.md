# danny2507/ai-thuc-chien-2026-qwen36-27b-capyura-lora

## Resumen

CapyURA es un adaptador LoRA de rango 32 entrenado sobre el modelo base Qwen/Qwen3.6-27B (revisión `1cda14dd71a3f47115850eb790f416f165da1cb5`), desarrollado por el usuario danny2507. Se trata de un ajuste fino supervisado (SFT) de 2 épocas sobre un corpus de 22.743 líneas en vietnamita centrado en administración pública, legislación, imágenes y vídeo. El adaptador se inicializó a partir de otro adaptador de 144 pasos entrenado previamente sobre un conjunto de datos más amplio.

El modelo está orientado a tareas de procesamiento documental y administrativo en vietnamita: extracción estructurada en JSON, respuesta a preguntas de opción múltiple sobre normativa, detección de objetos con bounding boxes, reconocimiento de texto en documentos y formularios, y llamada a herramientas con argumentos estructurados. La model card incluye un módulo de evaluación propio de 1.863 preguntas públicas organizadas en cinco módulos (M1 a M5).

La relevancia de esta ficha es limitada: el repositorio tiene cero descargas y cero likes, la licencia no está declarada y la información técnica disponible proviene exclusivamente de la model card del autor. No se dispone de datos sobre la arquitectura interna del modelo base más allá de su identificador y su naturaleza multimodal (la model card emplea `AutoModelForImageTextToText`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre Qwen/Qwen3.6-27B; el modelo base se carga con `AutoModelForImageTextToText`, lo que indica arquitectura multimodal texto-imagen |
| Parametros totales | no disponible (el adaptador LoRA ocupa 0,9 GB; los parámetros del modelo base no se detallan) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado sobre Qwen/Qwen3.6-27B. El entrenamiento consistió en un SFT de 2 épocas sobre 22.743 líneas en vietnamita, con temática de administración pública, legislación, imágenes y vídeo. El adaptador se inicializó desde otro adaptador de 144 pasos procedente de un entrenamiento anterior sobre un conjunto de datos más amplio, que incluía 609 preguntas de las secciones 6.3 y 6.4 generadas por GPT y Claude. El conjunto de datos de entrenamiento simplificado está publicado en Hugging Face.

La model card indica que el modo de razonamiento (thinking) está desactivado por defecto y se activa cuando `reasoning_effort` toma los valores medium o high, con configuración disponible en el directorio `serving/`. También se incluye un system prompt específico de competición en `serving/system_prompt.txt`. No se detalla la composición exacta del dataset, el número total de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en vietnamita, con modo thinking activable mediante `reasoning_effort`.
- Extracción de información estructurada en JSON a partir de documentos administrativos y legislativos.
- Respuesta a preguntas de opción múltiple sobre normativa legal vietnamita.
- Procesamiento multimodal de imágenes: la carga con `AutoModelForImageTextToText` sugiere entrada de imagen además de texto.
- Detección y localización de elementos mediante bounding boxes (métricas bbox_iou y bbox_iou_by_type en la evaluación).
- Reconocimiento de texto en documentos y formularios (pruebas mcocr, congvan, tablevqa).
- Llamada a herramientas con argumentos estructurados en JSON (pruebas json_tool_arguments sobre los conjuntos test y test_vnfc).
- Extracción de entidades nombradas (prueba ner sobre test_anle).
- Capacidades multilingües: únicamente vietnamita declarado.

## Casos de uso

- Tramitación administrativa automatizada: el modelo extrae campos estructurados en JSON de documentos oficiales vietnamitas, como demuestran las pruebas json_exact sobre los conjuntos test, test_data13 y test_congvan, con tasas de acierto del 100 % y 98,8 % respectivamente.
- Consulta normativa asistida: responde preguntas de opción múltiple sobre legislación vietnamita (conjuntos test_vlegal, test_gplx, test_vlsp), adecuado para sistemas de ayuda a ciudadanos o funcionarios.
- Digitalización de formularios con OCR: procesa imágenes de documentos y formularios (test_mcocr, test_tablevqa) para extraer texto y tablas, útil en la digitalización de archivos públicos.
- Detección de regiones en documentos escaneados: genera bounding boxes para localizar sellos, firmas o campos (test y test_congvan con bbox_iou del 100 %), aplicable a pipelines de verificación documental.
- Integración en agentes con tool calling: produce argumentos JSON para funciones externas (test y test_vnfc con json_tool_arguments), lo que permite conectarlo a APIs de gestión administrativa.
- Análisis de contratos o expedientes legales: la prueba de contenido y citación (json_content_and_citation) sugiere uso en extracción de cláusulas con referencia a la fuente, aunque el resultado es más moderado (66,7 %).
- Asistencia en atención al ciudadano por canales de mensajería: la prueba test_zalo (mcq, 72,5 %) indica cierta capacidad para responder consultas en formato conversacional de Zalo.

## Benchmarks y rendimiento

La model card presenta una evaluación propia de 1.863 preguntas públicas, agrupadas en cinco módulos, con puntuaciones en porcentaje. La columna `moe` corresponde a un checkpoint MoE de Gemma evaluado previamente por el autor, no a este adaptador. No se aportan resultados del adaptador CapyURA sobre estos conjuntos, por lo que no es posible atribuirle las cifras.

| Modulo | Media (%) |
|---|---|
| M1 | 77,7 |
| M2 | 80,2 |
| M3 | 86,8 |
| M4 | 80,8 |
| M5 | 92,2 |
| Media de todos los módulos | 83,6 |

Además, la model card incluye una evaluación de formato sobre la versión fusionada (`merged/mix2b`) con thinking desactivado y temperatura 0, midiendo porcentaje de formato correcto y porcentaje de respuesta correcta para cuatro tipos de tarea (mc, cc, js, ds). Los mejores resultados por tipo son: mc con prompt `mc_b` (100 % formato, 89,6 % respuesta), cc con prompt `cc_b` (92,2 % formato, 87,2 % respuesta), js con prompt `thi_c` (100 % formato, 100 % respuesta). La sección `ds` aparece truncada en la información disponible.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,9 GB en safetensors; el modelo base Qwen/Qwen3.6-27B debe cargarse por separado en bfloat16, lo que requiere aproximadamente 54 GB de VRAM solo para los pesos (27B × 2 bytes), sin contar caché KV ni activaciones.
- GPU recomendadas para el modelo base en bfloat16: A100 80 GB, H100 80 GB o configuraciones multi-GPU. No cabe en GPU de consumo en precisión completa.
- En GPU de consumo (RTX 4090 24 GB, RTX 3090 24 GB) solo sería viable con cuantización agresiva del modelo base (por ejemplo, 4 bits), opción no documentada en la model card.
- Opciones de despliegue: la model card proporciona código basado en `transformers` y `peft` con `merge_and_unload()`, lo que permite fusionar el adaptador y servir el modelo con vLLM o TGI. No se mencionan integraciones con llama.cpp u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (adaptadores LoRA en vietnamita para tareas administrativas y legales), ni resultados del propio adaptador que permitan una comparación rigurosa. El único punto de referencia es el checkpoint MoE de Gemma citado en la tabla de benchmarks, del que no se detallan parámetros, contexto ni licencia.

## Limitaciones y advertencias

- La licencia no está declarada, lo que impide determinar si se permite el uso comercial. Es un riesgo legal relevante para producción.
- El repositorio tiene cero descargas y cero likes, y fue creado y actualizado en diciembre de 2026; no hay evidencia de validación por parte de la comunidad.
- El modelo está especializado exclusivamente en vietnamita; no se declaran capacidades en castellano ni en otros idiomas.
- Los benchmarks presentados corresponden a un checkpoint MoE de Gemma y a la versión fusionada del adaptador, no al adaptador publicado en el repositorio; no hay resultados verificables del artefacto que se descarga.
- La evaluación se basa en conjuntos de test propios del autor, sin comparación con benchmarks estándar ni validación externa.
- Riesgo de alucinación en dominios legales y administrativos: las respuestas normativas pueden contener referencias incorrectas, especialmente en tareas de citación (66,7 % en json_content_and_citation).
- El modo thinking está desactivado por defecto y requiere configuración específica (`reasoning_effort` medium o high); un uso sin esa configuración puede degradar el rendimiento en tareas de razonamiento.
- El entrenamiento se inicializó desde un adaptador previo entrenado con datos generados por GPT y Claude, lo que puede introducir sesgos o estilos heredados de esos modelos.
- No se documentan sesgos conocidos, composición del dataset ni procesos de alineación (RLHF/DPO).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danny2507/ai-thuc-chien-2026-qwen36-27b-capyura-lora
- Conjunto de datos de entrenamiento simplificado: https://huggingface.co/datasets/danny2507/ai-thuc-chien-2026-qwen36-capyura-data-simplified
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
