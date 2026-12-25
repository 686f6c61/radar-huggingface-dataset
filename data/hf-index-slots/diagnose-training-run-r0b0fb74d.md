# hf-index-slots/diagnose-training-run-r0b0fb74d

## Resumen

`diagnose-training-run-r0b0fb74d` es un adaptador LoRA publicado bajo el identificador `hf-index-slots/diagnose-training-run-r0b0fb74d` que convierte informes de mantenimiento de viviendas en líneas de orden de trabajo con un formato fijo de campos separados por barras verticales (`WO|unidad|zona|código|avería|prioridad`). El adaptador se aplica sobre el modelo base `HuggingFaceTB/SmolLM2-135M-Instruct`, un transformer decoder-only de 135 millones de parámetros, y está pensado para integrarse en un sistema de ticketing que necesita normalizar texto libre en registros estructurados.

La propuesta es deliberadamente acotada: el modelo extrae y copia la unidad y el aparato del texto de entrada, mientras que la zona, el código de avería y la prioridad deben seleccionarse de tablas del sistema de ticketing. El repositorio incluye el pipeline completo de entrenamiento, evaluación e inferencia, con un tiempo de entrenamiento declarado de unos seis minutos sobre dos núcleos de CPU, lo que refleja un caso de uso de ajuste fino barato y reproducible.

Es relevante ahora porque ejemplifica un patrón creciente de adaptadores LoRA especializados sobre modelos pequeños, desplegables en CPU, para tareas de extracción estructurada en dominios concretos. La información pública del repositorio es muy limitada: no se declaran licencia, idiomas, benchmarks ni especificaciones de cuantización, y el modelo registra cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base `HuggingFaceTB/SmolLM2-135M-Instruct`) con adaptador LoRA |
| Parametros totales | 135 millones en el modelo base; parámetros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (los ejemplos de la model card están en inglés) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio describe un directorio `output_dir` con el adaptador tras ejecutar `train.py`) |

## Arquitectura y entrenamiento

El adaptador LoRA se entrena sobre `HuggingFaceTB/SmolLM2-135M-Instruct`, un modelo de 135 millones de parámetros con arquitectura transformer decoder-only. El entrenamiento se ejecuta con `python train.py --config config.yaml` sobre el fichero `data/train.jsonl`, con evaluación por coincidencia exacta (exact match) sobre `data/eval.jsonl`, y el resultado se escribe en `output_dir`. El tiempo de entrenamiento declarado es de aproximadamente seis minutos sobre dos núcleos de CPU, lo que sitúa el proceso en un régimen de ajuste fino muy ligero.

Los datos de entrenamiento consisten en un export del sistema de ticketing en formato JSON Lines, con un objeto por línea de la forma `{"input": report, "output": work-order line}`. No se indican el número de ejemplos, la composición del dataset, el rango o los hiperparámetros del LoRA (rank, alpha, módulos objetivo), ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documenta ninguna innovación técnica adicional: el pipeline de inferencia (`infer.py`) usa el chat template del modelo con el informe como único mensaje de usuario y decodificación greedy.

## Capacidades

- Extracción estructurada de texto libre a un formato de registro fijo con campos delimitados por barras verticales.
- Copia literal de la unidad de vivienda y del aparato mencionados en el informe de mantenimiento.
- Selección de valores de catálogo (zona, código de falsa avería y prioridad) a partir de las tablas del sistema de ticketing incluidas en los datos de entrenamiento.
- Inferencia en CPU con decodificación greedy, adecuada para entornos sin GPU.
- Capacidad multilingüe: no disponible; los ejemplos documentados están en inglés.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la tarea es de una sola pasada.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles.

## Casos de uso

