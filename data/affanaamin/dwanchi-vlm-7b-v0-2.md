# affanaamin/Dwanchi-VLM-7B-v0.2

## Resumen
Dwanchi-VLM-7B es un modelo vision-lenguaje multimodal de pesos abiertos desarrollado por el usuario affanaamin, especializado en la extraccion, el anclaje visual (grounding) y la auditoria de registros financieros publicos bilingues en urdu (Nastaliq) e ingles. Se construye sobre Qwen/Qwen2.5-VL-7B-Instruct mediante un ajuste fino con QLoRA de 4 bits usando la libreria Unsloth, y su objetivo es procesar documentos escaneados degradados de presupuestos municipales, gacetas provinciales de Pakistan (Khyber Pakhtunkhwa) y presentaciones corporativas de la Pakistan Stock Exchange (PSX).

El problema que aborda es concreto: en Asia del Sur gran parte de la informacion fiscal publica se publica solo como PDF escaneados no indexables, con maquetacion de rejilla que mezcla columnas en ingles de izquierda a derecha con clasificaciones en urdu de derecha a izquierda. Los OCR clasicos y los VLM en la nube fallan por contaminacion cruzada entre columnas numericas e inversiones de digitos en entornos RTL-LTR, ademas de plantear problemas de soberania de datos. Dwanchi-VLM se disena para ejecutarse de forma totalmente aislada (air-gapped) en GPUs de consumo.

La version v0.2 es la variante de produccion multi-tarea, con 294 paginas autenticas y 417 muestras, un rango LoRA de 32 y tres tareas de entrenamiento: extraccion de tablas, preguntas y respuestas sobre varianza fiscal y grounding visual 2D. La licencia es Apache 2.0 y el modelo soporta urdu e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje basada en Qwen2.5-VL-7B-Instruct, con adaptadores QLoRA (4 bits BNF4) |
| Parametros totales | 8,40B (base mas adaptadores en v0.2) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits BNF4 (entrenamiento e inferencia); safetensors |
| Idiomas soportados | urdu (Nastaliq y Naskh) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA sobre el modelo base) |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-VL-7B-Instruct, un transformer multimodal que procesa imagenes y texto. Sobre el se aplica un ajuste fino con QLoRA de 4 bits (BNF4) mediante Unsloth. En la version v0.2 el rango LoRA es r=32 con lora_alpha=32, lo que supone 103.043.072 parametros entrenables sobre 8,40B totales (1,23%). El entrenamiento se realizo durante 180 pasos con adamw_8bit, LR coseno de 2,0e-4 y 1,72 epocas, con una resolucion maxima de imagen de 1536 x 28 x 28 (1.204.224 px). La perdida final de entrenamiento fue de 0,2307 / 0,2788 en el kernel v5 bilingue (urdu + PSX), con un tiempo de 3.087,8 s en Kaggle Dual T4.

El conjunto de datos propio (affanaamin/dwanchi-vlm-dataset) contiene 294 paginas escaneadas autenticas y 417 muestras multi-tarea, distribuidas en extraccion de tablas (294), preguntas y respuestas sobre varianza fiscal (74) y grounding visual 2D (49). La innovacion tecnica destacable es la normalizacion de digitos perso-arabigos extendidos (۰-۹) y arabigos orientales (٠-٩), el manejo de ligaduras Nastaliq en cascada y la capacidad de exportar directamente a SQLite/.sql y Schema.org JSON-LD. No se documenta el uso de RLHF ni DPO.

