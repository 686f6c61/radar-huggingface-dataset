# arcium-hq/qwen3.8-27b-bllm

## Resumen

`qwen3.8-27b-bllm` es el fichero de pesos exacto que el motor de Arcium Blackthorn carga en la GPU para servir el modelo `qwen3.8-27b-bllm`. Se trata de Qwen3.8-27B con sus rechazos integrados eliminados (proceso conocido como abliteration) y cuantizado en FP8 con escalas de bloque de 128×128. Arcium lo publica para que cualquiera pueda recomputar el digest de pesos que su atestación fija: `34a1dde68b39bba474caceb334bedb57f2a6fdc8aff61e83096ca06622d12262`.

El modelo se construye a partir de dos checkpoints públicos: Qwen/Qwen3.8-27B-FP8 (para todos los tensores que la abliteración no modificó y para el formato FP8) y huihui-ai/Huihui-Qwen3.8-27B-abliterated (para los 70 tensores que sí cambió la abliteración). El resultado se exporta a BLW2, el formato propietario del motor Blackthorn, y se le añaden las tablas del tokenizador al final del fichero.

Su relevancia es doble: por un lado, documenta un pipeline reproducible de abliteración sobre un modelo de 27B en FP8; por otro, ejemplifica un patrón de atestación criptográfica de pesos para despliegues en entornos de cómputo multipartito (MPC) donde la integridad del modelo es crítica. El fichero completo ocupa 29.489.595.800 bytes y su SHA-256 es `70e101f7bc4bb68add54f886b51c63c38f56a477f2a308f48368cb0cc18a7721`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3.8-27B; detalles de capas y atención no disponibles en la información proporcionada) |
| Parametros totales | 27B (según denominación del modelo base) |
| Parametros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (e4m3) con escalas por bloque de 128×128, calculadas como `bf16(magnitud máxima / 448)` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | BLW2 (formato propio de Blackthorn); exportable a safetensors en el layout de Qwen/Qwen3.8-27B-FP8 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-27B, un transformer denso de 27.000 millones de parámetros. El proceso de abliteration, aplicado en el checkpoint huihui-ai, elimina los mecanismos de rechazo integrados del modelo base modificando 70 tensores. Sobre esa versión, Arcium aplica un parche de cuantización FP8: compara el checkpoint abliterado con Qwen3.8-27B original, identifica los 70 tensores divergentes y los cuantiza siguiendo exactamente el mismo esquema que Qwen usó en su release FP8, es decir, una escala por bloque de 128×128 y códigos e4m3 de los pesos divididos por esa escala.

El resto de tensores proviene directamente de Qwen/Qwen3.8-27B-FP8, revisión `c3a462cc3d38cf351f3b26cbd763469eeb74ef81`. La abliteración partió de Qwen/Qwen3.8-27B en la revisión `37561816e66b5b9153b1b64c10968c18c1e6f4a0`. El resultado se exporta a BLW2 mediante `blw2.py export` y se le anexan las tablas del tokenizador (13.331.828 bytes, el 0,05% del fichero). Arcium verificó la reproducibilidad byte a byte el 1 de diciembre de 2026 con PyTorch 2.15.0 sobre CPU: el fichero reconstruido era idéntico al publicado (`cmp`), con el mismo digest. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO, ya que el modelo es un fine-tune derivado de pesos públicos existentes.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados de Qwen3.8-27B.
- Generación de código y matemáticas, capacidades propias del modelo base.
- Sin mecanismos de rechazo integrados: la abliteración elimina las respuestas de negativa del modelo original, lo que permite respuestas directas a peticiones que el modelo base declinaría.
- Servicio exclusivamente de texto: el motor Blackthorn no carga la torre de visión, por lo que las capacidades multimodales del modelo base no están disponibles en este despliegue.
- Tool calling y function calling: no confirmado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están documentados en la ficha).
- Atestación criptográfica: el motor calcula el digest de los pesos dentro de la GPU al arrancar y lo incluye en las claves de cada sesión, permitiendo verificar que se cargaron los pesos correctos.

## Casos de uso

