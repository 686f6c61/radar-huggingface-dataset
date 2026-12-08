# lite-infer/krea-2-turbo-nunchaku-lite-int4_r32-bnb4-text-encoder

## Resumen

Krea 2 Turbo Nunchaku Lite INT4 r32 es una conversión cuantizada a INT4 del modelo de generación de imágenes `krea/Krea-2-Turbo`, publicada por el usuario `lite-infer`. El objetivo es permitir la ejecución del pipeline completo de difusión en GPUs de consumo de 24 GiB, donde el transformer en bf16 (26,3 GiB por sí solo) no cabe. La cuantización se ha realizado con `diffuse-compressor`, aplicando SVDQ INT4 con tamaño de grupo 64 y rango 32 sobre el transformer, y cuantización NF4 de 4 bits con cómputo en bf16 sobre el text encoder.

El resultado es un checkpoint que se carga con un `from_pretrained` estándar de Diffusers, sin parches de grafo en tiempo de ejecución ni paquetes adicionales más allá del paquete `kernels` de Hugging Face y una build de Diffusers que incluya el cuantizador `nunchaku_lite`. El modelo conserva el pipeline `Krea2Pipeline` y las capacidades de generación texto-a-imagen del modelo base, con un compromiso explícito entre velocidad y compatibilidad: las proyecciones QKV no están fusionadas, lo que reduce el rendimiento pero mantiene la carga a través del grafo estándar de Diffusers.

