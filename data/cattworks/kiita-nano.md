# cattworks/kiita-nano

## Resumen

Kiita Nano v1.4.1 es un modelo de reconocimiento automático del habla (ASR) multilingüe de 450 millones de parámetros, desarrollado por cattworks como un ajuste fino del modelo base CohereLabs/cohere-transcribe-2.0-nano. Su rasgo diferencial es que está diseñado como un sistema puramente acústico: no incorpora ningún LLM externo ni etapa de traducción o post-edición, y en su lugar utiliza un mecanismo de sesgo contextual (Context-LoRA) combinado con una cabeza CTC de reconocimiento en la capa 12 para aplicar diccionarios personalizados de más de 10.000 términos en una sola pasada.

El modelo se distribuye en precisión nativa (BF16 con cabeza de alineamiento en F32, sin cuantizar) y soporta 14 idiomas, incluyendo español, inglés, alemán, francés, italiano, portugués, árabe, griego, japonés, coreano, neerlandés, polaco, vietnamita y chino. Frente al modelo base congelado, mejora el error medio en el conjunto de test de google/fleurs de 6,17% a 5,68% (−0,49 puntos porcentuales) sin datos de entrenamiento de LibriSpeech, manteniendo un WER de 2,60% en librispeech_test.other.

Su relevancia actual radica en que resuelve un problema práctico de producción: la transcripción de dominios con vocabulario especializado (nombres propios, terminología técnica, marcas) sin depender de un LLM de post-edición, lo que reduce latencia y coste computacional. Existe además una variante cuantizada en GGUF pensada para inferencia local en Metal, Vulkan y CPU con menos de 500 MiB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer acústico (CohereAsrV2ForConditionalGeneration) con cabeza CTC de reconocimiento en capa 12 y Context-LoRA fusionado |
| Parametros totales | 450 millones (según model card; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precisión nativa BF16/F32 en este repo; variante Q4_K/Q8_0 disponible en cattworks/kiita-nano-gguf |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (937 tensores: 880 BF16, 33 F32, 24 I64) |

## Arquitectura y entrenamiento

Kiita Nano se construye sobre CohereLabs/cohere-transcribe-2.0-nano mediante un ajuste fino con Context-LoRA v1.4.1 fusionado directamente en el checkpoint. El adaptador LoRA afecta a 95 proyecciones lineales distribuidas entre el decodificador, las capas superiores del codificador (19 a 23) y el proyector puente. Las capas del codificador 0 a 18 permanecen completamente congeladas, de modo que las salidas CTC de la capa 8 (resolución de 80 ms) y de frontera de palabra de la capa 18 (10 ms) son bit a bit idénticas a las del modelo original (max_abs_diff = 0.0).

El entrenamiento del adaptador se realizó sobre 28.023 registros en los 14 idiomas nativos, durante una época, con empty_prob=0.34, neg_prob=0.24, synth_positive_only=true y dedup_synth_per_epoch=true. Este diseño busca evitar fugas de información y trampas negativas, logrando un 0,0% de falsos positivos en trampas negativas y un 0,0% de alucinaciones en silencio en modo prompted greedy. El modelo incluye además una cabeza CTC de reconocimiento en la capa 12 (rec_ctc/, 24,0 MiB) para aplicar diccionarios de más de 10.000 términos en una sola pasada.

## Capacidades

- Reconocimiento automático del habla multilingüe en 14 idiomas (ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh).
- Sesgo contextual mediante diccionario personalizado con la etiqueta especial de inicio de contexto (startofcontext) en una sola pasada.
- Cabeza CTC de reconocimiento en capa 12 para detección de términos clave (CTC spotting) con diccionarios de más de 10.000 entradas.
- Modos de decodificación greedy y prompted, con variantes fast (prompt de 60 términos) y precision (rescorer dual AED/CTC).
- Sistema 100% acústico: sin LLM traductor externo ni etapa de post-edición GER.
- Preservación de timestamps a nivel de palabra (10 ms) y de segmento CTC (80 ms).
- Compatible con inferencia en transformers (requiere CohereAsrV2ForConditionalGeneration) y con despliegue vLLM.
- Sin capacidad de visión, audio generativo, tool calling ni razonamiento multi-paso (es un modelo ASR puro).

## Casos de uso

- Transcripción de reuniones y llamadas con vocabulario corporativo: el modelo aplica un diccionario de nombres de empleados, productos y siglas internas mediante el prompt de contexto, reduciendo el WER de 19,91% a 13,07% en modo fast y a 8,11% en modo precision según la suite CATT 114×2.
- Subtitulado y transcripción de medios en 14 idiomas: su soporte multilingüe nativo y la preservación de timestamps de palabra a 10 ms permiten generar subtítulos sincronizados sin post-procesado adicional.
- Atención al cliente con terminología de marca: el sesgo contextual evita errores en nombres de productos y modelos, con 0,0% de falsos positivos en trampas negativas y 0,0% de alucinaciones en silencio en modo prompted greedy.
- Dictado médico o legal con jerga especializada: el diccionario personalizado de más de 10.000 términos (Tier-3) mantiene un WER de 11,99% y un Entity F1 de 79,48% en la suite adversarial, adecuado para dominios con vocabulario cerrado.
- Transcripción en tiempo real en dispositivos edge: la variante GGUF Q4_K/Q8_0 alcanza 105 ms de latencia p50 en Apple M4 Metal con menos de 500 MiB de VRAM, apta para aplicaciones de livestreaming o asistentes locales.
- Pipeline de búsqueda y análisis de audio a gran escala: al ser 100% acústico y no requerir LLM externo, reduce el coste por hora transcrita y facilita el despliegue en vLLM para procesamiento por lotes.
- Indexación de archivos de audio multilingües: el modelo base de 450M parámetros permite ejecutar la transcripción en GPU de consumo (por ejemplo, RTX 4090) para generar metadatos buscables en bibliotecas de podcasts o archivos históricos.

## Benchmarks y rendimiento

Suite CATT 114×2 (228 ejecuciones, clean + livestream_mix), medido en Apple Silicon MPS (bfloat16 + cabeza de alineamiento float32) y con spotter CTC en C++ (GGUF Q4_K/Q8_0, Apple M4 Metal):

| Configuracion | Precision / Runtime | WER | U-WER | B-WER | Entity P | Entity F1 | Exact-Form | Neg-Trap FPR | SilH | p50 Lat |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Upstream congelado cohere-transcribe-2.0-nano (empty) | BF16 PyTorch | 19,32% | 2,58% | 48,74% | — | — | — | 0,0% | 0,0% | — |
| v1.4.1 greedy sin prompt (empty) | BF16 PyTorch (MPS) | 19,91% | 2,83% | 49,93% | 100,0% | 60,23% | 31,62% | 0,0% | 0,0% | 169 ms |
| v1.4.1 fast (prompt space, 60 terminos) | BF16 PyTorch (MPS) | 13,07% | 4,69% | 27,79% | 96,97% | 78,46% | 65,44% | 0,0% | 0,0% | 191 ms |
| v1.4.1 fast (prompt comma, 60 terminos) | BF16 PyTorch (MPS) | 14,82% | 3,80% | 34,18% | 98,62% | 76,95% | 62,50% | 0,0% | 0,0% | 191 ms |
| v1.4.1 precision (Dual AED/CTC Rescorer) | BF16 PyTorch (MPS) | 8,11% | 3,13% | 16,86% | 98,10% | 90,23% | 83,24% | 7,7% | 0,0% | 477 ms |
| v1.4.1 + rec_ctc C++ Spotter (deck completo) | Q4_K/Q8_0 Metal | 10,59% | 2,83% | 24,22% | — | 82,55% | 70,74% | 7,7% | 0,0% | 116 ms |
| v1.4.1 + rec_ctc C++ Spotter (10k Tier-3) | Q4_K/Q8_0 Metal | 11,99% | 3,00% | 27,79% | — | 79,48% | 67,21% | 0,0% | 0,0% | 105 ms |

Regresión sin prompt frente al upstream congelado (google/fleurs test, n=168, 12 por idioma; greedy, bfloat16 PyTorch MPS):

| Idioma | Metrica | Upstream v0 | Kiita Nano v1.4.1 | Delta |
|---|---|---:|---:|---:|
| ar | WER | 14,02% | 13,26% | −0,76 pp |
| de | WER | 2,20% | 1,83% | −0,37 pp |
| el | WER | 8,25% | 8,25% | 0,00 pp |
| en | WER | 5,68% | 4,55% | −1,13 pp |
| es | WER | 3,09% | 3,09% | 0,00 pp |
| fr | WER | 6,16% | 6,72% | +0,56 pp |
| it | WER | 2,77% | 1,98% | −0,79 pp |
| ja | CER | 5,38% | 5,02% | −0,36 pp |
| ko | WER | 10,29% | 8,57% | −1,72 pp |
| nl | WER | 6,88% | 7,69% | +0,81 pp |
| pl | WER | 5,58% | 4,65% | −0,93 pp |
| pt | WER | 3,18% | 2,55% | −0,63 pp |
| vi | WER | 5,13% | 4,56% | −0,57 pp |
| zh | CER | 7,82% | 6,87% | −0,95 pp |

Resumen agregado: media de 14 idiomas en google/fleurs de 6,17% (v0) a 5,68% (v1.4.1), y librispeech_test.other (n=40, sin solapamiento de entrenamiento) de 2,60% WER / 1,01% CER a 2,60% WER / 0,93% CER.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa: el repositorio ocupa 931,5 MiB en disco (más 8,67 MiB de adapter y 24,03 MiB de rec_ctc), por lo que la inferencia en BF16/F32 requiere aproximadamente 1,5 a 2 GB de VRAM, incluyendo overhead de activaciones.
- Variante cuantizada GGUF (Q4_K/Q8_0): menos de 500 MiB de VRAM según la model card, con inferencia en Metal, Vulkan y CPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para precisión nativa; para la variante GGUF basta con aceleración integrada o CPU. En la model card se reportan mediciones en Apple Silicon MPS y Apple M4 Metal.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores en precisión nativa, y en prácticamente cualquier GPU integrada o CPU con la variante GGUF.
- Opciones de despliegue: transformers (requiere una build con CohereAsrV2ForConditionalGeneration, instalable desde main), vLLM, y la variante GGUF para llama.cpp/Ollama y runtimes Metal/Vulkan.
- Latencia y throughput: p50 de 169 ms en modo greedy sin prompt, 191 ms en modo fast, 477 ms en modo precision (BF16 PyTorch MPS); 105 a 116 ms con el spotter CTC en C++ sobre Q4_K/Q8_0 en Apple M4 Metal. La model card menciona 50× o más de tiempo real para la variante GGUF en edge.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kiita Nano v1.4.1 (cattworks) | 450M | No disponible | 5,68% WER medio en 14 idiomas (fleurs); 8,11% WER en suite adversarial con precision mode | Apache 2.0 | Hugging Face (cattworks/kiita-nano y cattworks/kiita-nano-gguf) |
| CohereLabs/cohere-transcribe-2.0-nano (upstream) | No disponible en la informacion | No disponible | 6,17% WER medio en 14 idiomas (fleurs); 19,32% WER en suite adversarial sin prompt | No disponible en la informacion | Hugging Face |
| Whisper large-v3 (referencia de la categoria) | 1.550M | 30 s de audio | No disponible en la informacion | MIT | Hugging Face, OpenAI API |

La comparativa con Whisper large-v3 se incluye como referencia de categoria por tamano y tarea (ASR multilingue), pero no se dispone de datos de benchmarks comparativos directos en la informacion proporcionada. Frente al modelo base CohereLabs, Kiita Nano mejora el WER medio en 14 idiomas y anade sesgo contextual con diccionario personalizado y cabeza CTC de spotting, manteniendo la licencia Apache 2.0.

## Limitaciones y advertencias

- El recuento de parametros (450M) esta marcado como no verificado en la informacion de Hugging Face; no debe inferirse tamano de pesos ni VRAM a partir de el.
- En la comparativa por idioma sin prompt, el modelo empeora ligeramente frente al upstream en frances (+0,56 pp WER) y neerlandes (+0,81 pp WER), por lo que conviene validar estos idiomas en produccion.
- El modo precision (Dual AED/CTC Rescorer) presenta un 7,7% de falsos positivos en trampas negativas, frente al 0,0% de los modos greedy y fast.
- El modelo es 100% acustico y no incorpora LLM de post-edicion; no corrige errores gramaticales ni normaliza formato mas alla de lo aprendido en el ajuste.
- No se dispone de informacion sobre sesgos demograficos, acentos o variantes dialectales mas alla de los datos de fleurs y LibriSpeech reportados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base CohereLabs/cohere-transcribe-2.0-nano tiene su propia licencia que no se detalla en la informacion proporcionada; conviene verificarla antes de desplegar en produccion.
- Requiere una version de transformers con CohereAsrV2ForConditionalGeneration (posiblemente desde main), lo que puede complicar despliegues con versiones fijadas de la libreria.
- La longitud de contexto no esta disponible, lo que limita la planificacion de inferencia sobre audios muy largos sin segmentacion previa.
- El numero de descargas (34) y likes (0) es bajo, lo que sugiere un modelo reciente con poca validacion comunitaria independiente.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/cattworks/kiita-nano
- Variante cuantizada GGUF: https://huggingface.co/cattworks/kiita-nano-gguf
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Dataset de evaluacion: https://huggingface.co/datasets/google/fleurs
- Repositorio de transformers (para la build con CohereAsrV2ForConditionalGeneration): https://github.com/huggingface/transformers.git
