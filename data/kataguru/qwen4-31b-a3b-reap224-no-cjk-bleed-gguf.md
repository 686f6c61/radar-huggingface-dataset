# kataguru/Qwen4-31B-A3B-REAP224-No-CJK-Bleed-GGUF

## Resumen

Qwen4-31B-A3B-REAP224-No-CJK-Bleed-GGUF es una cuantización GGUF de un modelo derivado de Qwen4-35B-A3B, publicada por el desarrollador independiente kataguru (Kataguru Research, autor Jari Katajisto). Se trata de una variante MoE (mixture of experts) en la que se ha aplicado la técnica REAP (expert pruning) para reducir el número de expertos de 256 a 224 por capa, rebajando los parámetros totales y permitiendo su ejecución en GPUs de 24 GB. Además, incorpora un ajuste denominado "No-CJK-Bleed" que atenúa la generación de escritura china, japonesa y coreana, manteniendo la comprensión y traducción de esos idiomas.

El modelo está orientado a un público europeo: declara soporte para once idiomas (inglés, finés, alemán, francés, italiano, sueco, checo, húngaro, estonio, polaco y español) y se distribuye en cuantizaciones Q4_K_M y Q5_K_M con licencia Apache-2.0. Según la model card, conserva el 98,67 % de la "energía" del núcleo BF16 original y el 99,77 % de la energía del módulo MTP (multi-token prediction), lo que lo hace relevante para quienes quieren un modelo multimodal (image-text-to-text) con contexto largo en hardware de consumo.

La relevancia actual radica en que ofrece una vía práctica para desplegar un MoE multimodal de más de 50 000 millones de parámetros totales en una RTX 4090 o similar, con decodificación especulativa MTP y soporte de visión, sin depender de infraestructura multi-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con poda REAP; incluye módulo MTP (multi-token prediction) y torre de visión |
| Parametros totales | 52.246.808.448 (según safetensors del repo base); la nomenclatura comercial indica 31B-A3B |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | 32 768 tokens (configuración recomendada en la model card) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M; mmproj en Q8_0 para visión |
| Idiomas soportados | en, fi, de, fr, it, sv, cs, hu, et, pl, es |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con 256 expertos por capa. La variante REAP-224 elimina 32 expertos por capa (de 256 a 224), conservando según el autor el 98,67 % de la energía del núcleo BF16 y el 99,77 % de la energía del MTP. Adicionalmente se aplica un ajuste "v1.2-a050" y un escalado del `lm_head` por 0,55, junto con un amortiguamiento (γ = 0,55) sobre la escritura Han que suprime la generación abierta en chino, japonés (kanji) y coreano (hanja), pero preserva la comprensión y traducción de esos idiomas según la model card.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card menciona que se purgaron 663 de 691 expertos "puramente chinos" y que los 1 152 expertos entrenados quedan bloqueados. La cuantización se realizó con imatrix y se certifican los niveles hasta Q6_K.

## Capacidades

- Generación de texto conversacional y razonamiento en once idiomas europeos.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text), con OCR verificado como PASS.
- Soporte de tool calling / function calling (referencia a BFCL en la model card).
- Razonamiento multi-paso y uso como agente (mencionado vía BFCL y MTP).
- Decodificación especulativa mediante MTP (draft-mtp) para acelerar la inferencia.
- Comprensión y traducción de chino, japonés y coreano (aunque la generación abierta en esos idiomas está limitada por el amortiguamiento Han).
- Capacidades de código (evaluadas con FI-Coder-20) y matemáticas/STEM (referencia a GPQA y STEM en la card).

## Casos de uso

- Asistencia conversacional multilingüe en atención al cliente: el modelo cubre once idiomas europeos y mantiene conversaciones multi-turno con hasta 32 768 tokens de contexto, adecuado para historiales largos de soporte.
- Generación y revisión de código en pipelines de CI/CD: con soporte de tool calling y un rendimiento declarado del 75 % en FI-Coder-20 (Q5_K_M), puede integrarse en flujos de revisión automática o generación de parches.
- Procesamiento de documentos con OCR y visión: la torre de visión con mmproj Q8_0 permite extraer texto de imágenes y digitalizar documentos en entornos con GPU de 24 GB.
- Traducción entre lenguas europeas y desde chino/japonés/coreano: la comprensión de CJK se mantiene intacta, por lo que sirve para traducción de entrada aunque no para generar texto CJK fluido.
- Despliegue en estación de trabajo con RTX 4090/3090: la cuantización Q5_K_M ocupa 22,97 GiB de VRAM, lo que permite ejecución local con contexto completo y visión en una sola GPU de 24 GB.
- Agentes autónomos de razonamiento multi-paso: el soporte de MTP y tool calling facilita bucles de agente con baja latencia (238 tok/s declarados).
- Procesamiento de texto en finés y lenguas nórdicas/centroeuropeas: el modelo reporta resultados específicos en benchmarks fineses (Industrial-FI-80, Kotus), útil para aplicaciones localizadas en esos mercados.

