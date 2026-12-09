# lite-infer/krea-2-turbo-nunchaku-lite-nvfp4_r32-bnb4-text-encoder

## Resumen

Krea 2 Turbo Nunchaku Lite NVFP4 r32 es una conversión cuantizada del modelo de difusión texto-a-imagen `krea/Krea-2-Turbo`, publicada por el usuario lite-infer. El objetivo es claro: hacer que un transformer de 26,3 GiB en bf16 quepa y funcione íntegramente en una GPU de 24 GiB, manteniendo la calidad visual lo más cerca posible del modelo denso original. Para ello se aplica SVDQuant en formato NVFP4 (punto flotante de 4 bits nativo de las GPU Blackwell) sobre las capas lineales del transformer, con grupo de cuantización de tamaño 16, rango 32 y 256 objetivos SVDQ.

La innovación principal es el método `nunchaku_lite`, que carga con un `from_pretrained` estándar de Diffusers, sin parches de grafo en tiempo de ejecución ni paquetes adicionales más allá del kernel remoto de Hugging Face. Además, el codificador de texto se cuantiza a 4 bits NF4 mediante BitsAndBytes con cómputo en bf16. El resultado es un checkpoint de 7.469.811.532 parámetros y 11,5 GB de repositorio que genera imágenes de 1024x1024 en 8 pasos con una latencia de 34,06 s y un pico de VRAM de 20,34 GiB en una RTX PRO 4000 Blackwell.

Es relevante ahora porque demuestra que la inferencia de modelos de difusión de gran tamaño puede ejecutarse sin offload en hardware de consumo profesional de 24 GiB, con una aceleración de 1,78x frente a la variante INT4 del mismo autor y una degradación de píxel medida (MAE 8,18 / RMSE 19,92) sustancialmente menor que la de esa alternativa INT4 (16,01 / 34,05).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (pipeline `Krea2Pipeline` de Diffusers) con cuantizacion SVDQuant NVFP4 en capas lineales |
| Parametros totales | 7.469.811.532 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (SVDQ, group size 16, rank 32, 256 objetivos SVDQ) en el transformer; BitsAndBytes 4-bit NF4 con computo bf16 en el text encoder; capas externas en bf16 |
| Idiomas soportados | No disponible |
| Licencia | krea-2-community-license (etiquetada como `other`) |
| Formato de pesos | safetensors (carga via `diffusers`) |

## Arquitectura y entrenamiento

El modelo base es Krea-2-Turbo, un modelo de difusión texto-a-imagen que opera en 8 pasos de inferencia con `guidance_scale=0.0`, lo que indica destilación para pocos pasos. Esta versión no reentrena el modelo: aplica cuantización post-entrenamiento con la herramienta `diffuse-compressor`. El transformer conserva ocho capas lineales externas en bf16 (`img_in`, los embedders de tiempo y texto, `time_mod_proj`, `text_fusion.projector` y `final_layer.linear`), mientras que el resto de proyecciones lineales se cuantizan a NVFP4 mediante SVDQuant, una técnica que descompone los pesos en un componente de bajo rango y un residuo cuantizado para preservar la precisión.

Un detalle técnico relevante es que las proyecciones QKV no están fusionadas, lo que sacrifica algo de velocidad a cambio de cargar a través del grafo estándar de Diffusers sin parches. La calibración se realizó sobre 32 prompts a 8 pasos y resolución 1024x1024. El codificador de texto se cuantiza de forma independiente con BitsAndBytes en NF4. No se dispone de información sobre el dataset de entrenamiento original de Krea-2-Turbo ni sobre si hubo RLHF, DPO u otras fases de alineación.

## Capacidades

- Generación de imágenes texto-a-imagen a 1024x1024 con 8 pasos de inferencia y `guidance_scale=0.0`.
- Carga directa con `Krea2Pipeline.from_pretrained` de Diffusers, sin paquetes de runtime adicionales más allá del paquete `kernels` de Hugging Face.
- Ejecución íntegra en GPU sin offload en tarjetas de 24 GiB.
- Cuantización NVFP4 con kernels remotos de Hugging Face (requiere `DIFFUSERS_TRUST_REMOTE_KERNELS=true`).
- Compatibilidad con semillas y generadores de PyTorch para reproducibilidad.
- No se documentan capacidades de tool calling, agentes, visión de entrada, audio ni modo de razonamiento; es un modelo estrictamente texto-a-imagen.

## Casos de uso

- Generación de imágenes en estaciones de trabajo con GPU de 24 GiB: el checkpoint completo cabe residente en una RTX PRO 4000 Blackwell con 20,34 GiB de pico, lo que permite iterar prompts sin recargar pesos ni recurrir a offload a CPU.
- Prototipado rápido de conceptos visuales: con 8 pasos y 34 s por imagen a 1024x1024, un equipo de diseño puede generar variaciones de un concepto en minutos dentro de un flujo de trabajo local.
- Producción de assets para web y marketing: la licencia comunitaria de Krea 2 debe revisarse para uso comercial, pero técnicamente el pipeline permite generar lotes de imágenes con semilla fija y parámetros reproducibles.
- Investigación en cuantización de modelos de difusión: sirve como referencia reproducible para comparar NVFP4 frente a INT4 en términos de latencia, VRAM y error de píxel (MAE/RMSE) sobre el mismo modelo base.
- Despliegue en servidores con GPU Blackwell de gama profesional: la ausencia de offload y la carga vía Diffusers estándar simplifican la integración en servicios de inferencia existentes basados en esa librería.
- Evaluación comparativa de kernels: útil para medir el impacto de los kernels remotos de Hugging Face y del método `nunchaku_lite` frente a alternativas con parches de grafo, en entornos controlados.

