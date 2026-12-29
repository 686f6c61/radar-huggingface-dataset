# ImmortalPie/Pie-H3-Fast4B-CLIP

## Resumen
Pie-H3-Fast4B-CLIP es un codificador de texto multimodal (CLIP) de un solo archivo para ComfyUI, publicado por ImmortalPie como fine-tuning destilado del modelo base PrunaAI/P-Image-OSS. Combina un backbone Qwen3-VL-4B con un conector de texto de 5 capas (arquitectura `p-h3-image_text_encoder`) y se destila de forma conjunta frente al teacher `qwen3vl_32b_minimax_h3_int8_convrot`, cubriendo datos de vídeo MiniMax H3, diálogo/audio, cámara/acción e I2V/Ref2V con medios reales.

Su propósito es sustituir al codificador de texto de 32B (25,28 GiB) en flujos MiniMax H3 de ComfyUI con una huella de 4,77 GiB (INT8) o 3,28 GiB (NVFP4 Blackwell), permitiendo que el CLIP coexista con el DiT de 18,81 GB en GPUs de 32 GB sin expulsarlo. En una RTX 5090 con 124 fotogramas a 1 MP, la generación completa pasa de 93,70-99,84 s con el 32B a 41,68 s en caliente (2,25x-2,40x más rápido, 52-58 s ahorrados por clip).

Es relevante ahora porque ofrece cuantización nativa INT8 ConvRot y NVFP4 mediante `comfy_kitchen`, carga directa con el nodo Load CLIP estándar (`type: minimax`) sin nodos personalizados, y supera al encoder stock `p-h3-image_text_encoder_int8_convrot` en todos los conjuntos de validación retenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL-4B con conector de texto de 5 capas (`p-h3-image_text_encoder`) |
| Parametros totales | 4B en el backbone Qwen3-VL (tamaño de archivo 4,77 GiB INT8 / 3,28 GiB NVFP4) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 ConvRot (`4.77 GiB`), NVFP4 Blackwell (`3.28 GiB`) |
| Idiomas soportados | No disponible |
| Licencia | `minimax-h3-community-license-agreement` (tipo `other`) |
| Formato de pesos | safetensors |
| Libreria | minimax-h3 |
| Tamano del repo | 8,7 GB |
| Modelo base | PrunaAI/P-Image-OSS (finetune) |
| Descargas / likes | 2.534 / 1 |

## Arquitectura y entrenamiento
El modelo parte de un backbone Qwen3-VL-4B al que se añade un conector de texto de 5 capas, siguiendo la arquitectura `p-h3-image_text_encoder`. Se ha destilado de forma conjunta frente al teacher `qwen3vl_32b_minimax_h3_int8_convrot` sobre datos de vídeo, diálogo y audio, cámara y acción, y datos I2V/Ref2V de medios reales con marcadores `<Picture>`, `<Audio>` y `<Video>`. El resultado es un encoder de texto/vídeo/multimodal compacto con la misma interfaz de tokens que el modelo base.

Incluye cuantización nativa en dos variantes: INT8 ConvRot, con soporte universal en Tensor Cores SM >= 7.5 (Turing, RTX 20-50), y NVFP4 para Blackwell (SM >= 10.0). Según la model card, la versión INT8 no presenta pérdida de cuantización frente a la validación en BF16. No se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO.

## Capacidades
- Codificación de texto y multimodal (texto, imagen, audio y vídeo) como text encoder para MiniMax H3 en ComfyUI.
- Procesamiento de tokens de visión con alineación de límites `<|vision_start|>` y `<|vision_end|>`.
- Soporte de I2V y Ref2V con referencias de imagen, audio y vídeo.
- Manejo de prompts de diálogo, señalización, física de acción y cortes multi-plano.
- Funcionamiento en modo T2V (texto a vídeo) dentro de flujos ComfyUI.
- Carga directa en el nodo Load CLIP (`type: minimax`) sin nodos personalizados.
- Dos variantes de precisión (INT8 ConvRot para SM >= 7.5, NVFP4 para SM >= 10.0).
- No se documentan capacidades de tool calling, function calling ni modo thinking.

