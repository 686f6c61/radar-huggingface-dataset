# kingjones777/DiffusionGemma-26B-A4B-it-ROCmFP4-GGUF

## Resumen

DiffusionGemma-26B-A4B-it-ROCmFP4-GGUF es una coleccion de cuantizaciones GGUF en formatos ROCmFP4 y ROCmFPX del modelo `google/diffusiongemma-26B-A4B-it`, publicada por el usuario kingjones777. Se trata de un modelo de lenguaje de tipo mixture-of-experts (MoE) con 25.250.987.068 parametros totales y aproximadamente 4.000 millones activos, 128 expertos con top-8, disenado para ejecutarse en GPU AMD con arquitectura RDNA3.5 / Strix Halo (gfx1151).

La diferencia clave frente a un modelo autorregresivo al uso es que se trata de un modelo de difusion por bloques: desruifica en paralelo un lienzo de 256 tokens a lo largo de N pasos, en lugar de generar token a token. El repositorio ofrece cuatro variantes con precisiones medias entre 4,57 y 8,39 bits por peso, con tamanos de 14,43 GB a 26,49 GB. Es relevante porque demuestra que las cuantizaciones de 4 bits no siempre son las mas rapidas en modelos de difusion: al estar el cuello de botella en coma flotante y no en ancho de banda, la variante de 8 bits (24,68 GiB) ejecuta cada paso mas rapido que la de 4 bits (13,46 GiB).

Requiere binarios especificos (`llama-diffusion-cli` o `llama-diffusion-gemma-server`) y un fork de llama.cpp con soporte de tensores ROCmFPX, ya que `llama-server` de la version principal no es compatible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con difusion por bloques (block-diffusion), 128 expertos, top-8 |
| Parametros totales | 25.250.987.068 (25,25 B) |
| Parametros activos | Aproximadamente 4 B (~4B segun model card) |
| Longitud de contexto | No disponible (lienzo de desruificacion de 256 tokens por paso) |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits/peso), ROCmFPX 6 y 8 bits (6,5 y 8,25 bits/peso), Q4_0, Q6_K, Q8_0 en embeddings y capas selectas |
| Idiomas soportados | No disponible |
| Licencia | Gemma |
| Formato de pesos | GGUF (ROCmFP4 / ROCmFPX, fork de llama.cpp) |

Variantes disponibles en el repositorio:

| Fichero | Cuantizacion | Bits/peso medio | Tamano | Pasos | Decode e2e |
|---|---|---:|---:|---:|---:|
| `diffusiongemma-26B-A4B-it-Q4_0_ROCMFP4_COHERENT.gguf` | 4 bits | 4,57 | 14,43 GB | 21 | 26,03 t/s |
| `diffusiongemma-26B-A4B-it-Q6_0_ROCMFPX_AGENT.gguf` | Mixta 6/8 bits | 7,42 | 23,42 GB | 18 | 21,08 t/s |
| `diffusiongemma-26B-A4B-it-Q8_0_ROCMFPX.gguf` | 8 bits | 8,27 | 26,1 GB | 16 | 37,85 t/s |
| `diffusiongemma-26B-A4B-it-Q8_0_ROCMFPX_AGENT.gguf` | 8 bits | 8,39 | 26,49 GB | 15 | 41,18 t/s |

Los routers, las capas de normalizacion y las escalas se mantienen en FP32. El embedding de entrada usa Q6_K en la variante de 4 bits y Q8_0 en las demas. El repositorio ocupa 90,5 GB en total.

## Arquitectura y entrenamiento

El modelo base es `google/diffusiongemma-26B-A4B-it`, un transformer MoE con 128 expertos y enrutamiento top-8, 25,25 B de parametros totales y unos 4 B activos. En lugar de decodificar autoregresivamente, emplea difusion por bloques: desruifica en paralelo un lienzo de 256 tokens durante N pasos controlados por un planificador dependiente de la entropia del propio modelo. El argumento `--diffusion-steps` se ignora: la parada se produce cuando se cumple el presupuesto de entropia.

No se dispone en la informacion proporcionada de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si el modelo paso por RLHF o DPO. Tampoco se incluye cabecera de borrador MTP (multi-token prediction) ni modulo `mmproj`, por lo que el modelo es solo de texto. Se indica que `tie_word_embeddings: true`, lo que implica que `--output-tensor-type` no tiene efecto y solo `--token-embedding-type` permite ajustar la precision del embedding.

