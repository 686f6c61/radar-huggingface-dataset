# jack-ti/NemoChonk-Nano-95B-A7B-Derisked-iq8r-radiance

## Resumen

NemoChonk-Nano-95B-A7B-Derisked-iq8r-radiance es una conversión cuantizada en formato Radiance (`.rad`) del checkpoint derisked `Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked`, que a su vez deriva de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. El modelo original es un transformer multimodal de tipo Mixture-of-Experts (MoE) con 95.000 millones de parámetros totales y aproximadamente 7.000 millones activos por token, con una torre de visión Pixtral y un cabezal de predicción multi-token (MTP). La conversión la publica el usuario `jack-ti` mediante la herramienta `rad-convert` v2.11.0 de Radiance (plugin ABI 52), orientada al runtime Radiance con plugin `mistrallarge5`.

La relevancia de esta ficha radica en que se trata de una cuantización W8A8 con transformación FWHT128 (receta IQ8R), que reduce el contenedor a 56,04 GiB manteniendo los 57.344 expertos enrutados en su formato nativo MXFP4 y la torre de visión en precisión de checkpoint. El paquete corrige además un problema de conversiones anteriores de esta familia, en las que el cabezal MTP quedaba en bf16 y el tronco alimentado con int8 lo rechazaba en tiempo de declaración (`RAD_E_DTYPE`).