## Casos de uso
- Generación de vídeo texto-a-vídeo (T2V) en ComfyUI: sustituye al CLIP de 32B para prompts de escena, diálogo y audio, con 0,053 s de codificación de texto en caliente y sin expulsar el DiT de la VRAM.
- Producción de vídeo de referencia (Ref2V/I2V): procesa referencias de imagen, audio y vídeo en 0,158 s en caliente con 5,10 GB de pico, adecuado para pipelines que encadenan varias referencias por clip.
- Generación de escenas con diálogo y audio por capas: la card muestra mejoras en la asignación de voces y en el respeto a indicaciones de música ambiental, evitando alucinaciones visuales como un guitarrista inexistente.
- Prototipado rápido en GPUs de consumo: con 3,28 GiB en NVFP4 (3,85 GB reservados) cabe en RTX 50 junto a un DiT de 18,81 GB en 32 GB de VRAM, habilitando flujos completos en máquinas de gama alta de escritorio.
- Escenas de acción y multi-plano: la card documenta pruebas con tomas de coche de rally con física de barro y cortes entre planos, donde el modelo mantiene coherencia multi-plano en prompts densos.
- Sustitución directa en flujos ComfyUI existentes: al ser un archivo único con tipo de CLIP `minimax`, permite intercambiar el encoder sin tocar el grafo (mismas semillas, DiT y VAE).
- Evaluación offline de prompts: útil para iterar prompts de guion y diálogo antes de renderizar, ya que la codificación de texto tarda decenas de milisegundos en caliente.

## Benchmarks y rendimiento
Resultados de la model card frente al encoder stock `p-h3-image_text_encoder_int8_convrot` en particiones retenidas estrictamente:

| Metrica | Stock 4B INT8 | Pie-H3-Fast4B (incl. NVFP4) | Delta |
|---|---|---|---|
| Alineacion `<|vision_start|>` (coseno) | 0,7352 | 0,9737 | +0,2385 |
| Alineacion `<|vision_end|>` (coseno) | 0,9069 | 0,9653 | Rel-L2 0,445 -> 0,262 |
| Ref2V texto post-vision (coseno) | 0,9264 | 0,9681 | +0,0417, -13,2 % Rel-L2 |
| Ref2V parches de vision (coseno) | 0,8656 | 0,8859 | +0,0203 |
| T2V/dialogo/accion text (coseno) | 0,9400 | 0,9459 | +0,0059 |
| Suite Stage 0.5 (coseno) | 0,9473 | 0,9538 | +0,0065 |

Rendimiento end-to-end en RTX 5090 (124 fotogramas a 1 MP, LoRA DMAD de 4 pasos, DiT INT8 de 18,81 GB, VAE `pie_h3_fast24_mt_crisp`):

| Encoder (CLIP) | Peso | Expulsa DiT | Fase CLIP | Tiempo end-to-end |
|---|---|---|---|---|
| `qwen3vl_32b_minimax_h3_int8_convrot` | 25,28 GiB | Si | ~49,9 s | 93,70-99,84 s |
| `p-h3-image_text_encoder_int8_convrot` | 4,77 GiB | No | ~5,8 s parcial | 55,89-60,68 s |
| `pie_h3_fast4b_clip_int8_convrot` | 4,77 GiB | No | ~2,78 s en caliente | 41,68 s en caliente |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son comparaciones de coseno y tiempos de ejecucion del propio autor.

