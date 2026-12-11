# DAIRLab/phystwin_models

## Resumen

PhysTwin fitted models es un repositorio de artefactos de investigación publicado por DAIRLab (grupo de investigación del autor de Hugging Face `DAIRLab`) que contiene ajustes de tipo PhysTwin sobre sesiones de laboratorio grabadas, es decir, modelos de muelle-masa (spring-mass) ajustados a secuencias reales de vídeo y seguimiento. No se trata de un modelo de lenguaje ni de un modelo generativo de propósito general: es un conjunto de checkpoints y metadatos de ajuste físico producidos por un pipeline de reconstrucción de dinámica de objetos deformables y rígidos a partir de observaciones.

El repositorio agrupa una carpeta por sesión de laboratorio y por ejecución de ajuste (`run`), con todos los checkpoints guardados, registros de ejecución y metadatos generados. El método subyacente es PhysTwin (repositorio `Jianghanxiao/PhysTwin`, licencia MIT), que ajusta una representación de muelle-masa a observaciones de vídeo y seguimiento mediante optimización (CMA-ES y Adam, con variantes fotométricas). La licencia del paquete es MIT, aunque esa licencia solo cubre los artefactos producidos por el proyecto y no las grabaciones enlazadas del dataset, que no declaran licencia.

Es relevante ahora porque documenta de forma reproducible el proceso de ajuste físico de sesiones reales, con presupuestos de optimización explícitos (número de generaciones CMA, traversals y updates de Adam) y una gestión cuidadosa de excepciones de alcance (cierres BEST, paquetes compactos FSC c6). El tamaño del repositorio es de aproximadamente 2966 GB, lo que refleja la cantidad de checkpoints y datos asociados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ajuste de modelo físico de muelle-masa (spring-mass) sobre observaciones; no es una red neuronal de lenguaje |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo físico) |
| Tipos de cuantización | no disponible (no aplica; checkpoints nativos del pipeline) |
| Idiomas soportados | no disponible |
| Licencia | MIT (solo artefactos del proyecto; las grabaciones del dataset no declaran licencia) |
| Formato de pesos | checkpoints nativos del pipeline PhysTwin; no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio no contiene un transformer ni un modelo de lenguaje: contiene ajustes de un modelo físico de muelle-masa (spring-mass) sobre sesiones de laboratorio grabadas, siguiendo el método PhysTwin. El ajuste se realiza mediante optimización numérica: CMA-ES (estrategias de evolución) y Adam, con variantes de ajuste fotométrico (`photometric_adam`) que incorporan la apariencia visual, además de ajuste basado en seguimiento (`tracking`). Cada ejecución registra presupuestos de cómputo concretos: por ejemplo, `lab-a-faithful-photo` ejecuta CMA con 100 generaciones completadas y 800 peticiones emitidas y atendidas, y `photometric_adam` con 500 traversals y 245500 updates; `lab-a-faithful-tracking` ejecuta CMA con 250 generaciones y 2750 peticiones, y Adam con 500 traversals y 245500 updates.

Los datos de entrenamiento son las sesiones de laboratorio del dataset `DAIRLab/phystwin_dataset`, junto con `serialexperimentsleon/phystwin_dataset_inlab_robot`, `DAIRLab/phystwin_dataset_2` y `DAIRLab/phystwin_inlab_distilled_appearances`. Cada ejecución tiene un padre declarado (por ejemplo, `lab-a-faithful-photo` parte de `lab-a-faithful-tracking` en `adam/c0012`), lo que documenta cadenas de refinamiento. No se especifica el número de tokens ni una composición de dataset en el sentido de entrenamiento de modelos de lenguaje; no hay RLHF ni DPO. Como innovación destacable, el repositorio documenta el uso de cierres BEST y paquetes compactos (FSC c6) con alcance de retención explícito, y advierte de que para ciertas ejecuciones (las listadas como excepción BEST-closure FD-42) solo se retienen los checkpoints listados y los registros/evidencias requeridos, con historiales completos en punteros de archivo externos.

## Capacidades

- Ajuste de dinámica física: reconstruye parámetros de muelle-masa a partir de observaciones de vídeo y seguimiento de sesiones de laboratorio.
- Ajuste fotométrico: variante `photometric_adam` que incorpora apariencia visual para refinar el ajuste.
- Ajuste basado en seguimiento: variante `tracking` que usa datos de seguimiento para guiar la optimización.
- Optimización evolutiva y gradiente: combina CMA-ES y Adam con presupuestos de cómputo registrados por ejecución.
- Reproducibilidad: cada ejecución incluye registros de ejecución (`run.json`), metadatos y revisión de código, con indicación de estado limpio o sucio.
- Encadenamiento de refinamiento: las ejecuciones declaran padre y checkpoint de partida, permitiendo continuar ajustes previos.
- Gestión de alcance: excepciones documentadas para cierres BEST y paquetes compactos FSC c6, con historiales externos referenciados.
- No soporta tool calling, agentes, razonamiento multi-step, multilingüismo ni modalidades de lenguaje, visión o audio en el sentido de un LLM.

