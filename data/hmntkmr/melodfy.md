# hmntkmr/melodfy

## Resumen

Melodfy v3 es un modelo ONNX para transcripción automática de piano a MIDI, desarrollado por hmntkmr (Hemant Kumar) como parte de la aplicación de escritorio de código abierto Melodfy. El modelo recibe un espectrograma Log-Mel dB de 24 kHz y produce eventos de onset, offset, frames, velocidad y pedal, lo que permite reconstruir una partitura MIDI a partir de audio de piano. Con 22,14 millones de parámetros y un tamaño de 35,84 MB en su variante INT8, está diseñado para ejecutarse en CPU sin GPU dedicada, con un factor de tiempo real (RTF) de aproximadamente 78x sobre el split de test de MAESTRO.

La arquitectura MelodfyNetV3 (etapa 13.8) emplea ramas Conformer-RoPE dedicadas por tarea, condicionamiento en cascada al estilo Kong y un frontend de extracción de características Log-Mel implementado en NumPy puro. El modelo se distribuye en dos variantes: INT8 cuantizada (por defecto) y FP32 completa, ambas con entradas de forma `(1, 229, T)`. Su relevancia actual radica en que ofrece transcripción de piano de alta calidad en un paquete muy ligero y ejecutable en CPU, lo que lo hace adecuado para aplicaciones de escritorio y entornos sin aceleración hardware.

El modelo se entrenó sobre el dataset MAESTRO v3.0.0 y utiliza MUSAN para aumentación de datos. Está publicado bajo licencia GPL-3.0, lo que condiciona su uso en productos derivados. La información disponible sobre benchmarks se limita a métricas de transcripción (onset, offset, velocidad) sobre MAESTRO, sin datos de benchmarks generales de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MelodfyNetV3 (Conformer-RoPE con ramas por tarea y condicionamiento en cascada estilo Kong) |
| Parametros totales | 22,14 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada Log-Mel `(1, 229, T)`, T variable; ejemplo de 8 s produce T=751) |
| Tipos de cuantizacion | INT8 (MatMul/Gemm) y FP32 |
| Idiomas soportados | en (el modelo es de audio, no de texto; el campo de idioma se refiere a la metadata de la model card) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`melodfy_v3_int8.onnx`, `melodfy_v3_fp32.onnx`) |

## Arquitectura y entrenamiento

MelodfyNetV3 es una red neuronal orientada a transcripción musical, no un modelo de lenguaje. Su diseño combina ramas Conformer con codificación posicional rotatoria (RoPE) dedicadas a cada tarea de predicción: onset, offset, frames, velocidad y pedal. El condicionamiento en cascada al estilo Kong permite que las predicciones de una tarea informen a las siguientes, lo que mejora la coherencia de la transcripción. La entrada es un espectrograma Log-Mel dB de 24 kHz con 229 bandas Mel, extraído mediante un frontend implementado en NumPy puro, lo que elimina dependencias pesadas de audio en el despliegue.

El entrenamiento utilizó el dataset MAESTRO v3.0.0, un corpus de interpretaciones de piano con alineación MIDI, y empleó MUSAN para aumentación y robustez frente a ruido. La model card no detalla el número de tokens ni la composición exacta del dataset más allá de estas fuentes, ni menciona fases de RLHF o DPO, que no aplican a este tipo de modelo. La innovación técnica principal es la combinación de ramas Conformer-RoPE por tarea con condicionamiento en cascada y una cuantización INT8 que reduce el tamaño a 35,84 MB manteniendo métricas de onset prácticamente idénticas a FP32.

## Capacidades

- Transcripción de audio de piano a eventos MIDI: detección de onset, offset, frames activos, velocidad de nota y pedal.
- Entrada de audio mono a 24 kHz con ventana variable (ejemplo de 8 s produce una matriz Log-Mel de `(1, 229, 751)`).
- Inferencia en CPU mediante ONNX Runtime con `CPUExecutionProvider`, sin necesidad de GPU.
- Dos variantes de precisión: INT8 (por defecto, 35,84 MB) y FP32 (88,76 MB).
- Frontend de extracción de características Log-Mel en NumPy puro, integrado en el repositorio Melodfy.
- Integración con la aplicación de escritorio Melodfy para transcripción interactiva.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo de lenguaje.
- Capacidades multilingües: no aplica (modelo de audio).

## Casos de uso