## Benchmarks y rendimiento

| Checkpoint | Latencia | VRAM maxima | MAE | RMSE |
|---|---:|---:|---:|---:|
| Este repo (Nunchaku Lite NVFP4 r32 + BNB4 text encoder) | 34,06 s (desv. 0,03 s) | 20,34 GiB | 8,18 | 19,92 |
| Nunchaku Lite INT4 r32 + BNB4 text encoder | 60,70 s (desv. 0,04 s) | 19,97 GiB | 16,01 | 34,05 |
| Denso bf16 (referencia) | No medido (no cabe en 24 GiB; transformer de 26,3 GiB) | No disponible | 0 (referencia) | 0 (referencia) |

Mediciones sobre NVIDIA RTX PRO 4000 Blackwell, un calentamiento y tres ejecuciones medidas, todo residente en GPU sin offload. La latencia cubre la llamada completa al pipeline. Este build es 1,78x más rápido que el INT4 en ese hardware.

## Requisitos de hardware

- VRAM estimada: 20,34 GiB de pico en el benchmark del autor para el pipeline completo a 1024x1024 y 8 pasos.
- GPU recomendadas: NVIDIA Blackwell o superior (RTX PRO 4000 Blackwell, RTX 50xx, B200). NVFP4 requiere Blackwell; Hopper no está soportado.
- En Turing, Ampere y Ada no es utilizable: el autor recomienda la variante INT4 para esas arquitecturas.
- Cabe en GPU de consumo de 24 GiB con arquitectura Blackwell; no cabe en tarjetas de 16 GiB ni en generaciones anteriores por falta de soporte NVFP4.
- Opciones de despliegue: Diffusers con `Krea2Pipeline`, paquete `kernels` de Hugging Face y `DIFFUSERS_TRUST_REMOTE_KERNELS=true`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un pipeline de difusión de este tipo).
- Latencia y throughput: 34,06 s por imagen de 1024x1024 a 8 pasos en RTX PRO 4000 Blackwell; no se publican cifras para otros hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Este repo (Krea 2 Turbo NVFP4 r32) | 7.469.811.532 | 1024x1024, 8 pasos | NVFP4 SVDQ + BNB4 | krea-2-community-license | Blackwell, 24 GiB |
| Krea 2 Turbo Nunchaku Lite INT4 r32 (mismo autor) | No disponible | 1024x1024, 8 pasos | INT4 SVDQ + BNB4 | krea-2-community-license | Turing a Ada y posteriores |
| krea/Krea-2-Turbo (denso bf16) | No disponible (transformer de 26,3 GiB) | 1024x1024, 8 pasos | bf16 | krea-2-community-license | Requiere mas de 24 GiB |

No se dispone de datos de benchmarks frente a otros modelos de difusión de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere GPU NVIDIA Blackwell o superior; en Hopper, Ada, Ampere o Turing no funciona. Para esas arquitecturas existe la variante INT4 del mismo autor.
- Necesita el paquete `kernels` de Hugging Face, una build de Diffusers con el cuantizador `nunchaku_lite` y la variable `DIFFUSERS_TRUST_REMOTE_KERNELS=true`, lo que implica ejecutar kernels remotos.
- La cuantización introduce degradación medible frente al denso: MAE 8,18 y RMSE 19,92 en la comparación publicada, aunque inferior a la del build INT4.
- Las proyecciones QKV no están fusionadas, lo que reduce el rendimiento frente a implementaciones con fusión.
- La calibración se hizo con solo 32 prompts a 8 pasos y 1024x1024; el comportamiento fuera de esa configuración (otros pasos, resoluciones o relaciones de aspecto) no está validado.
- Licencia `krea-2-community-license`: es necesario revisar el PDF enlazado antes de cualquier uso comercial; no es una licencia permisiva estándar.
- No se documentan sesgos, idiomas soportados ni tasas de alucinación visual; al ser texto-a-imagen, los riesgos se centran en sesgos del dataset original y en la fidelidad prompt-imagen.
- El modelo tiene 31 descargas y 0 likes en el momento de la consulta: es un artefacto reciente con validación comunitaria limitada.
- No debe confundirse con un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/lite-infer/krea-2-turbo-nunchaku-lite-nvfp4_r32-bnb4-text-encoder
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Repositorio de cuantización: https://github.com/rootonchair/diffuse-compressor
- Licencia (PDF): https://cdn.jsdelivr.net/gh/krea-ai/krea-2@db3984fbc6e13b34c0064990fc2d95ac64d00058/assets/hf_samples/LICENSE.pdf
