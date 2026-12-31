# mesmertech/MAGI-2-SN-LM-367

## Resumen

MAGI-2-SN-LM-367 es una cuantizacion mixta de precision del modelo MAGI-2 de Sand AI, un transformer de difusion conjunto de audio y video con arquitectura MoE de 482.000 millones de parametros, publicada por el usuario mesmertech en Hugging Face. El checkpoint cuantizado conserva 253.714.789.687 parametros en el Hub y ocupa 257,9 GB en el repositorio, con un checkpoint de transformer de 218,47 GiB (234,58 GB) en disco y una precision efectiva de 3,67 bits por parametro en las capas MoE enrutadas.

El metodo propuesto, denominado Adaptive Super-Neuron Lloyd-Max (SN-LM-367), aprovecha el sesgo de energia por neurona de las 36 capas MoE enrutadas (L02-L37, con 16 cabezas x 256 expertos = 4.096 expertos por capa y F = 2048 neuronas ocultas SwiGLU7): reordena fuera de linea las neuronas por importancia, asigna precision de forma adaptativa por capas y cuantiza con codebooks Lloyd-Max gaussianos universales tras una rotacion ConvRot-256. Segun la model card, ahorra 38,3 GiB (-14,9 %) frente a MAGI-2-SwiGLU-535 y 37,6 GiB (-14,7 %) frente a MAGI-2-W4A8-ConvRot, manteniendo una fidelidad SQNR de al menos 17,0 dB en la media armonica de 36 capas.

Es relevante ahora porque los modelos de generacion conjunta de audio y video de gran escala son muy costosos de servir, y esta ficha documenta una via de reduccion de huella con licencia comunitaria no comercial, lo que obliga a los desarrolladores a evaluar con cuidado tanto el rendimiento como los terminos legales antes de integrarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion MoE conjunto de audio y video (base: sand-ai/MAGI-2) |
| Parametros totales | 253.714.789.687 (metadatos del Hub); el modelo base se describe como MoE de 482.000 millones |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (INT8 tensorwise), 5/4/3/2-bit Lloyd-Max gaussianos, FP16 y FP32 en componentes protegidos |
| Idiomas soportados | no disponible |
| Licencia | magi-model-community-license (uso no comercial) |
| Formato de pesos | safetensors (indexados en model.safetensors.index.json) |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusion MoE que genera conjuntamente audio y video. En esta version cuantizada se protegen las capas de frontera multimodal (L00 y L39) en bf16 sin perdidas, las capas internas multimodales (L01 y L38) en INT8 tensorwise, las proyecciones densas de las capas MoE (qkv, proj, split, merge, shared y modality) en INT8 con ConvRot-256 por fila, y las normas, routers, sinks, linear_g y mhc_* en fp32. El backbone protegido ocupa 20,27 GiB.

Las 36 capas MoE enrutadas (L02-L37) se cuantizan con el metodo SN-LM-367: ordenacion fuera de linea de super-neuronas por experto segun imp[e,j] = ||W_gate[e,j,:]||_2 * ||W_down[e,:,j]||_2, clasificacion de cada capa por la fraccion de energia del cuartil inferior (q3_energy_frac), intercalado estridado en bloques de 256 dentro de cada tier antes de la rotacion Hadamard ConvRot-256, y codebooks Lloyd-Max gaussianos universales N(0,1) con escalas FP16 por fila y por tier en W_down. La model card no detalla los datos de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Generacion de audio asociado a la salida de video.
- Generacion de video a partir de imagen (image-to-video).
- Inferencia con cuantizacion mixta de precision en capas MoE enrutadas.
- Ejecucion acelerada con kernels Triton sobre la rotacion ConvRot-256.
- Capacidades de tool calling, agentes, razonamiento y matematiicas: no disponible.

## Casos de uso

