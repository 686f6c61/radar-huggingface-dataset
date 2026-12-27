# hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-045

## Resumen

Checkpoint de ajuste fino de Qwen/Qwen3-4B-Instruct-2507 publicado por el usuario hyunlp-evateam3 dentro de una campana experimental denominada `261018_medicine_static_pilot_seed42`. El identificador del repositorio (20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-045) indica un experimento de razonamiento medico (`rar-medicine`) en modo estatico, con normalizacion a 6400, implementacion en veRL y semilla 42, en el paso de entrenamiento 45.

Se trata de un modelo de 4.022.468.096 parametros (unos 4.020 millones) en punto flotante BrainFloat16, con arquitectura transformer derivada de Qwen3 y licencia Apache 2.0. El repositorio no incluye una model card descriptiva con hiperparametros, datos de entrenamiento ni evaluacion; toda la informacion disponible en el Hub son metadatos, el modelo base y una breve nota sobre la verificacion de la exportacion mediante SHA256 y el contenido de la carpeta `original_checkpoint/` en formato nativo veRL/FSDP. No se han publicado resultados de benchmarks.

El interes de esta ficha es principalmente practico para quien necesite integrar o auditar el checkpoint: saber de que base parte, en que formato se exporta y que advertencias hay que tener en cuenta antes de desplegarlo. El uso de `Qwen/Qwen3-4B-Instruct-2507` como base confiere a la variante un perfil de contexto largo y soporte multilingue, aunque el propio checkpoint no documenta cuantas de esas capacidades han sobrevivido al ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3) |
| Parametros totales | 4.022.468.096 (BF16) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen3-4B-Instruct-2507 hereda el contexto documentado por Qwen |
| Tipos de cuantizacion | no se publican cuantizaciones; el checkpoint raiz se exporta en BF16 (safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, BF16); checkpoint nativo veRL/FSDP en `original_checkpoint/` |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 (ajuste fino, `finetune`) |
| Tamano del repositorio | 25,7 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint instruct de Qwen3-4B-Instruct-2507. La arquitectura subyacente es un transformer denso de unos 4.020 millones de parametros; los archivos exportados en la raiz del repositorio se almacenan en BF16 dentro del formato safetensors compatible con la libreria `transformers`. No hay informacion publicada sobre numero de capas, dimensiones de atencion, uso de atencion deslizante o cualquier variante hibrida, de modo que esas especificaciones deben consultarse en la documentacion del modelo base.

El entrenamiento tiene lugar en un framework veRL con backend FSDP, segun la propia model card (`impl-verl`). El sufijo del identificador sugiere un paradigma estatico (`static`) con normalizacion a 6400 y un experimento de razonamiento (`rar-medicine`) ejecutado con semilla 42. El conjunto de datos, el numero de tokens vistos, la firma de la funcion de recompensa o la posible componente RLHR/RLV cerrado no estan documentados en el Hub. El proceso de exportacion indica que se recalcularon los SHA256 de todos los ficheros remotos antes de eliminar el checkpoint local, lo que sugiere un flujo de publicacion con verificacion de integridad. No hay evidencia publica de que el modelo se haya entrenado con etiquetas think visibles; el identificador del repositorio no las menciona.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Es inferible que conserve capacidades generales del modelo base Qwen3-4B-Instruct-2507 (razonamiento, codigo, matematicas y multilingue), pero no hay evaluacion publicada que lo acredite.
- Modo de razonamiento precargado (etiquetas think) si el modelo base lo trae: no verificable en el checkpoint.
- Tool calling / function calling: no documentado en la model card; se recomienda comprobarlo empíricamente.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades de vision o audio: no disponibles (el tag no incluye `multimodal`).
- Capacidad adicional relevante: el identificador sugiere un alineamiento especifico hacia dominio medico, pero la afirmacion no esta respaldada por documentacion.

## Casos de uso