## Requisitos de hardware
- VRAM en inferencia: 5,03 GB asignados / 5,10 GB reservados para INT8 ConvRot; 3,55 GB asignados / 3,85 GB reservados para NVFP4.
- GPUs compatibles: INT8 ConvRot requiere SM >= 7.5 (Turing en adelante, RTX 20-50); NVFP4 requiere SM >= 10.0 (Blackwell, RTX 50).
- Cabe en GPU de consumo: si, en RTX 20 series o superiores con la variante INT8; la NVFP4 solo en RTX 50. En un flujo completo con DiT de 18,81 GB, el pico observado es de 26,0 GB asignados / 31,8 GB reservados en RTX 5090 (32 GB).
- Despliegue: ComfyUI integrado con el nodo Load CLIP (`type: minimax`), sin nodos personalizados. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,053 s de codificacion de texto en caliente, 0,158 s de codificacion Ref2V en caliente; 41,68 s end-to-end en RTX 5090 con la configuracion indicada.
- Consejo de rendimiento de la card: desactivar Auto-offload CLIP con encoders de 3,3-4,8 GiB ahorra 3-4 s por generacion en GPUs de 32 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Peso | VRAM pico (asignada/reservada) | Contexto | Licencia | Notas |
|---|---|---|---|---|---|---|
| Pie-H3-Fast4B-CLIP INT8 | 4B | 4,77 GiB | 5,03 / 5,10 GB | No disponible | MiniMax H3 Community | Encoder recomendado; 41,68 s end-to-end en RTX 5090 |
| Pie-H3-Fast4B-CLIP NVFP4 | 4B | 3,28 GiB | 3,55 / 3,85 GB | No disponible | MiniMax H3 Community | Solo SM >= 10.0; 31 % mas pequeno que INT8 |
| `p-h3-image_text_encoder_int8_convrot` (stock) | 4B | 4,77 GiB | 26,1 / 31,8 GB (flujo completo) | No disponible | MiniMax H3 Community | Peor coseno en todas las particiones retenidas |
| `qwen3vl_32b_minimax_h3_int8_convrot` (teacher) | 32B | 25,28 GiB | 29,5 / 31,8 GB | No disponible | MiniMax H3 Community | Mayor adherencia a prompts densos; 93,7-99,8 s end-to-end |
| `qwen3vl_32b_minimax_h3_nvfp4_awq` | 32B | 14,61 GiB | No disponible | No disponible | MiniMax H3 Community | 99,67 % texto / 98,48 % vision coseno frente a 32B INT8 |

## Limitaciones y advertencias
- La licencia es `minimax-h3-community-license-agreement` (etiqueta `other`): conviene revisar los terminos del enlace de licencia antes de cualquier uso comercial.
- El modelo esta disenado como text encoder de MiniMax H3 en ComfyUI; no se documenta uso generalista como modelo de chat ni de generacion de texto libre.
- La variante NVFP4 solo funciona en GPUs Blackwell (SM >= 10.0); en sm_75 a sm_90 hay que usar INT8.
- En prompts extremadamente largos o guiones densos, el teacher de 32B ofrece mayor adherencia segun la propia card (se recomienda ese modelo si hay margen de VRAM y tiempo).
- Riesgo de alucinacion en la generacion downstream: la card documenta que el encoder stock interpreta literalmente indicaciones de audio ambiental y anade elementos no pedidos; este fine-tuning lo mitiga, pero no hay garantia general.
- No se declaran idiomas soportados ni longitud de contexto; son datos desconocidos para planificar aplicaciones multilingues o de contexto extenso.
- Tamaño del repo (8,7 GB) considerable pese a que cada archivo pesa entre 3,28 y 4,77 GiB.
- No hay datos publicados de sesgos, evaluaciones estandar ni soporte de herramientas/agentes.

## Enlaces
- Hugging Face: https://huggingface.co/ImmortalPie/Pie-H3-Fast4B-CLIP
- Modelo base: https://huggingface.co/PrunaAI/P-Image-OSS
- Licencia / repositorio MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Encoders oficiales MiniMax-H3 en Comfy: https://huggingface.co/Comfy-Org/MiniMax-H3
