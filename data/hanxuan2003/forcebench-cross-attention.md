# hanxuan2003/ForceBench-Cross-Attention

## Resumen

ForceBench-Cross-Attention es un repositorio de pesos publicado por hanxuan2003 que contiene ocho checkpoints específicos de tarea para el método Cross-Attention dentro del benchmark ForceBench, un entorno de evaluación de manipulación robótica con fuerza. Cada checkpoint se basa en el backbone pi0.5 (una política visión-lenguaje-acción) y se ha entrenado para una tarea concreta de simulación: Weight Sort, CoM Sort, Faucet Turn, Faucet Direction, Stove Turn, Stove Press, Drawer Pull y Nut Thread.

El paquete completo ocupa 99,66 GB (92,82 GiB) y cada checkpoint pesa aproximadamente 12,458 GB. Los pesos están en formato Orbax/OCDBT (JAX), no en safetensors ni GGUF, y requieren el entorno de ejecución original de ForceBench, el tokenizador y la jerarquía de normalización para funcionar. Las tasas de éxito reportadas provienen del manuscrito de ICRA y de registros de evaluación guardados, no de nuevas ejecuciones de validación.

La relevancia de este repositorio es acotada: se trata de una publicación de pesos para reproducibilidad de investigación en robótica con condición de fuerza, no de un modelo listo para producción ni de un asistente conversacional. La compatibilidad del cargador público con estos archivos exactos está explícitamente sin verificar según la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone pi0.5 (visión-lenguaje-acción) con atención cruzada condicionada por fuerza |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en precisión de entrenamiento, formato Orbax/OCDBT) |
| Idiomas soportados | inglés (según etiqueta `language: en`) |
| Licencia | Gemma (términos de PaliGemma/Gemma para el backbone); código ForceBench MIT y OpenPI Apache |
| Formato de pesos | Orbax/OCDBT (JAX), directorio por checkpoint con `params/`, `assets/` y `_CHECKPOINT_METADATA` |

## Arquitectura y entrenamiento

El modelo emplea el backbone pi0.5, una política visión-lenguaje-acción (VLA) que combina percepción visual, instrucciones en lenguaje natural y salida de acciones motoras. Sobre esa base, el método Cross-Attention introduce condicionamiento por fuerza mediante mecanismos de atención cruzada, de modo que la señal de fuerza del entorno modula la generación de acciones. El identificador público del método en el repositorio ForceBench es `F3`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones adicionales como decodificación especulativa. Los ocho checkpoints son específicos de tarea y se seleccionaron vinculando registros de evaluación de paper-rate guardados con identidades de checkpoint. Cada checkpoint incluye el payload de inferencia (`params/`, `assets/` con la jerarquía de normalización original y `_CHECKPOINT_METADATA`), sin estado de optimizador ni cachés de entrenamiento.

## Capacidades

- Generación de acciones motoras condicionadas por fuerza en tareas de manipulación robótica simulada.
- Percepción visual y comprensión de instrucciones en lenguaje natural (inglés) mediante el backbone VLA pi0.5.
- Ejecución de ocho tareas específicas: Weight Sort, CoM Sort, Faucet Turn, Faucet Direction, Stove Turn, Stove Press, Drawer Pull y Nut Thread.
- Condicionamiento por fuerza mediante atención cruzada (método Cross-Attention, identificador `F3`).
- Evaluación reproducible mediante seeds 300–499 (200 seeds por tarea y método).
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento textual ni multimodalidad más allá de visión y fuerza.

## Casos de uso

- Investigación en manipulación robótica con fuerza: replicar o comparar los resultados del manuscrito ICRA usando los checkpoints y los registros de evaluación guardados, con seeds fijos 300–499 para comparabilidad.
- Benchmarking de métodos de fusión de fuerza: usar los ocho checkpoints como línea base Cross-Attention (`F3`) frente a otros métodos de los seis repositorios de force-fusion del proyecto ForceBench.
- Estudio de tareas de alta precisión: analizar por qué tareas como Stove Press (2,5%) o Stove Turn (5,5%) tienen tasas bajas y evaluar mejoras en el condicionamiento por fuerza.
- Evaluación de atención cruzada condicionada por fuerza: comparar el rendimiento de Cross-Attention frente a otras estrategias de fusión (concatenación, gating, etc.) en el mismo protocolo de 200 seeds.
- Reproducibilidad de publicaciones: descargar un único checkpoint de tarea (12,458 GB) para verificar los números reportados en la tabla I del manuscrito sin necesidad de descargar los 99,66 GB completos.
- Análisis de fallos en simulación: inspeccionar los registros `summary.success_report` y los criterios de éxito (por ejemplo, la regla de ángulo inferior en Faucet Direction) para estudiar modos de fallo.

## Benchmarks y rendimiento

Tasas de éxito reportadas en el manuscrito ICRA (200 seeds por tarea, seeds 300–499):

