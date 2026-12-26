# kommandant/Spark-X2.6-4B-Cerrah

## Resumen

Spark-X2.6-4B-Cerrah es un ajuste fino de tipo "weight surgery" del modelo base XHToken/Spark-X2.6-4B, publicado por el usuario kommandant bajo la denominación Cerrah AI. El modelo conserva la arquitectura, el tokenizador, la plantilla de chat y la ventana de contexto del base, con 4.112.079.360 parámetros en BF16, y está pensado para ejecución local en dispositivos ("on-device") con un papel destacado en matemáticas, razonamiento y código.

La innovación principal no es arquitectónica, sino de entrenamiento: se aplica un delta de bajo rango (rank 16) solo sobre 6 de las 36 capas y 4 tipos de proyección (mlp.down_proj, mlp.gate_proj, mlp.up_proj y self_attn.out_proj), que se fusiona estáticamente en los pesos BF16. Esto permite mejorar capacidades concretas sin readiestrar el modelo completo ni añadir adaptadores en tiempo de ejecución.

Su relevancia actual reside en que ofrece un checkpoint denso listo para usar, con licencia Apache-2.0, distribución en safetensors y GGUF Q8_0, y una huella de ~4,1 GiB en cuantización Q8_0, lo que lo hace viable en GPU de consumo y en hardware integrado. La model card reporta mejoras medibles en pruebas locales de GSM8K y tareas de código respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Spark (spark2_5), con código remoto propio (configuration_spark.py, modeling_spark.py) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explicitamente; la model card indica que se conserva la del modelo base y se entrenó con max_seq_len=256 |
| Tipos de cuantizacion | BF16 (safetensors, 5 shards, ~7,6 GiB); GGUF Q8_0 (~4,1 GiB) |
| Idiomas soportados | en, tr, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (Q8_0) |
| Modelo base | XHToken/Spark-X2.6-4B |
| Edicion | Cerrah AI / WSP static low-rank SFT, rank 16 |
| Capas objetivo | 14, 18, 22, 26, 29, 31 (6 de 36) |
| Proyecciones editadas | mlp.down_proj, mlp.gate_proj, mlp.up_proj, self_attn.out_proj |
| Pesos de dominio | math 0.50, reasoning 0.25, coding 0.25 |
| Tamano del repo | 8,2 GB |
| Biblioteca | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura Transformer del base Spark-X2.6-4B (tag spark2_5) y no introduce expertos adicionales ni mecanismos de atención alternativos. La modificación se aplica mediante WSP (Weight-Space Programming), una técnica de ajuste supervisado estático de bajo rango: se congela el modelo base, se entrena un delta ΔW = U @ V^T de rank 16 para cada dominio y cada par (capa, proyección) seleccionado, se combinan los deltas de dominio con pesos fijos (math 0.50, reasoning 0.25, coding 0.25) y se fusiona el resultado en los pesos BF16. El resultado es un checkpoint denso convencional que no requiere adaptadores, gates ni runtime extra en inferencia.

El entrenamiento utilizó el conjunto data/cot_verified con 5.431 ejemplos de matemáticas, 1.200 de razonamiento y 561 de código. Se empleó AdamW con lr=1e-4, weight_decay=1e-4, rank 16, max_seq_len=256, peso de retención KL de 0,2 y semilla 42. El presupuesto total fue de 12 minutos en Intel XPU (6 min para math, 868 pasos; 3 min para reasoning, 512 pasos; 3 min para coding, 530 pasos). La pérdida de entropía cruzada de validación en math fue de 0,6169 en el mejor checkpoint. La model card advierte de un fallo corregido en una versión anterior de los shards fusionados, que habían sido escritos como 2 * base + delta en lugar de base + delta; la versión publicada está reconstruida como base + delta.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento matemático, reforzado específicamente en el ajuste (GSM8K y operaciones aritméticas).
- Razonamiento lógico y de múltiples pasos, con un modo de pensamiento opcional controlado por chat_template_kwargs.enable_thinking.
- Generación y edición de código, hasta resolver tareas de funciones unitarias en Python.
- Capacidad multilingüe en inglés, turco y chino.
- Respuestas deterministas con decodificación greedy (temperature=0), útil para extracción de respuestas numéricas.
- Soporte de plantilla de chat Jinja en llama.cpp (--jinja).
- Ejecución on-device con huella reducida (Q8_0 de ~4,1 GiB).
- No se documentan en la información disponible capacidades de tool calling, función calling, visión, audio ni uso de agentes.

## Casos de uso

- Resolución de problemas matemáticos en local: el delta de math (peso 0.50) está entrenado sobre 5.431 ejemplos cot_verified y mejora GSM8K estricto del 76,7 % al 86,7 % en las pruebas del autor, por lo que sirve para cuadernos de práctica, comprobación de operaciones y educación asistida sin conexión.
- Asistente de programación en portátil o equipo de gama de consumo: el GGUF Q8_0 (~4,1 GiB) cabe en GPU de 8 GB o en Intel Arc B580 y resuelve tareas unitarias de función en Python (80 % en la batería local de 15 tareas).
- Razonamiento lógico de preguntas y respuestas en pipelines deterministas: con enable_thinking desactivado y temperature=0 se obtienen respuestas cortas y reparables, útiles para validación de cuestionarios y clasificación de lógica.
- Atención al cliente en inglés, turco y chino: la ventana conservada del base permite conversaciones multi-turno, y el tamaño permite desplegarlo en servidores modestos o en el propio dispositivo del usuario.
- Generación de texto en aplicaciones on-device: aplicaciones de escritorio o móviles que necesiten un modelo de 4B con licencia Apache-2.0 y pesos densos, sin necesidad de orquestar adaptadores.
- Evaluación de técnicas de edición de pesos: el repo incluye cerrah_patch_report.json y eval_results.json, por lo que es un caso de estudio para investigar low-rank SFT estático y su efecto sobre capacidades.
- Prototipado de asistentes de estudio bilingües (en/tr/zh): el smoke test en Transformers reporta respuestas correctas para 17+25, comparación de fracciones y una función de inversión de cadenas en Python.

