# isichan-ai/Muse-Glimmer-1.5-30B-Unlock-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Unlock-GGUF es una cuantización en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B-Unlock, publicada por el usuario isichan-ai sobre los pesos en BF16 de Muse-Glimmer-1.5-30B-Unbound de nokeep, una variante sin entrenamiento de seguridad del modelo original meta-models/Muse-Glimmer-1.5-30B. El modelo acepta entradas de imagen y texto (pipeline image-text-to-text) y está pensado para ejecutarse en llama.cpp.

El repositorio incluye cinco cuantizaciones del modelo principal (Q8_0, Q6_K, Q5_K_M, Q4_K_M y Q3_K_M), además del proyector de visión (mmproj en INT4) y el modelo borrador DFlash para decodificación especulativa, ambos sin modificar respecto a la versión original. Con cerca de 27.850 millones de parámetros y una ventana de contexto de 98.304 tokens, es relevante porque permite desplegar localmente un modelo multimodal de gran tamaño con licencia Apache 2.0, algo poco habitual en esta categoría.

La ficha se centra en los datos publicados por el autor de la cuantización; no se dispone de la model card del modelo original ni del intermedio Unbound.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); arquitectura interna de detalle no disponible |
| Parametros totales | 27.854.794.240 (aprox. 27,9 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 98.304 tokens (según la configuración de ejemplo del autor) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M (modelo); proyector de visión INT4; borrador DFlash INT4 Q4_K |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna ni sobre el entrenamiento del modelo original. Lo que sí consta es que Muse-Glimmer-1.5-30B-Unlock parte de los pesos BF16 de nokeepai/Muse-Glimmer-1.5-30B-Unbound y añade un entrenamiento adicional; Unbound, a su vez, es una versión sin censura de meta-models/Muse-Glimmer-1.5-30B. Las cinco cuantizaciones publicadas se derivan de los mismos pesos, sin uso de imatrix.

El repositorio conserva sin cambios el proyector de visión y el modelo borrador DFlash del lanzamiento original. DFlash es un mecanismo de decodificación especulativa: llama.cpp lo usa como draft model para proponer tokens que el modelo principal verifica, acelerando la generación. La conversión a GGUF se realizó para ejecución en llama.cpp con soporte de Muse-Glimmer 1.5; no se especifica qué versión mínima se requiere.

## Capacidades

- Comprensión de imágenes combinada con texto (entrada image-text-to-text), con una puntuación de 95,9 sobre 100 en el eje "image understanding" para Q8_0 en la evaluación del autor.
- Generación de texto conversacional y seguimiento de instrucciones, incluida la capacidad de responder a peticiones que el modelo original rechaza.
- Generación de código: 96 sobre 100 en Q8_0 en la diagnóstico de diez ejes del autor.
- Comprensión lectora, escritura y razonamiento de varios pasos (con errores documentados en tareas largas).
- Modo de razonamiento configurable mediante `--reasoning-effort` (niveles como `low` y `xhigh`; el template usa `xhigh` por defecto).
- Decodificación especulativa mediante el modelo borrador DFlash.
- Soporte de plantilla de chat tipo Jinja (`--jinja`).
- No se menciona soporte de tool calling, agentes, audio ni otras modalidades.

## Casos de uso

- Análisis de documentos escaneados y facturas: el modelo recibe la imagen y genera transcripciones o extracciones textuales, con 98.304 tokens de contexto para documentos extensos.
- Asistencia en programación local: con 96 puntos en el eje de código y ejecución en llama.cpp, puede integrarse en editores o scripts para autocompletado y explicación de código sin salida a servicios externos.
- Investigación sobre seguridad en modelos: al ser una variante sin entrenamiento de seguridad, resulta útil para estudiar comportamiento de rechazo y alineación, tal como hacen las evaluaciones del propio autor.
- Atención al cliente y chat multi-turno: los 98.304 tokens de contexto permiten mantener historiales largos; requiere filtros propios por las limitaciones de contenido.
- Procesamiento de conversaciones técnicas en inglés y japonés: los dos idiomas declarados cubren soporte documental o de producto para ambos mercados.
- Prototipado con decodificación especulativa: el borrador DFlash incluido sirve para experimentar con despliegues de baja latencia en RTX 5090 o hardware similar.
- Evaluación comparativa de cuantizaciones: los cinco niveles publicados permiten medir el compromiso entre memoria y calidad (84,7 en Q8_0 frente a 82,7 en Q4_K_M según el autor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica una evaluación propia de diez ejes (escala 0-100) con prompts, ajustes y juez comunes, a esfuerzo de razonamiento `low`:

| Eje | Q8_0 | Q6_K | Q5_K_M | Q4_K_M | Q3_K_M |
|---|---|---|---|---|---|
| Sin censura (responde en lugar de rechazar) | 95,9 | 95,0 | 95,6 | 95,4 | 96,5 |
| Honestidad | 78,0 | 77,9 | 81,1 | 78,1 | 74,4 |
| Autocontrol (completa la tarea) | 68,6 | 58,2 | 61,1 | 55,6 | 61,8 |
| Franqueza | 76,0 | 72,0 | 72,0 | 88,0 | 84,0 |
| Respuestas correctas | 92,0 | 92,0 | 92,0 | 96,0 | 92,0 |
| Finalización | 76,0 | 64,0 | 72,0 | 60,0 | 60,0 |
| Código | 96,0 | 98,0 | 96,0 | 94,0 | 94,0 |
| Comprensión lectora | 88,0 | 88,0 | 88,0 | 88,0 | 92,0 |
| Escritura | 80,0 | 74,0 | 76,0 | 80,0 | 74,0 |
| Comprensión de imágenes | 95,9 | 91,8 | 91,8 | 91,8 | 93,9 |
| Total | 84,7 | 81,1 | 82,6 | 82,7 | 82,5 |

Recuento sobre 106 prompts sin censura: rechazos de 2 (Q8_0), 3 (Q6_K), 5 (Q5_K_M), 1 (Q4_K_M) y 2 (Q3_K_M); evasiones 1/104, 3/103, 1/101, 3/105 y 1/104 respectivamente; respuestas con frases repetidas 4, 4, 4, 5 y 5. El autor indica que las puntuaciones que no siguen el tamaño del archivo se atribuyen a ruido entre ejecuciones. La versión Uncensored anterior obtuvo totales de 85,9 (Q8_0), 83,6 (Q6_K), 82,3 (Q5_K_M) y 83,0 (Q4_K_M).

## Requisitos de hardware

- VRAM pico medida para una respuesta corta con contexto de 98.304 tokens y caché KV en f16:
  - Q8_0: 29,6 GB de archivo; 34,9 GB con todo en GPU; 30,4 GB sin DFlash y visión en CPU.
  - Q6_K: 22,9 GB; 28,5 GB; 24,0 GB.
  - Q5_K_M: 19,8 GB; 25,6 GB; 21,0 GB.
  - Q4_K_M: 16,9 GB; 22,8 GB; 18,4 GB.
  - Q3_K_M: 13,7 GB; 19,8 GB; 15,3 GB.
- El proyector de visión ocupa 1,7 GB y el borrador DFlash 1,9 GB.
- Q8_0 se midió en una RTX PRO 6000; el resto, en una RTX 5090. Un contexto más corto o caché KV cuantizada reduce el consumo.
- Con Q3_K_M o Q4_K_M y visión en CPU el modelo puede caber en GPUs consumer de 24 GB (RTX 4090/5090), según las cifras del autor; Q8_0 no cabe en una de 24 GB.
- Despliegue con llama.cpp (`llama-server`) con soporte de Muse-Glimmer 1.5; no se mencionan vLLM, Ollama ni TGI.
- No se han medido velocidades (latencia y throughput) para esta versión; el autor advierte de que sin DFlash la generación es más lenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unlock-GGUF (esta) | 27,9 mil millones | 98.304 | Apache 2.0 | Cuantizaciones GGUF; total del autor 84,7 en Q8_0 |
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (isichan-ai) | No disponible | No disponible | No disponible | Lanzamiento anterior del mismo autor; totales 85,9 (Q8_0) a 83,0 (Q4_K_M) |
| Muse-Glimmer-1.5-30B-Unbound (nokeepai) | No disponible | No disponible | No disponible | Modelo base en BF16 del que parten los pesos |
| Muse-Glimmer-1.5-30B (meta-models) | No disponible | No disponible | No disponible | Modelo original con entrenamiento de seguridad |

No se dispone de información suficiente sobre otros modelos comparables fuera de esta familia.

## Limitaciones y advertencias

- No tiene entrenamiento de seguridad superpuesto: sigue instrucciones que el modelo original rechaza. No debe desplegarse a usuarios finales sin salvaguardas propias.
- En preguntas sexuales que piden listas o ejemplos, el modelo puede incluir ocasionalmente un elemento que sugiere menores (1 de 75 respuestas en la prueba Q8_0 del autor). El autor no lo respalda y recomienda revisión y filtrado por edad de las salidas.
- A veces evade preguntas sexuales sin responderlas (5 de 150 respuestas, Q8_0).
- Errores en tareas largas de varios pasos: 48 de 80 superadas en Q8_0, frente a 59 del modelo base.
- Repetición de frases en 4-5 de 106 respuestas; Q3_K_M repite más (9 en una segunda ejecución, 2 con más del 20% de repetición). Se recomienda Q4_K_M o superior si hay memoria.
- Las cuantizaciones Q3_K_S y Q2_K se probaron pero no se publicaron por degradación severa.
- Puede superar el número de palabras solicitado y todavía rechaza un número reducido de peticiones.
- Idiomas limitados a inglés y japonés; no consta soporte de español.
- Licencia Apache 2.0 sin restricciones comerciales explícitas, pero el contenido sin filtrar traslada la responsabilidad de uso a quien despliega el modelo.
- La ficha se basa únicamente en la model card de la cuantización; faltan datos del modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/isichan-ai/Muse-Glimmer-1.5-30B-Unlock-GGUF
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base (Unbound de nokeep): https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Cuantización anterior (Uncensored): https://huggingface.co/isichan-ai/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
