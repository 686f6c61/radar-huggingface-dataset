# IteraCompute/IteraCoder-27B-v3-FP8

## Resumen

IteraCoder-27B-v3-FP8 es la versión cuantizada en FP8 de IteraCoder-27B-v3, un modelo multimodal de tipo image-text-to-text desarrollado por IteraCompute y derivado del modelo base Qwen/Qwen3.8-27B. El modelo está orientado a programación, uso de herramientas (tool-use) y flujos de agentes, y se distribuye con licencia Apache 2.0.

La cuantización emplea el esquema FineGrainedFP8 con bloques de 128×128 en formato E4M3 y activaciones dinámicas, reduciendo el peso de 51,75 GiB (BF16) a 29,10 GiB, un 43,77 % menos, con una SQNR media medida de 31,55 dB. Los subsistemas críticos (embeddings, lm_head, torre visual con 333 tensores, MTP con 15 tensores, gates de estado DeltaNet y normas) se mantienen en BF16 nativo para preservar la precisión.

Su relevancia radica en que permite servir un modelo de 27,8 mil millones de parámetros en una única GPU de 32–48 GB con vLLM o SGLang, manteniendo capacidades de visión, razonamiento y tool calling, lo que lo hace apto para despliegues de alta concurrencia en entornos locales o en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas DeltaNet y MTP (multi-token prediction), torre visual integrada |
| Parametros totales | 27.781.427.952 (27,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor de ejemplo en el comando de vLLM; no se documenta el máximo oficial) |
| Tipos de cuantizacion | FP8 E4M3 con bloques 128×128 y activaciones dinámicas (FineGrainedFP8); subsistemas protegidos en BF16 nativo |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 shards, 29,10 GiB); existe variante GGUF Q4_K_M / Q6_K en otro repo |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B e incorpora una arquitectura híbrida que combina capas de atención densa con capas DeltaNet (state-space con gates de estado), además de un módulo de predicción multi-token (MTP) con 15 tensores y una torre visual de 333 tensores para entrada de imagen. El pipeline declarado es image-text-to-text, por lo que el modelo procesa texto e imágenes conjuntamente.

El ajuste se realizó mediante técnicas de alineación y refuerzo indicadas en las etiquetas del repositorio: RS-LoRA, ORPO y RLVR (reinforcement learning con recompensa verificable), orientadas a mejorar programación, agentes y tool-use. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni detalles del proceso de RLHF/DPO. La cuantización FP8 se aplica a 400 matrices lineales densas (atención, DeltaNet y MLP), dejando en BF16 nativo los módulos sensibles a la precisión.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Programación y resolución de tareas de código (etiquetas coding, agent).
- Tool calling / function calling, con parser de herramientas qwen3_coder en vLLM.
- Razonamiento multi-paso y modo de razonamiento (reasoning parser qwen3 en vLLM, etiquetas think).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text, torre visual nativa en BF16).
- Decodificación especulativa mediante el módulo MTP (multi-token prediction).
- Compatibilidad con despliegue en vLLM y SGLang, con endpoints compatibles.

## Casos de uso

- Asistencia de programación en IDE: el modelo puede completar y revisar código en inglés y chino con soporte de tool calling, integrándose en extensiones que invocan herramientas del entorno de desarrollo.
- Agentes autónomos de software: la combinación de razonamiento multi-paso, tool-use y decodificación MTP permite ejecutar bucles de planificación-acción-verificación con latencia reducida.
- Atención al cliente técnica: la ventana de contexto de 32K tokens y el soporte multilingüe (en/zh) permiten conversaciones multi-turno con historial extenso.
- Análisis de capturas y diagramas: la torre visual permite interpretar imágenes junto con texto, útil para revisar interfaces, diagramas de arquitectura o errores en pantalla.
- Servicio de API de alta concurrencia: con 29,10 GiB en FP8 cabe en una GPU de 32–48 GB, lo que permite servir peticiones concurrentes con vLLM o SGLang y aprovechar los Tensor Cores FP8.
- Automatización de pipelines CI/CD: el tool calling y el razonamiento permiten generar parches, ejecutar comprobaciones y resumir resultados dentro de flujos automatizados.
- Evaluación de código con verificación: el entrenamiento con RLVR sugiere aptitud para tareas donde la recompensa es verificable (tests unitarios, ejecución de código).

## Benchmarks y rendimiento

La model card menciona un 86,1 % Pass@1 (+19,4 pp respecto al modelo insignia padre), pero no se especifica el benchmark concreto ni la metodología. No se han publicado resultados detallados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Metrica | Valor |
|---|---|
| Pass@1 (benchmark no especificado) | 86,1 % (+19,4 pp vs. padre) |
| SQNR media de reconstrucción de pesos | 31,55 dB (mín. 31,54 dB) |
| RMSE equivalente de pesos | 2,645 % |
| Reducción de huella vs. BF16 | -43,77 % (51,75 GiB → 29,10 GiB) |

## Requisitos de hardware

- VRAM estimada: 29,10 GiB de pesos en FP8; con overhead de KV cache y activaciones, se recomienda una GPU de 32–48 GB.
- GPU recomendadas: RTX 5090 (32 GB), L40S (48 GB), H100 (80 GB); el modelo BF16 original requiere una GPU de 80 GB (A100/H100/PRO 6000).
- Variante GGUF: Q4_K_M (15,84 GiB) y Q6_K (20,89 GiB) caben en una RTX 4090/3090 de 24 GB o en un Mac Apple Silicon de 32 GB.
- Despliegue: vLLM y SGLang para FP8; Ollama, LM Studio y llama.cpp para GGUF; Transformers para el checkpoint BF16.
- Latencia y throughput: no disponibles; el uso de Tensor Cores FP8 y MTP sugiere mejoras de throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-27B-v3-FP8 | 27,8B | 32K (ejemplo) | FP8 E4M3, safetensors | Apache 2.0 | Hugging Face |
| IteraCoder-27B-v3 (BF16) | 27,8B | no disponible | BF16, safetensors | Apache 2.0 | Hugging Face |
| IteraCoder-27B-v3-GGUF | 27,8B | no disponible | GGUF Q4_K_M / Q6_K | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | BF16 | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá del Pass@1 citado para la versión FP8.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al estar entrenado principalmente en inglés y chino, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinación: no se cuantifica; como modelo de código y agentes, conviene validar salidas con tests o herramientas.
- Limitaciones de contexto e idioma: solo se declaran en y zh; el contexto máximo oficial no está documentado (el ejemplo de vLLM usa 32.768).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen/Qwen3.8-27B, cuya licencia no se detalla en la información disponible.
- Caveats de producción: la cuantización FP8 introduce un error de reconstrucción (SQNR 31,55 dB, RMSE 2,645 %); los módulos visuales y MTP se mantienen en BF16, por lo que el consumo real supera el de los pesos FP8 puros (6,43 GiB en BF16 protegido).
- El repositorio tiene muy pocas descargas (4) y ningún like, lo que indica una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-27B-v3-FP8
- Modelo base BF16: https://huggingface.co/IteraCompute/IteraCoder-27B-v3
- Variante GGUF: https://huggingface.co/IteraCompute/IteraCoder-27B-v3-GGUF
- Colección IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Plataforma IteraCompute: https://iteracompute.com/
- Catálogo de modelos: https://iteracompute.com/models/
- Documentación de API: https://iteracompute.com/docs.html
- IteraBot Desktop: https://iteracompute.com/harness/
- Precios: https://iteracompute.com/pricing/
- Auto routing: https://iteracompute.com/auto/
