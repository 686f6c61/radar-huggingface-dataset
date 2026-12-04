# hmntkmr/melodfy

## Resumen

Melodfy v2 es un sistema de transcripción automática de piano (audio a MIDI) distribuido como pesos ONNX por el desarrollador hmntkmr. Forma parte del proyecto de código abierto Melodfy, una aplicación de escritorio multiplataforma para convertir grabaciones de piano en archivos MIDI. El modelo resuelve la tarea de detección de notas (onsets y offsets), estimación de velocidad (velocity) y pedalización a partir de audio mono a 24 kHz.

La arquitectura combina un frontend acústico determinista basado en una transformada CQT de 4 armónicos con derivada temporal de fase, que produce un tensor de entrada de forma (1, 5, 264, T), y un backbone neuronal denominado PhaseConformerRoPE con un OffsetRefinementHead. El modelo se ofrece en dos variantes: FP32 (60,87 MB) e INT8 cuantizada (25,04 MB), siendo esta última la predeterminada. Está entrenado sobre el dataset MAESTRO v3.0.0 y aumentado con MUSAN para robustez ante ruido y teléfono.

Su relevancia práctica radica en que ofrece un pipeline de transcripción musical ligero, ejecutable en CPU con un factor de tiempo real (RTF) superior a 60x de extremo a extremo, lo que lo hace viable en hardware de consumo sin GPU. La licencia MIT y el formato ONNX facilitan su integración en aplicaciones de escritorio, plugins de DAW o servicios web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Frontend CQT 4-armónicos + derivada de fase; backbone PhaseConformerRoPE con OffsetRefinementHead |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas de audio; ejemplo de 8,0 s a 24 kHz) |
| Tipos de cuantizacion | INT8 (MatMul/Gemm) y FP32 |
| Idiomas soportados | en (etiqueta de idioma; la tarea es audio a MIDI, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (frontend, INT8 y FP32) |

## Arquitectura y entrenamiento

El sistema se divide en dos etapas. El frontend `melodfy_v2_frontend.onnx` (117 KB) no contiene pesos aprendidos: calcula una representación CQT de 4 armónicos a 24 kHz junto con la derivada temporal de la fase, generando una entrada de forma (1, 5, 264, T) que alimenta al backbone. El backbone `PhaseConformerRoPE` emplea atención con codificación posicional rotatoria (RoPE) sobre una arquitectura tipo Conformer, e incorpora un `OffsetRefinementHead` que refina las estimaciones de offset. La salida incluye logits y regresiones de onset, offset y frame, además de velocity y logits de pedal.

El entrenamiento utiliza el dataset MAESTRO v3.0.0 (ddPn08/maestro-v3.0.0) para transcripción de piano, con aumentos de datos derivados de MUSAN (FluidInference/musan) para escenarios fuera de dominio (OOD) con ruido y teléfono. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO; la métrica declarada es F1. La cuantización INT8 se aplica a operaciones MatMul y Gemm, manteniendo una precisión prácticamente idéntica a FP32 según los benchmarks publicados.

## Capacidades

- Transcripción de audio de piano a MIDI: detección de onsets, offsets y estimación de velocity por nota.
- Detección de pedalización mediante logits de pedal.
- Procesamiento de audio mono a 24 kHz con ventanas configurables (el ejemplo usa 8,0 s, 192.000 muestras).
- Robustez ante ruido y condiciones de teléfono (evaluado en OOD con MUSAN).
- Inferencia en CPU con ONNX Runtime, sin necesidad de GPU.
- Ejecución en dos variantes: INT8 (por defecto, más ligera) y FP32 (mayor precisión nominal).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step; es un modelo especializado de audio a MIDI.
- Capacidades multilingües no aplicables: la tarea es musical, no lingüística.

## Casos de uso

- Aplicación de escritorio de transcripción: integración directa en Melodfy para que músicos conviertan grabaciones de piano en MIDI editable sin GPU, gracias al RTF de 62,98x en CPU.
- Plugins de DAW: el formato ONNX y el bajo peso (25 MB en INT8) permiten incrustar el modelo en estaciones de trabajo de audio para convertir pistas de piano a MIDI en tiempo real.
- Archivado y digitalización de grabaciones: procesamiento por lotes de colecciones de audio de piano para generar representaciones MIDI indexables, con velocidad suficiente para lotes grandes en CPU.
- Educación musical: análisis automático de interpretaciones para detectar notas, dinámica (velocity) y uso del pedal, útil en herramientas de feedback para estudiantes.
- Investigación en transcripción musical: modelo ligero y reproducible con licencia MIT para experimentos de comparación de arquitecturas Conformer con RoPE en tareas de AMT (automatic music transcription).
- Preprocesado para síntesis o edición: conversión de audio a MIDI como paso previo a re-síntesis, cuantización rítmica o corrección de interpretaciones en pipelines de producción musical.
- Despliegue en dispositivos de borde: el tamaño reducido y la inferencia en CPU permiten ejecutarlo en portátiles y equipos sin acelerador, con latencia adecuada para aplicaciones interactivas.

## Benchmarks y rendimiento

Resultados publicados sobre 12 pistas reales de Disklavier del conjunto de test, en condiciones limpias y OOD (MUSAN + teléfono):

| Variante | Tamano | Onset limpio | Offset limpio | Vel. limpia | Onset OOD | Offset OOD | Vel. OOD | RTF backbone CPU | RTF E2E CPU |
|---|---|---|---|---|---|---|---|---|---|
| melodfy_v2_int8.onnx (por defecto) | 25,04 MB | 87,19% | 58,23% | 43,87% | 79,81% | 50,46% | 35,94% | 137,20x | 62,98x |
| melodfy_v2_fp32.onnx | 60,87 MB | 87,18% | 58,09% | 43,89% | 79,75% | 50,81% | 36,39% | 135,47x | 59,44x |

No se han publicado resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para inferencia en CPU mediante ONNX Runtime.
- GPU recomendadas: no disponibles; no se documenta uso de GPU. Cualquier GPU compatible con ONNX Runtime podría ejecutarlo, pero no hay datos de rendimiento.
- Cabe en GPU de consumo: sí, por tamaño (25 MB INT8, 61 MB FP32), aunque el caso de uso previsto es CPU.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider en el ejemplo), aplicación Melodfy, integración en Python mediante `onnxruntime`.
- Latencia y throughput: RTF de 62,98x (INT8) y 59,44x (FP32) de extremo a extremo en CPU; RTF de backbone de 137,20x y 135,47x respectivamente. Un RTF superior a 1 indica procesamiento más rápido que tiempo real.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni especificaciones de modelos comparables en la información proporcionada. Se indica "no disponible".

