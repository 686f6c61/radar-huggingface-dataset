# kingjones777/ZAYA1-8B-ROCmFP4-GGUF

## Resumen

ZAYA1-8B-ROCmFP4-GGUF es una cuantización de 4 bits en formato ROCmFP4 del modelo Zyphra/ZAYA1-8B, publicada por el usuario kingjones777 y orientada específicamente a GPU AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo). El modelo base es un transformer híbrido con mezcla de expertos (MoE) de aproximadamente 8.840 millones de parámetros totales, entrenado por Zyphra, que combina atención convolucional comprimida (CCA) con componentes de espacio de estado (SSM).

El repositorio ofrece tres variantes GGUF: una de 4 bits (Q4_0_ROCMFP4_COHERENT, 4,86 GiB, 4,71 BPW) y dos de 8 bits (Q8_0_ROCMFPX y Q8_0_ROCMFPX_AGENT, en torno a 9,2–9,35 GB). La principal relevancia práctica es que reduce el peso a 4,86 GiB —0,32 GiB menos que un Q4_K_M convencional— partiendo de un GGUF BF16 de 16,52 GiB sin recuantización. Una advertencia clave: el modelo no es limitado por ancho de banda de memoria, por lo que la cuantización de 4 bits reduce tamaño pero no mejora la velocidad de decodificación (15,8 tok/s frente a 19,26 tok/s de Q4_K_M y 17,0 tok/s de BF16, con rangos solapados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE y atención convolucional comprimida (CCA) + componentes SSM; arquitectura `zaya` en llama.cpp |
| Parametros totales | 8.840.233.464 (~8,84B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ROCmFP4 4 bits (4,5 bits/peso, dos escalas por 32 pesos); ROCmFPX 8 bits (8,25 bits/peso); Q6_K para embedding de entrada; Q8_0 en variantes 8 bits; routers, normas y escalas en FP32 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); requiere fork ROCmFPX con soporte de arquitectura `zaya` y tipos ROCmFP4 |

## Arquitectura y entrenamiento

El modelo base Zyphra/ZAYA1-8B emplea una arquitectura híbrida que combina atención convolucional comprimida (Compressed Convolutional Attention, CCA) con componentes de espacio de estado (SSM). La model card del repositorio identifica rutas específicas como `cca_conv_grp` (convolución agrupada, 10 grupos por capa par), `cca_val_proj1/2`, `cca_k_scale` y `ssm_conv1d`. Además, el modelo incorpora una estructura MoE con 80 routers `ffn_gate_inp` en FP32 y expertos enrutados. Los detalles de entrenamiento (tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

La cuantización fue realizada por el autor del repositorio partiendo de un GGUF BF16 de 16,52 GiB (fuente sin pérdida, no recuantización). El archivo de 4 bits contiene 1283 tensores auditados: `token_embd.weight` en Q6_K, `cca_conv_grp.weight` en BF16 (nunca cuantizado), sesgos y escalas CCA en F32, `ssm_conv1d` en F32 (80 tensores), routers en F32 (80), normas en F32 (121), y expertos enrutados junto con `cca_val_proj1/2` en 4 bits. `tie_word_embeddings` es `true`, por lo que no existe `output.weight` separado y `--output-tensor-type` es un no-op silencioso.

Un hallazgo técnico destacable del autor: la convolución agrupada CCA representa aproximadamente el 55% del tiempo de decodificación y es idéntica entre cuantizaciones (pesos BF16 en todas). Un ajuste `t = fijo + bytes/BW` sitúa ~37 ms de los ~42 ms por token en coste fijo independiente del formato de pesos, de modo que la decodificación es ~88% independiente del formato. El autor prototipó una reescritura de una sola GEMM pero no la publicó por no ser numéricamente idéntica.

## Capacidades

- Generación de texto conversacional en inglés (`conversational`, `text-generation`).
- Razonamiento explícito: el modelo emite cadena de razonamiento; la model card indica leer tanto `reasoning_content` como `content`, con presupuesto de 2500 tokens, porque ZAYA1 razona de forma extensa.
- Razonamiento aritmético verificado: 17 × 23 = 391, con presupuesto de 2500 tokens.
- Conocimiento factual verificado: capital de Japón = Tokio; días en 2024 = 366.
- Arquitectura MoE con enrutamiento de expertos (`ffn_gate_inp`).
- Componentes SSM y atención convolucional comprimida para procesamiento de secuencias.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada (existe una variante `_AGENT` de 8 bits, pero sin detalles de capacidades de agente).
- Capacidades multilingües: limitadas a inglés según el campo `language`.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional en inglés sobre hardware AMD Strix Halo: el modelo cabe en 4,86 GiB y puede ejecutarse en una Ryzen AI MAX+ 395 con `llama-server` del fork ROCmFPX, gestionando conversaciones multi-turno con presupuesto de razonamiento de hasta 2500 tokens.
- Razonamiento matemático verificable en local: el modelo resuelve operaciones aritméticas con cadena de razonamiento; adecuado para prototipos de tutores o calculadoras razonadas en inglés, con la salvedad de que el autor verificó pocos casos.
- Despliegue en GPU de consumo o APU AMD con memoria compartida: al ocupar 4,86 GiB, deja espacio junto a otros modelos en una APU con memoria unificada, útil para entornos de desarrollo con varios modelos precargados.
- Investigación sobre cuantización hardware-específica: el repositorio documenta tipos ROCmFP4/ROCmFPX y análisis de coste de decodificación (convolución CCA ~55% del tiempo), sirviendo como referencia reproducible para estudiar cuantización en AMD rocm.
- Integración en pipelines llama.cpp sobre gfx1151: la variante 4 bits es adecuada cuando el criterio principal es huella de memoria y no rendimiento, ya que la velocidad es paridad con Q4_K_M y BF16.
- Evaluación de modelos MoE híbridos SSM+atención: permite experimentar con un MoE de ~8,84B parámetros en formato GGUF con routers en FP32, para estudiar comportamiento de enrutamiento y salida de razonamiento.
- Servidor de inferencia experimental con OpenAI-compatible endpoint: el tag `endpoints_compatible` sugiere compatibilidad con endpoints, aunque requiere compilar el fork ROCmFPX antes de servir.

## Benchmarks y rendimiento

El autor publica una medición propia de velocidad de decodificación en la misma máquina (mediana de 3 ejecuciones, descartado el calentamiento, máquina en reposo):

| Build | Tamano | Decode mediana (tok/s) | Rango |
|---|---|---|---|
| ROCmFP4 (este) | 4,86 GiB | 15,8 | 14,1 – 20,49 |
| Q4_K_M | 5,19 GiB | 19,26 | 15,26 – 19,88 |
| BF16 | 16,52 GiB | 17,0 | 16,38 – 17,41 |

Desglose del coste de decodificación (skipping estructural de la convolución CCA):

| Build | Baseline (tok/s) | Conv omitida (tok/s) | Cuota de la conv |
|---|---|---|---|
| ROCmFP4 | 25,0 / 24,5 | 56,7 / 52,7 | ~54% |
| Q4_K_M | 24,9 / 24,5 | 55,5 | ~56% |

Pruebas de corrección (presupuesto de 2500 tokens): 17 × 23 → 391 (correcto), capital de Japón → Tokio (correcto), días en 2024 → 366 (correcto).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 4,86 GiB para la variante ROCmFP4; ~9,2–9,35 GB para las variantes 8 bits; el repo completo ocupa 23,8 GB.
- GPU objetivo: AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo). No se han proporcionado requisitos para NVIDIA u otras GPU.
- Cabe en memoria unificada de APU AMD Strix Halo y en GPU AMD consumer con soporte ROCm compatible con gfx1151; no hay datos de compatibilidad con RTX 4090, A100 o H100.
- Despliegue: requiere compilar el fork `kingjones30/ROCmFPX` (el `llama.cpp` de upstream no carga la arquitectura `zaya`; PR draft #23112 no fusionado). Compilación: `cmake -B build -DGGML_HIP=ON -DGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON -DCMAKE_BUILD_TYPE=Release` y `cmake --build build --target llama-server`. Verificado el 2026-08-27 en gfx1151: 0 errores de compilación y generación coherente.
- Latencia/throughput: 15,8 tok/s mediana en ROCmFP4; ~42 ms por token; ~37 ms de coste fijo independiente del formato de pesos; la convolución CCA representa ~55% del tiempo de decodificación.
- Ollama, vLLM y TGI: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|---|
| ZAYA1-8B ROCmFP4 (este repo) | 8,84B | GGUF ROCmFP4 4,5 bits | 4,86 GiB | no disponible | Apache 2.0 | Requiere fork ROCmFPX; 15,8 tok/s en gfx1151 |
| ZAYA1-8B Q4_K_M | 8,84B (base) | GGUF Q4_K_M | 5,19 GiB | no disponible | Apache 2.0 | 19,26 tok/s en la misma máquina |
| ZAYA1-8B BF16 | 8,84B | GGUF BF16 | 16,52 GiB | no disponible | Apache 2.0 | 17,0 tok/s en la misma máquina |
| Zyphra/ZAYA1-8B (base) | 8,84B | safetensors (según modelo base) | no disponible | no disponible | Apache 2.0 | Modelo original en Hugging Face |

La comparativa principal es contra cuantizaciones del mismo modelo base: la ventaja de ROCmFP4 es únicamente el tamaño (0,32 GiB menos que Q4_K_M), sin ganancia de rendimiento demostrada.

## Limitaciones y advertencias

- El `llama.cpp` estándar no carga este modelo: la arquitectura `zaya` no está fusionada en upstream y los tipos ROCmFP4 tampoco; es obligatorio compilar el fork `kingjones30/ROCmFPX` y sustituir los comandos autogenerados de Hugging Face.
- La cuantización de 4 bits no aporta velocidad: el modelo no está limitado por ancho de banda de memoria; la decodificación es ~88% independiente del formato de pesos y los rangos de velocidad entre ROCmFP4, Q4_K_M y BF16 se solapan. Úsese por tamaño, no por throughput.
- El modelo base razona de forma extensa: con un límite bajo de tokens de generación puede parecer roto; la model card recomienda 2500 tokens y leer tanto `reasoning_content` como `content`.
- Idiomas: solo inglés según los metadatos del Hub; rendimiento en castellano no documentado.
- `tie_word_embeddings` es `true`: no existe `output.weight` y `--output-tensor-type` es un no-op silencioso, lo que puede confundir ajustes de cuantización.
- La etiqueta de cuantización de Hugging Face puede mostrar un valor distinto al real porque el Hub no conoce los tipos ROCmFP4; los datos fiables son los de la model card leídos de las cabeceras del archivo.
- Verificación limitada: solo tres pruebas de corrección (multiplicación, capital, año) y una cuantización auditada (1283 tensores); no hay benchmarks estándar publicados.
- Riesgo de alucinación: no disponible información específica; al ser un modelo de ~8,84B con razonamiento extenso, conviene validar salidas factuales en producción.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de un fork no fusionado de llama.cpp introduce riesgo de mantenimiento y de parches de seguridad.
- El prototipo de reescritura de GEMM para la convolución CCA no se publicó por no ser numéricamente idéntico; no existe aún una mejora de rendimiento aplicable.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/ZAYA1-8B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1-8B
- Fork ROCmFPX del autor: https://github.com/kingjones30/ROCmFPX
- Upstream ROCmFPX: https://github.com/charlie12345/ROCmFPX
- PR draft de llama.cpp para la arquitectura `zaya`: https://github.com/ggml-org/llama.cpp/pull/23112
