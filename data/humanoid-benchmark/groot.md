# humanoid-benchmark/groot

## Resumen

GR00T N1.7 (identificador interno Gr00tN1d7) es una familia de checkpoints de robótica humanoide publicada bajo el repositorio `humanoid-benchmark/groot` en Hugging Face. No se trata de un modelo de lenguaje generalista, sino de una colección de cabezas de acción (*action heads*) afinadas sobre tareas concretas del Humanoid Benchmark, manteniendo congelado el backbone VLM. El backbone es `nvidia/Cosmos-Reason2-2B`, un modelo de razonamiento visual de 2.000 millones de parámetros que se carga desde su propio repositorio restringido (*gated*).

Cada checkpoint corresponde a un entrenamiento de imitación con 100 demostraciones por tarea sobre el robot Unitree G1 (manos Inspire) o el H2 (manos Sharpa). Las tareas cubren manipulación doméstica y movilidad: abrir nevera, cerrar armario, recoger objetos del suelo, limpiar una mesa, verter agua, desenroscar tapones, empujar un carrito o transferir una cesta. El repositorio incluye variantes con distintos tamaños de batch global (256, 512 y 696) y protocolos de aumento de propiocepción alineados con la receta GR00T A20.

Su relevancia actual radica en que expone públicamente checkpoints de un modelo fundacional de robótica humanoide con evaluación estandarizada, algo poco habitual. El tamaño del repositorio (1.700 GB) refleja la acumulación de decenas de checkpoints en formato safetensors. La licencia y los idiomas no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM backbone (Cosmos-Reason2-2B) congelado + cabeza de acción afinada (imitation learning) |
| Parametros totales | no disponible (el backbone Cosmos-Reason2-2B tiene 2.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura sigue el patrón de los modelos fundacionales de robótica tipo GR00T: un backbone visión-lenguaje (VLM) `nvidia/Cosmos-Reason2-2B` que permanece congelado durante el ajuste, y una cabeza de acción específica que se entrena por tarea. El entrenamiento es de imitación (*imitation learning*) con 100 demostraciones por tarea, sobre el robot Unitree G1 con manos Inspire o el H2 con manos Sharpa. Las entradas del modelo son dos cámaras (`ego_view` y `chest` en el G1; `head` y `chest` en el H2) más propiocepción.

Se documentan varios protocolos de entrenamiento. Las primeras ejecuciones usan batch global 696 con checkpoints por época (`epoch-010`, `epoch-020`); las re-entrenamientos con el "protocolo actual" usan batch 256 o 512 y checkpoints por paso (`step-002000` hasta `step-008000` según la tarea). Todas las variantes aplican aumento de propiocepción "alineado" según la receta GR00T A20. No se especifican en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Control de robots humanoides mediante imitación: genera acciones motoras a partir de observaciones visuales (dos cámaras) y propiocepción.
- Manipulación de objetos domésticos: abrir puertas y neveras, cerrar armarios, recoger objetos del suelo, limpiar superficies, verter líquidos, desenroscar tapones y bombillas.
- Movilidad combinada con manipulación: caminar, agacharse, empujar carritos y transportar cestas.
- Percepción visual guiada por el backbone VLM (Cosmos-Reason2-2B), que aporta comprensión de escena.
- Ejecución de tareas de múltiples pasos (por ejemplo, abrir puerta del baño, coger un objeto de la encimera y colocarlo en la mesa).
- Soporte para dos plataformas de robot: Unitree G1 (manos Inspire) y H2 (manos Sharpa).
- No se documentan capacidades de tool calling, agentes de texto, multilingüismo ni modos de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Manipulación doméstica asistida: el checkpoint `a3-fridge-open` permite a un Unitree G1 abrir la puerta de una nevera, útil como bloque base para tareas de reposición o asistencia en cocina.
- Recogida de objetos del suelo: `a1-ground-object-pickup` combina marcha, agacharse y agarre con la mano derecha, aplicable en logística de almacén o limpieza de entornos.
- Limpieza de superficies: `b8-table-wipe` ejecuta el borrado de una mesa con un bloque plano, adecuado para robots de mantenimiento en oficinas o restaurantes.
- Tareas de cocina con líquidos: `a18-pour-water` vierte agua de una jarra a un vaso sobre el robot H2, base para servir bebidas de forma autónoma.
- Desenroscado de tapones y bombillas: `a17-unscrew-bottle` y `a14-unscrew-bulb` sirven para tareas de montaje fino o mantenimiento de iluminación.
- Transporte de cargas: `a20-basket-transfer` y `a10-trolley-push` permiten mover cestas y carritos, aplicable en almacenes y entornos hospitalarios.
- Investigación en imitación: los checkpoints con distintos batch y protocolos permiten reproducir experimentos de escalado de batch y de aumento de propiocepción sobre el Humanoid Benchmark.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El backbone VLM es de 2.000 millones de parámetros; la VRAM de inferencia depende del checkpoint de acción y del tamaño del estado, pero no se detalla en la información disponible.
- El repositorio completo ocupa 1.700 GB, por lo que el almacenamiento necesario para todos los checkpoints es elevado; para inferencia basta con descargar un único checkpoint.
- GPU recomendadas: no disponible de forma explícita; por el tamaño del backbone, una GPU con al menos 16-24 GB de VRAM es un punto de partida razonable, pero no está confirmado.
- No se confirma si cabe en GPU de consumo (RTX 4090, etc.).
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de robótica).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T N1.7 (este repo) | no disponible (backbone 2B) | no disponible | Robótica humanoide, imitación | no disponible | Hugging Face (repo público) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Cada checkpoint está especializado en una única tarea; no es un modelo generalista que resuelva tareas nuevas sin reentrenamiento.
- El backbone `nvidia/Cosmos-Reason2-2B` es un repositorio restringido (*gated*): es necesario solicitar acceso para cargarlo.
- Entrenado con solo 100 demostraciones por tarea, lo que limita la generalización a variaciones de entorno, iluminación u objetos.
- Solo se documentan dos plataformas de robot (Unitree G1 y H2); no se garantiza transferencia a otros hardware.
- No se declara licencia, por lo que el uso comercial es incierto y requiere consulta al autor.
- No se declaran idiomas soportados ni sesgos conocidos; al ser un modelo de control motor, el riesgo principal es de fallo físico en la ejecución, no de alucinación textual.
- El tamaño del repositorio (1.700 GB) y la multiplicidad de checkpoints complican la gestión y el versionado en producción.

## Enlaces

- Hugging Face: https://huggingface.co/humanoid-benchmark/groot
- Backbone VLM: https://huggingface.co/nvidia/Cosmos-Reason2-2B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
