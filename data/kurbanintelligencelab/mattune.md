# kurbanintelligencelab/MatTune

## Resumen

MatTune es un modelo de lenguaje compacto de 5,2 millones de parámetros desarrollado por Kurban Intelligence Lab, especializado en diseño inverso de materiales cristalinos condicionado por densidad. Recibe una densidad objetivo en g/cm³ y genera propuestas de composición química y parámetros de celda unidad de forma autorregresiva, guiando la selección de átomos mediante el presupuesto de masa restante y el equilibrio de cargas.

El modelo se entrenó sobre el split de entrenamiento del dataset MP-20 en dos fases: 6.000 pasos de entrenamiento autorregresivo con máscara gramatical y 800 pasos adicionales con ponderación química y características de conteo aprendidas. Su relevancia radica en que demuestra que un modelo de apenas 20,83 MB por checkpoint puede realizar control de densidad reutilizable en inferencia puramente CPU, sin necesidad de GPU ni del dataset original, algo poco habitual en el diseño inverso de materiales.

La versión liberada incluye tres checkpoints independientes (semillas de entrenamiento 0, 1 y 2) más un fichero de guía química compartido, y se distribuye bajo licencia MIT con código de inferencia y resultados de evaluación publicados en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje autorregresivo con máscara gramatical (transformer; detalles internos no disponibles) |
| Parametros totales | 5,2 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en PyTorch, 20,83 MB por checkpoint) |
| Idiomas soportados | No disponible (modelo orientado a representaciones químicas, no a lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) |
| Tamano del repo | 0,1 GB |
| Checkpoints | model-0.pt, model-1.pt, model-2.pt (semillas 0, 1, 2) |
| Ficheros auxiliares | guidance.json, config.json, SHA256SUMS |
| Hardware de inferencia | CPU (quickstart oficial sin GPU) |

## Arquitectura y entrenamiento

MatTune es un modelo de lenguaje autorregresivo con máscara gramatical que genera secuencias de composición química (conteos enteros de átomos) y parámetros de celda unidad. El entrenamiento se realizó sobre el split de entrenamiento del dataset MP-20 en dos etapas: primero 6.000 pasos de entrenamiento autorregresivo con máscara gramatical, y después 800 pasos con ponderación química y características de conteo aprendidas. Los tres checkpoints liberados corresponden a ejecuciones de entrenamiento independientes con semillas distintas.

La innovación principal es el mecanismo de guía en inferencia: durante la generación, el modelo utiliza el presupuesto de masa restante (derivado de la densidad objetivo) y el equilibrio de cargas para orientar la elección de átomos. Además, el código de inferencia aplica correcciones acotadas sobre los conteos enteros de átomos y realiza cribado de candidatos. La guía (guidance.json) se ajustó sobre datos de entrenamiento y es compartida entre los tres checkpoints. Los detalles arquitectónicos completos se describen en docs/model.md del repositorio de código.

## Capacidades

- Generación autorregresiva de composiciones químicas y parámetros de celda unidad condicionada por una densidad objetivo en g/cm³.
- Control de densidad reutilizable: la misma guía sirve para cualquier densidad solicitada sin reentrenar.
- Guiado durante la generación mediante presupuesto de masa restante y equilibrio de cargas.
- Corrección acotada de conteos enteros de átomos en inferencia (opción --without-correction para inspeccionar la generación cruda).
- Cribado de candidatos: tolerancia de densidad ±10%, equilibrio de cargas, ordenación de electronegatividad y volumen por átomo.
- Muestreo controlado por semilla (--seed) y número de intentos configurable (--attempts).
- Ejecución en CPU sin GPU ni acceso al dataset MP-20.
- No dispone de soporte documentado de tool calling, agentes, visión, audio ni capacidades multilingües de lenguaje natural.

## Casos de uso