Es relevante porque cubre el hueco de hardware entre Turing y Ada, donde NVFP4 no está disponible. El autor indica que INT4 es la build adecuada para esas arquitecturas, mientras que en Blackwell (con tensor cores FP4 nativos) la variante NVFP4 es 1,78 veces más rápida. El repositorio ocupa 11,1 GB y acumula 41 descargas desde su creación en agosto de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (pipeline `Krea2Pipeline`), cuantizado con SVDQ INT4 |
| Parametros totales | 6.882.135.628 (según safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | INT4 SVDQ (grupo 64, rango 32, 256 objetivos SVDQ, sin objetivos AWQ W4A16); text encoder en BitsAndBytes 4-bit NF4 con cómputo bf16; 8 lineales externas en bf16 |
| Idiomas soportados | no disponible |
| Licencia | krea-2-community-license (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors, cargable con Diffusers |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusión para generación texto-a-imagen. Esta versión no reentrena el modelo: aplica cuantización post-entrenamiento con `diffuse-compressor`, usando SVDQ (descomposición en valores singulares con cuantización) en INT4 con tamaño de grupo 64 y rango 32, sobre 256 objetivos SVDQ. Ocho capas lineales periféricas se mantienen en bf16: `img_in`, los embedders de tiempo y texto, `time_mod_proj`, `text_fusion.projector` y `final_layer.linear`. El componente `text_encoder` se cuantiza de forma independiente con BitsAndBytes en NF4 de 4 bits manteniendo el cómputo en bf16.

La calibración se realizó con 32 prompts a 8 pasos de inferencia y resolución 1024x1024. Una decisión técnica destacable es que las proyecciones QKV no se fusionan, lo que permite cargar el modelo mediante el grafo estándar de Diffusers a costa de algo de velocidad. No se dispone de información sobre los datos de entrenamiento originales del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada.

## Capacidades

- Generación de imágenes a partir de prompts de texto mediante `Krea2Pipeline`, con resolución de 1024x1024 en la configuración de referencia.
- Inferencia en 8 pasos con `guidance_scale=0.0`, lo que indica un modelo destilado o turbo orientado a baja latencia.
- Carga directa con `from_pretrained` de Diffusers, sin parches de grafo en tiempo de ejecución.
- Ejecución en GPUs NVIDIA Turing o posteriores; Hopper no está soportado según la model card.
- Control de reproducibilidad mediante semilla explícita en el generador.
- Compatibilidad con el paquete `kernels` de Hugging Face y la variable de entorno `DIFFUSERS_TRUST_REMOTE_KERNELS=true`.
- No se documentan capacidades de tool calling, agentes, visión de entrada, audio ni modo de razonamiento, al tratarse de un modelo texto-a-imagen.

## Casos de uso

- Generación de imágenes en estaciones de trabajo con GPU de 24 GiB: el pipeline completo cabe residente en memoria (19,97 GiB de pico), lo que permite iterar sin offload a CPU y sin degradar la latencia por transferencias.
- Prototipado rápido de conceptos visuales: con 8 pasos de inferencia y una latencia de 60,70 s en RTX PRO 4000 Blackwell, es viable generar variaciones de un prompt en un bucle de exploración creativa.
- Despliegue en hardware Turing o Ada: al ser la build INT4 la única que funciona en esas arquitecturas (NVFP4 no está disponible), es la opción para servir generación de imágenes en flotas con RTX 2080 Ti, RTX 3090 o RTX 4090.
- Integración en pipelines de Diffusers existentes: al cargarse con `from_pretrained` y el cuantizador `nunchaku_lite`, se puede sustituir el checkpoint denso en un servicio ya construido sobre `Krea2Pipeline` sin reescribir el código de orquestación.
- Generación de material gráfico por lotes con requisitos de memoria ajustados: el pico de 19,97 GiB deja margen en tarjetas de 24 GiB para el resto del proceso, lo que facilita ejecutar el modelo junto con otros componentes en la misma GPU.
- Evaluación comparativa de estrategias de cuantización: al publicarse junto a una variante NVFP4 con las mismas condiciones de benchmark, sirve para medir el coste de calidad de INT4 frente a FP4 (MAE 16,01 frente a 8,18) antes de decidir el formato de despliegue.
- Investigación sobre cuantización post-entrenamiento en modelos de difusión: el uso de SVDQ con rango 32 y grupo 64 sobre un transformer de 6,88 mil millones de parámetros es un caso de estudio reproducible para analizar el impacto en calidad visual.

## Benchmarks y rendimiento

| Checkpoint | Latencia | VRAM maxima | MAE / RMSE frente a denso |
|---|---:|---:|---:|
| Este repo (Nunchaku Lite INT4 r32 + BNB4 text encoder) | 60,70 s (desv. 0,04 s) | 19,97 GiB | 16,01 / 34,05 |
| Nunchaku Lite NVFP4 r32 + BNB4 text encoder | 34,06 s (desv. 0,03 s) | 20,34 GiB | 8,18 / 19,92 |
| Denso bf16 (referencia) | no disponible | no disponible (transformer solo: 26,3 GiB) | referencia |

Mediciones realizadas en NVIDIA RTX PRO 4000 Blackwell, con la configuración del snippet de ejecución, un calentamiento y tres ejecuciones medidas, todo residente en GPU sin offload. La latencia cubre la llamada completa al pipeline y la VRAM es el pico de uso del dispositivo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo texto-a-imagen.

## Requisitos de hardware

- VRAM estimada: 19,97 GiB de pico para el pipeline completo con INT4 y text encoder en NF4, medido en RTX PRO 4000 Blackwell.
- GPU recomendadas: NVIDIA RTX PRO 4000 Blackwell (medida de referencia), RTX 4090 y RTX 3090 para 24 GiB; arquitecturas Turing (RTX 2080 Ti) o Ada como mínimo soportado.
- Cabe en GPU de consumo de 24 GiB. No cabe en tarjetas de 16 GiB ni en el transformer denso en bf16 (26,3 GiB).
- Arquitecturas no soportadas: Hopper. NVFP4 no está disponible en Turing ni Ada, por lo que en esas generaciones INT4 es la única variante ejecutable.
- Opciones de despliegue: Diffusers con el cuantizador `nunchaku_lite`, el paquete `kernels` de Hugging Face y `DIFFUSERS_TRUST_REMOTE_KERNELS=true`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 60,70 s por imagen a 1024x1024 y 8 pasos en RTX PRO 4000 Blackwell. No se ha medido en Turing ni Ada. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Latencia (1024x1024, 8 pasos) | VRAM pico | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Este repo (Krea 2 Turbo Nunchaku Lite INT4 r32) | 6,88 mil M | no aplica | 60,70 s | 19,97 GiB | krea-2-community-license | Hugging Face |
| Krea 2 Turbo Nunchaku Lite NVFP4 r32 | no disponible | no aplica | 34,06 s | 20,34 GiB | krea-2-community-license | Hugging Face |
| krea/Krea-2-Turbo (bf16 denso) | no disponible | no aplica | no disponible | 26,3 GiB (solo transformer) | krea-2-community-license | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La latencia de 60,70 s está medida únicamente en RTX PRO 4000 Blackwell; el autor indica explícitamente que INT4 no se ha evaluado en Turing ni Ada, por lo que el rendimiento real en esas arquitecturas es desconocido.
- Pérdida de calidad medible frente al denso: MAE 16,01 y RMSE 34,05, aproximadamente el doble que la variante NVFP4 (8,18 / 19,92).
- La no fusión de las proyecciones QKV reduce la velocidad a cambio de compatibilidad con el grafo estándar de Diffusers.
- Hopper no está soportado, lo que excluye H100 y H200 del despliegue.
- Licencia `krea-2-community-license`: no es una licencia de código abierto estándar. Es necesario revisar el PDF enlazado antes de cualquier uso comercial, ya que puede imponer restricciones adicionales.
- Riesgo de sesgos y alucinaciones visuales heredado del modelo base; no se documentan en la información disponible las características del dataset original ni las mitigaciones aplicadas.
- Idiomas soportados no disponibles: se desconoce si los prompts funcionan igual de bien en castellano que en inglés.
- Requiere una build de Diffusers con el cuantizador `nunchaku_lite` y el paquete `kernels`, lo que puede limitar la portabilidad frente a checkpoints estándar.
- El repositorio tiene 41 descargas y 0 likes, con validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/lite-infer/krea-2-turbo-nunchaku-lite-int4_r32-bnb4-text-encoder
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Herramienta de cuantización `diffuse-compressor`: https://github.com/rootonchair/diffuse-compressor
- Licencia krea-2-community-license (PDF): https://cdn.jsdelivr.net/gh/krea-ai/krea-2@db3984fbc6e13b34c0064990fc2d95ac64d00058/assets/hf_samples/LICENSE.pdf
- Repositorio del modelo base en GitHub: https://github.com/krea-ai/krea-2