| Tarea | Checkpoint | Éxitos / 200 | Tasa | Payload (GB) |
|---|---|---:|---:|---:|
| Weight Sort | `checkpoints/weight_sort/9999` | 109 | 54,5% | 12,458 |
| CoM Sort | `checkpoints/rattle_sort/9999` | 102 | 51,0% | 12,458 |
| Faucet Turn | `checkpoints/faucet_turn/9999` | 13 | 6,5% | 12,458 |
| Faucet Direction | `checkpoints/faucet_force_turn/9999` | 66 | 33,0% | 12,458 |
| Stove Turn | `checkpoints/stove_turn_on/9999` | 11 | 5,5% | 12,458 |
| Stove Press | `checkpoints/stove_press_turn/9999` | 5 | 2,5% | 12,458 |
| Drawer Pull | `checkpoints/radmanso_drawer_sort_table/9999` | 13 | 6,5% | 12,458 |
| Nut Thread | `checkpoints/nut_thread/9999` | 35 | 17,5% | 12,457 |

Nota: estas tasas son valores de referencia del manuscrito respaldados por registros de evaluación guardados; no son resultados de nuevos rollouts ni de una reproducción end-to-end. En Faucet Direction, la tasa reportada usa una regla de ángulo inferior en el criterio de éxito, distinta de los contadores online originales de ángulo acotado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Cada checkpoint pesa 12,458 GB en disco en formato Orbax/OCDBT; la VRAM necesaria depende de la precisión de carga y del runtime, no especificados.
- GPU recomendadas: no disponible. El backbone pi0.5 y el formato JAX/Orbax sugieren hardware con soporte JAX (por ejemplo, aceleradores NVIDIA o TPU), pero no se documenta una lista concreta.
- Compatibilidad con GPU de consumo: no verificada. Los 12,458 GB por checkpoint exceden la VRAM de la mayoría de GPUs de consumo en carga completa; no se documentan opciones de cuantización.
- Opciones de despliegue: el repositorio no es un entorno ejecutable completo. Requiere el runtime congelado de ForceBench, la configuración exacta del modelo, el tokenizador y la normalización original. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ForceBench-Cross-Attention (`F3`) | VLA con atención cruzada por fuerza | no disponible | no disponible | Gemma (backbone) | Pesos en HF, runtime no incluido |
| Otros métodos de ForceBench (force-fusion) | VLA con otras estrategias de fusión de fuerza | no disponible | no disponible | no disponible | 6 repositorios, 48 checkpoints en total |
| pi0.5 base | VLA visión-lenguaje-acción | no disponible | no disponible | Gemma/PaliGemma | Referenciado como backbone |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada. La model card indica que los 48 checkpoints de tarea/método de los seis repositorios de force-fusion tienen asociación revisada entre evaluación paper-rate y checkpoint.

## Limitaciones y advertencias

- Compatibilidad del cargador público con estos archivos exactos sin verificar; leer `RUNTIME.md` antes de planificar inferencia.
- Es una publicación de pesos, no un entorno ejecutable: faltan runtime congelado, configuración exacta del modelo, tokenizador y normalización original.
- Las tasas reportadas provienen del manuscrito y de registros guardados, no de nuevos rollouts ni de reproducción end-to-end.
- El formato Orbax/OCDBT no es un `.pt` ni `.safetensors` estándar; requiere JAX y el cargador de ForceBench.
- Los datasets de entrenamiento, assets del tokenizador y assets del simulador no están incluidos en el repositorio.
- Licencia Gemma con restricciones de uso aplicables al backbone PaliGemma/Gemma; los términos del modelo son separados de las licencias MIT (ForceBench) y Apache (OpenPI) del código.
- En Faucet Direction, la tasa reportada depende de una regla de éxito específica (ángulo inferior) que difiere de los contadores online originales; no sustituir por `final_success_report` ni por éxito en cualquier frame.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto o idioma más allá de la etiqueta `language: en`.
- Riesgo de uso indebido: no fabricar recibos de checkpoint ni desactivar la guarda de identidad del cargador público.

## Enlaces

- Hugging Face: https://huggingface.co/hanxuan2003/ForceBench-Cross-Attention
- Código ForceBench (revisión inspeccionada): https://github.com/forcebench-platform/ForceBench/tree/31acf7353d2f723985e6576a5708f67a81707d61
- Documentación de la familia de modelos (pi05, método `F3`): https://github.com/forcebench-platform/ForceBench/blob/31acf7353d2f723985e6576a5708f67a81707d61/baselines/pi05/README.md
- Resultados congelados del paper: https://github.com/forcebench-platform/ForceBench/blob/31acf7353d2f723985e6576a5708f67a81707d61/results/paper_reference.json
- Protocolo del paper: https://github.com/forcebench-platform/ForceBench/blob/31acf7353d2f723985e6576a5708f67a81707d61/configs/paper_protocol.json
- Documentos del repositorio: `RUNTIME.md`, `PROVENANCE.json`, `RELEASE_SCOPE.md`, `LICENSES.md`, `LICENSE_GEMMA.txt`, `LICENSE_GEMMA_CURRENT.md`, `NOTICE`, `MODIFICATIONS.md`, `SHA256SUMS`
