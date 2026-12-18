# leochien1110/specialist-spoon-gr00t-n1.7

## Resumen

Specialist spoon · GR00T N1.7 es un checkpoint de investigación derivado de NVIDIA GR00T N1.7-3B (3.000 millones de parámetros), un modelo fundacional para robótica construido sobre NVIDIA Cosmos. El autor, leochien1110, lo ha ajustado (fine-tuning) para una tarea concreta de manipulación: una política de cámara de muñeca entrenada para recoger una cuchara y transferirla entre cuencos mediante aprendizaje por imitación.

El repositorio contiene varios directorios bajo `checkpoints/`, cada uno con un único estado de inferencia de fase tardía de entrenamiento, identificado por el número de paso del optimizador y el tipo de pesos. No son reanudaciones del optimizador ni controladores de robot autónomos ni paquetes garantizados de `from_pretrained`. La evaluación del propio autor en un diagnóstico simulado de brazo completo de 30 segundos por checkpoint no completó ninguna transferencia, por lo que el modelo no debe desplegarse en hardware físico sin validación independiente.

Su relevancia es limitada y experimental: sirve como ejemplo de adaptación de un modelo fundacional robótico a una tarea especializada, pero su rendimiento declarado es nulo en la tarea objetivo y su licencia impone condiciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo fundacional robótico basado en NVIDIA GR00T N1.7 (construido sobre NVIDIA Cosmos); detalles internos no disponibles |
| Parámetros totales | 3B (según el modelo base nvidia/GR00T-N1.7-3B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (NVIDIA Open Model License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de nvidia/GR00T-N1.7-3B, un modelo fundacional para robótica de NVIDIA construido sobre la plataforma Cosmos. El procesador upstream Cosmos-Reason2-2B debe obtenerse por separado y está construido sobre Qwen3-VL-2B-Instruct (Apache-2.0). La arquitectura interna concreta (transformer, MoE, híbrida) no está detallada en la información disponible.

El entrenamiento se ha realizado mediante aprendizaje por imitación (imitation learning) para una política de manipulación con cámara de muñeca, especializada en recoger una cuchara y transferirla entre cuencos. El repositorio incluye únicamente estados de inferencia de fase tardía de entrenamiento, identificados por paso del optimizador y tipo de pesos; no se incluyen grabaciones de entrenamiento, estados del optimizador, registros privados ni código ejecutable. No se dispone de datos sobre número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Política de manipulación robótica para una tarea específica: recoger una cuchara y transferirla entre cuencos.
- Entrada basada en cámara de muñeca (wrist-camera policy).
- Aprendizaje por imitación para control de manipulación.
- No disponible: generación de texto, razonamiento general, código, matemáticas, visión general, tool calling, agentes, capacidades multilingües, modo de pensamiento, audio u otras capacidades especiales.
- Cada checkpoint requiere su propio README con el cargador, preprocesamiento y convenciones de acción correspondientes.

## Casos de uso

- Investigación en aprendizaje por imitación: el modelo sirve como punto de partida para estudiar cómo se adapta un modelo fundacional robótico (GR00T N1.7-3B) a una tarea de manipulación concreta mediante fine-tuning, comparando estados de entrenamiento tardíos.
- Análisis de checkpoints intermedios: los directorios por paso del optimizador permiten estudiar la evolución de la política en fase tardía de entrenamiento, aunque no son reanudaciones del optimizador.
- Reproducción de experimentos en simulación: el diagnóstico simulado de brazo completo de 30 segundos descrito por el autor puede replicarse para evaluar configuraciones de renderizado distintas, dado que los resultados variaron según la configuración.
- Estudio de transferencia simulación-realidad: como caso de análisis de por qué una política que no completa la tarea en simulación no debe desplegarse en hardware físico sin validación independiente.
- Referencia de licenciamiento y cumplimiento: ejemplo práctico de las obligaciones de la NVIDIA Open Model License, la corrección de licenciamiento upstream y los términos de NVIDIA Trustworthy AI.
- Base para validación independiente: punto de partida para que un equipo externo valide el modelo antes de considerar cualquier uso en equipos físicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de evaluación proporcionado por el autor indica que, en un diagnóstico simulado de brazo completo de 30 segundos por cada checkpoint listado, ninguno completó la transferencia. Las ejecuciones usaron configuraciones de renderizado distintas y estos resultados no establecen el rendimiento en hardware.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 27,6 GB, lo que incluye varios checkpoints; el modelo base tiene 3B parámetros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; el repositorio no incluye código ejecutable y requiere el procesador upstream Cosmos-Reason2-2B obtenido por separado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| leochien1110/specialist-spoon-gr00t-n1.7 | 3B | no disponible | 0/1 transferencias completadas en diagnóstico simulado de 30 s | nvidia-open-model-license | Hugging Face (0 descargas, 0 likes) |
| nvidia/GR00T-N1.7-3B (modelo base) | 3B | no disponible | no disponible | nvidia-open-model-license | Hugging Face (upstream) |
| Cosmos-Reason2-2B (procesador upstream) | 2B | no disponible | no disponible | Apache-2.0 (construido sobre Qwen3-VL-2B-Instruct) | Requiere obtención separada |

## Limitaciones y advertencias

- Rendimiento nulo declarado: ninguno de los checkpoints completó la transferencia en el diagnóstico simulado de 30 segundos del autor.
- No son controladores de robot autónomos ni paquetes garantizados de `from_pretrained`; cada checkpoint necesita su propio cargador, preprocesamiento y convenciones de acción.
- No son reanudaciones del optimizador; son estados de inferencia de fase tardía.
- No desplegar en equipos físicos sin validación independiente.
- Los resultados de simulación no establecen rendimiento en hardware y variaron según la configuración de renderizado.
- Restricciones de licencia: NVIDIA Open Model License, con obligación de preservar salvaguardas y cumplir los términos de NVIDIA Trustworthy AI; sin respaldo de NVIDIA.
- El procesador upstream Cosmos-Reason2-2B debe obtenerse por separado.
- No se incluyen grabaciones de entrenamiento, estados del optimizador, registros privados, cachés de tokenizador de terceros ni código ejecutable.
- Idiomas soportados y sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica de forma directa al ser una política robótica; no disponible información al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/leochien1110/specialist-spoon-gr00t-n1.7
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Corrección de licenciamiento upstream: https://huggingface.co/nvidia/GR00T-N1.7-3B/discussions/5
- NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
