# IteraCompute/Lumine2-EN-NVFP4

## Resumen
Lumine2-EN-NVFP4 es una cuantización NVFP4 (W4A16) del modelo Lumine2-EN, desarrollado por IteraCompute a partir del modelo base LumineResearch/Lumine2-EN. Se trata de un modelo multimodal de tipo image-text-to-text orientado a agentes de juego y agentes generalistas de escritorio, con capacidad de control por teclado y ratón en tiempo real. La arquitectura subyacente es Qwen3_5ForConditionalGeneration, con un total de 9.65B parámetros según la model card.

La relevancia de esta variante reside en la compresión de pesos: reduce el tamaño de los safetensors de 17.98 GiB (BF16) a 8.73 GiB, un 51.5% menos, lo que permite ejecutar el modelo en GPUs consumer de 12–16 GB (RTX 5080, 5070 Ti, 4080) y deja margen en una RTX 5090 de 32 GB para co-ejecutar juegos AAA. La cuantización emplea el formato compressed-tensors NVFP4 E2M1 con group_size=16 y escalas FP8-E4M3, manteniendo en BF16 nativo el encoder visual, las puertas de estado recurrente SASH, los embeddings y los tensores de decodificación especulativa MTP.

El modelo está publicado con licencia Apache 2.0, soporta inglés y chino, y se distribuye en formato safetensors para su uso con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con Gated DeltaNet y atención completa) |
| Parametros totales | 9.65B (según model card del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 E2M1 W4A16 con group_size=16 y escalas FP8-E4M3 (compressed-tensors) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, librería vllm) |

## Arquitectura y entrenamiento
El modelo base Lumine2-EN es un Qwen3_5ForConditionalGeneration de 9.65B parámetros con arquitectura híbrida: combina 24 capas Gated DeltaNet (atención lineal recurrente con puertas de estado SASH) y 8 capas de atención completa, además de 32 bloques MLP. Incluye un encoder visual de 27 bloques con merger (333 tensores) y un módulo de Multi-Token Prediction (MTP) con 15 tensores para decodificación especulativa. El vocabulario es de 248K tokens.

La cuantización NVFP4 aplica precisión mixta: los 200 tensores lineales 2D pesados del backbone de lenguaje (MLP, Gated DeltaNet y atención completa) se cuantizan a NVFP4 E2M1 con group_size=16 y escalas FP8-E4M3 por bloque, con escalas globales compartidas alineadas con vLLM para (gate_proj, up_proj), (q_proj, k_proj, v_proj) e (in_proj_qkv, in_proj_z). Se mantienen en BF16 nativo el encoder visual completo, las puertas de estado recurrente SASH (in_proj_a, in_proj_b, conv1d, A_log, dt_bias), los embeddings de 248K, lm_head y los tensores MTP, con un total protegido de 5.11 GiB. La fidelidad medida es de 20.469 dB de SQNR medio (mínimo 20.44 dB). No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto multimodal: entrada de imagen y texto, salida de texto (pipeline image-text-to-text).
- Agente de juego en tiempo real: control por teclado y ratón, con etiquetas think para transiciones de razonamiento.
- Agente generalista de escritorio: interacción con interfaces gráficas y elementos HUD.
- Comprensión visual de alta fidelidad: texto de HUD 720p, minimapas, marcadores de misión y elementos de UI, gracias al encoder visual mantenido en BF16.
- Memoria recurrente de largo plazo mediante las puertas SASH de Gated DeltaNet, pensada para sesiones de varias horas.
- Decodificación especulativa mediante Multi-Token Prediction (MTP) para reducir latencia.
- Soporte multilingüe limitado a inglés y chino.
- No se menciona soporte explícito de tool calling ni function calling en la información disponible.

## Casos de uso
- Agentes de juego en tiempo real: el modelo puede controlar teclado y ratón en juegos AAA mientras se ejecuta en una RTX 5090 de 32 GB, ya que los pesos NVFP4 ocupan 8.73 GiB y dejan margen para el propio juego.
- Asistente de escritorio con visión: integrado en IteraBot Desktop, puede interpretar capturas de pantalla y actuar sobre la interfaz gráfica en sesiones prolongadas gracias a la memoria recurrente SASH.
- Servicio dedicado en GPU de 12–16 GB: en una RTX 5080, 5070 Ti o 4080, el modelo cabe completo en VRAM para servir agentes de baja latencia con vLLM.
- Análisis de HUD y UI en videojuegos: el encoder visual en BF16 preserva la legibilidad de texto 720p, minimapas y marcadores, útil para tareas de supervisión o asistencia en partidas.
- Investigación en agentes multimodales: como checkpoint cuantizado reproducible (con SHA256SUMS y quantization-run.json) para estudiar el impacto de NVFP4 en tareas de control.
- Evaluación de cuantización en producción: permite comparar NVFP4 frente a MXFP4 y BF16 en el mismo modelo base para medir latencia y calidad en pipelines reales.
- Prototipado de agentes bilingües inglés-chino: para aplicaciones de asistencia visual en entornos donde se requieran ambos idiomas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados son de fidelidad de cuantización: SQNR medio de 20.469 dB y mínimo de 20.44 dB sobre las matrices lineales cuantizadas.

## Requisitos de hardware
- VRAM para pesos: 8.73 GiB en NVFP4 (frente a 17.98 GiB en BF16), más overhead de activaciones y KV cache no especificado.
- GPU recomendadas: RTX 5090 (32 GB) para co-ejecución con juegos AAA; RTX 5080, RTX 5070 Ti y RTX 4080 (12–16 GB) para servicio dedicado.
- Compatibilidad: requiere GPUs Blackwell (RTX 5090, RTX 5080) para NVFP4 nativo; el formato está pensado para vLLM con compressed-tensors.
- Cabe en GPU consumer: sí, en el rango de 12–16 GB y superiores.
- Opciones de despliegue: vLLM (librería declarada del repo). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modelo incluye MTP para decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Lumine2-EN-NVFP4 | 9.65B | no disponible | NVFP4 W4A16 (8.73 GiB) | Apache 2.0 | Hugging Face, vLLM |
| LumineResearch/Lumine2-EN | 9.65B | no disponible | BF16 (17.98 GiB) | Apache 2.0 | Hugging Face |
| IteraCompute/Lumine2-EN-MXFP4 | 9.65B | no disponible | MXFP4 (8.53 GiB) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- Idiomas limitados a inglés y chino; no hay soporte declarado para castellano.
- Riesgo de alucinación no cuantificado en la información disponible; al ser un modelo de agentes con salidas de control, los errores pueden traducirse en acciones incorrectas sobre la interfaz o el juego.
- La cuantización NVFP4 introduce pérdida de precisión (SQNR medio 20.469 dB); aunque el encoder visual y las puertas SASH se mantienen en BF16, el backbone de lenguaje está cuantizado.
- Requiere hardware Blackwell para NVFP4 nativo; en GPUs anteriores el formato no es ejecutable directamente con vLLM compressed-tensors.
- La longitud de contexto no está documentada, lo que dificulta planificar despliegues con ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento no están detallados, por lo que conviene revisar la model card del modelo base antes de producción.
- El recuento de parámetros figura como no verificado en los metadatos de Hugging Face.
- No se documenta soporte de tool calling, lo que limita su integración en pipelines de agentes basados en funciones.

## Enlaces
- Hugging Face: https://huggingface.co/IteraCompute/Lumine2-EN-NVFP4
- Modelo base: https://huggingface.co/LumineResearch/Lumine2-EN
- Variante MXFP4: https://huggingface.co/IteraCompute/Lumine2-EN-MXFP4
- Colección de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
