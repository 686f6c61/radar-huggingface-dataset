# learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l10-round-joint27-s44-50k

## Resumen

`learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l10-round-joint27-s44-50k` es un checkpoint de política robótica de una sola tarea, obtenido mediante ajuste fino del modelo base NVIDIA GR00T N1.7 (3B parámetros) sobre el dominio de manipulación POSCO v6. La tarea aprendida consiste en coger con el brazo y la mano izquierdos el "round saggar" y colocarlo sobre la bandeja izquierda, con observaciones de cámara de cabeza y de muñeca y acciones expresadas como objetivos absolutos de 27 articulaciones (7 del brazo operativo y 20 de la mano).

El entrenamiento se realizó sobre el conjunto MP_MuJoCo_GRP v6, que contiene episodios de MuJoCo ejecutados con una banda de trayectoria gaussiana alrededor del camino planificado (sigma 0,15 rad, escala de longitud 1,0 s), etiquetados con el comando ejecutado. Se congeló el VLM del modelo base y se ajustó únicamente el cabezal de acción con horizonte 30, learning rate 1e-4, batch 32, semilla 44 y 50.000 pasos con checkpoints cada 10.000, todo sobre una única NVIDIA B200.

Es relevante ahora porque ejemplifica el patrón actual de especialización de modelos fundacionales de robótica: partir de un VLM-acción preentrenado de 3B y adaptarlo a una tarea concreta con datos sintéticos aumentados por perturbación de trayectoria, manteniendo el backbone congelado para reducir coste de entrenamiento y riesgo de olvido catastrófico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (modelo base nvidia/GR00T-N1.7-3B); VLM congelado + cabezal de acción con horizonte de 30 pasos |
| Parametros totales | 3B (modelo base); parámetros del cabezal de acción no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de política robótica, sin interfaz de lenguaje expuesta) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Espacio de estado/acción | joint27: 7 articulaciones del brazo operativo + 20 de la mano, objetivos absolutos |
| Entradas | Cámara de cabeza + cámara de muñeca operativa (render MuJoCo) |
| Tamano del repositorio | 12,6 GB |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura de GR00T N1.7: un modelo fundacional de visión-lenguaje-acción que combina un VLM como backbone de percepción y razonamiento con un cabezal generador de acciones que predice secuencias de comandos articulares. En este ajuste el VLM permanece congelado y solo se entrena el cabezal, con un horizonte de acción de 30 pasos y una configuración específica (`gr00t_ffw_sh5_posco_task_joint27_h30_config.py` más `modality.json`).

Los datos de entrenamiento proceden de MP_MuJoCo_GRP v6: episodios de MuJoCo del dominio POSCO v6 en los que la trayectoria ejecutada sigue el camino planificado con una banda aleatoria gaussiana (sigma 0,15 rad, escala de longitud 1,0 s, con banda lejana y banda cercana al agarre), lo que introduce variabilidad robusta alrededor de la trayectoria nominal. Las etiquetas son el comando ejecutado. Se usan los layouts v6 (`layout_real_v6.json`, sha256 961b7a1b...) y los episodios "round" de los layouts compartidos de entrenamiento, dejando 10 layouts reales por tarea como conjunto retenido. El ajuste se ejecutó 50.000 pasos con learning rate 1e-4, batch 32, semilla 44 y checkpoints cada 10.000 pasos en una NVIDIA B200.

## Capacidades

- Generación de comandos articulares absolutos para 27 articulaciones (brazo de 7 + mano de 20) a partir de observaciones visuales de cabeza y muñeca.
- Ejecución de una tarea de manipulación específica: agarrar el round saggar con el brazo y la mano izquierdos y depositarlo en la bandeja izquierda.
- Predicción multi-paso con horizonte de acción de 30 pasos.
- Política condicionada por layout: maneja los layouts v6 y los episodios round de los layouts compartidos de entrenamiento.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso en lenguaje ni multilingüismo; el modelo es una política robótica, no un asistente conversacional.

