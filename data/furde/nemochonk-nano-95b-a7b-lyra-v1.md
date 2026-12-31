# furde/NemoChonk-Nano-95B-A7B-Lyra-v1

## Resumen

NemoChonk-Nano-95B-A7B-Lyra-v1 es un modelo derivado mediante fusión comunitaria (merge + LoRA) de Mistral 5 Nano Preview, un modelo de arquitectura Mixture of Experts (MoE) con 95.000 millones de parámetros totales y 7.000 millones activos por token. Lo desarrolla el usuario `furde` en Hugging Face, no Mistral AI, y combina el checkpoint base con dos adaptadores externos (Epigon Delphinus Alpha y Spellbreak), ambos con coeficiente 1.0. Se distribuye para tareas de imagen-texto a texto (`image-text-to-text`) y requiere la librería Basalt para su uso.

Su relevancia es acotada: no es un lanzamiento oficial ni declara mejoras de capacidad general o seguridad, sino que existe para reproducir exactamente el artefacto resultante de una fusión concreta. La ventana de contexto, los idiomas soportados y los datos de entrenamiento originales no están documentados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) derivada de Mistral 5 Nano Preview, pipeline `image-text-to-text` |
| Parametros totales | 95B (aproximado, según nomenclatura 95B-A7B) |
| Parametros activos | 7B (según nomenclatura A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (payload de expertos en formato nativo cuantizado) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia `other` con LICENSE.md propio) |
| Formato de pesos | safetensors en 4 shards; empaquetado compilado Basalt no incluido (generable con el conversor oficial) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/NemoChonk-Nano-95B-A7B-Preview` (revisión `001e8a39c5a0559a4da5683056bcc5547f0a2a18`) y aplica dos adaptadores externos mediante fusión: `Epigon Delphinus Alpha` (RPG-GameMaster LoRA no censurada) y `Spellbreak` (versión uncensored del preview), ambos con coeficiente externo 1.0. Las actualizaciones de los adaptadores se acumularon en FP64 y se redondearon una sola vez a BF16; los tensores no modificados mantienen su representación original y los payloads de expertos cuantizados conservan su formato nativo (MXFP4).

No se incluyen datasets de entrenamiento ni transcripciones de evaluación privadas en el release. La model card tampoco detalla el número de tokens de entrenamiento, composición del dataset ni si el modelo base empleó RLHF o DPO. La innovación técnica principal del release es la trazabilidad criptográfica de la reconstrucción: `SHA256SUMS`, `reconstruction.json` y `tensor-sha256.json` permiten verificar cada tensor y regenerar el pack Basalt con un SHA256 histórico concreto (`2f16ac41368e8d4b7b67571e6b8157f00afcc89a238c9d97bec4b2fb40e87b4b`, 59.214.119.816 bytes) usando el conversor Basalt en una revisión fija (`ca90d593a5707d5a7b169593dee405d876177d04`).

## Capacidades

- Generación de texto y razonamiento sobre entradas mixtas de imagen y texto (pipeline `image-text-to-text`).
- Procesamiento de imágenes en entrada, dado el pipeline tag asignado al modelo.
- Preserva la estructura del checkpoint base Mistral 5 Nano Preview, incluyendo su ruta de atención y decodificación (detalles no documentados).
- No consta soporte explícito de tool calling o function calling en la información disponible.
- No consta soporte explícito de agentes multi-paso en la información disponible.
- Idiomas y cobertura multilingüe: no disponible.
- El ajuste con adaptadores RPG-GameMaster y uncensored sugiere un comportamiento menos restrictivo en contenido, aunque no se documenta formalmente.

## Casos de uso

- Generación narrativa de rol y Game Mastering: los adaptadores Epigon Delphinus Alpha (RPG-GameMaster) y Spellbreak están orientados a este tipo de contenido, por lo que el modelo puede usarse para dirigir partidas con descripciones textuales y entradas multimodales.
- Investigación sobre fusión de adaptadores: los ficheros `reconstruction.json` y `tensor-sha256.json` permiten validar metodologías de merge en FP64 con redondeo único a BF16 sobre modelos MoE de gran escala.
- Reproducibilidad de artefactos de investigación: la publicación del SHA256 del pack Basalt y del conversor pinneado permite replicar el mismo artefacto de despliegue byte a byte.
- Evaluación de cuantización MXFP4 en MoE: dado que los expertos mantienen su formato nativo cuantizado, es útil para estudiar el impacto de MXFP4 en modelos de 95B con 7B activos.
- Análisis de entradas imagen-texto en tareas internas de investigación: el pipeline permite alimentar imágenes con texto a un modelo MoE grande para estudio comparativo.
- Benchmark de eficiencia de routing MoE: con 7B activos por token sobre 95B totales, el modelo sirve como referencia para medir eficiencia de inferencia con expertos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 95B totales en pesos MXFP4 y BF16 mixtos y un repositorio de 63,3 GB, la carga completa exige del orden de 64-70 GB de VRAM en reposo para inferencia en BF16/MXFP4 sin cuantización adicional.
- GPU recomendadas: H100 80 GB, A100 80 GB o configuraciones multi-GPU (por ejemplo, 2x A100 40 GB o 2x RTX 4090 con sharding).
- Consumer GPU: no cabe en una sola GPU de 24 GB (RTX 4090, RTX 5090) sin cuantización agresiva adicional; requiere multi-GPU o cuantización por debajo de ~4 bits si existe soporte.
- Opciones de despliegue: el modelo requiere la librería Basalt y el conversor oficial; no consta soporte documentado de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Lyra-v1 (este) | 95B / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | HF, requiere Basalt |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B / 7B activos | no disponible | licencia de Mistral 5 | HF |
| NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-LoRA (adaptador) | adaptador sobre base | no disponible | no disponible | HF |

La comparativa se limita al ecosistema inmediato porque la información proporcionada no incluye modelos equivalentes fuera de la familia Mistral 5 Nano.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Mistral AI; los autores del repo son comunitarios y el propio aviso declara que el release no afirma mejoras de capacidad general ni de seguridad.
- Los adaptadores integrados incluyen versiones uncensored y RPG-GameMaster, por lo que puede heredar sesgos y comportamientos menos alineados que el base; no se ha evaluado formalmente.
- Riesgo de alucinación: no documentado; al ser un merge sin benchmarks publicados, debe evaluarse empíricamente.
- Contexto e idiomas no disponibles: no hay datos sobre la ventana real ni cobertura lingüística; asumir valores del base sin confirmar es arriesgado.
- Licencia: `mistral-5-ecosystem-open-weight-license` con condiciones adicionales de los adaptadores originales; es imprescindible revisar LICENSE.md y las licencias upstream antes de uso comercial.
- El pack Basalt compilado no está en el repo: es necesario regenerarlo con el conversor en la revisión exacta o el SHA256 no coincidirá.
- Las comprobaciones de conversión no constituyen certificación de seguridad ni de capacidad; no existen datasets de entrenamiento ni transcripciones de evaluación públicas.
- Tamaño y dependencia de librería Basalt: el despliegue en producción-ofertado por frameworks estándar no está verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/furde/NemoChonk-Nano-95B-A7B-Lyra-v1
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Revisión del base usada: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/001e8a39c5a0559a4da5683056bcc5547f0a2a18
- Adaptador Epigon Delphinus Alpha: https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-LoRA/tree/1f28240e4d98609dd6cbf0118395a12ed0f8fb67
- Adaptador Spellbreak: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored/tree/be556df096cb40e32a5fe1565684a54d6e235477
- Conversor Basalt (revisión fijada): https://github.com/jesdga95/basalt/tree/ca90d593a5707d5a7b169593dee405d876177d04
- Ficheros de verificación en el repo: SHA256SUMS, reconstruction.json, tensor-sha256.json y LICENSE.md (en el directorio raíz del modelo)
