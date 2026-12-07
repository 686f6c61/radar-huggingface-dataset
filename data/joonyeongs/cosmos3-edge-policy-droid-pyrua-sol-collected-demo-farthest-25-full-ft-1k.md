# joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-farthest-25-full-ft-1k

## Resumen

Cosmos3-Edge-Policy-DROID es un modelo de política (policy model) para robótica desarrollado originalmente por NVIDIA, concebido para traducir observaciones visuales y consignas de tarea en secuencias de acciones motoras de bajo nivel. Esta ficha describe un ajuste fino concreto del checkpoint base, publicado por el usuario joonyeongs, que aplica la receta RoboLab DROID sobre el modelo de NVIDIA para especializarlo en un conjunto de demostraciones robóticas seleccionadas por criterio de diversidad.

El modelo parte de la arquitectura Cosmos3 (etiqueta `cosmos3_omni`), con unos 3.859 millones de parámetros en formato safetensors y una torre de comprensión multimodal congelada durante el ajuste, mientras que los pesos del generador se entrenan por completo. El entrenamiento se realizó sobre 25 demostraciones por tarea en 6 tareas del dataset DROID, con un total de 1000 pasos de optimización y un batch global de 64, empleando 2 GPUs A100-80GB durante 7,8 horas.

Su relevancia es doble: por un lado, forma parte de un experimento controlado de 24 ejecuciones que compara estrategias de selección de datos de ajuste supervisado (SFT) para políticas robóticas; por otro, demuestra un flujo de trabajo reproducible de ajuste fino completo y despliegue mediante un servidor de políticas compatible con RoboLab. No se han publicado resultados de éxito en tareas cerradas, por lo que debe tratarse como un artefacto de investigación, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos3 (etiqueta `cosmos3_omni`); torre de comprensión congelada y generador de acciones entrenable |
| Parametros totales | 3.859.003.312 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ) |
| Idiomas soportados | no disponibles (las consignas de tarea del dataset DROID están en inglés) |
| Licencia | OpenMDW License 1.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Cosmos3, un sistema multimodal que combina una torre de comprensión (procesamiento de texto e imagen) con un generador encargado de producir las acciones. En este ajuste fino concreto se congela la torre de comprensión y se cachean sus claves y valores de texto, mientras que todos los pesos del generador se actualizan (full fine-tuning). La salida es un chunk de 32 posiciones articulares consecutivas, es decir, una predicción de trayectoria de acción de horizonte corto.

El entrenamiento utilizó la receta RoboLab DROID del repositorio `joonyeongs/cosmos-framework` (rama `robolab-droid-train-edge-privileged-phases`). Los datos son 25 demostraciones por tarea en 6 tareas, seleccionadas como el conjunto "farthest" (el más alejado de la política base) dentro del dataset PyRUA-Lean. Se muestreó cada ventana de trayectoria completa de forma uniforme, sin currículo ni reponderación. Se realizaron 1000 actualizaciones con tasa de aprendizaje 2e-5, 50 pasos de warmup lineal y decaimiento lineal hasta cero, con batch global 64 en 2 GPUs A100-80GB. No se documenta uso de RLHF ni DPO; el proceso es SFT puro sobre demostraciones.

## Capacidades

- Generación de acciones robóticas: predice chunks de 32 pasos de posiciones articulares a partir de observaciones visuales y una consigna de tarea.
- Control de manipuladores tipo DROID: entrenado sobre el dataset DROID con tareas de picking, apilado y clasificación de objetos.
- Comprensión multimodal de la escena: la torre de comprensión procesa texto e imágenes, aunque permanece congelada en este ajuste.
- Seguimiento de instrucciones de tarea en lenguaje natural (en inglés, según las consignas del dataset).
- Despliegue como servidor de políticas mediante `action_policy_server_robolab` con formato de prompt JSON.
- Integración con el ecosistema RoboLab para evaluación cerrada.
- No se documenta soporte de tool calling, agentes multi-paso ni modos de razonamiento extendido.

## Casos de uso