## Casos de uso

- Automatización de una celda de manipulación POSCO: el checkpoint puede ejecutar la recogida y colocación del round saggar en la bandeja izquierda dentro de un pipeline de control robótico, siempre que el entorno coincida con los layouts v6 y las cámaras de cabeza y muñeca estén calibradas como en el entrenamiento.
- Generación de datos sintéticos y aumento de trayectorias: sirve como política de referencia para evaluar en MuJoCo variantes de la tarea con perturbaciones gaussianas de trayectoria similares a las usadas en entrenamiento (sigma 0,15 rad, escala 1,0 s).
- Investigación en ajuste fino de modelos fundacionales de robótica: es un caso reproducible de especialización de GR00T N1.7 con VLM congelado, útil para comparar estrategias de congelación parcial, horizontes de acción y tamaños de dataset.
- Evaluación de robustez a variaciones de layout: al haberse retenido 10 layouts reales por tarea, el checkpoint permite medir generalización a disposiciones no vistas dentro del dominio v6.
- Benchmarking de políticas de manipulación bimanual/una mano: la representación joint27 (7+20) lo hace adecuado como línea base para comparar controladores de mano articulada en tareas de agarre y colocación.
- Prototipado de control por imitación en simulación antes de transferir a hardware: al entrenarse sobre renders de MuJoCo, puede usarse para validar pipelines de observación (cámara de cabeza + muñeca) y de acción absoluta antes de desplegar en un robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 12,6 GB en safetensors, coherente con un modelo base de 3B parámetros en precisión de 16 bits más el cabezal de acción; la VRAM de inferencia exacta no está documentada.
- Estimación orientativa para el backbone de 3B: aproximadamente 6-8 GB de VRAM en fp16/bf16, más el coste de los codificadores visuales y del cabezal de acción; no disponible como cifra oficial.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia se espera que quepa en GPUs de datacenter (A100, H100, B200) y, con cuantización, potencialmente en GPUs consumer de gama alta (RTX 4090), aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: no disponibles en la información proporcionada; al ser un checkpoint de GR00T N1.7, el despliegue dependería del stack de inferencia de ese modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (gr00t-n1.7-posco-r2s-v6-grp-s015-l10-round-joint27-s44-50k) | 3B (base) | Horizonte de acción 30 | Política de una tarea POSCO v6 (joint27) | no disponible | Hugging Face, 0 descargas, 0 likes |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | Modelo fundacional VLA generalista | no disponible | Modelo base referenciado por el autor |
| Otros checkpoints de la misma familia GR00T N1.7 ajustados a tareas | 3B (base) | no disponible | Políticas especializadas | no disponible | No disponible en la información proporcionada |

La comparativa se limita al modelo base y a la propia familia; no se dispone de datos de rendimiento ni de licencia para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- Política de una sola tarea: solo cubre la recogida y colocación del round saggar con brazo y mano izquierdos; fuera de esa tarea no hay garantía de comportamiento.
- Dependencia del dominio simulado: entrenado con renders de MuJoCo y layouts v6; el rendimiento en hardware real o con cámaras y calibraciones distintas no está documentado.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse la licencia del modelo base nvidia/GR00T-N1.7-3B y la del checkpoint antes de cualquier despliegue.
- Riesgo de sobreajuste a los layouts de entrenamiento: solo se retuvieron 10 layouts reales por tarea para evaluación, y no se publican métricas de éxito.
- Sin datos de cuantización, latencia ni requisitos de hardware verificados; cualquier estimación de despliegue es orientativa.
- Repositorio sin descargas ni likes y creado recientemente: no hay evidencia comunitaria de validación independiente.
- No se documentan sesgos, idiomas ni capacidades de lenguaje; el modelo no debe usarse como asistente conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l10-round-joint27-s44-50k
- Modelo base referenciado: https://huggingface.co/nvidia/GR00T-N1.7-3B