- Transcripción de grabaciones de piano para producción musical: el modelo convierte audio de piano en MIDI editable, lo que permite a compositores y productores modificar interpretaciones, cambiar instrumentos o corregir notas en un DAW. Su RTF de 78x en CPU permite procesar una pieza de varios minutos en segundos.
- Aplicación de escritorio de transcripción: integrado en Melodfy, el modelo permite a usuarios sin GPU transcribir audio de piano localmente, sin enviar datos a la nube, gracias a su tamaño de 35,84 MB y ejecución en CPU.
- Educación musical y análisis: estudiantes y profesores pueden obtener una representación MIDI de una interpretación para analizar digitación, dinámica (velocidad) y uso del pedal, con métricas de onset del 95,65% en condiciones limpias.
- Archivado y digitalización de grabaciones: bibliotecas de audio de piano pueden convertirse a MIDI para indexación, búsqueda por similitud melódica o generación de partituras, usando la variante INT8 por su bajo coste computacional.
- Generación de datos sintéticos para entrenamiento: el modelo puede transcribir grandes volúmenes de audio de piano para crear pares audio-MIDI que alimenten otros sistemas de transcripción o modelos generativos de música.
- Investigación en transcripción musical: sirve como línea base ligera y reproducible (ONNX, NumPy) para comparar arquitecturas Conformer-RoPE frente a otros enfoques en el split de test de MAESTRO.
- Herramientas de práctica musical: la detección de onset y velocidad permite evaluar la precisión rítmica y dinámica de un intérprete en tiempo casi real en CPU.

## Benchmarks y rendimiento

Resultados sobre el split de test completo de MAESTRO (177 pistas), con pedal extendido estándar, en condiciones limpias y fuera de distribución (OOD):

| Variante | Tamano | RTF CPU | Onset limpio | Offset limpio | Vel. limpia | Onset OOD | Offset OOD | Vel. OOD |
|---|---|---|---|---|---|---|---|---|
| melodfy_v3_int8.onnx (por defecto) | 35,84 MB | 78,12x | 95,65% | 78,80% | 70,83% | 87,81% | 61,74% | 51,15% |
| melodfy_v3_fp32.onnx | 88,76 MB | 75,79x | 95,65% | 78,82% | 70,91% | 87,84% | 61,70% | 51,17% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para CPU. En GPU, el consumo sería inferior a 1 GB en FP32 y aún menor en INT8.
- GPU recomendadas: no necesarias; cualquier GPU compatible con ONNX Runtime podría usarse, pero el modelo está optimizado para CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer (RTX 4090, RTX 3060, etc.), aunque no es su objetivo.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), aplicación Melodfy, integración directa en Python con `onnxruntime`.
- Latencia y throughput estimados: RTF de 78,12x en CPU para INT8 y 75,79x para FP32, lo que significa que procesa audio aproximadamente 78 veces más rápido que tiempo real en el hardware de referencia del autor (no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Melodfy v3 (este modelo) | 22,14 M | Log-Mel `(1, 229, T)`, T variable | Onset limpio 95,65%, OOD 87,81% | GPL-3.0 | ONNX en Hugging Face |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se recomienda consultar la literatura de transcripción automática de música (AMT) para alternativas como Onsets and Frames u otros sistemas basados en MAESTRO, pero no se incluyen datos concretos en esta ficha para no inventar cifras.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en piano; no transcribe otros instrumentos ni audio polifónico general.
- La licencia GPL-3.0 impone restricciones copyleft: el uso en productos derivados o distribuidos requiere liberar el código bajo la misma licencia, lo que puede limitar su adopción comercial propietaria.
- Los benchmarks OOD muestran una caída notable en offset (61,74%) y velocidad (51,15%) respecto a condiciones limpias, lo que indica menor robustez ante audio fuera de distribución.
- No se han publicado evaluaciones de sesgo, alucinación o robustez ante ruido más allá de MUSAN; el riesgo de errores en pasajes densos o con pedalización compleja no está cuantificado.
- El campo de idioma "en" en la model card no implica capacidades lingüísticas; es metadata del repositorio y no debe interpretarse como soporte multilingüe.
- La información sobre el hardware de referencia para el RTF no está especificada, por lo que las cifras de rendimiento pueden variar según la CPU.
- El modelo tiene solo 36 descargas y 0 likes en el momento de la consulta, lo que sugiere una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/hmntkmr/melodfy
- Repositorio GitHub de Melodfy: https://github.com/HemantKArya/Melodfy
- Perfil del autor en GitHub: https://github.com/iamhemantin
- Dataset MAESTRO v3.0.0: https://huggingface.co/datasets/ddPn08/maestro-v3.0.0
- Dataset MUSAN: https://huggingface.co/datasets/FluidInference/musan
