# Chargezen/Chargezen-PlainShape-4B-MLX-4bit

## Resumen

Chargezen-PlainShape-4B-MLX-4bit es un modelo de generacion de texto derivado de Qwen/Qwen3.5-4B mediante la fusion de un adaptador LoRA post-entrenado ("PlainShape") y posterior cuantizacion a 4 bits (group_size = 64) en formato MLX, optimizado para ejecucion nativa en Apple Silicon via Metal. Lo publica Chargezen, autor tambien del dataset PlainShapeBench-2027 y de la herramienta complementaria SlopMeter-10M-ONNX.

El modelo resuelve un problema editorial concreto: auditar prosa generada por IA y reescribirla en ingles plano sin perder cifras ni fechas. Combina un hook determinista de 8 caracteristicas estilometricas ([COMPUTED_PROSE_DIAGNOSTICS]) con el LoRA post-entrenado, de modo que el modelo emite JSON valido con clasificacion 4-way de `prose_class`, banda de `slop_band`, una reescritura sin cliches prohibidos y el 100% de los digitos originales. Segun la model card, alcanza un 86,67% de precision compuesta estricta en el split de test (n = 60), frente al 18,33% del modelo base sin adaptar.

Su relevancia es practica: es un modelo pequeno (repo de 2,4 GB, base de 4B parametros) que se ejecuta en local en Mac con `mlx_lm`, orientado a equipos de producto y redaccion que necesitan triaje y reescritura de borradores sin depender de APIs en la nube. La licencia Apache 2.0 facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B; detalles de arquitectura interna no disponibles) |
| Parametros totales | 4B (segun el nombre del modelo y el base_model; recuento verificado no disponible) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (el entrenamiento uso max_seq_length = 773) |
| Tipos de cuantizacion | 4-bit (group_size = 64), formato MLX |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX; el autor menciona exportacion a GGUF en el proceso, pero el repo distribuido es MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y aplica un post-entrenamiento LoRA con 110 iteraciones sobre Apple M5 Pro (Metal), con masked prompt loss, reduciendo la validation loss de 0,316856 a 0,03692 y con un pico de memoria de 18,14 GB. El conjunto de entrenamiento son 480 turnos group-disjoint de Chargezen/PlainShapeBench-2027, un benchmark propio orientado a diagnostico estilometrico y reescritura en ingles plano.

La innovacion principal es el emparejamiento del modelo con un hook determinista de hechos computados, [COMPUTED_PROSE_DIAGNOSTICS], que aporta 8 caracteristicas estilometricas al prompt para que el modelo juzgue severidad y detecte relleno. En la exportacion a GGUF, los pesos RMSNorm (81 tensores) y los ejes conv1d (24 tensores) se revierten a la convencion de Hugging Face y se verifican con llama-simple para retencion de conocimiento general y formato JSON. El entrenamiento impone objetivos de claridad en no ficcion breve (max_seq_length = 773) y preservacion completa de digitos.

## Capacidades

- Diagnostico editorial de prosa: clasificacion `prose_class` en 4 vias y asignacion de `slop_band`.
- Reescritura en ingles plano eliminando cliches y envoltorios prohibidos (por ejemplo, "robust", "crucial", "landscape").
- Preservacion estricta de cifras: mantiene el 100% de los digitos del texto fuente y no alucina numeros.
- Salida estructurada: emision de JSON valido (96,67% en el split de test) con el esquema exigido.
- Generacion de texto conversacional en ingles, heredada del modelo base.
- Compatibilidad con el chat template de Qwen con `enable_thinking=False` para respuestas directas.
- No hay soporte documentado de tool calling, vision, audio ni agentes multi-paso.

## Casos de uso

- Triaje editorial automatizado: el modelo clasifica y puntua borradores de marketing o documentacion tecnica y devuelve la banda de relleno estilometrico en JSON, aprovechando el hook de hechos computados para justificar la severidad.
- Reescritura de notas de producto: convierte parrafos inflados en ingles plano conservando cifras (latencia, porcentajes, fechas), gracias a la penalizacion explicita por digitos perdidos o inventados en el entrenamiento.
- Revision de documentacion con datos: en fichas tecnicas y changelogs donde cada numero importa, el modelo reescribe sin alterar valores, reduciendo el riesgo de errores de transcripcion en revisiones humanas.
- Pipeline local en Mac: integrable con `mlx_lm` en flujos de escritura o CI de documentacion para Mac y Linux, evitando enviar borradores a APIs externas por confidencialidad.
- Complemento de SlopMeter: combinacion con Chargezen-SlopMeter-10M-ONNX (8,09 ms en navegador) para triaje rapido en cliente y reescritura completa en local cuando el parrafo lo requiere.
- Generacion de informes internos concisos: resumenes de notas de reunion o incidencias en formato JSON estructurado y con digitos preservados, pensado para alimentar herramientas posteriores.
- Control de calidad de contenido asistido por IA: auditoria de textos generados por otros modelos para detectar y eliminar patrones de "AI slop" antes de publicar.

