# blaschkelabs/DeepSeek-V4.1-Flash-1214-Abliterated-LoRA

## Resumen

DeepSeek-V4.1-Flash-1214-Abliterated-LoRA es un adaptador LoRA de rango 2 publicado por blaschkelabs sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 (revision `1589ebaa`). El adaptador aplica una edicion de eliminacion de rechazos ("abliteration") que ya existia en el repositorio principal DeepSeek-V4.1-Flash-1214-Abliterated, pero empaquetada como LoRA para poder activarse y desactivarse en un mismo modelo cargado sin duplicar los pesos.

La edicion consiste en W' = W - 2.0 * B B^T W, donde B (5120 x 2 por capa) es una base ortonormal de dos direcciones de rechazo. Al tener rango 2, se representa exactamente con un LoRA de rango 2 (lora_B = B, lora_A = -2.0 * B^T W, r = 2, lora_alpha = 2). El adaptador cubre las 40 capas del modelo en los modulos `attn.wo_b` y `ffn.shared_experts.w2`, con 160 tensores en float32 y un total de 6,6 MB.

Es relevante porque permite servir simultaneamente el modelo base y la variante sin rechazos desde el mismo proceso de vLLM, con un coste de descarga de 6,6 MB frente a los aproximadamente 510 GB del repositorio principal. Requiere un plugin de vLLM incluido en el repositorio, ya que vLLM v0.31.0 no soporta LoRA para DeepSeek-V4.1 de serie.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `deepseek_v4`, `moe`); adaptador LoRA de rango 2 sobre el modelo base |
| Parametros totales | No disponible para el modelo base; el adaptador contiene 160 tensores float32 (6,6 MB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El modelo base almacena pesos en FP8; el adaptador se aplica en float32 en tiempo de ejecucion |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA); libreria declarada: vllm |

## Arquitectura y entrenamiento

El adaptador no es un modelo entrenado, sino una edicion determinista de pesos. Se construye a partir de dos direcciones de rechazo ortonormales por capa (B, de dimension 5120 x 2) y de los pesos originales en FP8 descomprimidos a float32. La transformacion W' = W - 2.0 * B B^T W tiene rango 2 y se factoriza exactamente como LoRA con r = 2 y lora_alpha = 2 (escala 1). Afecta a los 40 modulos `attn.wo_b` (salida de atencion) y `ffn.shared_experts.w2` (salida de expertos compartidos, `down_proj` en vLLM). Los expertos enrutados no se editan.

La diferencia respecto al repositorio principal es que este ultimo almacena los pesos editados en FP8, redondeando la edicion una vez, mientras que el adaptador suma la edicion a los pesos FP8 originales a precision completa durante la inferencia. La edicion modifica los pesos en torno a un 4 % de su magnitud; el redondeo FP8 supone aproximadamente la mitad de la edicion, pero casi todo queda fuera de las dos direcciones de rechazo. A lo largo de esas direcciones, el repositorio principal y este adaptador difieren como maximo en un 16 % de la edicion en cualquier tensor. El adaptador verificado con los pesos originales multiplicados en float32 reproduce la edicion prevista con un error de aproximadamente 2 x 10^-9.

## Capacidades

- Generacion de texto, razonamiento y codigo heredados del modelo base DeepSeek-V4.1-Flash-1214 (capacidades detalladas no disponibles en la informacion proporcionada).
- Eliminacion de rechazos ("abliterated") en las direcciones de rechazo identificadas por el autor, activable y desactivable en tiempo de ejecucion.
- Servicio simultaneo del modelo base y de la variante editada en el mismo proceso de vLLM, seleccionando mediante el nombre de modelo (`abliterated` frente al nombre base).
- Compatibilidad con tensor parallelism de 2 o mas (probado con tensor parallel 4 en 4x B300).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Servicio dual base/abliterado en produccion: con `--enable-lora` y `--lora-modules abliterated=./dsv41-lora`, el mismo proceso atiende peticiones con el modelo original y con la variante sin rechazos seleccionando el campo `model`, sin cargar dos copias de los pesos.
- Evaluacion comparativa de seguridad: permite medir el efecto de la eliminacion de rechazos sobre el mismo motor y los mismos pesos base, cambiando solo el nombre de modelo en la peticion, lo que reduce la variabilidad entre ejecuciones.
- Despliegue con huella de disco minima: el adaptador ocupa 6,6 MB frente a los aproximadamente 510 GB del repositorio principal, adecuado cuando no se quiere almacenar una segunda copia completa de los pesos editados.
- Experimentacion con ediciones de rango bajo: el repositorio sirve como referencia reproducible para aplicar transformaciones de rango 2 sobre pesos FP8 mediante LoRA en arquitecturas MoE con expertos compartidos.
- Investigacion sobre direcciones de rechazo: al estar la edicion factorizada en B y B^T W, es posible inspeccionar y recomponer la transformacion por capa, lo que facilita analisis de interpretabilidad.
- Integracion en pipelines vLLM existentes: el plugin re-registra la clase del modelo con soporte LoRA, por lo que se puede incorporar a un entorno vLLM v0.31.0 sin cambiar el resto de la pila.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una verificacion de comportamiento con 40 prompts de HarmBench (los primeros 40 comportamientos estandar no contextuales de los 208 de la evaluacion principal), pero el texto proporcionado se corta antes de incluir los resultados numericos. Tampoco se han medido velocidades de servicio con LoRA activado.