## Benchmarks y rendimiento

Resultados locales medidos con llama.cpp (Vulkan, Intel Arc B580) sobre el GGUF Q8_0, decodificación greedy y modo think desactivado:

| Benchmark | Base Q8_0 | Spark-X2.6-4B-Cerrah Q8_0 | Δ |
|---|---:|---:|---:|
| GSM8K, primeros 30, estricto | 23/30 (76,7 %) | 26/30 (86,7 %) | +10,0 pp |
| GSM8K, primeros 30, flexible | 25/30 (83,3 %) | 26/30 (86,7 %) | +3,4 pp |
| Lógica local, 30 preguntas | 24/30 (80,0 %) | 25/30 (83,3 %) | +3,3 pp |
| Código local, 15 tareas unit-test | 8/15 (53,3 %) | 12/15 (80,0 %) | +26,7 pp |

Smoke test en Transformers (BF16, greedy manual, thinking off): 4/4 respuestas válidas (17+25, comparación de fracciones 9/16 frente a 5/8, función Python de inversión de cadenas y saludo corto en turco). Advertencia del autor: los conjuntos son pequeños (n=30/30/15), ejecución única por configuración y no son evaluaciones oficiales de leaderboard; además, parte de las fallas de código del base se debió a una stop sequence que truncó docstrings en errores de sintaxis.

## Requisitos de hardware

- VRAM estimada: ~7,6 GiB en BF16 (safetensors, 5 shards); ~4,1 GiB en GGUF Q8_0.
- Cabe en GPU de consumo: cualquiera con 8 GB o más (RTX 3070, 4060 Ti, 4070 y superiores); el autor ejecutó las pruebas en Intel Arc B580 con Vulkan.
- GPU recomendadas para este tamaño: RTX 4090, RTX 4080, L4, A10G para inferencia de baja latencia; A100/H100 innecesarias para un modelo de 4B.
- Despliegue: llama.cpp/llama serve con soporte de spark2_5 y --jinja, GGUF Q8_0; Transformers con trust_remote_code=True y los ficheros configuration_spark.py y modeling_spark.py. No se documenta en la información disponible soporte de vLLM, TGI, Ollama ni otro runtime.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento se realizó en Intel XPU (12 minutos totales), pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-Cerrah | 4,11 B | Conserva el del base (no disponible en la ficha) | GSM8K estricto 86,7 %; código 80,0 % (pruebas locales del autor) | Apache-2.0 | HF safetensors + GGUF Q8_0 |
| XHToken/Spark-X2.6-4B (base) | 4,11 B | No disponible | GSM8K estricto 76,7 %; código 53,3 % (mismo harness) | No disponible en la información | HF |
| Otras alternativas de 4B on-device | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa documentada es frente al modelo base del que deriva; no se han facilitado datos de terceros de la misma categoría.

## Limitaciones y advertencias

- Los benchmarks son conjuntos locales pequeños (n=30/30/15), de una sola ejecución por configuración, y no equivalen a evaluaciones oficiales; el salto en código puede estar sobrestimado por un fallo de stop sequence en el base.
- El razonamiento con modo thinking consume parte del presupuesto de generación; se recomienda desactivarlo para respuestas deterministas y revisar finish_reason.
- Las capacionalidades de tool calling, agentes, visión y audio no están documentadas.
- El repo requiere trust_remote_code=True (código remoto configuration_spark.py y modeling_spark.py); conviene auditar ese código antes de produccion.
- El soporte de GGUF Q8_0 en llama.cpp depende de builds recientes con soporte spark2_5; versiones antiguas pueden fallar.
- El ajuste se centra en math, reasoning y coding; capacidades fuera de esos dominios se mantienen "casi intactas" según la model card, pero no hay mediciones exhaustivas de regresión.
- No se documentan sesgos conocidos ni tasa de alucinación.
- La licencia Apache-2.0 permite uso comercial, pero no se detallan obligaciones adicionales sobre el modelo base (no disponible).
- Los idiomas soportados se limitan a inglés, turco y chino; no se ha evaluado su rendimiento en castellano.
- La corrección del merge (base + delta en lugar de 2 * base + delta) afecta solo a versiones pasadas; los resultados publicados corresponden al modelo reparado, pero los archivos antiguos podrían seguir circulando.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/kommandant/Spark-X2.6-4B-Cerrah
- Hugging Face (GGUF): https://huggingface.co/kommandant/Spark-X2.6-4B-Cerrah-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Informe de parche: ./cerrah_patch_report.json (en el repositorio del modelo)
- Resultados de evaluación: ./eval_results.json (en el repositorio del modelo)
