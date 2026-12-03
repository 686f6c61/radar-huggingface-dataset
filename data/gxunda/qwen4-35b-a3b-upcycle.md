# gxunda/Qwen4-35B-A3B-Upcycle

## Resumen

Qwen4-35B-A3B-Upcycle es un modelo de lenguaje multimodal de tipo image-text-to-text publicado por el usuario gxunda en Hugging Face. Se trata de un "upcycle" del modelo Qwen/Qwen3.6-35B-A3B: el autor ha reconfigurado y reentrenado parcialmente los pesos del modelo base para aproximarse a la arquitectura de un supuesto Qwen4-35B-A3B, con 36.850 millones de parámetros totales y aproximadamente 3.000 millones activos por token (configuración MoE). La arquitectura combina capas de atención lineal GatedDeltaNet con atención completa QSA dispersa, hiper-conexiones de 4 flujos, embeddings por capa con n-gramas y predicción multi-token nativa.

El modelo es relevante como experimento técnico: demuestra cómo reciclar un modelo denso/MoE existente hacia una arquitectura híbrida más moderna sin entrenar desde cero, conservando una torre de visión ViT de 333 tensores y añadiendo decodificación especulativa mediante MTP. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

No obstante, conviene tratarlo con cautela: se trata de un modelo experimental de un autor individual, con muy pocas descargas y sin validación independiente. Los resultados publicados son autoinformados por el autor y las evaluaciones son de escala reducida (por ejemplo, GSM8K con solo 30 problemas).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 30 capas GatedDeltaNet (atención lineal) + 10 capas QSA (atención completa), con hiper-conexiones de 4 flujos |
| Parámetros totales | 36.854.966.931 (36,85 B; 68,648 GiB en BF16, 18 shards) |
| Parámetros activos | ~3 B (256 expertos enrutados, top-8, + 1 experto compartido) |
| Longitud de contexto | 262.144 tokens nativos; 1.048.576 con YaRN (según model card) |
| Tipos de cuantización | No disponible (pesos publicados en BF16; compatible con el conversor qwen4exp de llama.cpp) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); conversión a GGUF vía llama.cpp |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura híbrida de 40 capas: 30 capas de GatedDeltaNet con atención lineal (16 cabezas K, 32 cabezas V, dim 128, puerta de salida sigmoide calibrada desde silu) y 10 capas de atención completa QSA con GQA (16 cabezas Q, 2 cabezas KV, head_dim 256, RoPE parcial 0,25). El MoE usa 256 expertos enrutados con top-8 e intermediate 512, más un experto compartido con puerta. Incorpora hiper-conexiones de 4 flujos con rango bajo 256 en las 40 capas, embeddings por capa (PLE) en la capa 2 con n-gramas de tamaño 3 y vocabulario base de 250.000, y un índice QSA entrenado con presupuesto 2048 y ratio de compresión 4. La torre de visión ViT conserva 333 tensores.

El entrenamiento se describe como un "upcycle" destilado del modelo base Qwen3.6-35B-A3B, usando como datos OpenThoughts-114k, NuminaMath-CoT y CodeFeedback-Filtered-Instruction. El autor reporta una pérdida de entropía cruzada del estudiante de 0,729117 frente a 0,727223 del profesor (delta +0,001894) y una concordancia top-1 del 89,35%. Incluye predicción multi-token nativa (31 tensores mtp.*) que habilita decodificación especulativa con k=1..4.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat.
- Razonamiento con modo de pensamiento (etiquetas think) y cierre de razonamiento.
- Razonamiento matemático (entrenado con NuminaMath-CoT).
- Generación de código (entrenado con CodeFeedback-Filtered-Instruction).
- Procesamiento de imagen y texto (pipeline image-text-to-text, torre ViT).
- Decodificación especulativa nativa mediante MTP (aceptación media top-1 del 81,04% según el autor).
- Atención dispersa de largo contexto con recuperación tipo passkey.
- Capacidades multilingües limitadas a inglés y chino.
- No se documenta soporte explícito de tool calling ni de flujos de agentes multi-paso.

## Casos de uso

