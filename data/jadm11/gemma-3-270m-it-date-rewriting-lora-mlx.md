# jadm11/gemma-3-270m-it-date-rewriting-lora-mlx

## Resumen

`jadm11/gemma-3-270m-it-date-rewriting-lora-mlx` es un adaptador LoRA para MLX que especializa el modelo base Gemma 3 270M (en su versión instruida cuantizada a 8 bits distribuida por lmstudio-community) en una única tarea: reescribir fechas en inglés al formato `YYYY-MM-DD`. Lo publica el usuario jadm11 (Jacob Adm) como resultado de un experimento de selección de hiperparámetros realizado con su herramienta `tune-verdict`, que comparó seis configuraciones de LoRA y eligió la más barata en parámetros entrenables (843.776 frente a 3.375.104 de las configuraciones con rango 16).

El adaptador entrenó sobre 800 ejemplos del conjunto `jadm11/date-rewriting` y alcanza 200 aciertos sobre 200 fechas reservadas, frente a los 55 del modelo sin ajustar. Su relevancia es metodológica más que de producto: demuestra que un LoRA de rango 4 con 843.776 parámetros entrenables basta para una tarea de normalización de fechas determinista, entrenando en menos de un minuto en un Apple M4 Pro con mlx-lm 0.32.2. El repositorio ocupa 0,0 GB, no tiene descargas ni likes y se publicó el 26 de diciembre de 2026.