## Capacidades
- Extraccion estructurada de tablas financieras a partir de imagenes de documentos escaneados.
- Respuestas a preguntas sobre varianza fiscal (comparacion entre presupuestado, revisado y real).
- Grounding visual 2D con cajas delimitadoras en formato [ymin, xmin, ymax, xmax].
- OCR bilingue de urdu Nastaliq/Naskh e ingles en maquetaciones de rejilla mixtas.
- Normalizacion de numerales perso-arabigos y arabigos orientales.
- Exportacion a SQLite y Schema.org JSON-LD para auditoria.
- Capacidad de ejecucion aislada (air-gapped) sin llamadas a APIs externas.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Casos de uso
- Auditoria de presupuestos municipales: el modelo extrae las partidas de sanitation, agua y embankments de los presupuestos de TMA Haripur y las exporta a SQLite para conciliacion aritmetica (Allocated - Actual == Variance).
- Analisis de gacetas provinciales de Khyber Pakhtunkhwa: procesa whitepapers de desarrollo y presupuesto corriente en PDF escaneado y normaliza las cifras en urdu e ingles para su explotacion en hojas de calculo.
- Periodismo de investigacion: permite a redacciones locales extraer cifras de documentos publicos sin enviar material sensible a la nube, gracias a su ejecucion local en menos de 6 GB de VRAM.
- Auditoria de gobierno corporativo en PSX: extrae tablas de propiedad de empresas familiares y revela patrones de "Dynasty Discount" a partir de las memorias anuales escaneadas.
- Conciliacion de varianza fiscal: responde preguntas sobre desviaciones entre presupuesto estimado, revisado y ejecutado, con grounding visual sobre la celda de origen.
- Digitalizacion de archivos de ONG y think tanks: convierte archivos de CPPR (IMSciences Peshawar) en datos estructurados y consultables para estudios de equidad presupuestaria.
- Verificacion de integridad documental: el benchmark Dwanchi-Bench permite medir la tasa de alucinacion numerica y la contaminacion cruzada de columnas en pipelines de produccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el suite Dwanchi-Bench (benchmark/hallucination_bench.py) con 417 items y una integridad del corpus dorado del 100,0% en conciliacion aritmetica y completitud de campos bilingues, pero no se aportan cifras comparativas de MMLU, HumanEval, GSM8K ni de las metricas NHR, CCBR, DIR, ARE o IoU.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 5,5 GB en cuantizacion de 4 bits (Unsloth).
- GPU recomendadas: T4 (usada en entrenamiento con Dual T4 en Kaggle), asi como A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, con menos de 6 GB de VRAM en 4 bits, lo que incluye tarjetas de gama media como RTX 3060 o superiores.
- Opciones de despliegue: inferencia con Unsloth en 4 bits; el modelo base Qwen2.5-VL-7B-Instruct es compatible con vLLM, TGI y llama.cpp, aunque la model card solo documenta el flujo con Unsloth.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Dwanchi-VLM-7B v0.2 | 8,40B | no disponible | Apache 2.0 | Finanzas publicas bilingues urdu/ingles |
| Qwen2.5-VL-7B-Instruct | 7B | no disponible | Apache 2.0 | VLM generalista |
| Qwen2.5-VL-3B-Instruct | 3B | no disponible | Apache 2.0 | VLM generalista ligero |

Frente a Qwen2.5-VL-7B-Instruct, del que deriva, Dwanchi-VLM anade especializacion en maquetacion de rejilla bilingue y normalizacion de numerales, a costa de perder generalidad fuera del dominio financiero. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias
- Dominio muy restringido: entrenado solo con 294 paginas y 417 muestras de finanzas publicas de Pakistan; el rendimiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion numerica: la propia model card reconoce la contaminacion cruzada entre columnas y las inversiones de digitos como modos de fallo medidos por Dwanchi-Bench.
- Sesgo geografico y linguistico: cubre urdu e ingles de Pakistan; no hay evidencia de soporte para otras variedades de urdu ni para otros idiomas de Asia del Sur.
- Longitud de contexto no documentada, lo que limita la planificacion de despliegues con documentos muy extensos.
- El repositorio es de 0,8 GB y contiene adaptadores LoRA; requiere descargar el modelo base Qwen2.5-VL-7B-Instruct por separado.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantias de exactitud para decisiones de auditoria reales; se recomienda verificacion humana.
- Sin descargas ni likes en el momento de la consulta, lo que implica ausencia de validacion externa por la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/affanaamin/Dwanchi-VLM-7B-v0.2
- Version v0.1: https://huggingface.co/affanaamin/Dwanchi-VLM-7B-v0.1
- Dataset en Hugging Face: https://huggingface.co/datasets/affanaamin/dwanchi-vlm-dataset
- Dataset en Kaggle: https://www.kaggle.com/datasets/affanaamin/dwanchi-vlm-dataset-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
