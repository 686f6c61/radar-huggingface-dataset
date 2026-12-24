# Dexverse-CSI/DexVerse_single_OPFA_smolvla_full

## Resumen

DexVerse_single_OPFA_smolvla_full es una política robótica de manipulación diestra publicada por Dexverse-CSI sobre el modelo base SmolVLA. El modelo está entrenado sobre las 60 celdas de un solo brazo (10 tareas x 6 manos derechas) del benchmark DexVerse, con el objetivo de aprender una política única (One-Policy-Fits-All, OPFA) capaz de controlar distintas morfologías de mano con un mismo checkpoint. La aproximación re-expressa el latente compartido de la mano OPFA en sus 32 coordenadas principales mediante PCA, que capturan el 99,998 % de la varianza.

El checkpoint se distribuye en formato safetensors dentro de la estructura de política de LeRobot (`pretrained_model`), junto con archivos auxiliares de normalización de tarea, escala de muñeca y estadísticas del latente. Con aproximadamente 450 millones de parámetros y un tamaño de repositorio de 0,9 GB, el modelo no incluye el nombre de la mano en la instrucción, de modo que la política debe inferir la morfología a partir de las observaciones.

Su relevancia radica en que demuestra una transferencia cross-embodiment entrenada con fine-tuning completo de SmolVLA durante 20.000 pasos (batch global 128, semilla 42), sirviendo como referente para investigación en políticas compartidas para manos robóticas heterogéneas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de visión-lenguaje-acción basada en SmolVLA (checkpoint LeRobot `pretrained_model`) |
| Parametros totales | 450.067.785 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de SmolVLA en modo de fine-tuning completo y sustituye la salida nativa por un espacio de acción latente compartido entre manos. Concretamente, OPFA define un latente de 1024 dimensiones que se proyecta a sus 32 coordenadas principales mediante un PCA calculado sobre los fotogramas de entrenamiento (99,998 % de la varianza explicada). La decodificación se realiza como `OPFA decoder(mean + c·P)`, de manera que la política actúa sobre esos 32 coeficientes en lugar del latente original de 1024 dimensiones. La cabeza de acción es la estándar de SmolVLA y las observaciones incluyen una muñeca de simulador duplicada (wrist x2). El autor declara explícitamente una desviación respecto al paper por el uso de coordenadas PCA.

El entrenamiento cubre las 60 celdas de un solo brazo de DexVerse (10 tareas x 6 manos derechas), con 20.000 pasos, batch global de 128 y semilla 42. La instrucción no incluye el nombre de la mano, por lo que la adaptación a la morfología depende únicamente de las observaciones. Los archivos del repositorio incluyen metadatos de normalización (`normalization/`: normalización de tarea, escala de muñeca y estadísticas del latente del conjunto de entrenamiento), un `settings.json` y un `CONVENTION.md`.

## Capacidades

- Generación de acciones robóticas para manipulación diestra de un solo brazo, entrenada sobre 60 celdas (10 tareas, 6 manos derechas).
- Política compartida para múltiples morfologías de mano (cross-embodiment) sin especificar el nombre de la mano en la instrucción.
- Control de acción en 32 coordenadas PCA derivadas del latente OPFA de 1024 dimensiones.
- Integración con el ecosistema LeRobot mediante la estructura `pretrained_model` y archivos de normalización.
- No se ha documentado soporte de tool calling, capacidades de agente, razonamiento multilingüe ni generación de lenguaje natural fuera del contexto de política VLA.
- Percepción visual a través de las observaciones de cámara (muñeca duplicada), inferida del pipeline de SmolVLA; no se detallan cámaras adicionales.

## Casos de uso