Al ser un adaptador, no es un modelo autónomo: requiere el modelo base `lmstudio-community/gemma-3-270m-it-MLX-8bit` y el runtime MLX en hardware Apple silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 4, escala 2.0, 16 capas, sin dropout) sobre Gemma 3 270M instruct, en formato MLX |
| Parametros totales | No disponible para el adaptador; el modelo base Gemma 3 270M tiene 270 millones de parametros (dato no explicitado en la model card) |
| Parametros activos | No aplica (no es MoE). Parametros entrenables del adaptador: 843.776 |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base indicado es una version MLX de 8 bits |
| Idiomas soportados | Ingles |
| Licencia | Gemma Terms of Use (restricciones de uso de la seccion 3.2) |
| Formato de pesos | MLX (adaptador LoRA para `mlx-lm`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 3 270M en su variante instruct cuantizada a 8 bits para MLX, publicada por lmstudio-community. El LoRA usa rango 4, escala 2.0, se aplica en 16 capas y no emplea dropout. El entrenamiento se hizo con Adam, tasa de aprendizaje 1e-4, tamaño de lote 8, 200 iteraciones y semilla 18, usando mlx-lm 0.32.2 en un Apple M4 Pro; según el autor, el entrenamiento completo tardó menos de un minuto.

Los datos son 800 ejemplos del dataset `jadm11/date-rewriting`. El autor indica que el adaptador reconoce cinco formas de escribir una fecha en inglés para años entre 1950 y 2049, y que no ha probado otras. No se documenta ninguna innovación técnica adicional (no hay decodificación especulativa, atención lineal ni técnicas de RLHF/DPO); el objetivo del experimento es comparar configuraciones de LoRA, no mejorar la arquitectura del modelo base.

## Capacidades

- Reescritura de fechas en inglés al formato `YYYY-MM-DD`, siguiendo una instrucción fija.
- Tarea de un solo turno: la entrada es una frase con instrucción y fecha, y la salida es únicamente la fecha.
- Solo responde correctamente con la instrucción exacta de entrenamiento: "Write this date as YYYY-MM-DD. Reply with the date only." seguida de la línea "Date: ...".
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Multilingüismo no disponible: entrenado y etiquetado solo en inglés.
- Sin capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Normalización de fechas en formularios: el adaptador convierte expresiones como "the 4th of March, 2029" a `2029-03-04` antes de validarlas o almacenarlas en base de datos, con 200/200 de acierto en el conjunto reservado.
- Limpieza de registros históricos en inglés: procesar columnas de texto libre con fechas entre 1950 y 2049 para homogeneizar formatos en un pipeline ETL.
- Preprocesado de corpus para entrenamiento: convertir fechas de documentos en inglés a un formato canónico antes de indexar o tokenizar, aprovechando que el adaptador es ligero (843.776 parámetros entrenables).
- Extracción de fechas en correos y documentos internos: integrar el adaptador en un script local sobre macOS para convertir fechas en lenguaje natural a ISO 8601 sin depender de servicios en la nube.
- Pruebas de integración de pipelines LoRA en MLX: usar el adaptador como referencia reproducible para validar flujos de `hf download`, carga de adaptador y generación con `mlx_lm.generate`.
- Evaluación de técnicas de ajuste eficiente: comparar el coste en parámetros entrenables de rango 4 frente a rango 16 con los resultados publicados en la model card, útil como caso de estudio docente.
- Prototipado en Apple silicon: desplegar en un Mac un asistente local que normalice fechas en inglés a `YYYY-MM-DD` con latencia baja, dado el tamaño de 270M y la cuantización de 8 bits del modelo base.

## Benchmarks y rendimiento

Los únicos datos publicados son de la tarea propia de normalización de fechas (acierto exacto y pérdida de validación), no benchmarks estándar.

| Ejecución | Rango | Tasa de aprendizaje | Parametros entrenables | Aciertos de 200 | Perdida de validacion |
|---|---:|---:|---:|---:|---:|
| Modelo sin ajustar | - | - | - | 55 | - |
| r4-lr1e-05 | 4 | 1e-5 | 843.776 | 198 | 0,493 |
| r4-lr0.0001 | 4 | 1e-4 | 843.776 | 200 | 0,242 |
| r4-lr0.001 | 4 | 1e-3 | 843.776 | 200 | 0,244 |
| r16-lr1e-05 | 16 | 1e-5 | 3.375.104 | 200 | 0,324 |
| r16-lr0.0001 | 16 | 1e-4 | 3.375.104 | 200 | 0,242 |
| r16-lr0.001 | 16 | 1e-3 | 3.375.104 | 0 | 2,925 |

El autor indica que recargó el archivo publicado el 26 de diciembre de 2026 y lo puntuó sobre los mismos 200 elementos con idéntico resultado. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- Entorno de ejecución obligatorio: macOS con Apple silicon, ya que el adaptador es de MLX y no se distribuye en otros formatos.
- VRAM/unified memory: no disponible de forma explícita; el modelo base es Gemma 3 270M en MLX 8 bits, por lo que la huella es reducida, pero el autor no publica cifras de memoria.
- GPUs recomendadas por el autor: Apple M4 Pro (usada para entrenar y validar); no se mencionan GPUs NVIDIA ni AMD.
- Compatibilidad con GPU de consumo: específica de Apple silicon; no se documenta uso en RTX 4090, A100, H100 ni similares.
- Opciones de despliegue: `mlx-lm` mediante `mlx_lm.generate` con `--model` y `--adapter-path`. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el único dato temporal publicado es que el entrenamiento tardó menos de un minuto en un M4 Pro.

## Comparativa con modelos similares

| Modelo / variante | Parametros entrenables | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adaptador r4-lr0.0001 (este) | 843.776 | No disponible | 200/200 | Gemma Terms | Hugging Face, MLX |
| Adaptador r16-lr0.0001 | 3.375.104 | No disponible | 200/200 | Gemma Terms | Misma ejecución de tune-verdict |
| Adaptador r16-lr0.001 | 3.375.104 | No disponible | 0/200 | Gemma Terms | Misma ejecución de tune-verdict |
| Gemma 3 270M instruct sin ajustar (base) | - | No disponible | 55/200 | Gemma Terms | lmstudio-community en Hugging Face (MLX 8 bits) |

No se dispone de datos de otros modelos comparables fuera del conjunto de ejecuciones comparadas por el autor.

## Limitaciones y advertencias

- Evaluado en una sola tarea, una sola máquina (Mac M4 Pro) y una sola semilla por configuración; no hay validación de robustez ni de generalización a otros dominios.
- Cubre únicamente cinco formas de escribir fechas en inglés y el rango de años 1950 a 2049; el autor no ha probado otros formatos ni rangos.
- El rendimiento depende de la instrucción exacta de entrenamiento; cambiar la redacción del prompt puede degradar los resultados.
- Riesgo de alucinación en entradas fuera de distribución: al ser un ajuste estrecho sobre un modelo de 270M, no se documenta comportamiento ante fechas inválidas, idiomas distintos del inglés o expresiones ambiguas.
- Restricciones de licencia: es una modificación de Gemma sujeta a las Gemma Terms of Use y a las restricciones de uso de la sección 3.2; para uso comercial hay que revisar dichos términos.
- Dependencia de hardware: requiere Apple silicon y `mlx-lm`; no es portable a entornos sin MLX sin conversión adicional.
- El propio autor advierte de que unas pocas líneas de Python resuelven la misma tarea y que el adaptador está publicado para mostrar cómo se compararon las ejecuciones.
- Repositorio sin actividad (0 descargas, 0 likes), por lo que no hay evidencia externa de mantenimiento ni de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jadm11/gemma-3-270m-it-date-rewriting-lora-mlx
- Dataset de entrenamiento: https://huggingface.co/datasets/jadm11/date-rewriting
- Modelo base: https://huggingface.co/lmstudio-community/gemma-3-270m-it-MLX-8bit
- Herramienta de selección de ejecuciones: https://github.com/jacob-adm/tune-verdict
- Gemini Terms of Use: https://gemma.ai/resources/terms
