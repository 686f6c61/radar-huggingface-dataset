# blaschkelabs/DeepSeek-V4.1-Flash-1214-Abliterated-LoRA

## Resumen

DeepSeek-V4.1-Flash-1214-Abliterated-LoRA es un adaptador LoRA de rango 2 publicado por blaschkelabs que aplica una edición de eliminación de rechazos ("abliteration") sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 (revisión `1589ebaa`). El adaptador no es un modelo completo: pesa 6,6 MB en 160 tensores float32 y se sirve junto a los pesos originales, lo que permite activar y desactivar la edición dentro de un mismo proceso de inferencia.

La edición consiste en una proyección ortogonal de rango 2 sobre dos direcciones de rechazo (W' = W − 2,0 · B Bᵀ W), aplicada a los 40 bloques del modelo en los módulos de salida de atención (`attn.wo_b`) y de expertos compartidos (`ffn.shared_experts.w2`). Los expertos enrutados no se modifican. El adaptador se distribuye en formato PEFT estándar (safetensors) con una licencia MIT, e incluye un plugin de vLLM que añade soporte LoRA a la clase del modelo, ausente en vLLM v0.31.0.

Su relevancia es doble: por un lado, ofrece una alternativa ligera (6,6 MB frente a los ~510 GB del repositorio principal ya editado en FP8) para servir el modelo con la edición desactivada por defecto y activarla por petición; por otro, evita el redondeo a FP8 de la propia edición, que se añade a plena precisión en tiempo de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 2 sobre un modelo MoE (deepseek_v4); el adaptador en sí es una edición de rango 2 |
| Parametros totales | No disponible para el adaptador (160 tensores float32, 6,6 MB); los del modelo base no se detallan en la información proporcionada |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base se distribuye en FP8 según la model card |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (formato PEFT LoRA: `adapter_config.json` + `adapter_model.safetensors`); existe versión GGUF en otro repositorio |

## Arquitectura y entrenamiento

El adaptador no se entrena: se construye de forma determinista a partir de los pesos del modelo base. La edición es W' = W − 2,0 · B Bᵀ W, donde B (5120 × 2 por capa) es una base ortonormal de dos direcciones de rechazo. Como la modificación tiene rango 2, un LoRA de rango 2 la representa exactamente: `lora_B = B` y `lora_A = −2,0 · Bᵀ W`, con W dequantizado de FP8 a float32, `r = 2` y `lora_alpha = 2` (escala 1).

La edición cubre las 40 capas del modelo en dos módulos: `attn.wo_b` (salida de atención) y `ffn.shared_experts.w2` (salida de los expertos compartidos, mapeado a `down_proj` en vLLM). Los expertos enrutados quedan intactos y no requieren adaptador. El archivo tiene 160 tensores float32 con sha256 `d94a12acd6948bc72d89489a8d8e905791de847d5ba1800d3fbdf63aaa2c5a05`.

La diferencia respecto al repositorio principal (que almacena los pesos editados en FP8) es que este adaptador suma la edición a los pesos FP8 originales a plena precisión durante la ejecución, sin redondearla a FP8. La edición modifica los pesos en torno a un 4 % de su tamaño; el redondeo FP8 de los pesos editados es aproximadamente la mitad de la edición, pero casi todo queda fuera de las dos direcciones de rechazo. A lo largo de esas direcciones, ambos repositorios difieren como máximo en un 16 % de la edición en cualquier tensor.

## Capacidades

- Eliminación de rechazos ("abliteration") sobre el modelo base, activable y desactivable por petición en un mismo proceso de vLLM.
- Servido simultáneo del modelo base sin editar y del modelo editado mediante el nombre de modelo `abliterated`.
- Compatibilidad con el formato PEFT LoRA estándar, con pesos `lora_A` / `lora_B` y nombres de módulo propios del checkpoint.
- Plugin de vLLM incluido que re-registra la clase del modelo con soporte LoRA (vLLM v0.31.0 rechaza `--enable-lora` para este modelo sin el plugin).
- Versión GGUF del adaptador para llama.cpp, probada sobre un GGUF cuantizado 1214.
- El resto de capacidades (generación, razonamiento, código, tool calling, multilingüismo) depende íntegramente del modelo base y no se detalla en la información proporcionada.

## Casos de uso

- Investigación sobre seguridad y alineación: comparar el comportamiento del modelo con y sin la edición en el mismo motor de inferencia, enviando peticiones a `abliterated` o al nombre base, para medir el efecto de las direcciones de rechazo sobre las respuestas.
- Evaluación de robustez de filtros de contenido: servir ambos modelos desde un único proceso y someterlos al mismo conjunto de prompts para calibrar clasificadores o guardarraíles externos.
- Despliegue con conmutación por petición: entornos que necesitan el modelo sin editar por defecto y la variante sin rechazos solo para casos concretos, sin cargar dos modelos de ~510 GB.
- Ahorro de almacenamiento y ancho de banda: distribuir la variante editada como 6,6 MB adicionales sobre los pesos originales, frente a los ~510 GB del repositorio principal ya editado.
- Servido con vLLM en clústeres multi-GPU: con paralelismo de tensores 4 sobre 4×B300 (configuración probada), usando `--lora-target-modules wo_b down_proj` y el plugin incluido.
- Inferencia local con llama.cpp: aplicar el adaptador en formato GGUF sobre una cuantización 1214 para equipos con recursos limitados.
- Integración en pipelines PEFT personalizados: al usar nombres de módulo del checkpoint y pesos estándar, puede cargarse en frameworks distintos de vLLM, aunque el autor no los ha probado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que no se repitió la evaluación completa con el adaptador y remite a la model card del repositorio principal para los resultados del método. Como verificación solo se describe la comparación de pesos frente al repositorio principal: la edición supone ~4 % del tamaño de los pesos editados, el redondeo FP8 ~la mitad de la edición, y la diferencia máxima a lo largo de las direcciones de rechazo es del 16 % de la edición por tensor.

## Requisitos de hardware

- VRAM: no disponible de forma explícita; el modelo base ocupa ~510 GB en FP8 y el adaptador añade 6,6 MB.
- Configuración probada: 4×B300 con paralelismo de tensores 4 en vLLM v0.31.0 (`vllm/vllm-openai:v0.31.0`).
- Paralelismo de tensores obligatorio de 2 o más y sin paralelismo de secuencia: con TP=1 o con sequence parallelism, vLLM fusiona el experto compartido (y `wo_b` en el segundo caso) en kernels que omiten el LoRA. El plugin desactiva la fusión del experto compartido fijando `VLLM_DISABLE_DSV4_MEGAMOE_SHARED_EXPERT_FUSION=1`.
- No cabe en GPU de consumo: los ~510 GB del modelo base en FP8 exceden cualquier tarjeta individual; la ruta para hardware limitado es la versión GGUF con llama.cpp.
- Despliegue: vLLM con el plugin incluido (`pip install --no-deps ./dsv41-lora/vllm_plugin`) y llama.cpp mediante el adaptador GGUF. Otros frameworks no se han probado.
- Latencia y throughput: no medidos. La model card advierte de que con `--enable-lora` vLLM ejecuta los expertos enrutados con el kernel Marlin en lugar de FlashInfer, lo que puede cambiar la velocidad; para el máximo rendimiento recomienda el repositorio principal.

## Comparativa con modelos similares

| Modelo | Formato | Tamano de descarga | Edicion conmutable | Pesos evaluados exactos | Licencia |
|---|---|---|---|---|---|
| Este LoRA | PEFT LoRA (safetensors) | 6,6 MB + pesos originales | Si | No, muy proximo (difiere hasta 16 % de la edicion en las direcciones de rechazo) | MIT |
| DeepSeek-V4.1-Flash-1214-Abliterated (repositorio principal) | Pesos completos en FP8 | ~510 GB | No | Si, byte a byte | No disponible en la informacion proporcionada |
| DeepSeek-V4.1-Flash-1214-Abliterated-LoRA-GGUF | GGUF | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | Pesos originales | No disponible | No aplica (sin edicion) | No aplica | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere descargar los pesos originales de deepseek-ai/DeepSeek-V4.1-Flash-1214 (revisión `1589ebaa`) y no funciona por sí solo.
- No es idéntico al repositorio principal evaluado: la edición se aplica a plena precisión sin el redondeo FP8, con diferencias de hasta el 16 % de la edición en las direcciones de rechazo. Para reproducir exactamente los pesos evaluados hay que usar el repositorio principal.
- El autor no ha repetido la evaluación completa con el adaptador; los resultados publicados corresponden al repositorio principal.
- `--lora-target-modules wo_b down_proj` es obligatorio en vLLM: sin él, vLLM envuelve también los expertos enrutados en su capa LoRA de MoE y el arranque falla.
- TP=1 o sequence parallelism desactivan silenciosamente el LoRA en los kernels fusionados; hay que usar TP≥2 sin sequence parallelism.
- Con `--enable-lora`, vLLM cambia el kernel de los expertos enrutados (Marlin en lugar de FlashInfer), por lo que las salidas difieren ligeramente y la velocidad puede cambiar; no se ha medido.
- Solo se ha probado en vLLM v0.31.0; otros frameworks no están verificados aunque el formato sea PEFT estándar.
- La licencia MIT del adaptador no exime de cumplir la licencia del modelo base, que no se detalla en la información proporcionada.
- Al eliminar los rechazos, el modelo puede producir contenido que el modelo base rechazaría; los sesgos y riesgos de alucinación del modelo base siguen presentes y no se documentan en esta ficha.
- Idiomas y longitud de contexto no disponibles en la información proporcionada.
- El repositorio no registra descargas ni likes en el momento de la consulta y el tamaño del repositorio aparece como 0,0 GB, coherente con un adaptador diminuto.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/blaschkelabs/DeepSeek-V4.1-Flash-1214-Abliterated-LoRA
- Modelo principal editado: https://huggingface.co/blaschkelabs/DeepSeek-V4.1-Flash-1214-Abliterated
- Versión GGUF para llama.cpp: https://huggingface.co/blaschkelabs/DeepSeek-V4.1-Flash-1214-Abliterated-LoRA-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
