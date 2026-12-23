# IteraCompute/Fara1.5-27B-MXFP4

## Resumen

Fara1.5-27B-MXFP4 es una cuantización en formato OCP MXFP4 (E2M1 con escalas E8M0 por bloques de 32) del modelo multimodal `microsoft/Fara1.5-27B`, un agente de 27.000 millones de parámetros especializado en computer-use y automatización de interfaces gráficas (GUI). La cuantización la publica IteraCompute y reduce el peso de los pesos de 50,96 GiB en BF16 a 17,68 GiB, una disminución del 65,3 %, lo que permite ejecutar un modelo de 27B con contexto de 256K en una única GPU de 24 GB.

El modelo base emplea una arquitectura híbrida Qwen3.5 que combina capas Gated DeltaNet (estado recurrente) con capas de atención completa, e incluye un codificador visual de 27 bloques para procesar capturas de pantalla. La cuantización solo afecta a 400 matrices lineales del decodificador (12,04 GiB empaquetados); el codificador visual, las puertas de estado DeltaNet, los embeddings de 248K tokens, `lm_head` y las LayerNorm se conservan en BF16 nativo (5,64 GiB) para preservar la precisión en tareas de percepción visual.

Su relevancia radica en que demuestra que es posible desplegar un agente GUI multimodal de gran tamaño en hardware de consumo con vLLM, manteniendo una calidad de reconstrucción medida de 18,955 dB de SQNR, y con licencia MIT heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 (Gated DeltaNet + atención completa) con codificador visual multimodal |
| Parametros totales | 27B (según nombre y model card; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256K (nativa); 32.768 tokens en el ejemplo de despliegue con vLLM |
| Tipos de cuantizacion | OCP MXFP4 (E2M1, grupo de 32, escala E8M0 power-of-two) vía `compressed-tensors`; BF16 para capas protegidas |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (5 shards, 17,68 GiB / 18,98 GB); repo de 19,0 GB |

## Arquitectura y entrenamiento

El modelo base `microsoft/Fara1.5-27B` es un transformer multimodal híbrido de la familia Qwen3.5. Combina 64 capas de decodificador repartidas entre Gated DeltaNet (atención lineal con estado recurrente y compuertas) y atención completa estándar, lo que reduce el coste de memoria de la caché KV en contextos largos. Incluye un codificador visual de 27 bloques (`model.visual.*`) para procesar imágenes y capturas de pantalla, y un vocabulario de 248K tokens con embeddings y `lm_head` propios.

La cuantización de IteraCompute aplica MXFP4 únicamente a 400 matrices lineales del decodificador, usando una búsqueda MSE de tres candidatos para seleccionar la escala E8M0 por bloque de 32 elementos. Se protegen en BF16 el codificador visual completo, las 48 compuertas de estado/convolución de Gated DeltaNet, los embeddings de 248K, `lm_head`, las QK-norms y las LayerNorms. El resultado medido es un SQNR medio de reconstrucción de 18,955 dB (mínimo 18,28 dB, RMSE equivalente del 11,28 %) sobre 1.584 tensores de salida frente a la revisión `299c8406` del modelo original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline `image-text-to-text`).
- Comprensión de imágenes y capturas de pantalla mediante el codificador visual de 27 bloques en BF16.
- Agente de computer-use (CUA) y automatización de GUI: interpretación de pantallas y generación de acciones sobre interfaces.
- Soporte de conversación multi-turno con contexto de hasta 256K tokens.
- Capacidades multilingües limitadas a inglés y chino.
- Compatibilidad con endpoints y despliegue en vLLM (W4A4 nativo en Blackwell SM100+ con FlashInfer; W4A16 Marlin en Ampere/Hopper SM80+ y AMD ROCm).
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Automatización de escritorio y RPA: el modelo puede actuar como agente GUI que observa capturas de pantalla y decide clics, escritura o navegación, aprovechando el codificador visual en BF16 para no degradar la percepción de la interfaz.
- Asistentes de navegador: integrado en un agente local que rellena formularios, extrae datos de páginas y ejecuta flujos multi-paso, con 256K de contexto para mantener el historial de la sesión.
- Testing de interfaces: generación de secuencias de interacción para pruebas end-to-end de aplicaciones, comparando el estado visual esperado con el observado.
- Atención al cliente con soporte visual: el modelo puede analizar capturas enviadas por el usuario (errores, pantallas de configuración) y responder en inglés o chino dentro de conversaciones multi-turno.
- Despliegue local en estación de trabajo: al ocupar 17,68 GiB, cabe en una RTX 4090 o L4 de 24 GB, lo que permite ejecutar el agente sin conexión a servicios en la nube.
- Servicio de inferencia en producción con vLLM: el ejemplo oficial usa `--max-model-len 32768` y `--gpu-memory-utilization 0.92`, adecuado para servir peticiones concurrentes de agentes GUI en una sola GPU.
- Investigación en agentes multimodales: base cuantizada para experimentar con políticas de computer-use en entornos controlados con hardware asequible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El `model-index` del autor declara una entrada vacía (`results: []`). El único dato de calidad publicado es el SQNR de reconstrucción de pesos: 18,955 dB de media (mínimo 18,28 dB, RMSE equivalente 11,28 %) medido sobre 1.584 tensores de salida frente al modelo BF16 original.