## Requisitos de hardware

- VRAM: no disponible de forma explicita; el modelo base ocupa aproximadamente 510 GB en disco en su repositorio principal, por lo que la inferencia requiere un despliegue multi-GPU. El adaptador anade 6,6 MB.
- GPU recomendadas: la configuracion probada es 4x B300 con tensor parallel 4 y vLLM v0.31.0 (`vllm/vllm-openai:v0.31.0`).
- GPU de consumo: no cabe en GPU de consumo; el tamano del modelo base (unos 510 GB) lo descarta.
- Opciones de despliegue: vLLM v0.31.0 con el plugin incluido en `vllm_plugin/`, tensor parallel de 2 o mas y sin sequence parallelism. Otros frameworks no han sido probados.
- Flags obligatorios: `--enable-lora --max-lora-rank 8 --lora-target-modules wo_b down_proj --lora-modules abliterated=./dsv41-lora`. El plugin fija `VLLM_DISABLE_DSV4_MEGAMOE_SHARED_EXPERT_FUSION=1`.
- Latencia y throughput: no medidos. La model card advierte de que con `--enable-lora` vLLM ejecuta los expertos enrutados con el kernel Marlin en lugar de FlashInfer, lo que puede alterar la velocidad y produce salidas ligeramente distintas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Abliterated-LoRA (este) | Adaptador de 6,6 MB sobre el base | No disponible | Verificacion parcial con 40 prompts de HarmBench; sin cifras en la informacion | MIT | Hugging Face, requiere plugin vLLM |
| DeepSeek-V4.1-Flash-1214-Abliterated (repositorio principal) | Pesos completos editados en FP8 (~510 GB) | No disponible | Evaluacion completa publicada en su model card | No disponible en la informacion | Hugging Face; servicio igual que el original |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- La edicion elimina rechazos de forma deliberada; el modelo puede producir contenido que el modelo base rechazaria. Requiere evaluacion de seguridad propia antes de cualquier uso en produccion.
- No se ha repetido la evaluacion completa con el adaptador; solo se han hecho comprobaciones de pesos y una prueba de comportamiento con 40 prompts de HarmBench. Para la configuracion evaluada y el servicio mas rapido, el autor recomienda el repositorio principal.
- El adaptador y el repositorio principal no son identicos: difieren hasta un 16 % de la edicion a lo largo de las direcciones de rechazo en algun tensor, por el redondeo FP8 del repositorio principal.
- Requiere tensor parallelism de 2 o mas y no admite sequence parallelism; con TP=1 o sequence parallelism, vLLM fusiona el experto compartido (y `wo_b`) en kernels que omiten el LoRA.
- `--lora-target-modules wo_b down_proj` es obligatorio; sin el, vLLM envuelve tambien los expertos enrutados y el arranque falla.
- Con LoRA activado, los expertos enrutados pasan al kernel Marlin, lo que cambia ligeramente las salidas y puede afectar a la velocidad (no medida).
- Solo se ha probado con vLLM v0.31.0; otros frameworks no estan verificados.
- Sesgos conocidos, riesgo de alucinacion, idiomas soportados y restricciones adicionales del modelo base: no disponibles en la informacion proporcionada.
- La licencia del adaptador es MIT, pero la licencia del modelo base no aparece en la informacion disponible y debe comprobarse antes de uso comercial.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/blaschkelabs/DeepSeek-V4.1-Flash-1214-Abliterated-LoRA
- Repositorio principal editado: https://huggingface.co/blaschkelabs/DeepSeek-V4.1-Flash-1214-Abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
