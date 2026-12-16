# IteraCompute/DR-Tulu2-4B-NVFP4

## Resumen

DR-Tulu2-4B-NVFP4 es una cuantización en formato NVFP4 (W4A16) del modelo allenai/DR-Tulu2-4B, un agente de deep research de código abierto de 4B parámetros entrenado con RL por Allen Institute for AI (Ai2) sobre la base Qwen3.5-4B. El modelo original está diseñado para tareas de búsqueda multi-turno, navegación web mediante terminal y hasta 150 llamadas a herramientas por rollout, cubriendo dominios como web general, ciencia y finanzas. Esta versión, publicada por IteraCompute, reduce el peso en GPU de 8,46 GiB (BF16) a 3,68 GiB, una rebaja del 56,5 %, manteniendo en BF16 nativo los componentes críticos para la precisión del agente.

La relevancia de esta build radica en que permite ejecutar un agente de deep research con contexto de 128K en GPUs de 8-12 GB, y libera cerca de 5 GiB en tarjetas de 16-24 GB para cachés KV de contexto largo en rollouts concurrentes. La cuantización se aplica solo a las 200 matrices lineales 2D del backbone de lenguaje, mientras que las puertas de estado recurrente Gated DeltaNet, los embeddings ligados de 248.320 tokens, las RMSNorm y los 297 tensores del subsistema visual se preservan en BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet recurrente + Full Attention, con backbone de lenguaje y subsistema visual (Qwen3_5ForConditionalGeneration) |
| Parámetros totales | 4B (según nombre del modelo; recuento sin verificar) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K (mencionado en la model card para rollouts multi-turno) |
| Tipos de cuantización | NVFP4 E2M1 con group_size=16, escalas FP8-E4M3 por bloque, W4A16; componentes críticos en BF16 nativo |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), librería vllm |

## Arquitectura y entrenamiento

El modelo base DR-Tulu2-4B es un agente de deep research entrenado con aprendizaje por refuerzo sobre Qwen3.5-4B, orientado a búsqueda multi-turno, navegación web por terminal y ejecución de hasta 150 llamadas a herramientas por rollout. La arquitectura combina 24 bloques con capas Gated DeltaNet (estado recurrente) y 8 capas de Full Attention, además de 32 bloques Dense MLP y un subsistema visual de 24 bloques con 297 tensores. El vocabulario ligado alcanza 248.320 tokens.

La cuantización NVFP4 de IteraCompute convierte a FP4 las 200 matrices lineales 2D pesadas del backbone (MLP denso, proyecciones `in_proj_qkv`/`in_proj_z`/`out_proj` de Gated DeltaNet y `q/k/v/o_proj` de atención completa), usando escalas compartidas alineadas con vLLM en los grupos `(gate_proj, up_proj)`, `(q_proj, k_proj, v_proj)` e `(in_proj_qkv, in_proj_z)`. Se preservan en BF16 las puertas de estado Gated DeltaNet (`in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`, `norm`), los embeddings ligados, las RMSNorm y todo el subsistema visual. El SQNR medio de las matrices lineales cuantizadas es de 20,455 dB (mínimo 20,43 dB). La build se generó desde el commit `bde87918a2252548660c1ed7cdb46bc87fc341d9` de allenai/DR-Tulu2-4B.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a investigación.
- Uso de herramientas (tool calling) y function calling para búsqueda web y terminal.
- Agentes de deep research con hasta 150 llamadas a herramientas por rollout.
- Navegación web y ejecución de comandos en terminal dentro del bucle del agente.
- Contexto largo de 128K para retención de estado recurrente entre documentos y turnos.
- Capacidades multimodales parciales: el subsistema visual se preserva en BF16 (297 tensores), aunque la model card no detalla tareas de visión específicas.
- Soporte multilingüe limitado a inglés y chino.
- Compatible con despliegue en vLLM mediante compressed-tensors.

## Casos de uso

