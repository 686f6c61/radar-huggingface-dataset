# IteraCompute/MolmoWeb2-9B-NVFP4

## Resumen

MolmoWeb2-9B-NVFP4 es una cuantización oficial-comunitaria del modelo multimodal allenai/molmoweb2_9B, un agente web y de uso de ordenador desarrollado por Ai2 (Allen Institute for AI) sobre la base de Qwen3.5-9B. La versión NVFP4 la publica IteraCompute, que aplica un esquema compressed-tensors en formato de 4 bits con activaciones en BF16 (W4A16) para reducir el peso del checkpoint de 17,53 GiB en BF16 a 8,27 GiB (un 52,8 % menos), manteniendo el codificador de visión ViT completo y los estados recurrentes de Gated DeltaNet en BF16 nativo.

El modelo resuelve tareas de automatización de navegador y grounding visual: recibe capturas de pantalla y texto, y emite acciones estructuradas sobre la interfaz (clics, escritura, llamadas a herramientas de navegador). Su relevancia actual radica en que, con esta cuantización, el modelo cabe en una GPU de consumo de 12 o 16 GB, lo que abarata la inferencia de agentes multimodales frente a un despliegue en BF16.

La arquitectura combina un transformer híbrido de 32 capas (24 de Gated DeltaNet con atención lineal y 8 de atención completa, hidden_size 4096, intermediate_size 12288) con un ViT de 27 bloques (hidden 1152, 16 cabezas, patch_size 16, spatial_merge_size 2). El contexto máximo recomendado en la configuración de ejemplo es de 16 384 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3_5ForConditionalGeneration (Qwen3.5-9B): 24 capas Gated DeltaNet (atención lineal) + 8 capas de atención completa, con codificador ViT de 27 bloques |
| Parametros totales | 9B (según el nombre del modelo base; alcance de recuento sin verificar) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16 384 tokens en la configuración de ejemplo de vLLM (no se declara un máximo oficial) |
| Tipos de cuantizacion | NVFP4 (E2M1) con escala de bloque FP8 E4M3 por grupo de 16 elementos y escala global FP32; cuantización de pesos a 4 bits con activaciones en BF16 (W4A16); 200 matrices lineales cuantizadas; ViT, merger, gates de DeltaNet, embeddings, lm_head y norms en BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors en 2 shards (8,88 GB / 8,27 GiB); formato compressed-tensors `nvfp4-pack-quantized` |

## Arquitectura y entrenamiento

El modelo base es allenai/molmoweb2_9B, un VLM de 9B parámetros entrenado con refuerzo (RL) para actuar como agente web y de uso de ordenador, según describen los metadatos del autor. El backbone lingüístico proviene de Qwen3.5-9B: un transformer híbrido de 32 capas en el que 24 emplean Gated DeltaNet (recurrencia con estado, atención lineal) y 8 usan atención completa, con hidden_size 4096 e intermediate_size 12288. A esto se añade un codificador visual ViT de 27 bloques con hidden 1152, 16 cabezas, patch_size 16 y spatial_merge_size 2, encargado del grounding de capturas de pantalla y de la emisión de llamadas estructuradas a herramientas de navegador.

La cuantización de IteraCompute sigue un criterio consciente de la arquitectura: solo se cuantizan 200 matrices lineales de los bloques del decodificador (3,62 GiB empaquetados), mientras se protegen en BF16 nativo el ViT completo (`model.visual.*`), el merger, patch_embed, pos_embed, los gates sensibles de DeltaNet (`in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`), `embed_tokens`, `lm_head` y todas las normas. Para las proyecciones cuantizadas, `(in_proj_qkv, in_proj_z)`, `(q_proj, k_proj, v_proj)` y `(gate_proj, up_proj)` comparten tensores `weight_global_scale` co-fusionados. La SQNR medida de reconstrucción de pesos es de 20,470 dB de media (mínimo 20,44 dB, RMSE equivalente del 9,47 %) sobre 1 160 tensores de salida. No se detallan en la información disponible los volúmenes de datos de entrenamiento, la composición del dataset ni las técnicas concretas de RL.

## Capacidades

- Generación de texto, razonamiento multimodal y comprensión de capturas de pantalla de páginas web.
- Grounding visual de interfaz: localización de coordenadas pulsables, iconos y elementos densos en capturas de pantalla.
- Llamada a herramientas estructurada (browser tool calling) orientada a automatización de navegador.
- Soporte de agentes y razonamiento multi-paso para tareas de computer use.
- Comprensión bilingüe en inglés y chino.
- Flujo conversacional (pipeline image-text-to-text) con entradas de imagen y texto.

## Casos de uso

