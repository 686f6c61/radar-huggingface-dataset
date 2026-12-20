# Loke-60000/NemoChonk-Nano-95B-A7B-abliterated-directions

## Resumen

NemoChonk-Nano-95B-A7B-abliterated-directions es un repositorio de direcciones de espacio de rechazo (refusal-subspace directions) para el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario Loke-60000. No es un modelo de pesos completos, sino un conjunto de tensores que permiten aplicar la edición de abliteración en tiempo de servicio, de forma que una única copia de los pesos del modelo base pueda comportarse como el modelo original o como su variante sin rechazos según la petición.

Las direcciones provienen de la edición del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored (v2, revisión ebe0214), mapeadas por índice de capa del checkpoint, y sus valores no se han modificado. El interés práctico reside en que separa el comportamiento abliterado del almacenamiento de pesos, lo que reduce el coste de almacenamiento y permite alternar entre ambos comportamientos por petición.

El modelo base es un MoE de 95B parámetros totales y 7B activos, con contexto y arquitectura detallados en la model card del repositorio base, no disponible en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según el nombre del modelo base: 95B totales, A7B activos); el repositorio contiene direcciones de edición, no pesos completos |
| Parametros totales | 95B (modelo base) |
| Parametros activos | 7B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el fichero de direcciones se distribuye en F32) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (F32) para las direcciones; el modelo base usa consolidated.safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: contiene el vector de edición de abliteración extraído del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored (v2, revisión ebe0214). El fichero `cyber_directions.safetensors` incluye, para cada uno de los 28 bloques editados (bloques 8 a 35), un par de tensores: `layers.<N>.basis` con forma [3072, 3] de columnas ortonormales, y `layers.<N>.strength` con forma [3] y valor 1,15 en cada componente.

La edición modifica cada escritor residual denso W de un bloque editado (atención `wo`, experto compartido `w2` y `routed_expert_up_proj`) según W' = W - B diag(s) Bᵀ W. Como restar B diag(s) Bᵀ y de la salida y del escritor produce el mismo resultado, la edición puede aplicarse a filas individuales en tiempo de servicio, lo que permite aplicar o no la dirección de rechazo por petición sobre una única copia de los pesos. La dimensión 3072 de la base corresponde al tamaño del residual del modelo base.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- El repositorio no aporta capacidades propias: las capacidades son las del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, no detalladas en la información disponible.
- Aplicación selectiva de la dirección de abliteración por petición, permitiendo alternar entre el comportamiento original y el abliterado con una sola copia de los pesos.
- Edición de escritores residuales densos (atención `wo`, experto compartido `w2`, `routed_expert_up_proj`) en los bloques 8 a 35.
- No se especifican capacidades de tool calling, agentes, multilingüismo, visión o audio en la información disponible.

## Casos de uso

- Despliegue dual con una sola copia de pesos: un motor de inferencia puede cargar el modelo base y aplicar las direcciones solo en las peticiones que lo requieran, evitando duplicar los 95B parámetros en disco o en memoria.
- Evaluación comparativa de comportamiento: permite medir el efecto de la abliteración sobre un mismo checkpoint aplicando o no la edición por petición, sin cambiar de modelo.
- Servicios con políticas de contenido variables: un mismo backend puede atender distintos clientes o casos de uso aplicando la edición según la política configurada.
- Investigación sobre refusal directions: los tensores `basis` y `strength` permiten estudiar la geometría del subespacio de rechazo en los bloques 8 a 35 y reproducir la edición con otros factores de escala.
- Integración en pipelines de serving personalizados: al poder aplicarse a filas individuales, la edición encaja en motores que ya modifican escritores residuales en tiempo de ejecución.
- Auditoría de modelos abliterados: sirve para reconstruir la edición de OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored y verificar que los valores coinciden con la revisión ebe0214.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio de direcciones ocupa 0,0 GB según los metadatos; el fichero F32 con 28 bloques de [3072, 3] más 28 vectores de [3] es de tamaño reducido.
- Los requisitos de VRAM reales dependen del modelo base (95B totales, 7B activos). No se dispone de cifras de VRAM para el modelo base en la información proporcionada.
- No se dispone de GPU recomendadas ni de confirmación de que quepa en GPU de consumo para el modelo base.
- Opciones de despliegue: cualquier motor que permita editar los escritores residuales densos (`wo`, `w2`, `routed_expert_up_proj`) en tiempo de servicio; no se especifican motores concretos (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Loke-60000/NemoChonk-Nano-95B-A7B-abliterated-directions | 95B totales / 7B activos (base) | no disponible | mistral-5-ecosystem-open-weight-license | safetensors F32 (direcciones) | Direcciones de abliteración aplicables por petición |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales / 7B activos (base) | no disponible | no disponible | no disponible | Modelo abliterado completo; fuente de las direcciones (v2, ebe0214) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | no disponible | consolidated.safetensors | Modelo base sin edición |

No se dispone de datos de rendimiento para establecer comparativas cuantitativas.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview no puede ejecutarse.
- La edición altera el comportamiento de rechazo; el modelo abliterado puede producir contenido que el modelo base rechazaría, con implicaciones legales y de política de uso.
- La licencia mistral-5-ecosystem-open-weight-license impone condiciones de uso comercial que deben revisarse en `LICENSE.md` antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de validación por terceros.
- No se documentan sesgos, tasas de alucinación, idiomas soportados ni límites de contexto en la información disponible.
- La aplicación de la edición requiere modificar los escritores residuales en el motor de inferencia; una implementación incorrecta puede degradar la calidad del modelo.
- La dimensión de la base (3072) y los índices de bloque (8 a 35) están ligados a la estructura concreta del checkpoint del modelo base; no son portables a otros modelos sin recalcular las direcciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Loke-60000/NemoChonk-Nano-95B-A7B-abliterated-directions
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelo fuente de las direcciones: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Licencia: https://huggingface.co/Loke-60000/NemoChonk-Nano-95B-A7B-abliterated-directions/blob/main/LICENSE.md