- Agente de deep research en local: ejecutar rollouts de búsqueda multi-turno con hasta 150 llamadas a herramientas en una GPU de 8-12 GB, aprovechando la reducción de pesos a 3,68 GiB y el contexto de 128K.
- Búsqueda web asistida con terminal: el modelo puede navegar y ejecutar comandos en un bucle agéntico, adecuado para pipelines de recopilación y síntesis de información en dominios de ciencia y finanzas.
- Despliegue en estaciones de trabajo con RTX 5090/5080: la build está etiquetada para Blackwell y cabe con margen amplio, dejando VRAM libre para cachés KV de contexto largo.
- Servicio de atención al usuario con contexto extenso: la ventana de 128K y el estado recurrente Gated DeltaNet permiten conversaciones largas con recuperación de documentos sin degradar la retención.
- Investigación académica reproducible: la build incluye SHA256SUMS, `quantization-run.json` y scripts de validación estructural, útil para estudios de cuantización NVFP4 frente a BF16.
- Integración en pipelines de agentes con vLLM: al estar empaquetado como compressed-tensors y alineado con escalas compartidas de vLLM, se integra en servidores de inferencia existentes sin cambios de código.
- Evaluación comparativa NVFP4 vs MXFP4: existe una build hermana MXFP4 (3,58 GiB, SQNR 18,974 dB) para comparar fidelidad y compatibilidad de hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad de cuantización:

| Métrica | Valor |
|---|---|
| Tamaño de pesos BF16 (base) | 8,46 GiB (9,08 GB) |
| Tamaño de pesos NVFP4 | 3,68 GiB (3,95 GB) |
| Reducción de VRAM | 56,5 % |
| SQNR medio (matrices lineales) | 20,455 dB |
| SQNR mínimo | 20,43 dB |
| Tensores preservados en BF16 | 24 puertas Gated DeltaNet, 248.320 embeddings ligados, RMSNorm, 297 tensores visuales |

## Requisitos de hardware

- VRAM de pesos: 3,68 GiB en NVFP4 (frente a 8,46 GiB en BF16).
- GPU objetivo: 8-12 GB para uso local; 16-32 GB para rollouts 128K de alta concurrencia.
- GPUs recomendadas: Blackwell (RTX 5090, RTX 5080) por el formato NVFP4; el soporte en Hopper/Ampere no está confirmado para NVFP4 (la build hermana MXFP4 cubre Hopper, Ampere Marlin y ROCm).
- Cabe en GPU de consumo: sí, en tarjetas de 8-12 GB como mínimo para pesos; para contexto 128K se recomienda 16 GB o más.
- Opciones de despliegue: vLLM con compressed-tensors (librería declarada); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| allenai/DR-Tulu2-4B (BF16) | 4B | 128K | safetensors BF16 | Apache 2.0 | Hugging Face |
| IteraCompute/DR-Tulu2-4B-NVFP4 | 4B | 128K | NVFP4 W4A16 (compressed-tensors) | Apache 2.0 | Hugging Face |
| IteraCompute/DR-Tulu2-4B-MXFP4 | 4B | 128K | MXFP4 (3,58 GiB) | Apache 2.0 | Hugging Face |

La diferencia principal entre las tres builds es el formato de cuantización y el hardware objetivo: BF16 como referencia, NVFP4 para Blackwell con mayor SQNR (20,455 dB) y MXFP4 para mayor compatibilidad de hardware (Hopper, Ampere, ROCm) con SQNR algo inferior (18,974 dB).

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se declara soporte para castellano.
- El recuento de parámetros (4B) no está verificado según la información de Hugging Face.
- La cuantización NVFP4 está orientada a GPUs Blackwell; en hardware anterior el soporte puede ser limitado o inexistente.
- Riesgo de alucinación inherente a modelos de 4B en tareas de investigación; no se han publicado benchmarks que cuantifiquen la degradación frente a BF16.
- Aunque se preservan en BF16 las puertas de estado recurrente y los embeddings para proteger la precisión de citas y delimitadores de tool calling, no hay evaluación publicada del impacto en tareas agénticas reales.
- El subsistema visual se preserva en BF16, pero la model card no describe capacidades de visión verificadas.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base allenai/DR-Tulu2-4B.
- El repositorio tiene pocas descargas (48) y 0 likes en el momento de la consulta; madurez de la build no contrastada por la comunidad.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/IteraCompute/DR-Tulu2-4B-NVFP4
- Modelo base: https://huggingface.co/allenai/DR-Tulu2-4B
- Build hermana MXFP4: https://huggingface.co/IteraCompute/DR-Tulu2-4B-MXFP4
- Colección NVFP4 y MXFP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