- Prototipado de generacion texto-a-video con audio sincronizado: el pipeline text-to-video del modelo permite producir clips con pista sonora en entornos de investigacion donde no se requiere uso comercial.
- Experimentacion academica con cuantizacion de MoE: las utilidades de SN-LM-367 (ordenacion por importancia, intercalado y codebooks Lloyd-Max) sirven como caso de estudio reproducible sobre sesgo de energia neuronal.
- Evaluacion de compromiso precision-tamano en inferencia local: el checkpoint permite medir el impacto de 3,67 bpp efectivos frente a variantes W4A8 y SwiGLU-535 en la misma GPU.
- Integracion en pipelines de Difusion con Triton: los kernels Triton incluidos en la descripcion permiten desplegar la rotacion y de-cuantizacion en un servidor con soporte de Triton.
- Pruebas de fidelidad de ruta MoE: la preservacion documentada de mas del 99,3 % del enrutado Top-8 hace del modelo un candidato para validar que la cuantizacion no altera la seleccion de expertos en produccion experimental.
- Investigacion sobre generacion image-to-video condicionada: el soporte de image-to-video permite estudiar transferencia de estilo y coherencia temporal desde una imagen semilla.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar como MMLU, HumanEval o GSM8K. Los unicos datos de rendimiento disponibles son metricas internas de cuantizacion:

| Metrica | Valor |
|---|---|
| Precision efectiva MoE enrutado | 3,67 bpp |
| Tamano del checkpoint de transformer | 218,47 GiB (234,58 GB) |
| Ahorro frente a MAGI-2-SwiGLU-535 | -38,3 GiB (-14,9 %) |
| Ahorro frente a MAGI-2-W4A8-ConvRot | -37,6 GiB (-14,7 %) |
| SQNR armonica SwiGLU7 (36 capas) | >= 17,0 dB |
| Preservacion de enrutado Top-8 | > 99,3 % |

## Requisitos de hardware

- VRAM estimada: el repo ocupa 257,9 GB y el checkpoint de transformer 218,47 GiB, por lo que la inferencia requiere al menos 234 GB de memoria en el dispositivo o un esquema de descarga por capas desde disco.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano, se necesita hardware de clase H100/H200 o multi-GPU de gama alta.
- Compatibilidad con GPU de consumo: no cabe en tarjetas consumer tipo RTX 4090 de 24 GB.
- Opciones de despliegue: inferencia con Triton (los kernels ConvRot-256 dependen de Triton); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Tamano en disco |
|---|---|---|---|---|---|
| MAGI-2-SN-LM-367 | 253.714.789.687 | no disponible | Mixta (8-bit, Lloyd-Max 5/4/3/2-bit) | No comercial | 257,9 GB |
| MAGI-2-SwiGLU-535 | no disponible | no disponible | Mixta | No comercial | 256,8 GiB |
| MAGI-2-W4A8-ConvRot | no disponible | no disponible | W4A8 | No comercial | 256,1 GiB |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: la model card no aporta evaluaciones de calidad perceptiva ni de alucinacion en video o audio.
- Limitaciones de idioma y contexto: los idiomas soportados y la longitud de contexto no estan documentados.
- Restricciones de licencia: uso exclusivamente no comercial bajo la MAGI Model Community License Agreement v1.0; todo uso por o para una organizacion con animo de lucro, incluida la inferencia alojada gratuita, exige licencia escrita de Sand AI.
- La seccion V.2 prohibe usar el modelo o sus salidas para desarrollar o mejorar otros modelos de IA sin autorizacion previa escrita.
- Es una modificacion no oficial: Sand AI no respalda este checkpoint; hay que conservar la licencia, el aviso (NOTICE) y la atribucion e informar a los receptores de las mismas restricciones.
- En produccion, la dependencia de kernels Triton y el coste de memoria de 234 GB limitan seriamente el despliegue a entornos especializados.

## Enlaces

- Hugging Face: https://huggingface.co/mesmertech/MAGI-2-SN-LM-367
- Modelo base MAGI-2 (Sand AI): https://huggingface.co/sand-ai/MAGI-2
- Contacto de licencia comercial: opensource@sand.ai