No obstante, el modelo tiene tracción nula en el momento de redactar esta ficha: 0 descargas, 0 likes y publicación el 19 de diciembre de 2026. Es un artefacto experimental de cuantización, no un modelo listo para producción sin validación previa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts multimodal con torre de visión Pixtral y cabezal MTP (predicción multi-token) |
| Parámetros totales | 95B (95.000 millones) |
| Parámetros activos | ~7B (A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | W8A8 con transformación FWHT128 (receta IQ8R: `rtn codes=i8 group=256 scale=u8 scale2=bf16 block2=1x* transform=fwht128 clamp=sym rule=search`); expertos enrutados en MXFP4 nativo; torre de visión y normas/sesgos en bf16 |
| Idiomas soportados | inglés (en) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (con términos de Model-as-a-Service en la Sección 2) |
| Formato de pesos | Contenedor Radiance `.rad` (56,04 GiB); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 95B parámetros totales con ~7B activos por token, lo que lo sitúa en la categoría de modelos de razonamiento de alta capacidad con coste de inferencia contenido por token. Incluye una torre de visión Pixtral (multimodal), un router GLM (`glm_router`) para la selección de expertos y un cabezal MTP (`mtp.blk.72.*`) para decodificación especulativa multi-token. Los 57.344 expertos enrutados se almacenan en formato MXFP4 nativo, lo que explica que el contenedor final (56,04 GiB) sea mucho menor que lo que cabría esperar de 95B parámetros en bf16.

La cuantización aplicada por `jack-ti` afecta a 158 lineales densas del tronco (`gdp_in`, `gdp_out`, `attn_qkv`, `attn_output`, `attn_idx_wq_b`, `ffn_up`, `ffn_down`, `ffn_latent_in`, `ffn_up_shexp`) y del cabezal MTP (`attn_qkv`, `attn_output`, `attn_idx_wq_b`, `ffn_latent_in`, `ffn_up_shexp`, `ffn_down_shexp`), con un error relativo de Frobenius medio de ~0,69 % por regla medido por `rad-convert` en tiempo de conversión. Se dejan deliberadamente en bf16 `attn_idx_wkw`, `ffn_latent_out`, `mtp.eh_proj`, todas las normas y sesgos, `glm_router` y los expertos enrutados. El checkpoint derisked de Blackfrost-Research aplica una "bake" de banco de direcciones DWM que edita 68 pesos, manteniendo MTP y tensores de visión byte-idénticos al upstream.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF/DPO en el modelo original; estos datos no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en inglés con razonamiento multi-paso, apoyado por el cabezal MTP para decodificación especulativa.
- Capacidades multimodales mediante la torre de visión Pixtral (procesamiento de imágenes junto con texto).
- Razonamiento matemático y generación de código, heredadas del modelo base Mistral 5 Ecosystem.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada; el modelo base pertenece a la familia Mistral, pero la model card no lo confirma para esta conversión.
- Soporte de agentes y razonamiento multi-paso: plausible por el cabezal MTP y el tamaño, pero no confirmado en la información disponible.
- Capacidades multilingües: limitadas al inglés según el campo `language: en` de la model card.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en inglés con imágenes y texto: el modelo conserva la torre de visión Pixtral en precisión de checkpoint, por lo que puede usarse para descripción de imágenes, respuesta a preguntas visuales y extracción de información de documentos escaneados, siempre que el runtime Radiance exponga la ruta multimodal.
- Generación de código asistida en pipelines de desarrollo: con 7B parámetros activos por token, el coste de inferencia es manejable para autocompletado y revisión de código en inglés, aunque la licencia Mistral 5 Ecosystem debe revisarse antes de integrarlo en productos comerciales.
- Razonamiento matemático y resolución de problemas: la combinación de 95B totales y ~7B activos permite abordar problemas de varios pasos con un coste por token inferior al de un modelo denso de 95B.
- Evaluación de cuantizaciones W8A8/FWHT128: este paquete es un caso de estudio útil para investigadores que comparan el impacto de la receta IQ8R frente a bf16 en un MoE multimodal, dado el error relativo de Frobenius reportado (~0,69 %).
- Despliegue en entornos AMD: las etiquetas `amd` y `radiance` sugieren compatibilidad con el runtime Radiance en hardware AMD, lo que lo hace relevante para equipos que evitan CUDA.
- Decodificación especulativa con MTP: el cabezal MTP cuantizado con la misma regla que el tronco permite acelerar la generación en el runtime Radiance, siempre que el plugin `mistrallarge5` lo soporte.
- Servicio gestionado (Model-as-a-Service): la licencia incluye términos específicos de la Sección 2 para ofrecer el modelo como servicio, sujetos a condiciones comerciales adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor `.rad` ocupa 56,04 GiB, por lo que se necesita al menos ~60 GiB de VRAM para cargarlo completo en memoria; con overhead de activaciones y KV cache, se recomienda un mínimo de 64-80 GiB.
- GPU recomendadas: AMD Instinct MI300X (192 GB) o MI250X (128 GB) por las etiquetas `amd` y `radiance`; en NVIDIA, A100 80GB o H100 80GB son las opciones naturales por capacidad.
- Cabe en GPU de consumo: no, 56 GiB excede la VRAM de cualquier GPU consumer actual (RTX 4090 con 24 GB, RTX 5090 con 32 GB).
- Opciones de despliegue: runtime Radiance v2.11.0 con plugin `mistrallarge5` (ABI 52); no se distribuyen pesos en safetensors, GGUF ni formatos compatibles con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Derisked-iq8r-radiance (este) | 95B totales / ~7B activos | no disponible | Mistral 5 Ecosystem Open-Weight | `.rad` (Radiance) | 0 descargas, 0 likes |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked | 95B / ~7B | no disponible | Mistral 5 Ecosystem Open-Weight | safetensors (checkpoint derisked) | checkpoint base |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / ~7B | no disponible | Mistral 5 Ecosystem Open-Weight | safetensors | upstream oficial |

La comparativa se limita a la cadena de derivación del propio modelo, ya que no se dispone de datos de rendimiento ni de contexto para comparar con alternativas de otros fabricantes. La diferencia clave entre las tres variantes es el formato y la cuantización: el upstream y el derisked están en precisión de checkpoint, mientras que esta conversión aplica W8A8/FWHT128 sobre 158 lineales densas y reduce el tamaño a 56,04 GiB.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un derivado de un modelo Mistral entrenado principalmente en inglés, es esperable un sesgo hacia contenido anglófono.
- Riesgo de alucinación: no evaluado en esta conversión; la cuantización W8A8 introduce un error relativo de Frobenius de ~0,69 % por regla que puede degradar ligeramente la fidelidad en tareas sensibles.
- Limitaciones de contexto e idioma: solo inglés (`language: en`); la longitud de contexto no está documentada en la model card.
- Restricciones de licencia: Mistral 5 Ecosystem Open-Weight License con términos de Model-as-a-Service en la Sección 2; es obligatorio incluir el aviso de copyright y permiso en copias o porciones sustanciales. El uso comercial como servicio requiere revisar esas condiciones.
- Caveat de producción: 0 descargas y 0 likes en el momento de la ficha; es un artefacto experimental sin validación comunitaria. El formato `.rad` solo es utilizable con el runtime Radiance, lo que limita la portabilidad frente a safetensors o GGUF.
- Dependencia de versión: el contenedor requiere Radiance v2.11.0 con plugin ABI 52; versiones distintas del runtime pueden rechazar el contenedor.
- El modelo base es un "Preview" y el derisked aplica una edición de 68 pesos mediante DWM; no hay garantía de que el comportamiento sea idéntico al upstream oficial.
- La corrección del cabezal MTP (cuantizado en lugar de bf16) es específica de este paquete; conversiones anteriores de la misma familia fallan en tiempo de declaración con `RAD_E_DTYPE`.

## Enlaces

- Hugging Face: https://huggingface.co/jack-ti/NemoChonk-Nano-95B-A7B-Derisked-iq8r-radiance
- Modelo base derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Modelo upstream: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio Radiance: https://codeberg.org/StillDeadcode/radiance
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