- Diseño inverso de materiales con densidad objetivo: dado un valor en g/cm³, MatTune propone composiciones y celdas candidatas que cumplen la tolerancia de densidad y los cribados químicos, sirviendo como generador de hipótesis para pipelines de descubrimiento.
- Generación de candidatos para construcción de estructuras y relajación posterior: las propuestas de composición y celda alimentan herramientas de construcción estructural y cálculos DFT de relajación aguas abajo.
- Exploración rápida en CPU de espacios composicionales: al ejecutarse sin GPU y con checkpoints de 20,83 MB, permite barridos de densidades en estaciones de trabajo convencionales o entornos de CI.
- Evaluación reproducible de modelos generativos de materiales: los tres checkpoints con semillas independientes y las secuencias de muestreo fijas del repositorio permiten medir varianza entre ejecuciones de entrenamiento.
- Filtrado y priorización de candidatos en cribados virtuales: las pantallas integradas (carga, electronegatividad, volumen por átomo, densidad ±10%) reducen el número de propuestas que pasan a etapas costosas de simulación.
- Investigación metodológica sobre guiado en inferencia: el mecanismo de presupuesto de masa y equilibrio de cargas es un caso de estudio reproducible para técnicas de control condicionado en modelos autorregresivos pequeños.
- Prototipado docente: el flujo de instalación con uv y ejecución en CPU facilita demostraciones de diseño inverso de materiales en entornos sin infraestructura GPU.

## Benchmarks y rendimiento

Los únicos datos de evaluación publicados en la información disponible son los del cribado de candidatos del release:

| Metrica | Valor |
|---|---|
| Formulas distintas cribadas por 64 intentos (media sobre 10 densidades) | 37,46 |
| Formulas distintas cribadas por 64 intentos con corrección de conteo emparejada | 42,53 |
| Criterios de cribado | Densidad ±10%, equilibrio de cargas, ordenación de electronegatividad, volumen por átomo |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los resultados completos de la comparativa externa están en results/external_comparison/comparison.json del repositorio de código.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el quickstart oficial se ejecuta en CPU (--device cpu).
- GPU recomendadas: no se requieren; cualquier GPU compatible con PyTorch podría usarse, pero no está documentado.
- Cabe en cualquier equipo consumer: cada checkpoint ocupa 20,83 MB y el repo completo 0,1 GB.
- Opciones de despliegue: CLI propia del repositorio (mattune generate) instalada con uv (Python 3.13, extra crystal); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la evaluación reporta 64 intentos por densidad, pero sin tiempos medidos.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de diseño inverso de materiales con control de densidad y tamaño similar, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, MatTune se distingue por su tamaño reducido (5,2 M de parámetros), su ejecución en CPU y su licencia MIT permisiva, frente a enfoques generativos de materiales habitualmente de mayor tamaño y con requisitos de GPU. Los datos de comparación externa del propio proyecto están en results/external_comparison/comparison.json del repositorio.

## Limitaciones y advertencias

- Las pantallas químicas y la densidad objetivo por sí solas no establecen estabilidad ni sintetizabilidad de los materiales propuestos; se requieren etapas posteriores de construcción estructural y relajación.
- El modelo genera propuestas de composición y celda, no estructuras cristalinas completas ni garantías de viabilidad termodinámica.
- Riesgo de alucinación química: las composiciones generadas pueden ser inviables aunque superen los cribados; la corrección de conteos y el cribado mitigan pero no eliminan este riesgo.
- Entrenado únicamente sobre el split de entrenamiento de MP-20, lo que limita la generalización fuera de la distribución de ese dataset.
- No hay información sobre sesgos, cobertura de elementos químicos ni comportamiento en composiciones con elementos poco representados en MP-20.
- Longitud de contexto e idiomas soportados no disponibles; el modelo no está pensado para lenguaje natural.
- Licencia MIT: permite uso comercial sin restricciones documentadas, pero el aviso de no garantía de estabilidad o sintetizabilidad debe tenerse en cuenta en producción.
- El código de inferencia depende de una revisión concreta del repositorio (commit 1f06dc8ecf5f64f0c165be0d01b19e23353caf35) y de Python 3.13 con el extra crystal; versiones distintas pueden romper la compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kurbanintelligencelab/MatTune
- Paper (arXiv): https://arxiv.org/abs/2612.25489
- Codigo y resultados: https://github.com/KurbanIntelligenceLab/MatTune
- Documentacion de arquitectura: docs/model.md (en el repositorio)
- Documentacion de validacion: docs/validation.md (en el repositorio)
- Resultados de comparativa externa: results/external_comparison/comparison.json (en el repositorio)
