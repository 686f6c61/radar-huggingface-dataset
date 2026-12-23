# ManuelBoissiere/lerobot-jepa-gramreg-so101-v03

## Resumen

`lerobot-jepa-gramreg-so101-v03` es un checkpoint de política robótica (`JEPAGramRegPolicy`, versión `v0.3.0`) publicado por ManuelBoissiere para brazos robóticos físicos de 6 grados de libertad SO-101 (perfil `so100_follower`) con configuración de doble cámara web. El modelo se entrenó sobre 40 episodios reales de hardware del dataset `lerobot/svla_so101_pickplace`, disjuntos a nivel de episodio, y se distribuye como baseline reproducible de ablación junto al checkpoint `ManuelBoissiere/lerobot-jepa-gramreg-so101-v04`.

La propuesta técnica combina un modelo del mundo basado en JEPA (Joint Embedding Predictive Architecture) con un mecanismo de creencia de oclusión (`U_world`) sobre la cámara principal, orientado a mantener estimaciones fiables del estado cuando una de las dos vistas queda total o parcialmente bloqueada. El checkpoint `v03` corresponde a la configuración de referencia con `stereo_complementary_dims = 0`, `belief_anisotropic_precision = False` y `local_contrast_norm = False`, verificada formalmente con el Teorema 15 en Lean 4.36.0.

Es relevante ahora porque documenta de forma cuantitativa el efecto de añadir estéreo 3D complementario en `v04`: la precisión pasa de 68,08 % a 77,03 % en condiciones limpias, de 29,79 % a 69,93 % con cambio de sala, de 39,13 % a 56,48 % con apagón de cámara superior y de 21,94 % a 57,40 % con apagón de cámara lateral. El autor recomienda `v04` para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `JEPAGramRegPolicy` (política robótica con modelo del mundo JEPA y creencia de oclusión `U_world`); detalles internos de capas no disponibles |
| Parametros totales | 383.517 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por paso: dos imágenes de 64x64 y estado `observation.state`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no aplica / no disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `lerobot`; incluye `action_stats.json`) |

## Arquitectura y entrenamiento

El modelo es una política de control robótico de 383.517 parámetros que consume dos vistas de cámara (`observation.images.up` y `observation.images.side`, 64x64 RGB) más el estado de observación (`observation.state`) y emite una acción de 6 grados de libertad expresada en grados, desnormalizada con `action_mean_deg` y `action_std_deg` de `action_stats.json`. El componente JEPA actúa como modelo del mundo predictivo en espacio latente, y la variante `v0.3.0` incorpora una creencia de oclusión `U_world` calculada sobre la cámara principal.

El entrenamiento se realizó sobre 40 episodios reales de hardware del dataset `lerobot/svla_so101_pickplace`, con partición disjunta por episodio respecto al checkpoint hermano `v04`. El checkpoint corresponde a la semilla 11. La configuración de ablación fija `stereo_complementary_dims = 0`, `belief_anisotropic_precision = False` y `local_contrast_norm = False`. La corrección formal del esquema se respalda con el Teorema 15 verificado en Lean 4.36.0; el número total de tokens o pasos de entrenamiento no está disponible en la información proporcionada.

## Capacidades

- Control robótico de 6 grados de libertad para brazos SO-101 en perfil `so100_follower`.
- Política de imitación entrenada sobre demostraciones reales (`svla_so101_pickplace`, tarea de pick-and-place).
- Fusión de dos vistas de cámara web (`up` y `side`) con estado proprioceptivo.
- Mantenimiento de una creencia de oclusión `U_world` sobre la cámara principal para escenarios de visión degradada.
- Inferencia determinista por paso mediante `select_action(obs)` tras `policy.reset()`.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No se documentan modos de pensamiento, visión generalista, audio ni otras modalidades fuera de las dos cámaras RGB de 64x64.

## Casos de uso