- Automatización de pruebas end-to-end de aplicaciones web: el agente recibe capturas del navegador y emite clics tecleos y navegación, adecuado por su grounding visual y su ventana de 16 384 tokens para conservar historial e instrucciones largas.
- Asistentes de relleno de formularios en portales de administración pública o completar tareas repetitivas de back office: el modelo interpreta el formulario renderizado y propone acciones.
- Extracción estructurada de información de páginas dinámicas: el modelo analiza la captura y devuelve datos de tablas o fichas que el DOM oculta, útil para monitorización de precios o seguimiento de catálogos.
- Monitorización y QA de interfaces en CI/CD: ejecutado en una GPU de 12–16 GB en los runners, permite validaciones visuales y flujos de compra automatizados.
- Copiloto de navegación en atención al cliente que guía al usuario paso a paso sobre capturas de su pantalla en español o chino.
- RPA local para PYMEs: al caber en una RTX 4060 Ti de 16 GB, permite automatizar tareas de navegador en estaciones de trabajo sin servidores dedicados.
- Accesibilidad: descripción de interface y generación de instrucciones de uso para usuarios con discapacidad visual a partir de capturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El model-index del autor declarado contiene una lista de resultados vacía. El único dato cuantitativo de rendimiento de la cuantización es la SQNR de reconstrucción de pesos de 20,470 dB (mínimo 20,44 dB) medida sobre 1 160 tensores de salida.

## Requisitos de hardware

- VRAM de inferencia: el checkpoint cuantizado ocupa 8,27 GiB (8,88 GB) en disco; el objetivo mínimo declarado es una GPU única de 12–16 GB.
- GPUs recomendadas: RTX 4060 Ti 16 GB, RTX 4070 o RTX 4080 en consumo; las matrices NVFP4 W4A16 se ejecutan con kernels Marlin en Ampere, Ada, Hopper y Blackwell.
- Compatibilidad en GPU de consumo: sí, en tarjetas desde 12 GB.
- Despliegue: vLLM ≥ 0,8.5 con transformers ≥ 4.53.0 y compressed-tensors (comando de ejemplo `vllm serve IteraCompute/MolmoWeb2-9B-NVFP4 --dtype bfloat16 --max-model-len 16384 --gpu-memory-utilization 0.90`). No se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Sin cuantizar (BF16), el modelo necesita un mínimo de 24 GB de VRAM según la tabla del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Encaje en GPU |
|---|---|---|---|---|---|
| IteraCompute/MolmoWeb2-9B-NVFP4 | 9B (denso) | 16 384 (configuración de ejemplo) | NVFP4 W4A16 (compressed-tensors) | Apache-2.0 | 12–16 GB, una GPU |
| allenai/molmoweb2_9B | 9B (denso) | No disponible | BF16 nativo | Apache-2.0 | 24 GB, una GPU |
| IteraCompute/MolmoWeb2-9B-MXFP4 | 9B (denso) | No disponible | MXFP4 | Apache-2.0 | No disponible |

El resto de alternativas de la misma categoría de agente web multimodal no se han documentado en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo solo se declara para inglés y chino; el rendimiento en español u otros idiomas no está garantizado y la tarea de grounding puede degradarse.
- Riesgo de alucinación: al ser un modelo de RL para agentes web, puede proponer acciones sobre elementos de interfaz inexistentes. Requiere verificación de acciones antes de ejecutarlas en producción.
- Impacto de la cuantización: la reconstrucción de pesos tiene un RMSE equivalente del 9,47 % y una SQNR mínima de 20,44 dB; aunque se protegen ViT y gates de DeltaNet, no hay evaluación de tareas publicada que cuantifique el impacto en el grounding.
- Licencia: Apache-2.0 permite uso comercial y modificación, con obligaciones de atribución y aviso de licencia; se hereda del modelo base.
- Producción: los kernels NVFP4 requieren GPU Ampere o posterior; este formato no ejecuta en GPUs más antiguas. El contexto recomendado en la configuración de ejemplo es de 16 384 tokens, no se confirma un máximo oficial superior.
- Metadatos: el recuento de parámetros y la fecha de creación (28 de diciembre de 2026) provienen de la ficha y no han sido verificados; el recuento de parámetros no debe usarse para inferir el tamaño real de los pesos.
- La información disponible no detalla 量化 de activaciones ni precisión efectiva en servidores con GPU sin soporte FP4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/MolmoWeb2-9B-NVFP4
- Modelo base: https://huggingface.co/allenai/molmoweb2_9B
- Variante MXFP4: https://huggingface.co/IteraCompute/MolmoWeb2-9B-MXFP4
- Colección NVFP4/MXFP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Cuaderno de reproducción en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/47_colab_molmoweb2_9b_nvfp4_mxfp4.ipynb
- Repositorio de compressed-tensors: https://github.com/vllm-project/compressed-tensors
