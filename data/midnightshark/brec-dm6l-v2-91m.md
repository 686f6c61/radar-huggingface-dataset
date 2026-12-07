# Midnightshark/BReC-DM6L-v2-91M

## Resumen

BReC-DM6L-v2-91M es un modelo de lenguaje base de 90,73 millones de parámetros desarrollado por Midnightshark, publicado bajo licencia Apache 2.0 y entrenado exclusivamente en inglés. Se trata de la ampliación del checkpoint BReC-DM6L-v2-50M mediante una técnica propietaria denominada Function-Preserving Engram-Grow, que ensancha la memoria condicional de N-gramas de complejidad O(1) desde 9,43M hasta 37,70M de parámetros de lookup. La arquitectura combina atención híbrida con sliding-window attention, ausencia de codificación posicional rotatoria (NoPE) y capas DeltaNet, orientadas a contexto largo con coste de caché KV constante.

El modelo se ha entrenado con 6.949 ventanas disjuntas durante una época, combinando replay de preentrenamiento al 50/50 con síntesis on-policy generada por Qwen3-4B-4bit y destilación por prefijo de bytes entre tokenizadores distintos (BPM, Wang et al., arXiv:2607.22334), además de Span-RepKD sobre la penúltima capa h_g4. Su propuesta de valor es inusual para su tamaño: mantiene una caché KV de 2.242,02 KB a 8 KB de contexto, idéntica a la del modelo de 61M del que deriva y 6,45 veces menor que un Transformer denso de 18M, con un throughput de 818,5 tok/s en decodificación estática BF16 de 8K sobre un Apple Mac Studio M4 Max.

Es relevante ahora porque demuestra que es posible escalar la memoria de lookup de un modelo pequeño sin incrementar el coste de caché ni ralentizar la decodificación, y publica una paridad verificada de 4,77e-5 (FP32) frente a MLX en PyTorch standalone. No obstante, el propio autor reconoce que aproximadamente el 95% de la mejora sobre la versión de 50M proviene de los datos SeqKD on-policy y del Engram-Grow, no de los términos auxiliares de destilación, y que la exposición total de entrenamiento (~0,52B tokens) sitúa al modelo en un régimen de token-starvation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con sliding-window attention, NoPE, capas DeltaNet y memoria condicional de N-gramas Engram |
| Parametros totales | 90.733.905 (91,06M reportados; 90,47M de inferencia) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8 KB en decodificación estática; demo interactiva de 32 KB; global_cap de 4096 en el motor estático |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16), con código PyTorch standalone incluido en el repo |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido que sustituye la atención completa por una combinación de sliding-window attention y capas DeltaNet, sin codificación posicional rotatoria (NoPE). El componente diferencial es Engram, una memoria condicional de N-gramas de coste O(1) que actúa como tabla de lookup y que en esta versión se ha ensanchado cuatro veces (engram_d_emb_head de 24 a 96 en engram_g2 y engram_g4), pasando de 9,43M a 37,70M parámetros de lookup. Este diseño mantiene la caché KV constante en 2.242,02 KB a 8 KB de contexto, sin sobrecoste respecto al modelo de 61M del que deriva.

El entrenamiento combina 6.949 ventanas disjuntas durante una época con replay de preentrenamiento al 50/50. Sobre esa base se aplica síntesis on-policy generada por Qwen3-4B-4bit y destilación cross-tokenizer mediante byte-prefix (BPM, Wang et al., arXiv:2607.22334), junto con Span-RepKD sobre la penúltima capa h_g4. La exposición total es de aproximadamente 0,52B tokens, es decir, unos 10 tokens por parámetro sobre el núcleo denso. El autor documenta una ablación controlada 1:1 en la que el entrenamiento Pure CE alcanza WT-103 = 1,4195 y 5-QA BN = 50,03%, frente a 1,4189 y 50,31% con PrefixBridge-KL + Span-RepKD, lo que atribuye el grueso de la mejora a los datos y al Engram-Grow.

## Capacidades

- Generación de texto autoregresiva en inglés, con decodificación estática verificada a 818,5 tok/s en BF16 8K.
- Modelado de lenguaje base: no se distribuye como modelo instruct en este checkpoint (existe un checkpoint Instruct separado, BReC-DM6L-v2-91M-Instruct).
- Razonamiento de sentido común y QA de opción múltiple a nivel de modelo pequeño: ARC-Easy 38,34%, SciQ 69,10%, WinoGrande-XL 50,99%, PIQA-1k 59,00%.
- Capacidad de DocQA de contexto largo en el checkpoint Instruct asociado: 100% en n=64 sobre 32 KB según la model card.
- Identificación algorítmica zero-leak sobre 1500M: 99,5% (199/200).
- Soporte de contexto largo con caché KV constante gracias a la combinación de sliding-window attention, NoPE y DeltaNet.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Experimentación en investigación sobre arquitecturas híbridas de atención: el modelo sirve como banco de pruebas reproducible para estudiar Engram, DeltaNet y NoPE en un tamaño de 91M con paridad PyTorch/MLX verificada a 4,77e-5.
- Prototipado de completado de código en local: el ejemplo de la model card genera una firma de función Python (binary_search) y completa 48 tokens, adecuado para autocompletado ligero en entornos sin GPU dedicada.
- DocQA sobre documentos de hasta 32 KB: el checkpoint Instruct reporta 100% en n=64 sobre 32 KB, útil para responder preguntas sobre contratos, manuales o artículos acotados en inglés.
- Despliegue en hardware de consumo y Apple Silicon: con 90,47M parámetros de inferencia y 0,2 GB de repo, cabe en cualquier portátil moderno y se ejecuta a 818,5 tok/s en un M4 Max.
- Filtrado y clasificación de texto a pequeña escala: sus resultados en BoolQ-1k (53,30%) y ARC-C ByteNorm (21,93%) permiten usarlo como baseline en tareas de QA binaria y razonamiento científico elemental.
- Generación de datos sintéticos y destilación: dado su pipeline de entrenamiento con SeqKD, puede emplearse como alumno o profesor auxiliar en experimentos de destilación cross-tokenizer con BPM.
- Evaluación de eficiencia de caché KV: su caché constante de 2.242,02 KB a 8 KB lo convierte en un caso de referencia para comparar motores de inferencia y estrategias de atención.

