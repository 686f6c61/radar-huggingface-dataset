# inductiveML/Coastline-Qwen3.8-27B-1.77bit

## Resumen

Coastline-Qwen3.8-27B-1.77bit es una compresion sub-2-bit del modelo Qwen/Qwen3.8-27B realizada por inductive.ml mediante su pipeline propietario de compresion post-entrenamiento con auto-destilacion. El resultado es un checkpoint completo de 5,941 GB (5,533 GiB, 1,767 bpw efectivos) que comprime la totalidad de los 26.895.998.464 parametros de texto del modelo original, incluidas las embeddings de entrada y la proyeccion de salida, sin dejar tablas en BF16 sin cuantizar.

El modelo esta disenado especificamente para ejecucion nativa en Apple Silicon mediante el runtime MLX `inductiveML/coastline-mlx`, que incluye kernels Metal personalizados y decodificacion especulativa sin perdida con el modelo auxiliar Qwen3.8-27B-MTP-4bit. Con un presupuesto de memoria Metal activa de 6,42-6,45 GB, alcanza velocidades de decodificacion de 41-48 tok/s en un M4 Max de 48 GB, lo que lo situa en un rango de rendimiento poco habitual para un modelo de este tamano comprimido a menos de 2 bits por peso.

La relevancia del modelo radica en su metodo de produccion: se construyo con aproximadamente 130 Google Colab Compute Units (unas 11,5 horas de GPU en una unica NVIDIA RTX PRO 6000 Blackwell G4), usando exclusivamente los pesos BF16 de Qwen3.8-27B como auto-profesor, un coste ordene de magnitud inferior al de las ejecuciones QAT multi-nodo habituales en compresiones sub-2-bit. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B), compresion sub-2-bit con auto-destilacion |
| Parametros totales | 26.895.998.464 parametros de texto (5.931.738.112 tensores reportados en safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 1,767 bpw efectivos (sub-2-bit, formato coastline-mlx) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (runtime coastline-mlx / MLX) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer de Qwen3.8-27B y aplica una compresion de modelo completo a 1,767 bits por peso efectivos. A diferencia de otras compresiones sub-2-bit que dejan las embeddings de entrada y la proyeccion de salida en BF16, esta version cuantiza la totalidad de las tablas de texto, lo que explica que el checkpoint final (5,941 GB) sea 52,7 MB mas pequeno en disco que Ternary-Bonsai-2.5-27B-PTQ1_0.gguf (5,994 GB, 1,783 bpw) pese a partir de un modelo de mayor tamano.

El entrenamiento de compresion se realizo con el pipeline propietario de inductive.ml de post-entrenamiento sub-2-bit con auto-destilacion, usando estrictamente Qwen/Qwen3.8-27B en BF16 como auto-profesor. El coste computacional declarado es de aproximadamente 130 Google Colab Compute Units, equivalentes a unas 11,5 horas de GPU en una unica RTX PRO 6000 Blackwell G4 (95 CU en una ejecucion ininterrumpida). No se detalla la composicion del dataset de calibracion ni el numero de tokens empleados. En el lado de inferencia, el runtime coastline-mlx incorpora kernels Metal personalizados y decodificacion especulativa sin perdida con Qwen3.8-27B-MTP-4bit.

## Capacidades

- Generacion de texto y conversacion multi-turno, con pipeline text-generation.
- Razonamiento matematico con cadena de pensamiento (Math CoT), con decodificacion de 46,9-48,1 tok/s en M4 Max.
- Generacion de codigo, con 70,73% pass@1 y 93,29% pass@8 en HumanEval-164.
- Razonamiento de sentido comun y conocimiento STEM (PIQA, ARC-C, WinoGrande, MMLU-STEM).
- Servidor HTTP/SSE compatible con la API de OpenAI, integrable con Open WebUI, Cursor, Cline, Jan y el SDK de Python de OpenAI.
- Decodificacion especulativa nativa sin perdida mediante el modelo auxiliar Qwen3.8-27B-MTP-4bit.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en Apple Silicon: el modelo puede integrarse en Cursor o Cline apuntando al servidor local compatible con OpenAI en `http://127.0.0.1:8080/v1`, con 70,73% pass@1 en HumanEval y un consumo de 6,42-6,45 GB de RAM Metal, lo que permite mantener el editor y el modelo en un mismo equipo de 48 GB.
- Razonamiento matematico asistido en portatil: con 90,50% en GSM8K-200 raw 4-shot y decodificacion de 46,9-48,1 tok/s en Math CoT, es adecuado para tutoria o resolucion de problemas paso a paso sin conexion a la nube.
- Prototipado de agentes y pipelines conversacionales: el servidor HTTP/SSE compatible con OpenAI permite sustituir llamadas a APIs externas por inferencia local en fases de desarrollo, reduciendo coste y latencia de red.
- Procesamiento de texto en entornos con recursos limitados: al ocupar 5,941 GB en disco y unos 6,4 GB de RAM activa, cabe en equipos Apple Silicon de gama media-alta y en portatiles sin GPU dedicada.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia reproducible para estudiar el impacto de la compresion sub-2-bit frente a BF16 (94,6% de la media de 5 benchmarks) y frente a alternativas como Ternary-Bonsai-2.5-27B.
- Despliegue de chat local con interfaz web: la integracion directa con Open WebUI y Jan permite montar un asistente conversacional privado sin salida de datos a terceros.
- Investigacion sobre auto-destilacion en compresion: el modelo documenta un caso de compresion sub-2-bit con un presupuesto de ~130 CU en una sola GPU, util para reproducir o comparar metodologias de compresion post-entrenamiento.

## Benchmarks y rendimiento

| Metrica | Qwen3.8-27B BF16 (53,79 GB) | Coastline-Qwen3.8-27B-1.77bit (5,941 GB) | Ternary-Bonsai-2.5-27B (5,994 GB GGUF) |
|---|---|---|---|
| Tamano / bpw_eff | 53,792 GB (16,000) | 5,941 GB (1,767) | 5,994 GB (1,783) |
| WT2-512 PPL (menor es mejor) | 8,080 | 10,888 | 14,627 |
| WT2-2K PPL | 6,518 | 8,548 | 12,361 |
| WT2-4K PPL | 6,358 | 7,956 | 12,431 |
| GSM8K-200 (raw 4-shot) | 96,00% | 90,50% | 0,00% raw (88,50% ChatML) |
| ZS-Easy (PIQA / ARC-C / WinoG) | 72,70% | 70,65% (81,3 / 57,2 / 73,5) | 71,40% |
| MMLU-STEM-400 | 77,25% | 67,75% | 70,25% |
| HumanEval-164 pass@1 / pass@8 | 79,27% / 96,34% | 70,73% / 93,29% | 86,59% / 96,34% |
| Media All-5 / All-6 | 78,27% / 78,44% | 74,04% (94,6%) / 73,49% (93,7%) | 56,89% / 61,84% raw (74,59% / 76,59% ChatML) |

Rendimiento en Apple Silicon MLX (M4 Max, 48 GB, GPU en frio, runtime coastline-mlx):

| Metrica | Standalone (--no-mtp) | MTP-4bit nativo (por defecto) |
|---|---|---|
| Prompt processing (pp512) | 228-237 tok/s | 228-237 tok/s |
| Decode tg128 Math CoT | 15,6 tok/s | 46,9-48,1 tok/s |
| Decode tg128 Code | 15,2 tok/s | 39,8-42,9 tok/s |
| Decode tg128 Prose | 15,3 tok/s | 35,8-36,5 tok/s |
| Decode tg128 media 3 dominios | 15,4 tok/s | 41,1-41,8 tok/s |
| tg256 sostenido (media 3 dominios) | 15,2 tok/s | 36,9 tok/s (40,5 Code / 37,7 Math / 32,5 Prose) |
| RAM Metal activa | 6,24 GB | 6,42-6,45 GB |

## Requisitos de hardware

- VRAM/RAM estimada: 6,42-6,45 GB de memoria Metal activa con MTP y 6,24 GB en modo standalone; 5,941 GB en disco.
- GPU recomendadas: Apple Silicon (medido en M4 Max de 48 GB); no se documenta soporte para NVIDIA, AMD ni otras plataformas, ya que el runtime es MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (el modelo ocupa unos 6,4 GB activos, por lo que encaja en configuraciones de 16 GB o superiores, aunque el rendimiento medido corresponde a 48 GB).
- Opciones de despliegue: runtime `inductiveML/coastline-mlx` con subcomandos `serve`, `chat` y `bench`; servidor compatible con OpenAI; integracion con Open WebUI, Cursor, Cline, Jan y SDK de OpenAI. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 228-237 tok/s en prompt processing y 41,1-41,8 tok/s de decodificacion media con MTP en M4 Max; 15,4 tok/s sin decodificacion especulativa.
- Presupuesto de construccion del modelo: ~130 Google Colab Compute Units (~11,5 GPU-horas en una RTX PRO 6000 Blackwell G4).

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | bpw efectivo | Contexto | GSM8K-200 | HumanEval pass@1 | Licencia |
|---|---|---|---|---|---|---|---|
| Coastline-Qwen3.8-27B-1.77bit | 26,9B (texto) | 5,941 GB | 1,767 | no disponible | 90,50% | 70,73% | Apache 2.0 |
| Qwen3.8-27B BF16 (base) | 26,9B (texto) | 53,792 GB | 16,000 | no disponible | 96,00% | 79,27% | Apache 2.0 |
| Ternary-Bonsai-2.5-27B-PTQ1_0.gguf | no disponible | 5,994 GB | 1,783 | no disponible | 0,00% raw (88,50% ChatML) | 86,59% | no disponible |

La comparativa se limita a los dos modelos presentes en la model card. Frente al modelo base BF16, Coastline conserva el 94,6% de la media de 5 benchmarks con una reduccion de tamano de aproximadamente 9 veces. Frente a Ternary-Bonsai-2.5-27B, ofrece mejor perplejidad en todos los tramos de contexto (10,888 vs 14,627 en 512; 7,956 vs 12,431 en 4K) y mejor media combinada (73,49% vs 61,84% raw), aunque Ternary-Bonsai obtiene mejor HumanEval pass@1 (86,59% vs 70,73%).

## Limitaciones y advertencias

- La compresion a 1,767 bpw introduce degradacion medible: la perplejidad en WT2-512 sube de 8,080 a 10,888 y MMLU-STEM cae de 77,25% a 67,75%, una perdida de 9,5 puntos porcentuales.
- GSM8K-200 baja de 96,00% a 90,50% y HumanEval pass@1 de 79,27% a 70,73%; el modelo no es equivalente al BF16 en tareas de razonamiento y codigo.
- El runtime es exclusivo de Apple Silicon (MLX); no hay soporte documentado para CUDA, ROCm ni CPU generica, lo que limita el despliegue en servidores tradicionales.
- No se especifican los idiomas soportados ni la longitud de contexto, por lo que no puede garantizarse un comportamiento multilingue ni el uso con ventanas largas.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad; el modelo base Qwen3.8-27B hereda los sesgos de su dataset de entrenamiento, no detallado en la model card.
- El pipeline de compresion es propietario y la model card no publica la composicion del dataset de calibracion ni los hiperparametros, lo que dificulta la reproducibilidad.
- El rendimiento declarado (41-48 tok/s) depende de la decodificacion especulativa con Qwen3.8-27B-MTP-4bit; sin ella, la velocidad cae a unos 15,4 tok/s.
- La licencia Apache 2.0 permite uso comercial, pero debe revisarse el fichero NOTICE para las atribuciones del modelo base.
- El modelo tiene 0 descargas y 1 like en el momento de la ficha, por lo que no existe validacion independiente de los resultados declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inductiveML/Coastline-Qwen3.8-27B-1.77bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime coastline-mlx: https://github.com/inductiveML/coastline-mlx
- Sitio de inductive.ml: https://inductive.ml
- Licencia Apache 2.0: https://huggingface.co/inductiveML/Coastline-Qwen3.8-27B-1.77bit/blob/main/LICENSE
- Atribuciones upstream: https://huggingface.co/inductiveML/Coastline-Qwen3.8-27B-1.77bit/blob/main/NOTICE