- Normalización de informes de mantenimiento en un sistema de ticketing: el modelo recibe el texto libre de un inquilino y devuelve la línea `WO|unidad|zona|código|avería|prioridad` que el sistema espera, evitando la carga manual del registro.
- Enrutado de incidencias urgentes: al asignar una prioridad (`P1` en el ejemplo documentado), el sistema puede redirigir automáticamente las incidencias críticas a la cola de servicio adecuada.
- Clasificación de averías con códigos de catálogo: la selección del código de avería a partir de las tablas del sistema reduce la variabilidad de la clasificación frente a la entrada en texto libre.
- Despliegue de bajo coste en entornos con recursos limitados: el entrenamiento de seis minutos en dos núcleos de CPU y la inferencia sobre un modelo de 135 millones de parámetros permiten ejecutar el servicio sin infraestructura GPU.
- Reentrenamiento rápido ante cambios de catálogo: con el pipeline `train.py`/`infer.py` y los datos en JSONL, un equipo puede regenerar el adaptador cuando se modifiquen las tablas de zonas, códigos o prioridades.
- Integración en CI como prueba de regresión del pipeline de datos: el script de entrenamiento reporta exact match sobre `data/eval.jsonl`, lo que permite detectar degradaciones de formato cuando cambia el export del ticketing.
- Anonimización y registro auditado: la salida estructurada y determinista (decodificación greedy) facilita almacenar las decisiones del modelo en los logs del sistema de ticketing.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es la métrica de exact match sobre `data/eval.jsonl` que calcula `train.py`, sin que se indique su valor; los ficheros de la carpeta `logs/` (`train.log`, `eval_samples.jsonl`, `infer.log`) contienen la última ejecución, pero sus contenidos no se detallan en la ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. Con un modelo base de 135 millones de parámetros, el peso en precisión completa ronda los 0,5 GB y en cuantizaciones de 8 bits o 4 bits sería inferior, pero estos valores son estimaciones de referencia y no proceden de la documentación del modelo.
- GPU recomendadas: no disponibles. El repositorio no documenta requisitos de GPU.
- Ejecución en GPU de consumo: no documentada; el flujo declarado se ejecuta en CPU.
- Entrenamiento documentado: aproximadamente seis minutos sobre dos núcleos de CPU con `python train.py --config config.yaml`.
- Opciones de despliegue: el repositorio proporciona `infer.py`, que carga el directorio de `output_dir` y genera con decodificación greedy aplicando el chat template del modelo base. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hf-index-slots/diagnose-training-run-r0b0fb74d` (LoRA sobre SmolLM2-135M-Instruct) | 135 M (base) + LoRA | No disponible | Exact match sobre eval propio, valor no publicado | No disponible | Hugging Face, 0 descargas |
| `HuggingFaceTB/SmolLM2-135M-Instruct` (modelo base) | 135 M | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face |
| Otros adaptadores LoRA de extracción estructurada para ticketing | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al tratarse de un LoRA ajustado sobre un export concreto de un sistema de ticketing, el comportamiento está condicionado a la distribución de ese export y a las tablas de catálogo incluidas en los datos.
- Riesgo de alucinación: el modelo puede generar valores de zona, código de avería o prioridad que no correspondan a las tablas del sistema; la model card indica explícitamente que esos campos deben "recogerse de las filas", por lo que conviene validar la salida contra el catálogo.
- Limitaciones de contexto e idioma: no se declara la longitud de contexto ni los idiomas soportados; los únicos ejemplos documentados están en inglés, por lo que el comportamiento con informes en castellano no está verificado.
- Restricciones de licencia: la licencia no está declarada ni en la ficha del repositorio ni en la información disponible, lo que impide confirmar si se permite el uso comercial. Debe consultarse la licencia del modelo base `SmolLM2-135M-Instruct` antes de cualquier despliegue.
- Madurez del repositorio: cero descargas y cero likes, creado y actualizado el mismo día (25 de diciembre de 2026), sin pipeline declarado ni etiquetas más allá de `region:us`.
- Dependencia del pipeline: el formato de salida está acoplado a los scripts `train.py` e `infer.py` y al chat template del modelo base; cualquier cambio en el esquema del ticketing exige reentrenar el adaptador.
- Uso en producción: no hay datos publicados de latencia, throughput, tamaño del adaptador ni comportamiento ante entradas fuera de distribución.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hf-index-slots/diagnose-training-run-r0b0fb74d
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- No se han encontrado otros enlaces (papers, blogs, repositorios de código o demos) en la información disponible.
