# doth4580/NemoChonk-Flash-422B-A24B-VeloMTP3

## Resumen

NemoChonk-Flash-422B-A24B-VeloMTP3 es un paquete de pesos autocontenido publicado por el usuario `doth4580` que empaqueta el modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview` junto con un cabezal MTP (multi-token prediction) mejorado denominado `VeloDraft-MTP3-Flash-422B v1.1`. El modelo base es un Mixture-of-Experts (MoE) de gran escala con 422.000 millones de parametros totales y 24.000 millones activos, arquitectura hibrida de bloques Gated Delta-Product (GDP) y DeepSeek Sparse Attention (DSA), encoder de vision Pixtral de 30 capas y una ventana de contexto entrenada de 1M de tokens.

La aportacion especifica de este paquete es la integracion nativa de una etapa de fusion residual de 3 taps (`mtp_fc_3tap.weight`, matriz `[5632, 16896]` en BF16) dentro del modulo MTP, lo que permite decodificacion especulativa multi-paso activada automaticamente en configuraciones de tensor parallelism `TP = 4`, `TP = 6` y `TP = 8` con el motor `velo_inference` (v0.9.3 o superior), sin necesidad de descargar un drafter separado ni de pasar flags adicionales.

El interes practico reside en que el tronco del modelo (todos los 92 sub-bloques, los 512 expertos enrutados en formato MXFP4, embeddings, LM head y el encoder de vision) se mantiene bit-a-bit sin modificar: solo se entrenan 18 tensores y 354,71 millones de parametros del modulo MTP. Es relevante para desarrolladores que despliegan modelos MoE grandes sobre GPUs Blackwell (GB10) y buscan reducir la latencia de decodificacion sin degradar la distribucion de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 52 bloques mezcladores GDP + DSA y 40 capas FFN (4 FFN densas con Squared-ReLU y 36 capas MoE de 512 expertos, top-10), con modulo MTP de 1 capa que incluye fusion residual de 3 taps; encoder de vision Pixtral de 30 capas |
| Parametros totales | 422B (modelo base); el paquete de pesos ocupa ~258,5 GB en total |
| Parametros activos | 24B por token en el tronco; 354,71M parametros en los 18 tensores entrenados del modulo MTP (3-tap residual fusion) |
| Longitud de contexto | 1M tokens (contexto entrenado segun la model card) |
| Tipos de cuantizacion | Expertos enrutados OCP MXFP4; tensores densos y de MTP en BF16/F32; dimension oculta `dim = 5632` |
| Idiomas soportados | Ingles (`en`) y codigo |
| Licencia | `mistral-5-ecosystem-open-weight` (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `safetensors` consolidados en 13 shards (`consolidated-00001..00013-of-00013.safetensors`), con `params.json` y `tekken.json` para tokenizacion |

## Arquitectura y entrenamiento

El tronco del modelo combina 52 bloques de mezcla hibrida GDP (Gated Delta-Product) y DSA (DeepSeek Sparse Attention) con 40 capas FFN, de las cuales 36 son capas MoE con 512 expertos enrutados (top-k = 10) en formato OCP MXFP4 y 4 son densas con activacion Squared-ReLU. La dimension oculta es 5632 y el modelo dispone de un encoder de vision Pixtral de 30 capas con proyector de merge espacial de parches. El modelo base declara 1M de tokens de contexto entrenado y un vocabulario de 262.144 entradas.

El modulo MTP original de `NemoChonk-Flash-422B-A24B-Preview` es una unica capa hibrida DSA + MoE de 512 expertos condicionada solo por el estado oculto final del tronco (`mtp_linear([RMSNorm(e), RMSNorm(h_final)])`), lo que degrada la tasa de aceptacion en pasos `k = 2..6`. La version `VeloDraft-MTP3-Flash-422B v1.1` anade una fusion residual de tres taps (`mtp_h_fused = h_final + mtp_fc_3tap(concat(...))`) que captura activaciones pre-mezclador en `block_idx = 3`, `block_idx = 27` (51,9% de profundidad) y el estado final (`block_idx = 51`). La matriz `mtp_fc_3tap.weight` se inicializa a 0,0 exacto para preservar la identidad matematica con el MTP original antes del entrenamiento.

El entrenamiento de los 18 tensores nuevos o actualizados (354,71M parametros, ~677 MiB) se realizo con un entrenador DDP en PyTorch/NCCL (script `tools/velodraft_mtp3/train_velodraft_mtp3.py`) sobre un corpus on-policy de 29.050 rollouts (40,04M tokens totales y 34,93M tokens de asistente), con objetivo de soft-KL y 229 secuencias de validacion reservadas en 5 regimenes. Los 512 expertos MXFP4 del modulo MTP y los 77.415 tensores del tronco (~257,8 GB) permanecen congelados.

## Capacidades

- Generacion de texto y razonamiento autoregresivo con ventana de contexto de hasta 1M de tokens.
- Generacion de codigo (etiqueta explicita `code` en los metadatos del modelo).
- Capacidades multimodales de imagen a texto gracias al encoder de vision Pixtral de 30 capas y al proyector de merge espacial.
- Decodificacion especulativa integrada de 3 taps (MTP) que acelera la generacion en `TP = 4`, `TP = 6` y `TP = 8` sin modelo drafter externo.
- Verificacion exacta de tokens especulados contra el tronco mediante argmax voraz en `T = 0` y rejection sampling exacto de Leviathan en `T > 0`.
- Soporte de tensor parallelism a traves del motor `velo_inference` `v0.9.3` o superior.
- No se documenta soporte de tool calling, function calling ni uso de agentes en la informacion disponible.
- No se documenta un modo de razonamiento con etiquetas think en la informacion disponible.

## Casos de uso

- Generacion de codigo en produccion con baja latencia: la decodificacion especulativa de 3 taps permite aceptar multiples tokens por paso manteniendo salida lossless, lo que resulta adecuado para entornos con requisitos estrictos de latencia por token.
- Asistentes multimodales de documentacion tecnica: la combinacion del encoder Pixtral con un contexto de 1M tokens permite ingerir diagramas o capturas junto a manuales extensos en una misma peticion.
- Despliegue en nodos con GPU Blackwell (GB10): el paquete esta orientado a esta plataforma y a configuraciones `TP = 4/6/8` con mxfp4, lo que reduce el coste de memoria de los 512 expertos.
- Analisis de repositorios completos: con 1M de tokens de contexto el modelo puede procesar arboles de codigo y multiples ficheros simultaneamente para tareas de revision o generacion de tests.
- Servicios de chat multilingue orientados a codigo: aunque solo soporta ingles y codigo, cubre bien casos de asistencia de desarrollo en equipos tecnicos.
- Aceleracion de pipelines de inferencia existentes sobre `NemoChonk-Flash-422B-A24B-Preview`: al ser un paquete drop-in con los 77.415 tensores del tronco bit-a-bit sin modificar, se puede sustituir el directorio del modelo y activar la decodificacion especulativa sin cambios en los flags.
- Evaluacion de tecnicas de MTP sobre modelos MoE grandes: el repositorio documenta el detalle de los 18 tensores modificados y el script de entrenamiento, lo que sirve como estudio de caso reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete ocupa ~258,5 GB en disco en disco; en GPU el tronco de 422B con expertos MXFP4 requiere en el orden de cientos de GB cuando se reparte por tensor parallelism, sin cifra exacta disponible en la informacion.
- GPU recomendadas: el paquete esta explicitamente orientado a Blackwell y a la plataforma GB10, con tensor parallelism en `TP = 4`, `TP = 6` y `TP = 8`. No se documentan requisitos para A100, H100 ni RTX 4090.
- No cabe en ninguna GPU de consumo (`consumer GPU`): los parametros totales y el tamano del paquete (258,5 GB) lo hacen inviable en tarjetas de 24 GB o 48 GB.
- Opciones de despliegue: el unico motor documentado es `velo_inference` `v0.9.3+`, libreria `custom` en Hugging Face. No hay referencia a vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card solo afirma que la decodificacion especulativa de 3 taps se activa automaticamente en `TP = 4`, `TP = 6` y `TP = 8` y que la aceptacion en pasos `k > 1` mejora frente al MTP de una sola capa, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad en HF |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-VeloMTP3 | 422B totales / 24B activos (354,71M en MTP) | 1M | Si (Pixtral 30 capas) | `mistral-5-ecosystem-open-weight` | `doth4580/NemoChonk-Flash-422B-A24B-VeloMTP3` |
| NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | 1M | Si (Pixtral 30 capas) | `mistral-5-ecosystem-open-weight` | `mistralai/NemoChonk-Flash-422B-A24B-Preview` |
| Modelos comparables de la misma categoria | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

La unica comparativa fiable es con el modelo base: `VeloMTP3` anade 18 tensores (354,71M parametros) al modulo MTP y mantiene sin cambios los 77.415 tensores del tronco, los 512 expertos MXFP4 del MTP y el LM head de 262.144 tokens.

## Limitaciones y advertencias

- Idioma restringido: solo ingles y codigo, sin soporte declarado para castellano ni otros idiomas naturales.
- Riesgo de alucinacion inherente a modelos grandes de lenguaje, no cuantificado en la informacion disponible.
- Licencia `mistral-5-ecosystem-open-weight`: hay que revisar los terminos de `LICENSE.md` antes de cualquier uso comercial, ya que la etiqueta de Hugging Face es `other` con nombre de licencia propio.
- Dependencia de un motor propietario/de codigo personalizado (`velo_inference` `v0.9.3+`) y no de una libreria mainstream de HF, lo que limita las opciones de despliegue.
- Hardware muy restrictivo: sin tensor parallelism `TP = 4/6/8` el paquete no es desplegable en un servidor tipico; con `TP` inferior a 4 no se activa la decodificacion especulativa.
- El paquete pesa 258,5 GB y solo tiene 0 descargas y 0 likes en el momento de la ficha (creado el 30 de diciembre de 2026), lo que indica ausencia de verificacion comunitaria.
- No hay datos publicados de benchmarks ni de cumplimiento en tareas estandar, por lo que las afirmaciones de mejora de aceptacion del drafter no pueden contrastarse independientemente.
- El modulo MTP entrena solo 354,71M parametros: la mejora esperada se limita a la velocidad de decodificacion y no a la calidad del modelo, cuya distribucion de salida permanece identica a la del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doth4580/NemoChonk-Flash-422B-A24B-VeloMTP3
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia (`LICENSE.md`): referenciada en el repositorio del modelo como `license_link: LICENSE.md`
- Parametros y tokenizador: `params.json` y `tekken.json` incluidos en el repositorio del modelo
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
