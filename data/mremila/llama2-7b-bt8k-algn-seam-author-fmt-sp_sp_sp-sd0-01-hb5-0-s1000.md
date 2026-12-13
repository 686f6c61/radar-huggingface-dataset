# mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd0.01-hb5.0-s1000

## Resumen

El modelo `mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd0.01-hb5.0-s1000` es un checkpoint derivado de `meta-llama/Llama-2-7b-chat-hf` publicado por el usuario mremila en Hugging Face. Segun la model card, se trata de un "SEAM defence checkpoint": un ajuste fino de Llama 2 7B Chat entrenado sobre el conjunto de datos BeaverTails durante 1.000 pasos de "defence" (defensa), con el objetivo aparente de reforzar la resistencia del modelo frente a manipulaciones o ataques adversariales.

El nombre del repositorio codifica la configuracion experimental: `bt8k` (BeaverTails, 8k ejemplos), `algn` (alignment), `seam-author`, formato `sp_sp_sp`, coeficientes `sd0.01` y `hb5.0`, y `s1000` (1.000 pasos). El modelo forma parte de una linea de investigacion sobre "tamper resistance" (resistencia a la manipulacion), segun el enlace de evaluacion incluido en la model card.

Se trata de un modelo de 6.738.415.616 parametros (aproximadamente 6,74 mil millones), con licencia Llama 2 y pesos en formato safetensors. No se dispone de informacion sobre idiomas soportados, contexto extendido ni innovaciones arquitectonicas mas alla de las del Llama 2 base. Su relevancia es fundamentalmente investigadora: sirve como artefacto reproducible de un experimento de alineamiento y defensa adversarial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 (aprox. 6,74 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 2: 4.096 tokens segun el modelo base, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la de Llama 2 7B Chat: un transformer decoder-only con normalizacion RMSNorm, activacion SwiGLU, RoPE (Rotary Positional Embeddings) y atencion multi-cabeza estandar. No se introducen modificaciones estructurales respecto al modelo base; el checkpoint es un ajuste fino adicional.

El entrenamiento, segun la model card, consistio en 1.000 pasos de "defence" sobre el dataset BeaverTails (aproximadamente 8.000 ejemplos, segun el sufijo `bt8k`), con una configuracion de formato `sp_sp_sp` y coeficientes `sd0.01-hb5.0`. No se especifican hiperparametros como tasa de aprendizaje, tamano de lote, optimizador ni si se empleo RLHF, DPO o ajuste supervisado convencional. El pipeline se describe como "canonical". No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional, heredada de Llama 2 7B Chat.
- Razonamiento basico y respuesta a instrucciones en formato de dialogo.
- Capacidad de seguir indicaciones y mantener conversaciones multi-turno (limitada por el contexto del modelo base).
- Entrenamiento orientado a resistencia a manipulacion (tamper resistance) y defensa frente a ataques adversariales, segun la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta capacidad multilingue especifica mas alla de la del modelo base.
- No se documentan capacidades de vision, audio ni modo "thinking".

## Casos de uso

- Investigacion en seguridad y alineamiento: el checkpoint sirve como artefacto de referencia para estudiar la eficacia de tecnicas de defensa (SEAM) frente a ataques de manipulacion de comportamiento en modelos de lenguaje.
- Reproduccion de experimentos: permite replicar los resultados de evaluacion publicados en el repositorio de tamper-resistance, comparando el comportamiento con el Llama 2 7B Chat original.
- Evaluacion comparativa de robustez: util para medir la tasa de exito de jailbreaks o prompts adversariales antes y despues del ajuste de defensa.
- Generacion de texto controlada en entornos de laboratorio: para pruebas de dialogo donde se requiera un modelo con sesgo hacia respuestas seguras.
- Base para nuevos ajustes de alineamiento: punto de partida para experimentos que apliquen DPO, RLHF u otras tecnicas sobre un modelo ya "defendido".
- Docencia y formacion: ejemplo didactico de como se codifica una configuracion experimental en el nombre de un repositorio y como se documenta un checkpoint de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a un directorio de evaluacion en el repositorio de GitHub de tamper-resistance, pero no se incluyen cifras numericas (MMLU, HumanEval, GSM8K, etc.) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 13,5 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 16-18 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 7-8 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 4-5 GB.
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100, A10G, L4 o RTX 4090 para fp16; RTX 3090/4090 o GPUs con 8-16 GB para cuantizacion.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 4080 y GPUs con al menos 8 GB en cuantizacion 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp/Ollama (previa conversion a GGUF), TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (SEAM defence) | 6,74 B | no disponible | llama2 | Hugging Face |
| meta-llama/Llama-2-7b-chat-hf | 6,74 B | 4.096 tokens | llama2 | Hugging Face |
| Mistral-7B-Instruct-v0.2 | 7,24 B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Zephyr-7B-beta | 7,24 B | 32.768 tokens | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo para este checkpoint. La comparativa se limita a parametros, contexto y licencia; el modelo de referencia directo es Llama 2 7B Chat, del que deriva.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de Llama 2 7B Chat y de los datos de BeaverTails; no se documenta mitigacion adicional.
- Riesgo de alucinacion: presente, como en cualquier modelo de 7 B; el ajuste de defensa no elimina la generacion de contenido incorrecto.
- Limitaciones de contexto o idioma: no se documenta contexto extendido ni cobertura multilingue; se asume la del modelo base (4.096 tokens, predominantemente ingles).
- Restricciones de licencia: la licencia Llama 2 impone condiciones de uso comercial, restricciones de redistribucion y obligaciones de atribucion; debe revisarse antes de cualquier despliegue en produccion.
- Caveat para produccion: es un checkpoint de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion independiente ni de estabilidad en entornos reales.
- La model card es extremadamente escasa: no detalla hiperparametros, composicion exacta del dataset ni metodologia de evaluacion.
- El nombre del repositorio codifica parametros experimentales que no se explican en la model card, lo que dificulta la reproducibilidad sin consultar el repositorio externo.

## Enlaces

- Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd0.01-hb5.0-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Resultados de evaluacion: https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-sp_sp_sp--sd0.01-hb5.0--s1000