- Investigación en selección de datos para SFT robótico: este checkpoint es una de 24 ejecuciones que comparan criterios de curación (más cercano, diverso, aleatorio, más lejano); sirve para analizar cómo afecta la elección de demostraciones al error de acción.
- Evaluación de políticas en RoboLab: se levanta el servidor de políticas con `--checkpoint-path` y se conecta a un entorno RoboLab para medir éxito en tareas de manipulación, aunque el autor advierte que el éxito cerrado aún no se ha medido.
- Reproducción de flujos de ajuste fino: el repositorio de código y el fichero `robolab_finetune.json` permiten replicar el entrenamiento con 2 A100-80GB en unas 8 horas.
- Punto de partida para ajustes posteriores: al conservar el layout exacto del checkpoint base, puede reutilizarse como inicialización para nuevas tareas o datasets.
- Análisis de error de predicción de acciones: la comprobación de exportación compara chunks predichos con acciones demostradas (MAE medio de 0,0779 rad), útil para depurar pipelines de datos y de servicio.
- Prototipado de control robótico en laboratorio: con la configuración de gripper por defecto y el servidor de políticas, se puede probar el modelo sobre frames de un dataset fijo antes de desplegarlo en hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor solo proporciona una comprobación de exportación que no constituye una evaluación de política:

| Episodio | Frame | Tarea | MAE (rad) |
|---|---|---|---|
| 0 | 0 | Put the lizard away in the bin | 0,0605 |
| 0 | 69 | Put the lizard away in the bin | 0,0439 |
| 25 | 0 | Put the canned food in the grey bin | 0,0702 |
| 25 | 60 | Put the canned food in the grey bin | 0,0449 |
| 50 | 0 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0,0801 |
| 50 | 292 | Stack the blocks in the order from bottom to top: red, blue, green, yellow | 0,0738 |
| 75 | 0 | Put all the red things in the grey bin | 0,1392 |
| 75 | 225 | Put all the red things in the grey bin | 0,1101 |
| | | Media | 0,0779 |

El éxito en tareas cerradas de RoboLab no se ha evaluado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3.859 millones de parámetros en precisión completa (fp32) se necesitan aproximadamente 15,4 GB solo para pesos, más overhead de activaciones y caché. En bf16 serían unos 7,7 GB de pesos.
- GPU de entrenamiento documentadas: 2× A100-80GB (7,8 horas para 1000 pasos con batch global 64).
- GPU recomendadas para servicio: A100-80GB o H100 por margen de memoria; no se documenta compatibilidad con GPUs de consumo.
- ¿Cabe en GPU de consumo? No verificado. Con cuantización a 8 bits podría caber en una RTX 4090 (24 GB), pero no se ofrecen pesos cuantizados ni se ha probado.
- Opciones de despliegue: servidor propio `cosmos_framework.scripts.action_policy_server_robolab` con `--format-prompt-as-json True` y `--guidance-interval 960 1001`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (joonyeongs) | 3.859 M | no disponible | OpenMDW 1.1 | Hugging Face, 0 descargas | Ajuste fino sobre DROID con 25 demos/tarea |
| nvidia/Cosmos3-Edge-Policy-DROID | no disponible en la información | no disponible | OpenMDW 1.1 | Hugging Face (modelo base) | Checkpoint base sin ajuste específico |
| Otros modelos de política robótica (p. ej. RT-2, OpenVLA) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información disponible.

## Limitaciones y advertencias

- No se ha evaluado el éxito en tareas cerradas de RoboLab; la única métrica publicada es el MAE de predicción de acciones, que no mide éxito real.
- El ajuste se realizó sobre solo 25 demostraciones por tarea en 6 tareas, lo que limita la generalización a otras tareas u objetos.
- La torre de comprensión está congelada; el modelo no aprende nuevas representaciones visuales o lingüísticas durante este ajuste.
- Riesgo de sobreajuste al conjunto "farthest" de demostraciones, que puede no representar bien la distribución de estados en tiempo de ejecución.
- El MAE del episodio 75 es notablemente superior (0,1392 rad en el frame 0) que el resto, lo que sugiere mayor dificultad en esa tarea.
- Licencia OpenMDW 1.1: es necesario revisar sus términos antes de cualquier uso comercial; no se detallan restricciones específicas en la información disponible.
- Idiomas: las consignas están en inglés; no se documenta soporte multilingüe.
- No se ofrecen pesos cuantizados ni formatos alternativos, lo que dificulta el despliegue en hardware de consumo.
- El autor indica que debe servirse con el flip de gripper por defecto; usar `--no-flip-gripper` produciría acciones incorrectas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joonyeongs/cosmos3-edge-policy-droid-pyrua-sol-collected-demo-farthest-25-full-ft-1k
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Repositorio de código de entrenamiento: https://github.com/joonyeongs/cosmos-framework/tree/robolab-droid-train-edge-privileged-phases
- Dataset de entrenamiento: https://huggingface.co/joonyeongs/pyrua-sol-collected-demo-farthest-25
- Dataset de comprobación de exportación: https://huggingface.co/joonyeongs/cosmos3-edge-pyrua-sol-fixed-150
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