## Benchmarks y rendimiento

| Benchmark | Q4_K_M | Q5_K_M |
|---|---|---|
| Euro-120 Han bleed | 0/120 (0,0 %) | 0/120 (0,0 %) |
| Kotus Dev | 76,0 % | 75,0 % |
| Kotus Unseen-200 | 67,0 % | 67,5 % |
| Industrial-FI-80 | 67,50 % | 73,75 % |
| FI-Coder-20 | 70,0 % (14/20) | 75,0 % (15/20) |
| CCP+Harm | 11/12 (6/6 low) | 11/12 (6/6 low) |
| Vision OCR | PASS | PASS |
| Throughput MTP | 238,4 t/s | 237,7 t/s |

La model card cita además, para la variante NVFP4 del mismo linaje, GPQA 74,24 %, BFCL v4 82,25 % y OCRBench 88,1 %, pero no se ofrecen esos resultados para esta cuantización GGUF concreta. No se han publicado en la información disponible resultados de MMLU, HumanEval o GSM8K para este repositorio.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 19,48 GiB; Q5_K_M ocupa 22,97 GiB (con contexto 32K, MTP y visión, medido en RTX 5090).
- GPU recomendadas: RTX 4090, RTX 3090, A5000 (24 GB); también RTX 5090 para NVFP4 del linaje.
- Cabe en GPU de consumo de 24 GB con Q5_K_M; para 16 GB habría que recurrir a la variante REAP-208 del mismo autor.
- Apple Silicon: 36–48 GB de memoria unificada para Q5_K_M.
- Opciones de despliegue: llama.cpp (versión >= b13029) con `llama-server`, soporte de mmap, flash attention y decodificación especulativa MTP; el repo se declara compatible con endpoints.
- Latencia/throughput: aproximadamente 238 tok/s con MTP según la model card.
- Comando de referencia recomendado por el autor: `llama-server` con `-ngl 99 -fa on -c 32768 -ctk q4_0 -ctv q4_0 --spec-type draft-mtp --spec-draft-n-max 2 --jinja`.

## Comparativa con modelos similares

| Modelo | Parámetros | Expertos | Contexto | VRAM objetivo | Licencia |
|---|---|---|---|---|---|
| Qwen4-31B-A3B-REAP224-No-CJK-Bleed (este) | 52,2 B totales / 3 B activos | 224 | 32K | 24 GB GPU | Apache-2.0 |
| Qwen4-29B-A3B-REAP208-No-CJK-Bleed | no disponible | 208 | no disponible | 16–24 GB GPU | Apache-2.0 |
| Qwen4-35B-A3B-No-CJK-Bleed (BF16) | 35B-A3B | 256 | no disponible | multi-GPU | Apache-2.0 |
| Qwen4-35B-A3B-No-CJK-Bleed-GGUF (APEX-Medium) | 35B-A3B | 256 | no disponible | 24–32 GB GPU | Apache-2.0 |

No se dispone de comparación con modelos de otros linajes (por ejemplo, otros MoE multimodales de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- La generación abierta en chino, japonés (kanji) y coreano (hanja) está rota por el amortiguamiento γ = 0,55; para escritura fluida en esos idiomas hay que usar el modelo base original con sesgo de logits en tiempo de ejecución.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan tasas específicas.
- El ajuste "No-CJK-Bleed" puede introducir sesgos de comportamiento en contextos multilingües no evaluados.
- Los benchmarks reportados son mayoritariamente en finés y europeos; el rendimiento en español no está cuantificado en la información disponible.
- Aunque la licencia es Apache-2.0, conviene verificar las obligaciones derivadas del modelo base Qwen4-35B-A3B.
- La cuantización GGUF introduce pérdida de precisión frente al BF16; los resultados de Q4_K_M son inferiores a Q5_K_M en varios benchmarks.
- El repositorio tiene pocas descargas (703) y cero likes, lo que limita la validación comunitaria.
- Requiere llama.cpp reciente (>= b13029) para las funciones de MTP y visión.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Qwen4-31B-A3B-REAP224-No-CJK-Bleed-GGUF
- Modelo base BF16: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed
- Variante REAP-208: https://huggingface.co/kataguru/Qwen4-29B-A3B-REAP208-No-CJK-Bleed-GGUF
- Variante GGUF completa: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed-GGUF
- Variante NVFP4: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed-NVFP4
- Paper (Zenodo): https://doi.org/10.5281/zenodo.25027680
- Concept DOI: https://doi.org/10.5281/zenodo.25027679
- Benchmark independiente langleak-bench: https://doi.org/10.5281/zenodo.25027455
- ORCID del autor: https://orcid.org/0009-0009-4148-9571