## Benchmarks y rendimiento

Ablacion de 3 vias sobre el split de test disjunto de PlainShapeBench-2027 (n = 60, decodificacion greedy, temp = 0,0):

| Brazo de evaluacion | JSON valido | Precision compuesta estricta |
|---|---:|---:|
| Arm A: Qwen3.5-4B base (prompt crudo) | 98,33% | 18,33% |
| Arm B: Qwen3.5-4B base + [COMPUTED_PROSE_DIAGNOSTICS] | 100,00% | 55,00% |
| Arm C: PlainShape-4B post-entrenado + hook | 96,67% | 86,67% |

La precision compuesta exige JSON valido, coincidencia exacta de `prose_class` y `slop_band`, 0 cliches o envoltorios prohibidos y 100% de digitos preservados con 0 numeros alucinados. La ganancia de Arm C frente a Arm A es de +68,33 puntos (IC 95% [+55,00%, +80,00%], McNemar exacto p = 1.000e-11). No hay resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 2,4 GB en pesos MLX 4-bit; el peso en memoria en inferencia es del mismo orden (estimacion no verificada por el autor).
- Entrenamiento realizado en Apple M5 Pro con pico de 18,14 GB, aunque la inferencia cuantizada a 4 bits cabe holgadamente en Apple Silicon con 8 GB o mas de memoria unificada.
- Ejecucion nativa en Apple Silicon via Metal con `mlx_lm`; el autor tambien menciona verificacion en Linux mediante GGUF exportado, pero el repo distribuido es MLX.
- No cabe en GPUs CUDA sin conversion previa; el formato MLX no es directamente compatible con vLLM, llama.cpp o TGI.
- Latencia y throughput de inferencia no disponibles en la informacion proporcionada (solo se cita 8,09 ms para el modelo auxiliar SlopMeter-10M-ONNX, no para este modelo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chargezen-PlainShape-4B-MLX-4bit | 4B (4-bit MLX) | No disponible | 86,67% precision compuesta (test n=60) | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 18,33% (prompt crudo) / 55,00% (con hook) | No disponible en la informacion | Hugging Face |
| Chargezen-SlopMeter-10M-ONNX | 10M | No disponible | Triaje en 8,09 ms (tarea distinta: solo puntuacion) | No disponible en la informacion | Hugging Face, ONNX |
| Otras alternativas del mismo tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se documenta soporte de otros idiomas.
- Solo apto para no ficcion breve: el entrenamiento impone compresion maxima con max_seq_length = 773, por lo que transcripciones largas o dialogo creativo se sobre-comprimen y pierden la voz narrativa intencionada.
- Hay que dividir documentos largos por parrafos y evitar ficcion o citas legales literales.
- La precision compuesta del 86,67% se midio sobre n = 60; la varianza del benchmark es alta y no hay evaluacion en conjuntos mas amplios.
- Riesgo de sobreajuste al formato JSON y al esquema especifico de PlainShapeBench-2027; usos fuera de ese esquema no estan evaluados.
- La cuantizacion a 4 bits (group_size = 64) puede degradar capacidades generales del modelo base respecto al Qwen3.5-4B original.
- Licencia Apache 2.0 sin restricciones comerciales documentadas, pero el dataset de entrenamiento (PlainShapeBench-2027) no tiene licencia explicita en la informacion disponible; conviene verificarla antes de uso comercial intensivo.
- Sesgos conocidos no documentados en la model card; se heredaran los del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-PlainShape-4B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/Chargezen/PlainShapeBench-2027
- Modelo auxiliar SlopMeter: https://huggingface.co/Chargezen/Chargezen-SlopMeter-10M-ONNX
- Space interactivo: https://huggingface.co/spaces/Chargezen/SlopMeter-and-PlainShape-Writer
- Blog tecnico: https://chargezen.com/blog/slopmeter-plainshape-strip-ai-slop-macbook-mlx
- SmartyTap / Bellwether Studio: https://chargezen.com/smartytap