- Investigación en políticas cross-embodiment: el modelo permite evaluar si una única política puede controlar hasta 6 manos derechas distintas sin cambiar el checkpoint, cuantificando la degradación por morfología.
- Comparativa metodológica contra el espacio latente OPFA original: al operar en 32 coordenadas PCA, sirve para medir el coste de la reducción de dimensionalidad frente al latente de 1024 dimensiones.
- Reproducción del baseline en el benchmark DexVerse: las 60 celdas de evaluación se pueden ejecutar para validar una línea base estable y trazable (semilla 42, 20k pasos).
- Transferencia a nuevas manos: dado entrenamiento cross-embodiment, el checkpoint puede usarse como inicialización para fine-tuning con una mano adicional no vista.
- Desarrollo de pipelines de manipulación en simulación: el modelo se ejecuta sobre el simulador de DexVerse con observaciones de muñeca y acciones decodificadas a articulaciones de mano.
- Estudio de la generalización dependiente de la tarea: al cubrir 10 tareas con las mismas 6 manos, se puede analizar la dificultad relativa por tarea y la variabilidad por morfología.
- Base de evaluación en investigación académica: servir como referencia reproducible en publicaciones que comparen políticas VLA para manipulación diestra.

## Benchmarks y rendimiento

El autor indica en la model card que la evaluación está pendiente ("evaluation pending") para el benchmark DexVerse single de 60 celdas (50 episodios por celda, una ronda). Existe un archivo `eval/metrics.json` destinado a resultados por celda, pero no se han publicado números.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: aproximadamente 0,9 GB en FP16/BF16 para los pesos (450 M de parámetros a 2 bytes), sin contar activaciones ni buffers de observación. No se especifica cuantización en la model card.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabe con holgura en tarjetas de consumo como RTX 3060 (12 GB), RTX 4070 o superiores; también en GPUs de datacenter (A100, H100) para evaluación en paralelo de las 60 celdas.
- Compatibilidad con consumer GPU: sí, dado el tamaño del checkpoint; la viabilidad real depende del simulador DexVerse y de la memoria de renderizado.
- Opciones de despliegue: infraestructura LeRobot con `pretrained_model`; no se documentan exportaciones GGUF, vLLM, llama.cpp ni Ollama, al tratarse de una política robótica y no de un modelo de texto puro.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Espacio de accion | Morfologias de mano | Licencia | Evaluacion |
|---|---|---|---|---|---|
| DexVerse_single_OPFA_smolvla_full | 450.067.785 | 32 coords PCA sobre latente OPFA 1024-d | 6 manos derechas | no disponible | pendiente |
| DexVerse_OPFA_space_single_right_full (espacio latente OPFA, según autor) | no disponible | latente OPFA 1024-d | no disponible | no disponible | no disponible |
| SmolVLA base | no disponible | salida estandar SmolVLA | no disponible | no disponible | no disponible |
| Otras politicas VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de los modelos comparables no están publicados en la información disponible; solo existe referencia al espacio OPFA y al SmolVLA base. No se incluyen cifras de contexto ni licencias de los comparables.

## Limitaciones y advertencias

- Licencia no especificada en el repositorio: antes de uso comercial es imprescindible obtener del autor la condición de licencia; no se puede asumir permisividad.
- Evaluación no publicada: el repositorio incluye `eval/metrics.json`, pero la tabla de resultados está "evaluation pending" con 50 episodios por celda y una sola ronda de evaluación, lo que limita la significancia estadística.
- Entrenamiento restringido a un solo brazo y a manos derechas; no hay evidencia de que la política generalice a configuraciones bimanuales ni a manos izquierdas.
- Desviación explícita respecto al paper: la política opera en 32 coordenadas PCA en lugar del latente de 1024 dimensiones, de modo que los resultados no son directamente equiparables con métricas publicadas para la formulación original.
- La instrucción no incluye el nombre de la mano, lo que incrementa la dificultad del modelo pero también la ambigüedad si la morfología no se observa con claridad.
- Idiomas no definidos; al no ser un modelo de texto, las consideraciones de sesgo lingüístico no aplican del mismo modo, pero tampoco hay información sobre sesgos ni alucinación en el dominio de acción.
- Riesgo de alucinación específico en políticas VLA: no se han publicado estudios de seguridad ni de robustez ante observaciones fuera de distribución.
- Requiere el simulador de DexVerse y dependencias de LeRobot; el despliegue fuera de ese entorno no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_single_OPFA_smolvla_full
- Espacio OPFA de referencia: https://huggingface.co/Dexverse-CSI/DexVerse_OPFA_space_single_right_full
- Paper, blog, repositorio de código y demo: no disponibles en la información proporcionada.