- Pick-and-place en banco de laboratorio con SO-101: el modelo reproduce la tarea del dataset `svla_so101_pickplace` usando las dos cámaras web y el estado articular, siendo adecuado por su entrenamiento directo sobre hardware real de ese perfil.
- Baseline de ablación reproducible: sirve para medir el impacto de componentes concretos (`stereo_complementary_dims`, `belief_anisotropic_precision`, `local_contrast_norm`) frente a `v04`, gracias a la configuración fijada y verificada con el Teorema 15.
- Evaluación de robustez ante oclusión de cámara: el checkpoint permite cuantificar el comportamiento bajo apagón de la cámara superior (39,13 % de precisión) o lateral (21,94 %), útil para analizar fallos de percepción.
- Investigación en modelos del mundo latentes para robótica: su naturaleza JEPA con creencia `U_world` lo hace apto como punto de partida para experimentos sobre representación predictiva en manipulación.
- Docencia y prototipado de bajo coste: con 383.517 parámetros y entradas de 64x64, puede ejecutarse en hardware modesto para demostrar pipelines LeRobot de extremo a extremo.
- Comparación controlada de cambios de dominio: los resultados de cambio de sala (29,79 %) permiten estudiar generalización espacial en políticas de imitación con pocos episodios.

## Benchmarks y rendimiento

| Metrica | v03 (este checkpoint) | v04 (Complementary 3D Stereo) |
|---|---|---|
| Clean precision | 68,08 % | 77,03 % |
| Room-Shift precision | 29,79 % | 69,93 % |
| Overhead-Blackout precision | 39,13 % | 56,48 % |
| Side-Blackout precision | 21,94 % | 57,40 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 383.517 parámetros en safetensors el peso es inferior a 2 MB en fp32, por lo que la memoria dominante será la de las activaciones de las dos imágenes de 64x64 y el grafo de la política.
- GPU recomendadas: no disponibles en la documentación; por tamaño, cualquier GPU consumer reciente es suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos cientos de MB de VRAM libre; también es viable en CPU para inferencia por paso.
- Opciones de despliegue: librería `lerobot` con `JEPAGramRegPolicy.from_pretrained` y `select_action`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de política).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ManuelBoissiere/lerobot-jepa-gramreg-so101-v03` | 383.517 | Dos imágenes 64x64 + estado | Clean 68,08 %; Room-Shift 29,79 %; Overhead-Blackout 39,13 %; Side-Blackout 21,94 % | MIT | Hugging Face |
| `ManuelBoissiere/lerobot-jepa-gramreg-so101-v04` | no disponible | Dos imágenes 64x64 + estado (estéreo 3D complementario) | Clean 77,03 %; Room-Shift 69,93 %; Overhead-Blackout 56,48 %; Side-Blackout 57,40 % | MIT | Hugging Face |
| Otras políticas LeRobot para SO-101 | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable documentado en la información proporcionada es `v04`, que supera a `v03` en las cuatro métricas reportadas y es la opción recomendada por el autor para producción.

## Limitaciones y advertencias

- El autor recomienda explícitamente `v04` para despliegue en producción; `v03` es un baseline de ablación con rendimiento notablemente inferior en cambio de sala y en oclusiones.
- Precisión baja en cambio de sala (29,79 %) y en apagón de cámara lateral (21,94 %), lo que indica poca robustez fuera de las condiciones de entrenamiento.
- Entrenado con solo 40 episodios reales, lo que limita la generalización a nuevas configuraciones, objetos o entornos.
- Entradas de resolución muy reducida (64x64), insuficiente para tareas que requieran detalle fino.
- Depende de la normalización de acciones en `action_stats.json`; usar estadísticas distintas a las del entrenamiento degradará el control.
- No es un modelo de lenguaje: no ofrece generación de texto, razonamiento simbólico ni soporte multilingüe.
- Licencia MIT: permite uso comercial, pero no se documentan garantías de seguridad física para operar brazos reales.
- Riesgo de alucinación no aplica en el sentido lingüístico; el riesgo equivalente es una estimación errónea del estado bajo oclusión.
- No se documentan sesgos de datos ni evaluaciones de seguridad adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/ManuelBoissiere/lerobot-jepa-gramreg-so101-v03
- Checkpoint hermano (recomendado para producción): https://huggingface.co/ManuelBoissiere/lerobot-jepa-gramreg-so101-v04
- Dataset: https://huggingface.co/datasets/lerobot/svla_so101_pickplace
- Repositorio del proyecto: https://github.com/TPFLegionaire/jepa-gramre
- DOI Zenodo: https://doi.org/10.5281/zenodo.25464878