- Evaluacion de investigacion del paradigma RAR en medicina: el checkpoint se publica como paso intermedio (step 45) de un piloto, por lo que el uso natural es la reproducion del experimento `261018_medicine_static_pilot_seed42`, no el despliegue en produccion.
- Comparacion de pasos dentro de una curva de entrenamiento: al existir los metadatos de paso y semilla, sirve para contrastar el efecto de la normalizacion a 6400 frente a pasos anteriores o posteriores.
- Extraccion de informacion clinica estructurada: si el ajuste ha especializado el modelo en notas medicas, se podria usar para convertir texto libre en campos estructurados; requiere validacion previa porque la model card no documenta la tarea.
- Kits de demostracion con `text-generation-inference` y endpoints compatibles: el modelo esta marcado como `endpoints_compatible` y `text-generation-inference`, por lo que puede servirse con la infraestructura estandar de HF.
- Base para un ajuste fino posterior en dominio sanitario: al estar bajo Apache 2.0 y exportado en safetensors, sirve como punto de partida para nuevos ciclos de SFT o post-entrenamiento en un dominio concreto.
- Analisis de sesgos y seguridad en modelos de medicina: permite auditar el comportamiento de un LLM de 4B especializado en medicina frente a prompts de riesgo clinico, con el precio de computo de una GPU consumer.
- Integracion en pipelines de investigacion sobre RL con recompensa verificable: la carpeta `original_checkpoint/` en formato veRL/FSDP permite reanudar el entrenamiento sin re-exportar a transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en BF16: unos 8-9 GB de VRAM solo para pesos (4.022 millones x 2 bytes) mas overhead de activaciones; con contexto largo y KV cache el consumo real puede subir a 12-16 GB.
- Cuantizacion a 8 bits: aproximadamente 4-5 GB para pesos; a 4 bits (GPTQ/AWQ/GGUF q4_0/q4_K_M): aproximadamente 2,5-3,5 GB.
- GPUs recomendadas: A100 40/80 GB, H100 SXM o L40S para uso concurrente y contexto largo; RTX 4090 24 GB y RTX 3090 24 GB validas para una unica peticion en BF16; RTX 4080/4070 Ti Super 16 GB admiten BF16 con contexto moderado o cuantizacion.
- Consumer GPU: un modelo de ~4B cabe sin problema incluso en GPUs de 8 GB si se cuantiza a 4 bits; en BF16 cabe en cualquier GPU de 12 GB o mas.
- Opciones de despliegue: transformers, text-generation-inference (el modelo esta marcado con ese tag), vLLM, llama.cpp y Ollama si se convierte a GGUF; el checkpoint nativo permite reanudar entrenamiento con veRL.
- Latencia y throughput: no disponibles (no se publican mediciones en la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-045 | 4.022 millones (BF16) | no disponible en la model card | sin benchmarks | Apache 2.0 | Hub HF, safetensors |
| Qwen/Qwen3-4B-Instruct-2507 | ~4.020 millones | documentado por el autor (contexto largo) | benchmarks de Qwen3-4B publicados por Qwen | Apache 2.0 | Hub HF, safetensors |
| Qwen/Qwen3-4B (base sin tener) | ~4.020 millones | documentado por el autor | benchmarks de Qwen3-4B | Apache 2.0 | Hub HF |
| Otros fine-tunes de Qwen3-4B en medicina | variable | variable | habitualmente sin publicar | variable (Apache 2.0 en la familia) | Hub HF |

## Limitaciones y advertencias

- Es un checkpoint intermedio (step 45) de un piloto y no esta documentado como modelo final; no se debe asumir la calidad de la version ya terminada.
- La model card no describe datos de entrenamiento, proceso de datos medicos, validacion clinica ni filtrados de seguridad; el riesgo de alucinacion medica es elevado y no se conoce el grado.
- No hay evaluacion de sesgos, idioma ni robustez frente a prompt injection; los idiomas soportados figuran como "no disponibles".
- No consta si conserva el comportamiento instruct redundante del modelo base tras el ajuste fino con veRL; conviene verificar las etiquetas think y el formato de chat.
- Uso clinico: no hay autorizacion, revision regulatoria ni datos de validacion; este checkpoint no debe usarse en decisiones medicas.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero la responsabilidad sobre el contenido generado y los datos de entrenamiento es del usuario.
- El repositorio pesa 25,7 GB; en la raiz solo estan los safetensors BF16, y si se quiere reanudar con veRL hay que descargar tambien `original_checkpoint/`.
- La informacion de la model card procede de los metadatos y la nota de verificacion del autor; no hay paper asociado en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-045
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