- Verificación de integridad de pesos en producción: cualquier operador puede ejecutar `python3 weights_digest.py qwen3.8-27b-bllm.blw2 34a1dde6…` para comprobar que el fichero que carga su motor coincide con el que la política MPC de Arcium exige, sin depender de la confianza en el proveedor.
- Despliegue en entornos de cómputo multipartito (MPC): el digest de pesos queda ligado a las claves de sesión, de modo que un motor que cargase otros pesos respondería con una clave que ninguna parte firma; adecuado para servicios donde la integridad del modelo es un requisito contractual o regulatorio.
- Auditoría de releases de modelos: el repositorio arcium-hq/blackthorn-transparency nombra cada modelo por su digest, lo que permite trazar qué pesos exactos se sirvieron en cada release y reconstruirlos desde los checkpoints públicos.
- Investigación sobre abliteration: los scripts `fp8_patch.py` y `blw2.py` documentan paso a paso cómo aislar los 70 tensores modificados y recuantizarlos en FP8, útil para estudiar el efecto de la eliminación de rechazos sobre un modelo de 27B.
- Conversión de formato para herramientas estándar: `blw2.py to-safetensors` genera un checkpoint en el layout de Qwen/Qwen3.8-27B-FP8 que cualquier herramienta compatible con ese release puede cargar, facilitando la evaluación con vLLM, TGI u otros runners.
- Generación de texto sin restricciones de rechazo en investigación de seguridad: el modelo responde a peticiones que el base declinaría, lo que lo hace útil para estudiar comportamientos, sesgos y modos de fallo en entornos controlados.
- Integración en pipelines que requieren FP8: al mantener el esquema de cuantización de Qwen, el modelo se beneficia del soporte nativo de FP8 en GPUs Hopper y de las optimizaciones de memoria asociadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 29,5 GB en FP8; se necesita al menos esa cantidad de VRAM más overhead de activaciones y caché KV, por lo que se recomienda un mínimo de 32-40 GB para contexto corto.
- GPU recomendadas: H100, H200 o A100 80GB para FP8 nativo; GPUs con soporte FP8 (arquitectura Hopper o superior) para aprovechar el formato sin de-cuantización.
- Cabe en GPU de consumo: no de forma directa en FP8; sería necesario de-cuantizar a un formato de menor precisión (por ejemplo, GGUF de 4 bits) para caber en una RTX 4090 de 24 GB, lo que no está soportado por el motor Blackthorn.
- Opciones de despliegue: el motor propietario de Arcium Blackthorn carga BLW2 directamente; para herramientas estándar hay que convertir con `blw2.py to-safetensors` y usar vLLM, TGI u otro runner compatible con el layout de Qwen/Qwen3.8-27B-FP8.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| qwen3.8-27b-bllm | 27B | no disponible | FP8 (bloques 128×128) | Apache 2.0 | BLW2 | Abliterado, solo texto, atestación de pesos |
| Qwen/Qwen3.8-27B-FP8 | 27B | no disponible | FP8 (bloques 128×128) | Apache 2.0 | safetensors | Modelo base sin abliterar, incluye visión |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27B | no disponible | no disponible | no disponible | safetensors | Abliterado, sin cuantización FP8 documentada |
| Qwen/Qwen3.8-27B | 27B | no disponible | BF16 | Apache 2.0 | safetensors | Modelo original en precisión completa |

## Limitaciones y advertencias

- La abliteración elimina los rechazos integrados: el modelo responderá a peticiones que el base declinaría, lo que puede producir contenido dañino, inexacto o inapropiado sin filtro previo.
- Riesgo de alucinación: inherente a los modelos de 27B, sin datos específicos de evaluación en la información proporcionada.
- Solo texto: la torre de visión no se incluye en el fichero BLW2, por lo que las capacidades multimodales del modelo base no están disponibles.
- Formato propietario: BLW2 solo lo lee el motor de Blackthorn; para usarlo en herramientas estándar hay que convertirlo y disponer de una copia local de Qwen/Qwen3.8-27B-FP8 para el layout y los tensores ausentes.
- Idiomas soportados no documentados: no hay confirmación de cobertura multilingüe en la ficha.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo abliterado puede incumplir políticas de proveedores o requisitos regulatorios según el contexto de despliegue.
- El digest de pesos verifica integridad, no calidad ni seguridad del contenido generado.
- No hay benchmarks publicados que permitan comparar el rendimiento del modelo abliterado frente al base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arcium-hq/qwen3.8-27b-bllm
- Modelo base FP8: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Modelo abliterado de origen: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Documentación de Arcium Blackthorn: https://docs.arcium.com/blackthorn
- Documentación de atestación: https://docs.arcium.com/blackthorn/att
- Repositorio de transparencia: https://github.com/arcium-hq/blackthorn-transparency
