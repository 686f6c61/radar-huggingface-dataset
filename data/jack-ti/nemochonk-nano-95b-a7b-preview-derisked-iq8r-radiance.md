# jack-ti/NemoChonk-Nano-95B-A7B-Preview-Derisked-iq8r-radiance

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Derisked-iq8r-radiance es una cuantizacion en formato `.rad` del checkpoint derisked de Blackfrost-Research, que a su vez deriva de mistralai/NemoChonk-Nano-95B-A7B-Preview. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) multimodal con 95.000 millones de parametros totales y aproximadamente 7.000 millones activos por token (de ahi el sufijo A7B), con torre de vision Pixtral integrada y un cabezal MTP (multi-token prediction).

El autor, jack-ti, ha aplicado la receta de cuantizacion `w8a8_fwht128` mediante la herramienta Radiance v2.11.0 (plugin `mistrallarge5`, ABI 52). La cuantizacion afecta a 158 capas lineales densas del tronco y del cabezal MTP, mientras que los 57.344 expertos enrutados permanecen en su formato MXFP4 nativo y la torre de vision Pixtral y las normas/sesgos se mantienen en precision del checkpoint. El error relativo de Frobenius medio por regla es de aproximadamente el 0,69%.

Es relevante porque permite desplegar un MoE multimodal de 95B en hardware con menos VRAM (contenedor de 56,04 GiB) manteniendo los expertos en MXFP4, e incluye el tokenizador Tekken v15 y la plantilla de chat integrados en el contenedor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tronco denso + expertos enrutados MXFP4 + torre de vision Pixtral + cabezal MTP) |
| Parametros totales | 95B (segun el nombre del modelo) |
| Parametros activos | A7B (aproximadamente 7B activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8 con transformada FWHT128 (receta IQ8R); expertos enrutados en MXFP4 nativo; capas sensibles en bf16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (con terminos de Model-as-a-Service y licencia comercial en la seccion 2) |
| Formato de pesos | Contenedor Radiance `.rad` (56,04 GiB); no GGUF ni safetensors |
| Tamano del repositorio | 60,2 GB |
| Modelo base | Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked |
| Modelo original | mistralai/NemoChonk-Nano-95B-A7B-Preview (revision 9cd610c3f4de49ebdaed5ca745acee74757713d6) |
| Tokenizador | Tekken v15 (incluido en el contenedor y en `tokenizer/`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con 57.344 expertos enrutados que se conservan en MXFP4 nativo. El checkpoint incorpora una torre de vision Pixtral (multimodal) y un cabezal MTP (multi-token prediction) en `mtp.blk.72.*`, que permite decodificacion especulativa con prediccion de multiples tokens. El checkpoint derisked de Blackfrost-Research aplica una "bake" de banco de direcciones DWM que edita 68 pesos, manteniendo los tensores MTP y de vision identicos byte a byte al modelo original.

La cuantizacion aplicada por jack-ti usa el cuantizador `rtn` de Radiance con la regla `rtn codes=i8 group=256 scale=u8 scale2=bf16 block2=1x* transform=fwht128 clamp=sym rule=search`. Afecta a 158 pesos lineales densos: en el tronco (`blk.*`) a `gdp_in`, `gdp_out`, `attn_qkv`, `attn_output`, `attn_idx_wq_b`, `ffn_up`, `ffn_down`, `ffn_latent_in` y `ffn_up_shexp`; en el cabezal MTP (`mtp.blk.72.*`) a `attn_qkv`, `attn_output`, `attn_idx_wq_b`, `ffn_latent_in`, `ffn_up_shexp` y `ffn_down_shexp`. Se dejan deliberadamente en bf16 `attn_idx_wkw`, `ffn_latent_out`, `mtp.eh_proj`, todas las normas y sesgos, `glm_router` y los expertos enrutados. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Capacidades multimodales: torre de vision Pixtral integrada en el checkpoint base.
- Decodificacion especulativa mediante el cabezal MTP (multi-token prediction).
- Soporte de etiquetas think segun el ecosistema Mistral 5 (no verificado en la informacion disponible).
- MoE con 57.344 expertos enrutados, lo que permite un coste de inferencia por token cercano a un modelo de aproximadamente 7B activos.
- Capacidades de codigo, matematicas y tool calling: no confirmadas en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Despliegue de un MoE multimodal de 95B en un unico nodo con 64-80 GB de VRAM: el contenedor `.rad` ocupa 56,04 GiB, por lo que cabe en una A100 80GB o H100 80GB con margen para el contexto y el estado KV.
- Inferencia acelerada en GPUs AMD: el plugin `mistrallarge5` de Radiance y la etiqueta `amd` indican soporte para el ecosistema ROCm, util en entornos con MI250/MI300.
- Aplicaciones de vision-lenguaje en ingles: analisis de imagenes, extraccion de informacion de documentos y respuesta a preguntas visuales gracias a la torre Pixtral.
- Generacion de texto de alta calidad con coste reducido: el enrutamiento MoE activa solo aproximadamente 7B parametros por token, lo que reduce el coste computacional frente a un denso de 95B.
- Decodificacion especulativa en produccion: el cabezal MTP cuantizado con la misma regla que el tronco permite usar prediccion multi-token para aumentar el throughput de generacion.
- Evaluacion de tecnicas de cuantizacion W8A8 con FWHT128: util para investigadores que comparan recetas de cuantizacion sobre MoE multimodales (error relativo de Frobenius ~0,69% por regla).
- Integracion en pipelines de investigacion sobre derisking de modelos: el checkpoint base aplica una bake DWM que edita 68 pesos, lo que permite estudiar el impacto de dichas ediciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor `.rad` ocupa 56,04 GiB, por lo que se necesita al menos 64 GB de VRAM para cargar los pesos completos; con estado KV y margen de contexto, 80 GB es el objetivo recomendado.
- GPUs recomendadas: NVIDIA A100 80GB, H100 80GB; GPUs AMD con soporte ROCm (la etiqueta `amd` indica compatibilidad).
- Cabe en GPU de consumo: no en RTX 4090 (24 GB) ni en GPUs de 48 GB; requiere hardware de clase servidor.
- Opciones de despliegue: Radiance v2.11.0 con plugin `mistrallarge5` (ABI 52) es el runtime nativo del formato `.rad`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Derisked-iq8r-radiance | 95B | ~7B | no disponible | `.rad` (W8A8 FWHT128 + MXFP4) | Mistral 5 Ecosystem Open-Weight | Hugging Face, 0 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B | ~7B | no disponible | safetensors (presumible) | Mistral 5 Ecosystem Open-Weight | Hugging Face (upstream) |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked | 95B | ~7B | no disponible | safetensors (presumible) | Mistral 5 Ecosystem Open-Weight | Hugging Face |

La diferencia principal frente a los dos checkpoints base es el formato y la cuantizacion: esta version reduce el tamano a 56,04 GiB mediante W8A8 con FWHT128 sobre 158 capas lineales densas, manteniendo los expertos en MXFP4, y corrige un problema previo en el que el cabezal MTP quedaba en bf16 y el tronco en int8 rechazaba la carga (`RAD_E_DTYPE`).

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- El formato `.rad` requiere el runtime Radiance v2.11.0 con plugin `mistrallarge5` (ABI 52); no es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un modelo base sin datos de RLHF/DPO, el riesgo es relevante en produccion.
- La licencia Mistral 5 Ecosystem Open-Weight incluye terminos especificos de Model-as-a-Service y licencia comercial en la seccion 2; es obligatorio incluir el aviso de copyright y permiso en todas las copias o porciones sustanciales.
- El checkpoint derisked aplica una bake DWM que edita 68 pesos; no se documentan los efectos de esas ediciones sobre el rendimiento.
- La cuantizacion introduce un error relativo de Frobenius medio de aproximadamente el 0,69% por regla, lo que puede degradar tareas sensibles a precision.
- El modelo tiene 0 descargas y 0 likes en Hugging Face; no hay evidencia de uso en produccion ni validacion comunitaria.
- No se dispone de longitud de contexto, datos de entrenamiento ni benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/jack-ti/NemoChonk-Nano-95B-A7B-Preview-Derisked-iq8r-radiance
- Modelo base derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Modelo original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Repositorio Radiance: https://codeberg.org/StillDeadcode/radiance
- Licencia en el repo: https://huggingface.co/jack-ti/NemoChonk-Nano-95B-A7B-Derisked-iq8r-radiance/blob/main/LICENSE