ROCmFP4 es un formato de 4 bits disenado para GPU AMD: ocupa 4,5 bits por peso con dos escalas por cada 32 pesos. Los tensores ROCmFP4 y ROCmFPX provienen del fork ROCmFPX de llama.cpp y no existen en la version principal; cargarlos exige un build compatible con dichos tipos.

## Capacidades

- Generacion de texto conversacional en modo chat (pipeline `text-generation`, tag `conversational`).
- Generacion de codigo y prosa (el autor recomienda validar la calidad con pruebas de generacion de codigo, no solo con preguntas factuales).
- Razonamiento y respuesta a preguntas factuales (el autor menciona pruebas de "needle-in-haystack" y gates factuales).
- Desruificacion paralela de un lienzo de 256 tokens, con lo que la longitud de salida se puede planificar por bloques (por ejemplo, `-n 512` para dos bloques).
- Ejecucion sobre GPU AMD Strix Halo (gfx1151) mediante ROCm, con el backend HIP funcionando en ROCm 7.2.4 sin enlazar librerias Vulkan.
- No dispone de vision (no hay `mmproj`), ni de cabecera MTP, ni de capacidades de audio.
- No se detalla soporte de tool calling ni de agentes; el tag `AGENT` de dos variantes hace referencia al build/clasificacion del fichero de cuantizacion, no a una funcionalidad documentada de agentes.

## Casos de uso

- Generacion de texto conversacional en local sobre Strix Halo: el modelo puede ejecutarse en un equipo con iGPU AMD gfx1151 usando llama-diffusion-gemma-server, aprovechando la ventaja de que 8 bits ejecuta mas rapido que 4 bits en este hardware.
- Generacion de codigo con validacion en canal: validar primero el pipeline con un gate de calidad de codigo que detecte salidas degeneradas (el autor observo colapso a 8 pasos que las pruebas factuales no detectaron).
- Evaluacion comparativa de decodificacion por difusion frente a autorregresiva: comparar `diffusiongemma-26B-A4B-it` frente a su hermano autorregresivo `Gemma-4-26B-A4B-it` (54,39 t/s sin borrador en el mismo equipo) midiendo curvas por longitud de salida.
- Investigacion de cuantizacion en GPU AMD: usar las cuatro variantes para medir el efecto de precision en regimens compute-bound y validar la eficacia de ROCmFP4 frente a ROCmFPX.
- Investigacion de planificadores de difusion: experimentar con `--diffusion-eb-entropy-bound 0.8 --diffusion-eb-confidence 0.05` para reducir pasos manteniendo la calidad (el autor lo demuestra con un incremento de 45,3 a 53,56 t/s).
- Generacion de respuestas completas de lienzo largo (por ejemplo, bloques de hasta 512 tokens) donde la latencia de un unico paso amortiza el coste total de la desruificacion.
- Pruebas de robustez y deteccion de colapsos: usar respuestas largas de codigo para detectar dobles impresiones de respuestas (por ejemplo `391391`) o cortes a mitad de lienzo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Solo hay metricas de velocidad y de pasos, facilitadas por el autor:

| Variante | Pasos | ms por paso | Throughput e2e | Notas |
|---|---:|---:|---:|---|
| Q4_0 ROCmFP4 COHERENT | 21 | ~468 | 26,03 t/s | 13,46 GiB |
| Q6_0 ROCmFPX AGENT | 18 | — | 21,08 t/s | 21,82 GiB |
| Q8_0 ROCmFPX | 16 | — | 37,85 t/s | 24,32 GiB |
| Q8_0 ROCmFPX AGENT | 15 | ~414 | 41,18 t/s | 24,68 GiB |
| Q8_0 (mainline) con ajuste de planificador | 12 | ~398 | 53,56 t/s | `--diffusion-eb-entropy-bound 0.8 --diffusion-eb-confidence 0.05`, mediana de 5 ejecuciones |
| Q8_0 con `-n 512` | — | — | 55,3 t/s | dos bloques |