- Razonamiento matemático asistido: el modelo se ha ajustado con NuminaMath-CoT y puede resolver problemas paso a paso con modo de pensamiento, útil en herramientas educativas o de verificación de cálculos.
- Generación y revisión de código: su entrenamiento con CodeFeedback permite usarlo como asistente de programación en IDE o en pipelines de revisión, aunque sin garantías de calidad de producción.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados combinados con instrucciones textuales.
- Experimentación en arquitecturas híbridas: sirve como banco de pruebas para investigadores que quieran estudiar atención lineal, atención dispersa QSA o hiper-conexiones sin entrenar desde cero.
- Investigación en decodificación especulativa: el MTP nativo y los tensores mtp.* permiten medir tasas de aceptación y aceleración de inferencia en entornos controlados.
- Procesamiento de contexto largo: con ventana nativa de 262K tokens y recuperación passkey verificada, puede emplearse en resumen o búsqueda sobre documentos extensos (con cautela por la validación limitada).
- Despliegue local con llama.cpp: el conversor qwen4exp y el soporte --mtp permiten probar el modelo en estaciones de trabajo con GPU de consumo, aunque el tamaño total exige cuantización agresiva.

## Benchmarks y rendimiento

Resultados autoinformados por el autor (evaluaciones de escala reducida, sin validación independiente):

| Benchmark | Resultado |
|---|---|
| CE estudiante vs profesor (128 × 2048) | 0,729117 vs 0,727223 (delta +0,001894) |
| Concordancia top-1 / top-32 con profesor | 89,35% / 73,44% |
| Aceptación especulativa top-1 (k=1/2/3/4) | 88,1% / 82,2% / 78,4% / 75,5% |
| Tokens aceptados medios por paso (greedy) | 3,3017 |
| Aceleración TPOT (RTX PRO 6000 Blackwell) | 1,893× (37,6 → 19,86 ms/token) |
| CE contexto largo 8K (QSA vs densa) | 0,643621 vs 0,643391 (recall 95,86%) |
| CE contexto largo 16K (QSA vs densa) | 0,637403 vs 0,639426 (recall 94,49%) |
| Passkey retrieval 4K/8K/12K | 12/12 (100%) |
| GSM8K (30 problemas, think + MTP) | 60,0% |
| Stop probe (8 prompts) | 5/8 EOS |

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 69 GiB solo para pesos, más caché KV; requiere GPUs de 80 GB o múltiples GPUs.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU; el autor cita RTX PRO 6000 Blackwell para sus pruebas de latencia.
- GPU de consumo: no cabe en BF16 en una sola GPU de consumo; sería necesario cuantizar (por ejemplo, a 4 bits) y aun así el modelo completo supera los 20 GB, por lo que solo sería viable en GPUs de 24 GB o más con cuantización agresiva.
- Opciones de despliegue: transformers >= 5.22 (clase Qwen4ExpForConditionalGeneration, sin trust_remote_code), llama.cpp con el conversor qwen4exp (soporte --mtp). No se documenta soporte de vLLM, TGI u Ollama.
- Latencia: el autor reporta 37,6 ms/token sin especulación y 19,29-19,86 ms/token con MTP en una RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Upcycle | 36,85 B totales / ~3 B activos | 262K nativo (1M YaRN) | Apache 2.0 | Hugging Face (68 descargas) |
| Qwen3.6-35B-A3B (base) | ~35 B totales / ~3 B activos | No disponible en la información | No disponible en la información | Hugging Face (oficial) |
| Alternativas MoE de ~30-40 B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental de un autor individual, con 68 descargas y 1 like; no hay validación independiente de los resultados.
- Las evaluaciones son de escala reducida (GSM8K con 30 problemas, stop probe con 8 prompts), lo que limita la fiabilidad de las cifras.
- El stop probe solo alcanza 5/8 EOS, lo que indica problemas de terminación de generación en algunos casos.
- La recarga en transformers produce un WARN con similitud coseno de 0,999455, no una coincidencia exacta.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a modelos destilados y de razonamiento; no se han publicado evaluaciones de sesgo.
- El contexto de 1M tokens con YaRN es una extensión declarada, no verificada más allá de 16K en las pruebas.
- Aunque la licencia es Apache 2.0, el uso comercial debería evaluarse con cautela dado el carácter experimental y la falta de garantías.
- El soporte de tool calling y agentes no está documentado, por lo que no debería asumirse en producción.

## Enlaces

- Hugging Face: https://huggingface.co/gxunda/Qwen4-35B-A3B-Upcycle
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset OpenThoughts-114k: https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k
- Dataset NuminaMath-CoT: https://huggingface.co/datasets/AI-MO/NuminaMath-CoT
- Dataset CodeFeedback-Filtered-Instruction: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