## Requisitos de hardware

- VRAM estimada: 17,68 GiB de pesos (18,98 GB) más caché KV y activaciones; el ejemplo de vLLM usa `--gpu-memory-utilization 0.92` con contexto de 32.768 tokens.
- GPU mínima recomendada por el autor: 1x 24 GB (RTX 4090 o L4) o 1x 32 GB (RTX 5090 / Blackwell).
- GPU de referencia del modelo BF16 original: 1x 80 GB (H100 / A100).
- Compatibilidad de kernels: W4A4 nativo en Blackwell (SM100+) con FlashInfer; W4A16 Marlin en Ampere/Hopper (SM80+) y AMD ROCm.
- Despliegue: vLLM >= 0.8.5, transformers >= 4.51.0 y `compressed-tensors`. No se documenta soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fara1.5-27B-MXFP4 (este) | 27B | 256K | MXFP4 (compressed-tensors) | MIT | Hugging Face, vLLM |
| microsoft/Fara1.5-27B (BF16) | 27B | 256K | BF16 | MIT | Hugging Face |
| IteraCompute/Fara1.5-27B-NVFP4 | 27B | 256K | NVFP4 | MIT | Hugging Face |

La alternativa directa es el modelo BF16 original, que requiere 50,96 GiB frente a los 17,68 GiB de esta versión; la edición NVFP4 del mismo autor es otra cuantización de 4 bits orientada a GPUs NVIDIA. No se dispone de datos de benchmarks para comparar el rendimiento efectivo entre variantes.

## Limitaciones y advertencias

- La cuantización introduce un error de reconstrucción de pesos medido de 18,955 dB de SQNR (RMSE equivalente del 11,28 %); no se han publicado evaluaciones de tareas downstream que cuantifiquen el impacto en precisión de agente GUI.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado; en tareas de computer-use, una acción incorrecta sobre la interfaz puede tener consecuencias reales.
- Idiomas: solo inglés y chino; no hay soporte declarado de español.
- El recuento de parámetros de 27B no está verificado y no debe usarse para inferir el tamaño de los pesos (el dato fiable es el tamaño del repo, 19,0 GB).
- Restricciones de licencia: MIT, heredada del modelo base, permite uso comercial con atribución; conviene revisar los términos del modelo original `microsoft/Fara1.5-27B`.
- En producción, el ejemplo oficial limita el contexto a 32.768 tokens, muy por debajo de los 256K nativos, por consumo de memoria.
- El despliegue requiere versiones concretas de vLLM, transformers y `compressed-tensors`; no se documenta compatibilidad con otros runners.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Fara1.5-27B-MXFP4
- Modelo base: https://huggingface.co/microsoft/Fara1.5-27B
- Edición NVFP4: https://huggingface.co/IteraCompute/Fara1.5-27B-NVFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Notebook de reproducción en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/37_colab_fara1_5_27b_nvfp4_mxfp4.ipynb
- Plataforma de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