## Limitaciones y advertencias

- Especializado exclusivamente en piano; no está diseñado para otros instrumentos ni para música polifónica general.
- El offset limpio (58,23%) y la estimación de velocity (43,87%) son notablemente inferiores al onset (87,19%), lo que puede afectar a la precisión rítmica y dinámica en producción.
- El rendimiento cae en condiciones OOD (onset 79,81%, velocity 35,94%), por lo que grabaciones con ruido o canal telefónico degradan la calidad.
- Riesgo de notas espurias o faltantes en pasajes densos o con pedalización compleja; no se documentan métricas de F1 por nota más allá de los porcentajes indicados.
- La etiqueta de idioma es "en", pero la tarea es musical; no hay implicaciones lingüísticas.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda conservar el aviso de copyright.
- No se documentan sesgos demográficos ni de otro tipo; el modelo no procesa texto ni datos personales.
- No se especifican limitaciones de contexto temporal más allá del ejemplo de ventana de 8,0 s; el manejo de grabaciones largas depende del pipeline de la aplicación.

## Enlaces

- Hugging Face: https://huggingface.co/hmntkmr/melodfy
- Repositorio GitHub: https://github.com/HemantKArya/Melodfy
- Perfil del autor en GitHub: https://github.com/iamhemantin
- Dataset MAESTRO v3.0.0: https://huggingface.co/datasets/ddPn08/maestro-v3.0.0
- Dataset MUSAN: https://huggingface.co/datasets/FluidInference/musan