## Benchmarks y rendimiento

| Métrica | BReC-DM6L-v2-50M (61,02M) | BReC-DM6L-v2-91M (91,06M) | Delta |
|---|---|---|---|
| WikiText-103 BPB (externo) | 1,4397 | 1,4189 | -0,0208 BPB |
| LAMBADA-1k EM | 11,70% | 13,00% | +1,30% |
| ARC-Easy (Acc / ByteNorm) | 37,79% / 36,99% | 38,34% / 37,46% | +0,55% / +0,47% |
| SciQ (Acc) | 68,30% | 69,10% | +0,80% |
| WinoGrande-XL | 49,80% | 50,99% | +1,19% |
| HellaSwag-1k ByteNorm | 34,70% | 35,00% | +0,30% |
| PIQA-1k | 58,10% | 59,00% | +0,90% |
| Media 5 tareas QA ByteNorm | 49,58% | 50,31% | +0,73% |
| ARC-C BN / OBQA BN / BoolQ-1k | no disponible | 21,93% / 27,20% / 53,30% | media 34,14% |
| Algo ID zero-leak 1500M | 99,5% | 99,5% (199/200) | sin cambio |
| Code 2K / Code 16K / Edu 2K BPB interno | 0,6086 / 0,3961 / 1,1730 | 0,6124 / 0,3994 / 1,1772 | +0,0038 / +0,0033 / +0,0042 |
| Caché KV 8 KB / decodificación fría BF16 8K | 2.242,02 KB / 824 tok/s | 2.242,02 KB / 818,5 tok/s | 0 KB de sobrecoste |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia en bfloat16 (90,47M parámetros de inferencia); el repo completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; el autor reporta cifras en Apple Mac Studio M4 Max, no en GPU NVIDIA.
- Cabe en GPU de consumo: sí, en cualquier RTX (incluidas series 20xx en adelante), GTX 16xx, así como en Apple Silicon y CPU.
- Opciones de despliegue: código PyTorch standalone incluido en el repo (brec_dm6l_v2_torch.py) con StaticBReCDM6LV2TorchEngine; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 24,99 ms de prefill y 818,5 tok/s de decodificación estática BF16 8K en M4 Max; paridad FP32 de 4,77e-5 y 4,96e-5 en el motor KV estático frente a MLX.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BReC-DM6L-v2-91M | 90,73M | 8 KB estático / 32 KB demo | Apache 2.0 | Hugging Face + GitHub | Caché KV constante, 818,5 tok/s en M4 Max |
| BReC-DM6L-v2-50M | 61,02M | no disponible | Apache 2.0 | Hugging Face | Predecesor directo; WT-103 1,4397, 5-QA 49,58% |
| Transformer denso de 18M (referencia del autor) | 18M | no disponible | no disponible | no disponible | Caché KV 6,45x mayor que la del 91M según la model card |
| Qwen3-4B-4bit | 4B (aprox.) | no disponible | no disponible | no disponible | Usado como generador de datos on-policy en el entrenamiento |

## Limitaciones y advertencias

- Token-starvation: la exposición total es de ~0,52B tokens (~10 tok/parámetro sobre el núcleo denso), por lo que la síntesis abierta de Python y el recuerdo de conocimiento del mundo quedan acotados por el presupuesto de preentrenamiento.
- Engram parcialmente despierto: el Engram-Grow post-hoc solo activó las +28,3M columnas de lookup añadidas hasta un ~46,1% RMS respecto a las columnas preentrenadas.
- Atribución de mejoras: en la ablación 1:1, el Pure CE alcanza resultados prácticamente idénticos (1,4195 vs 1,4189 en WT-103; 50,03% vs 50,31% en 5-QA), dentro del error binomial de una sola semilla; los términos KL/RepKD aportan un margen mínimo.
- Idiomas: entrenado solo en inglés; no se documenta soporte multilingüe.
- Contexto: la ventana estática verificada es de 8 KB, con demo de 32 KB; no hay datos publicados sobre degradación más allá de ese rango.
- Es un checkpoint base, no instruct: no incluye alineación RLHF/DPO en este repositorio; para instrucciones debe usarse BReC-DM6L-v2-91M-Instruct.
- Sin soporte documentado de tool calling, agentes, visión ni audio.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantías ni datos de sesgos publicados; al ser un modelo pequeño y con exposición limitada, el riesgo de alucinación en conocimiento factual es alto.
- No se han publicado resultados de benchmarks frente a modelos de tamaño similar de otros autores; las comparativas disponibles son internas contra el propio 50M y referencias del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Midnightshark/BReC-DM6L-v2-91M
- Checkpoint predecesor: https://huggingface.co/Midnightshark/BReC-DM6L-v2-50M
- Checkpoint Instruct: https://huggingface.co/Midnightshark/BReC-DM6L-v2-91M-Instruct
- GitHub: https://github.com/Mid-NIGHTSHARK/BReC-DM6L
- Demo Colab 32 KB: https://colab.research.google.com/github/Mid-NIGHTSHARK/BReC-DM6L/blob/main/export/BReC_DM6L_v2_91M_Demo.ipynb
- Paper BPM (Wang et al.): arXiv:2607.22334