Punto clave reportado: con 8 pasos el modelo alcanza 78,5 t/s pero produce salida degenerada (`"list1111 ****"`), mientras los gates factuales seguian pasando. El autor fija 12 pasos como minimo para salida limpia de lienzo completo.

## Requisitos de hardware

- GPU objetivo: AMD RDNA3.5 / Strix Halo (gfx1151). El autor probo HIP sobre ROCm 7.2.4.
- VRAM estimada: al menos 14,5 GB para la variante de 4 bits; 24 a 27 GB para las variantes de 6 y 8 bits.
- Almacenamiento: el repositorio completo ocupa 90,5 GB; basta con descargar la variante deseada (de 14,43 a 26,49 GB).
- Recomendacion del autor: tomar la de 8 bits salvo escasez de disco, porque en gfx1151 la 4 bits es mas lenta por la descompresion software de FP4 en pasos con batch 256.
- No cabe en GPU consumer NVIDIA/AMD convencionales con 16 GB en las variantes de 8 bits; solo la de 4 bits encaja en 16 GB. No hay datos de RTX 4090 ni A100/H100: el formato ROCmFP4/ROCmFPX esta orientado a AMD.
- Despliegue: binarios `llama-diffusion-cli` y `llama-diffusion-gemma-server` procedentes de un fork ROCmFPX de llama.cpp. `llama-server` de la version principal no es compatible.
- Latencia: un prompt corto como "Say hi" cuesta 9 pasos y aproximadamente 4 s porque se desruifica siempre el lienzo completo de 256 tokens.
- Throughput e2e: 26,03 t/s (4 bits), 41,18 t/s (8 bits AGENT), 53,56 t/s con planificador ajustado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiffusionGemma-26B-A4B-it ROCmFP4/FPX (este) | 25,25 B totales, ~4 B activos | No disponible | 41,18 t/s (8 bits AGENT; 53,56 t/s ajustado) | Gemma | GGUF, fork llama.cpp |
| Gemma-4-26B-A4B-it ROCmFP4-GGUF (hermano autorregresivo, mismo receta) | 25,25 B totales | No disponible | 54,39 t/s sin borrador | Gemma | GGUF, ROCmFP4 |
| Modelos autorregresivos MoE equivalentes (Gemma 2/3 27B) | ~27 B totales | No disponible | No disponible | Gemma | GGUF, safetensors |

No hay comparativa con modelos de difusion para LLM dentro de la informacion disponible.

## Limitaciones y advertencias

- Riesgo de salida degenerada: por debajo de 12 pasos el modelo puede colapsar en texto incoherente aunque pase pruebas factuales cortas; hay que validar con generacion de codigo o prosa.
- Doble impresion ocasional en respuestas (por ejemplo `391391`) y corte mid-canvas en respuestas largas de codigo cuando el planificador detiene la generacion; el autor lo atribuye al comportamiento del decoder, no a la cuantizacion.
- El coste de difusion no depende de la longitud de la respuesta: incluso respuestas cortas cuestan varios pasos completos, por lo que no compite con modelos autorregresivos en tareas de turno rapido.
- Requiere binarios y tipos de tensor no presentes en llama.cpp principal (ROCmFPX); sin el fork adecuado el modelo no carga.
- Etiquetas y formatos ROCmFP4/ROCmFPX no son reconocidos todavia por Hugging Face, por lo que las etiquetas de la web pueden mostrar precisiones distintas a las reales del fichero.
- La licencia Gemma impone sus propias restricciones de uso comercial y redistribucion; hay que revisar sus terminos antes de desplegar en produccion.
- Idiomas soportados no especificados; no se garantiza calidad multilingue.
- No hay soporte de vision ni de borrador MTP; las tareas multimodales o de aceleracion por draft no estan cubiertas.
- El autor advierte que una cifra antigua de 0,73x t/s provino de un equipo con rocBLAS incapaz de cargar la libreria Tensile de gfx1151 y caida a Vulkan con sampler en CPU; no es representativa de este build.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/DiffusionGemma-26B-A4B-it-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/google/diffusiongemma-26B-A4B-it
- Hermano autorregresivo: https://huggingface.co/kingjones777/Gemma-4-26B-A4B-it-ROCmFP4-GGUF
- Fork ROCmFPX de llama.cpp: no disponible en la informacion proporcionada
