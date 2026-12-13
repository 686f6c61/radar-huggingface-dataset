# learner1119/gr00t-n1.7-posco-r2s-v6-grp-s030-l10-square-joint27-50k

## Resumen

gr00t-n1.7-posco-r2s-v6-grp-s030-l10-square-joint27-50k es una política robótica de una sola tarea derivada de NVIDIA GR00T N1.7 (nvidia/GR00T-N1.7-3B), publicada por el usuario learner1119 en Hugging Face. El modelo está afinado para ejecutar una tarea concreta en un entorno de manipulación tipo MuJoCo: colocar con el brazo y la mano derechos un cuadrado (saggar cuadrado) sobre la bandeja derecha. Se trata, por tanto, de un artefacto de investigación de robótica, no de un modelo de lenguaje de propósito general.

La política consume y produce vectores de articulaciones de 27 dimensiones (7 articulaciones del brazo de trabajo más 20 de la mano de trabajo) como objetivos absolutos, con un horizonte de acción de 30 pasos. El entrenamiento parte del modelo base GR00T N1.7-3B con el VLM congelado y se ejecuta durante 50.000 pasos con un lote de 32 y una tasa de aprendizaje de 1e-4 sobre una única GPU NVIDIA B200, guardando un checkpoint cada 10.000 pasos.

El interés de esta ficha es acotado: documenta un experimento de ajuste fino reproducible sobre GR00T N1.7 con datos sintéticos aumentados (banda gaussiana aleatoria alrededor de la trayectoria planificada) y con particiones de validación por layouts reales retenidos. No hay información pública sobre licencia, idiomas, benchmarks ni pipeline de despliegue, y el repositorio no registra descargas ni interacciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (modelo base nvidia/GR00T-N1.7-3B) con cabezal de acción; VLM congelado durante el ajuste fino |
| Parametros totales | 3B en el modelo base (el checkpoint publicado no detalla el desglose de parámetros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (política robótica; no es un modelo de lenguaje conversacional) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dimension de estado/accion | joint27: 7 articulaciones del brazo de trabajo + 20 de la mano de trabajo, objetivos absolutos |
| Horizonte de accion | 30 pasos |
| Camaras de entrada | cabeza + muñeca de trabajo (render MuJoCo) |
| Tamano del repositorio | 12,6 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de GR00T N1.7-3B, una arquitectura visión-lenguaje-acción (VLA) en la que un backbone VLM procesa observaciones visuales y contexto y un cabezal genera secuencias de acciones. En este ajuste el VLM permanece congelado y solo se entrena la parte de acción, con configuración `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y un `modality.json` colocado en el directorio `meta/` del dataset. La salida es un vector de 27 articulaciones (7 del brazo + 20 de la mano) como objetivos absolutos, con horizonte de 30.

Los datos proceden del conjunto MP_MuJoCo_GRP v6: episodios del planificador de movimiento v6 ejecutados con una banda de trayectoria gaussiana aleatoria alrededor del camino planificado (sigma 0,30 rad, escala de longitud 1,0 s, con banda lejana y banda cercana al agarre), etiquetados con el comando efectivamente ejecutado. Se usan los layouts v6 (layout_real_v6.json, sha256 961b7a1b...), con bandejas y el saggar recogido en el marco del brazo, más los episodios cuadrados de los layouts de entrenamiento compartidos y 10 layouts reales por tarea retenidos para validación. El entrenamiento se ejecuta con semilla 42, 50.000 pasos, lote 32, lr 1e-4 y checkpoints cada 10.000 pasos en una NVIDIA B200.

## Capacidades

- Ejecución de una única tarea de manipulación: colocar el saggar cuadrado con el brazo y la mano derechos sobre la bandeja derecha.
- Control de articulaciones de alta dimensionalidad: genera objetivos absolutos para 27 articulaciones (7 de brazo + 20 de mano).
- Predicción de secuencias de acción con horizonte de 30 pasos.
- Percepción multimodal limitada a dos cámaras: cabeza y muñeca de trabajo (render MuJoCo).
- Seguimiento de comandos etiquetados según el comando ejecutado en los episodios de entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, razonamiento explícito ni capacidades multilingües.

## Casos de uso

- Investigación en políticas VLA de una sola tarea: servir como referencia reproducible de ajuste fino de GR00T N1.7 con VLM congelado para comparar variantes de datos sintéticos.
- Evaluación de aumento de datos por banda gaussiana: medir cómo afecta sigma 0,30 rad y escala de longitud 1,0 s a la robustez de la política en la colocación del saggar.
- Estudio de generalización a layouts: usar los 10 layouts reales retenidos por tarea para cuantificar la transferencia de simulación a configuraciones no vistas.
- Control de manipulación bimanual parcial: emplear el vector joint27 para probar estrategias de agarre y colocación con mano de 20 articulaciones en MuJoCo.
- Baseline para comparativas de políticas: contrastar esta política de 50.000 pasos con los checkpoints intermedios cada 10.000 pasos para analizar curvas de aprendizaje.
- Reproducción de experimentos: reentrenar con la configuración y el `modality.json` publicados para validar resultados en hardware equivalente (B200).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 12,6 GB en safetensors, lo que da una cota inferior del espacio en disco necesario.
- GPU de entrenamiento documentada: una NVIDIA B200.
- GPU recomendadas para inferencia: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documenta vLLM, llama.cpp, Ollama ni TGI; al ser una política robótica, el despliegue típico sería mediante el stack de GR00T).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-v6-grp-s030-l10-square-joint27-50k | 3B (base) | no disponible | Colocación de saggar cuadrado con brazo derecho | no disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | VLA generalista | no disponible en la informacion proporcionada | Modelo base en Hugging Face |
| Otras variantes POSCO v6 del mismo autor | no disponible | no disponible | Variantes de la misma tarea | no disponible | no disponible |

## Limitaciones y advertencias

- Política de una sola tarea: no generaliza a otras tareas de manipulación fuera de la colocación del saggar cuadrado.
- Entrenada principalmente sobre datos sintéticos de MuJoCo con aumento gaussiano; el rendimiento en el mundo real no está documentado.
- Sin información de licencia: no se puede asumir uso comercial permitido; verificar con el autor y con la licencia del modelo base GR00T N1.7.
- Sin métricas de éxito, benchmarks ni tasas de error publicadas; no hay evidencia cuantitativa de rendimiento.
- Dependencia del entorno: requiere los layouts v6, el `modality.json` y las cámaras (cabeza y muñeca) en el formato exacto de entrenamiento.
- Riesgo de sobreajuste a los layouts de entrenamiento; solo 10 layouts reales por tarea quedan retenidos para validación.
- Repositorio sin descargas ni interacciones: no hay validación comunitaria ni informes de uso independientes.
- El VLM congelado limita la adaptación a instrucciones en lenguaje natural no vistas durante el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-s030-l10-square-joint27-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Perfil del autor: https://huggingface.co/learner1119