## Casos de uso

- Reconstrucción de dinámica de objetos deformables: usar los checkpoints ajustados para simular el comportamiento de objetos blandos observados en sesiones de laboratorio, aprovechando el ajuste de muelle-masa sobre vídeo y seguimiento.
- Evaluación de métodos de ajuste físico: comparar ejecuciones con distintos presupuestos (CMA 100 vs 250 generaciones, Adam 500 traversals) para estudiar el efecto del cómputo en la calidad del ajuste.
- Reproducción de experimentos de laboratorio: reutilizar las ejecuciones con revisión de código declarada (`e80a85d1526e`, `2b53aa2040ed`, etc.) para replicar resultados en un entorno controlado.
- Refinamiento incremental: partir de un checkpoint padre (por ejemplo, `lab-a-faithful-tracking adam/c0012`) y continuar el ajuste con una nueva ejecución, como hace `lab-a-faithful-photo`.
- Estudio de ajuste fotométrico frente a seguimiento: comparar `lab-b-photo` (parte de `lab-b-tracking adam/c0123`) con su padre para analizar la contribución de la apariencia visual.
- Integración en pipelines de simulación robótica: usar los ajustes de sesiones con robot (`phystwin_dataset_inlab_robot`) para calibrar modelos físicos en entornos de manipulación.
- Auditoría de artefactos de investigación: revisar los registros de ejecución y las excepciones de alcance (BEST-closure FD-42, FSC c6) para verificar qué checkpoints e historiales están disponibles y cuáles son externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no es un modelo de lenguaje y no se especifican requisitos de GPU para ejecutar los checkpoints.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: no se documentan opciones como vLLM, llama.cpp, Ollama o TGI; el consumo es mediante el pipeline PhysTwin (`Jianghanxiao/PhysTwin`).
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio ocupa aproximadamente 2966 GB, por lo que se requiere espacio de disco considerable para descargar todos los checkpoints.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DAIRLab/phystwin_models | Ajustes físicos de muelle-masa (PhysTwin) | no disponible | no aplica | MIT (artefactos) | Hugging Face, ~2966 GB |
| Jianghanxiao/PhysTwin | Método/código de ajuste físico | no disponible | no aplica | MIT | Repositorio de código |
| Modelos de dinámica de objetos alternativos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros conjuntos de ajustes comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni respuestas; no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K.
- La licencia MIT solo cubre los artefactos producidos por el proyecto (checkpoints nativos, registros de ejecución y metadatos); no relicencia las grabaciones de `DAIRLab/phystwin_dataset`, que no declaran licencia, ni código o datos de terceros.
- Las excepciones BEST-closure (FD-42) implican que para las ejecuciones listadas solo se retienen los checkpoints indicados y los registros/evidencias requeridos; los historiales completos son externos y no se implementa ni se reclama restauración de historial.
- Los paquetes compactos FSC c6 (`fsc-<episode>-c6-final` y `fsc-<episode>-c6-pre`) no son ejecuciones de ajuste y no les aplican las descripciones de todos-los-checkpoints, paquete-de-ejecución ni estado-de-continuación.
- Varias ejecuciones declaran revisión de código "dirty reported" o "clean state not recorded for every stage", lo que puede afectar a la reproducibilidad exacta.
- El tamaño del repositorio (~2966 GB) supone una barrera práctica de almacenamiento y descarga.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de contexto o idioma en el sentido habitual de un LLM; no aplica.

## Enlaces

- Hugging Face: https://huggingface.co/DAIRLab/phystwin_models
- Dataset principal: https://huggingface.co/datasets/DAIRLab/phystwin_dataset
- Dataset de robot en laboratorio: https://huggingface.co/datasets/serialexperimentsleon/phystwin_dataset_inlab_robot
- Dataset secundario: https://huggingface.co/datasets/DAIRLab/phystwin_dataset_2
- Apariencias destiladas: https://huggingface.co/datasets/DAIRLab/phystwin_inlab_distilled_appearances
- Código del método PhysTwin: https://github.com/Jianghanxiao/PhysTwin
