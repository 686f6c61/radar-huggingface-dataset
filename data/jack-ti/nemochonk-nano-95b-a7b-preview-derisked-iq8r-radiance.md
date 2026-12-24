# jack-ti/NemoChonk-Nano-95B-A7B-Preview-Derisked-iq8r-radiance

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Derisked iq8r radiance es una conversion cuantizada en formato `.rad` del checkpoint Derisked de Blackfrost-Research, que a su vez deriva del modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral. El paquete lo publica el usuario `jack-ti` en Hugging Face y esta pensado para el runtime Radiance v2.11.0 (plugin ABI 52), en concreto para el plugin `mistrallarge5` que sirve la receta `w8a8_fwht128` (IQ8R).

El modelo es un transformer multimodal de tipo mezcla de expertos (MoE) con 95.000 millones de parametros totales y 7.000 millones activos (A7B), con torre de vision Pixtral y un modulo MTP (multi-token prediction). Esta orientado a tareas de imagen-texto a texto (*image-text-to-text*) y conversacion, y su relevancia reside en ser una conversion funcional de un MoE grande en un contenedor de 56,04 GiB que mantiene los expertos enrutados en su formato nativo MXFP4 mientras cuantiza 158 capas densas a int8 con activaciones int8.

El checkpoint es un artefacto derivativo y muy reciente (creado el 19 de diciembre de 2026), con cero descargas y cero likes en el momento de la consulta. La licencia es la Mistral 5 Ecosystem Open-Weight License, con clausulas de Model-as-a-Service y licencia comercial en la seccion 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (torre de vision Pixtral + tronco MoE + cabeza MTP de prediccion multi-token) |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | 7.000 millones (7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ8R / `w8a8_fwht128` (int8 con grupo de 256, escalas u8 + bf16, transformada FWHT de 128); expertos enrutados en MXFP4 nativo; normas y sesgos en bf16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | Contenedor propietario `.rad` de Radiance (56,04 GiB); tokenizador Tekken v15 con conversion HF en `tokenizer/` |

Detalles adicionales de la cuantizacion:

| Aspecto | Valor |
|---|---|
| Numero de pesos cuantizados | 158 |
| Error relativo de Frobenius medio | ~0,69% por regla (medido por `rad-convert`) |
| Expertos enrutados | 57.344, mantenidos en MXFP4 nativo |
| Tensores dejados en bf16 | `attn_idx_wkw`, `ffn_latent_out`, `mtp.eh_proj`, normas, sesgos, `glm_router` |
| Revision fijada del modelo base | `9cd610c3f4de49ebdaed5ca745acee74757713d6` |

## Arquitectura y entrenamiento

Arquitectura MoE multimodal: un tronco de solo 7B parametros activos sobre 95B totales, con 57.344 expertos enrutados y un router (`glm_router`, conservado en bf16). Incluye capas especificas identificadas en la receta: `gdp_in`, `gdp_out`, `attn_qkv`, `attn_output`, `attn_idx_wq_b`, `ffn_up`, `ffn_down`, `ffn_latent_in`, `ffn_up_shexp`, `ffn_down_shexp` y `attn_idx_wkw`. La torre de vision es Pixtral y procesa la entrada de imagen.

Sobre la cabeza MTP (`mtp.blk.72.*`): esta conversion cuantiza `attn_qkv`, `attn_output`, `attn_idx_wq_b`, `ffn_latent_in`, `ffn_up_shexp` y `ffn_down_shexp` con la misma regla que el tronco. El autor senala que conversiones anteriores de esta familia dejaban la cabeza MTP en bf16, lo que provoca un error `RAD_E_DTYPE` al declarar el plugin cuando el tronco se alimenta con int8; esta version corrige ese problema.

Sobre el derisking: el checkpoint intermedio de Blackfrost-Research aplica una tecnica denominada DWM (bake de banco de direcciones) que edita 68 pesos, dejando los tensores MTP y de vision byte a byte identicos al upstream. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni sobre etapas de RLHF o DPO, ya que la model card no los menciona.

La transformada FWHT de 128 canales (`fwht128`) aplicada dentro de la receta IQ8R es la innovacion tecnica principal de esta cuantizacion, combinada con reglas asimetricas por bloque (`clamp=sym`, `rule=search`).

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Comprension de imagenes: pipeline `image-text-to-text` con torre de vision Pixtral.
- Prediccion multi-token (MTP) mediante la cabeza dedicada, que acelera la decodificacion autoregresiva.
- Razonamiento y tareas generativas en general: el autor no detalla capacidades especificas de codigo, matematicas o tool calling, por lo que no se pueden certificar.
- Soporte multilingue limitado al ingles (`language: en`).
- Capacidad de ejecucion en hardware AMD: el tag `amd` indica que la conversion esta orientada al stack de Radiance sobre GPUs AMD; no se confirma soporte CUDA en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo *thinking* o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal en ingles: el modelo acepta imagenes y texto, de modo que un servicio de soporte puede recibir capturas de pantalla o fotos de producto junto con la consulta del usuario y responder en la misma conversacion. Su condicion de MoE A7B reduce el coste por token frente a un denso de 95B.
- Analisis de documentos escaneados: la torre Pixtral permite extraer informacion de facturas, tickets o formularios enviados como imagen y resumirlos en texto, integrandolo en un pipeline de digitacion.
- Inferencia con MTP en hardware AMD: el paquete esta orientado al runtime Radiance sobre GPUs AMD con la cabeza MTP cuantizada, por lo que es adecuado para despliegues que ya usen ese stack y quieran aprovechar la prediccion multi-token para reducir latencia.
- Clasificacion y enrutado de imagenes a escala: con solo 7B parametros activos y un contenedor de 56,04 GiB, permite servir un modelo de calidad 95B en una unica GPU de 64 GiB o 80 GiB, util para enrutar imagenes entrantes a departamentos o colas.
- Prototipado de asistentes visuales internos: equipos que necesitan evaluar un MoE multimodal grande sin montar infraestructura de varios nodos pueden cargar este `.rad` en un servidor AMD unico con Radiance 2.11.0.
- Investigacion sobre cuantizacion W8A8 con FWHT: el paquete incluye la receta (`nemochonk-nano-iq8r.recipe`) y el error de Frobenius medido (~0,69%), lo que lo convierte en material reproducible para estudiar el impacto de IQ8R en MoE de 95B.
- Benchmarking comparativo de derisking: al mantener los tensores de vision y MTP identicos al upstream, sirve para medir en igualdad de condiciones el efecto del bake DWM de Blackfrost frente al modelo original de Mistral.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de rendimiento es la fidelidad de la cuantizacion: error relativo de Frobenius medio de ~0,69% por regla sobre los 158 pesos cuantizados, medido por `rad-convert` en tiempo de conversion.

| Metrica | Valor | Fuente |
|---|---|---|
| Error relativo de Frobenius medio | ~0,69% por regla | `rad-convert` (autor) |
| MMLU / HumanEval / GSM8K / MMMU | no disponible | no publicados |
| Latencia y throughput | no disponible | no publicados |

## Requisitos de hardware

- VRAM: el contenedor `.rad` ocupa 56,04 GiB, por lo que la inferencia necesita al menos ~60 GB de VRAM efectiva para cargarlo completo sin descarga a CPU; con overhead de contexto y buffers conviene reservar entre 64 y 80 GB.
- GPU recomendadas: GPUs AMD con 64 GB o 80 GB de HBM, coherante con el tag `amd` y el stack Radiance; no se confirma compatibilidad con GPU NVIDIA en la informacion disponible.
- GPU de consumo: no cabe en GPUs de consumo (24 GB o inferiores) en su formato actual, porque el contenedor supera los 56 GiB y el formato `.rad` no ofrece variantes GGUF de menor bit-width en este repositorio.
- Opciones de despliegue: Radiance v2.11.0 o superior con el plugin `mistrallarge5` (ABI 52); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para el contenedor `.rad`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|---|
| jack-ti/NemoChonk-Nano-95B-A7B-Preview-Derisked-iq8r-radiance | 95B | 7B | no disponible | Mistral 5 Ecosystem Open-Weight | `.rad` (IQ8R) | Conversion de terceros, 0 descargas |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked | 95B | 7B | no disponible | Mistral 5 Ecosystem Open-Weight | safetensors (no confirmado) | Checkpoint intermedio con bake DWM (68 pesos) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B | 7B | no disponible | Mistral 5 Ecosystem Open-Weight | safetensors (no confirmado) | Modelo upstream de Mistral, revision fijada `9cd610c3f4de49ebdaed5ca745acee74757713d6` |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible | no hay modelos comparables descritos en la informacion |

La diferencia practica entre las tres versiones es el formato y el peso en disco: el upstream y el derisked almacenan los expertos y las capas densas en precision original, mientras que esta conversion reduce las 158 capas densas a int8 con activaciones int8 y comprime el contenedor a 56,04 GiB. Cabeza MTP y torre de vision se mantienen identicas al upstream en contenido.

## Limitaciones y advertencias

- Cobertura linguistica reducida al ingles; no se declara soporte de castellano ni de otros idiomas.
- Artefacto muy reciente y sin traccion: 0 descargas y 0 likes en el momento de la consulta, y no hay evaluaciones independientes publicadas que validen la calidad tras la cuantizacion ni tras el bake de derisking.
- Riesgo de alucinacion no caracterizado: no se reportan benchmarks que permitan acotarlo, y cualquier cuantizacion W8A8 con ~0,69% de error por regla introduce deriva adicional respecto al checkpoint bf16.
- Dependencia dura de un runtime especifico: el `.rad` solo se carga con Radiance v2.11.0 (plugin ABI 52) y el plugin `mistrallarge5`; sin ese stack el paquete es inutilizable, y no hay alternativa GGUF ni safetensors en el repo.
- Restricciones de licencia: Mistral 5 Ecosystem Open-Weight License incluye en su seccion 2 terminos de Model-as-a-Service y licencia comercial; el uso como servicio hospedado puede requerir licencia adicional de Mistral. Debe conservarse el aviso de copyright y permiso en copias o porciones sustanciales.
- Requisito de atribucion: el paquete deriva de dos trabajos previos (Mistral y Blackfrost-Research) y el fichero `NOTICE` recoge esas atribuciones; omitirlas incumple los terminos.
- Hardware: no se documenta soporte CUDA, por lo que desplegar en NVIDIA queda sin garantia; y el tamano del contenedor impide ejecucion en GPUs de consumo.
- Ausencia de datos de contexto y de evaluacion: no se indica longitud de contexto soportada, lo que impide planificar aplicaciones de contexto largo sin pruebas propias.
- La cabeza MTP cuantizada corrige un error conocido (`RAD_E_DTYPE`) de conversiones anteriores; conviene verificar la version de Radiance y del plugin antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jack-ti/NemoChonk-Nano-95B-A7B-Preview-Derisked-iq8r-radiance
- Modelo base (derisked): https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Modelo upstream de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Licencia en el repo de la conversion: https://huggingface.co/jack-ti/NemoChonk-Nano-95B-A7B-Derisked-iq8r-radiance/blob/main/LICENSE
