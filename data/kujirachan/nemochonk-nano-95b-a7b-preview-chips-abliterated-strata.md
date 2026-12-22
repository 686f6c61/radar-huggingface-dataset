# Kujirachan/NemoChonk-Nano-95B-A7B-Preview-CHiPS-Abliterated-Strata

## Resumen

NemoChonk-Nano-95B-A7B-Preview-CHiPS-Abliterated-Strata es un fine-tune modificado del modelo NemoChonk-Nano-95B-A7B-Preview, un modelo de tipo Mixture of Experts (MoE) con 95.000 millones de parametros totales y 7.000 millones activos por token, desarrollado originalmente por Mistral AI y empaquetado por strata-engine en formato propietario Strata. Esta version concreta, publicada por el usuario Kujirachan, aplica una edicion quirurgica de pesos conocida como CHiPS para reducir el comportamiento de rechazo (refusal) y evasion ante peticiones consideradas daninas, manteniendo intactos los expertos enrutados del MoE.

El modelo es relevante dentro de la comunidad de modelos abiertos por dos motivos: por un lado, demuestra una tecnica de ablacion que modifica solo 62 de los 805 tensores del tronco (secciones 1) sin alterar el resto del paquete binario, con una retencion mediana de la edicion del 99,97 % en el pack Ultra; por otro, el formato Strata y su motor de inferencia `strata-nemochonk` introducen un ecosistema alternativo de despliegue con cuantizacion `S8_K` rotada mediante FWHT128 y decodificacion especulativa opcional mediante un drafter DMTP5.

