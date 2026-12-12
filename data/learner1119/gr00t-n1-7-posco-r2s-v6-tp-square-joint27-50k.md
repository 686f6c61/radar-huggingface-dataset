# learner1119/gr00t-n1.7-posco-r2s-v6-tp-square-joint27-50k

## Resumen

El modelo `gr00t-n1.7-posco-r2s-v6-tp-square-joint27-50k` es una política robótica de una sola tarea ("one-task policy") publicada por el usuario `learner1119` en Hugging Face. Se trata de un ajuste fino del modelo base `nvidia/GR00T-N1.7-3B`, un modelo visión-lenguaje-acción (VLA) de NVIDIA, especializado en una tarea concreta: coger con el brazo y la mano derechos una bandeja cuadrada ("square saggar") y colocarla sobre la bandeja derecha.

El modelo se ha entrenado sobre datos de teleoperación real reproducidos en un simulador MuJoCo (enfoque real2sim), con un espacio de acciones de 27 articulaciones (7 del brazo de trabajo más 20 de la mano) expresadas como objetivos articulares absolutos. La tarea se enmarca en el proyecto POSCO v6 y compara tres variantes (TP, MP y GRP), de las que este checkpoint corresponde a la variante TP.

Es relevante como ejemplo de política VLA de manipulación fina con manos articuladas de 20 grados de libertad, pero debe considerarse un artefacto de investigación: no hay información sobre licencia, idiomas ni benchmarks, y el repositorio tiene cero descargas y cero "likes", por lo que no existe validación externa de su rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base GR00T N1.7 (VLA de NVIDIA); VLM congelado durante el ajuste fino, cabeza de acción entrenada |
| Parametros totales | No disponible (el modelo base se denomina "3B" en el nombre del checkpoint) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Espacio de estado/acción | joint27: 7 articulaciones del brazo de trabajo + 20 de la mano, objetivos articulares absolutos |
| Horizonte de acción | 30 pasos |
| Tamaño del repositorio | 12,6 GB |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/GR00T-N1.7-3B`, un modelo visión-lenguaje-acción que combina un backbone VLM con un módulo generador de acciones. En este ajuste fino el VLM permanece congelado y se entrena la parte de acción, con un horizonte de predicción de 30 pasos y un espacio de acción de 27 articulaciones (brazo de 7 GDL más mano de 20 GDL) en forma de objetivos articulares absolutos. La configuración empleada es `gr00t_ffw_sh5_posco_task_joint27_h30_config.py`, junto con un `modality.json` colocado en el directorio `meta/` del dataset.

Los datos de entrenamiento provienen de la variante TP_MuJoCo v6: episodios de teleoperación real del 12-09 reproducidos en el modelo MuJoCo real2sim `posco_square_round_tray_tp_real2sim_mujoco_v6`, con layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`, incluyendo bandejas y la bandeja recogida en el marco del brazo) y los episodios cuadrados de los layouts de entrenamiento compartidos (`meta/episodes.jsonl`, `real_episode`). Se reservan 10 layouts reales por tarea como conjunto de evaluación. Las cámaras utilizadas son la de la cabeza y la de la muñeca de trabajo, ambas renderizadas en MuJoCo. El entrenamiento se realizó con semilla 42, 50.000 pasos, learning rate 1e-4, batch de 32, checkpoint cada 10.000 pasos y una única GPU NVIDIA B200.

## Capacidades

- Control robótico de manipulación: genera objetivos articulares absolutos para un brazo de 7 GDL y una mano de 20 GDL.
- Ejecución de una tarea única y específica: recoger una bandeja cuadrada con el brazo derecho y depositarla en la bandeja derecha.
- Percepción visual multimodal a partir de dos cámaras (cabeza y muñeca de trabajo).
- Predicción de secuencias de acción con horizonte de 30 pasos.
- Condicionamiento por instrucción en lenguaje natural heredado del modelo base VLA (no verificado en este checkpoint).
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes ni soporte multilingüe.

## Casos de uso

- Investigación en manipulación con manos articuladas: sirve como referencia reproducible para estudiar políticas VLA con espacios de acción de 27 GDL en tareas de pick-and-place.
- Evaluación de pipelines real2sim: permite comparar el comportamiento de una política entrenada en MuJoCo con su despliegue en un robot real, dado que los datos provienen de episodios reales reproducidos en simulación.
- Benchmark interno de variantes de política: al formar parte de una familia (TP, MP, GRP) con el mismo esquema de datos, facilita comparaciones controladas entre variantes.
- Estudio de ajuste fino con VLM congelado: útil para analizar hasta qué punto la cabeza de acción puede adaptarse a una tarea nueva sin reentrenar el backbone.
- Prototipado de control de manos de 20 GDL: el espacio de acción conjunto brazo-mano permite experimentar con agarres finos en entornos simulados.
- Docencia y reproducción de experimentos: la configuración y el `modality.json` publicados permiten replicar el entrenamiento en hardware similar (B200).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 12,6 GB en safetensors, lo que da una cota inferior del orden de magnitud de memoria necesaria en precisión nativa.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia no se especifican requisitos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al ser una política VLA robótica, requeriría el stack de GR00T).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-v6-tp-square-joint27-50k | No disponible (base "3B") | No disponible | Política de una tarea (bandeja cuadrada, brazo derecho) | No disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B (modelo base) | ~3B (según denominación) | No disponible | VLA generalista | No disponible en la información proporcionada | Hugging Face (referenciado) |
| Otras variantes POSCO v6 (MP, GRP) | No disponible | No disponible | Misma tarea, distinta variante | No disponible | No disponible en la información proporcionada |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Política de una sola tarea: no generaliza a otras tareas ni objetos fuera de la bandeja cuadrada descrita.
- Entrenada en simulación (real2sim): el gap sim-a-real puede degradar el rendimiento en el robot físico; no se documenta validación en hardware real.
- Sin información de licencia: no se puede garantizar el uso comercial; además, hereda las condiciones del modelo base `nvidia/GR00T-N1.7-3B`, que deben verificarse por separado.
- Sin benchmarks ni métricas de éxito publicadas: no hay evidencia cuantitativa de la tasa de acierto de la tarea.
- Sin información sobre sesgos, alucinación o limitaciones idiomáticas; al ser una política robótica, el riesgo principal es de ejecución física incorrecta, no de generación de texto.
- Repositorio sin descargas ni "likes": no existe validación por parte de la comunidad.
- Dependencia de un stack específico (GR00T, configuración y `modality.json` concretos) y de dos cámaras concreta (cabeza y muñeca), lo que limita la portabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-tp-square-joint27-50k
- Modelo base referenciado: https://huggingface.co/nvidia/GR00T-N1.7-3B
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