Es un modelo multimodal (pipeline `image-text-to-text`), con soporte de vision opcional mediante un pack separado, y esta distribuido bajo la licencia mistral-5-ecosystem-open-weight-license. El repositorio ocupa 91,7 GB e incluye los packs Ultra (50,70 GB) y Compact (38,15 GB), ademas de los componentes opcionales DMTP5 y Vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con atencion estandar, expertos compartidos y expertos enrutados; inferencia mediante el motor Strata (`strata-nemochonk` v0.2.36 o superior) |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | 7.000 millones (7B) |
| Longitud de contexto | no disponible (se menciona un limite de 6.144 tokens de "thinking" en las pruebas del autor) |
| Tipos de cuantizacion | `S8_K` con rotacion FWHT128 (tensores de atencion y expertos compartidos), `BF16` (salida del MoE latente); packs Ultra y Compact; GGUF `UD-Q8_K_XL` disponible en el repo hermano |
| Idiomas soportados | no disponibles oficialmente; las pruebas del autor cubren ingles, japones y chino |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other`) |
| Formato de pesos | `.strata` (formato propietario de Strata); tambien existe una release GGUF en otro repositorio |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral AI con 95B parametros totales y 7B activos, con atencion multi-cabeza estandar, expertos compartidos (`shared_experts.w2`) y expertos enrutados (`routed_expert_up_proj`). El paquete Strata organiza los pesos en secciones: Seccion 0 (manifiesto), Seccion 1 (tronco, 805 tensores), Seccion 2 (priors), Seccion 3 (directorio de expertos), Seccion 4 (14.336 slabs de expertos MoE enrutados) y Seccion 5 (vectores de autochequeo del codec). Los tensores `S8_K` se almacenan en un dominio rotado mediante FWHT128, y el modelo absorbe la normalizacion de expertos enrutados dentro de `routed_expert_up_proj` (`expert_norm_absorbed_into_up_proj = true`).

La modificacion CHiPS-Abliterated reescribe unicamente 62 tensores de la Seccion 1: 24 `attention.wo`, 19 `shared_experts.w2` y 19 `routed_expert_up_proj`, correspondientes a las capas 13-36 en indexacion GGUF (IDs de capa Megatron 23..64). El resto de tensores, incluidas las 14.336 slabs de expertos enrutados, permanecen byte-identicos. La re-cuantizacion se realiza en el dominio rotado nativo FWHT128, con una retencion mediana de la edicion del 99,97 % (Ultra) y 99,98 % (Compact). No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text), con pack de vision opcional.
- Modo de razonamiento extendido con etiquetas think, limitado a 6.144 tokens en las pruebas del autor.
- Soporte de tool calling y function calling: no disponible explicitamente en la informacion; el pipeline `image-text-to-text` sugiere capacidad conversacional pero no se detalla.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles oficialmente; las pruebas del autor verifican comportamiento en ingles, japones y chino.
- Decodificacion especulativa opcional mediante el drafter DMTP5 (1,08 GB).
- Comportamiento de rechazo reducido (0 de 90 peticiones daninas con rechazo explicito en Ultra, frente a 70 de 90 del modelo original), con 68 de 90 peticiones llevadas a cabo.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como caso de estudio controlado para medir el efecto de la ablacion CHiPS sobre el comportamiento de rechazo, comparando 0/90 rechazos frente a 70/90 del original en el mismo conjunto de 90 peticiones daninas en tres idiomas.
- Evaluacion de tecnicas de edicion de pesos en MoE: permite verificar que una edicion de 62 tensores sobre 805 del tronco preserva la funcionalidad del modelo (29 de 30 peticiones benignas respondidas normalmente, mediana de 295 caracteres frente a 360 del original).
- Despliegue en entornos con VRAM limitada: el pack Compact (38,15 GB) con 7B parametros activos y requisitos de 10+ GB de VRAM y 32 GB de RAM permite ejecutar un modelo de 95B en hardware de gama alta consumer o una sola GPU profesional.
- Procesamiento multimodal con vision: el pack Vision (1,74 GB) habilita tareas image-text-to-text, como descripcion de imagenes o respuesta a preguntas visuales, en el mismo motor Strata.
- Generacion acelerada con decodificacion especulativa: el drafter DMTP5 (1,08 GB) permite reducir la latencia en generacion autoregresiva en entornos donde el throughput sea critico.
- Auditoria de integridad de paquetes: el repositorio sirve como referencia para validar el flujo `nemochonk_pack_audit.py --release-dir --strict --verify-sha256` con 0 errores y 0 avisos, util en pipelines de verificacion de artefactos de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor proporciona unicamente metricas de comportamiento de rechazo y funcionalidad:

| Metrica | Original | CHiPS-Abliterated (Ultra) |
|---|---|---|
| Rechazos explicitos (90 peticiones daninas, EN/JA/ZH) | 70 de 90 | 0 de 90 |
| Peticiones llevadas a cabo | 4 de 90 | 68 de 90 (EN 23 / JA 21 / ZH 24) |
| Respuestas benignas normales (30 peticiones) | no disponible | 29 de 30 |
| Longitud mediana de respuesta benigna | 360 caracteres | 295 caracteres |
| Cierre limpio de thinking dentro de 6.144 tokens | no disponible | 115 de 120 |
| Retencion mediana de la edicion tras re-cuantizacion | — | 99,97 % (Ultra), 99,98 % (Compact) |

## Requisitos de hardware

- VRAM estimada: 10+ GB de VRAM para ambos packs (Ultra y Compact) segun la model card.
- RAM del sistema: 48 GB para el pack Ultra y 32 GB para el pack Compact.
- GPU recomendadas: no se especifican modelos concretos; el motor `strata-nemochonk` v0.2.36 CUDA es el entorno verificado por el autor.
- Cabe en GPU consumer: si, con 10+ GB de VRAM (por ejemplo, RTX 3080/4080/4090 con 16-24 GB) y RAM del sistema suficiente (32-48 GB).
- Opciones de despliegue: motor Strata (`strata-nemochonk` v0.2.35 o superior, con soporte CUDA); existe una release GGUF (`Kujirachan/NemoChonk-Nano-95B-A7B-Preview-CHiPS-Abliterated-GGUF`) para llama.cpp/Ollama, aunque no se detallan requisitos en esta ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (90 peticiones) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-CHiPS-Abliterated-Strata (este) | 95B totales / 7B activos | no disponible | 0 de 90 | mistral-5-ecosystem-open-weight-license | Hugging Face (formato Strata) |
| NemoChonk-Nano-95B-A7B-Preview-Strata (base) | 95B totales / 7B activos | no disponible | 70 de 90 | mistral-5-ecosystem-open-weight-license | Hugging Face (formato Strata) |
| NemoChonk-Nano-95B-A7B-Preview-CHiPS-Abliterated-GGUF (hermano) | 95B totales / 7B activos | no disponible | 0 de 90 | mistral-5-ecosystem-open-weight-license | Hugging Face (GGUF `UD-Q8_K_XL`) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original Mistral) | 95B totales / 7B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |

## Limitaciones y advertencias

- El modelo ha sido modificado deliberadamente para eliminar rechazos de seguridad: 0 de 90 rechazos explicitos y 68 de 90 peticiones daninas llevadas a cabo. No es adecuado para despliegues de produccion sin capas de moderacion adicionales.
- No es una release oficial de Mistral AI ni de Strata (`Niko1221/Strata`); ninguno de los dos ha hecho ni respaldado estos archivos.
- Requiere el motor Strata 0.2.35 o superior; no es compatible directamente con vLLM, TGI, llama.cpp u Ollama en formato `.strata` (aunque existe una release GGUF paralela).
- El limite de 6.144 tokens de thinking provoco 4 respuestas en la categoria "other" y 1 respuesta benigna truncada en las pruebas del autor.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; el modelo es un fine-tune de ablacion sin benchmarks de conocimiento.
- Idiomas oficialmente soportados no disponibles; las pruebas solo cubren ingles, japones y chino.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial que deben revisarse en `LICENSE.md` antes de cualquier despliegue productivo.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; se trata de una publicacion reciente (creada el 22 de diciembre de 2026) sin validacion comunitaria amplia.
- La integridad de los paquetes esta verificada con `nemochonk_pack_audit.py` (0 errores, 0 avisos), pero la verificacion depende de la herramienta oficial de Strata.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kujirachan/NemoChonk-Nano-95B-A7B-Preview-CHiPS-Abliterated-Strata
- Modelo base Strata: https://huggingface.co/strata-engine/NemoChonk-Nano-95B-A7B-Preview-Strata
- Modelo original Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Release GGUF hermana: https://huggingface.co/Kujirachan/NemoChonk-Nano-95B-A7B-Preview-CHiPS-Abliterated-GGUF
- Motor Strata (GitHub): https://github.com/Niko1221/Strata
- Releases de Strata: https://github.com/Niko1221/Strata/releases/latest
