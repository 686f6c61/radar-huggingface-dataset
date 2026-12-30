# AEUPH/jinxai-qwen3-0.6b-pot71-v1

## Resumen
JINXAI EISEN-NC7 — PoT 7+1 v1 es una cuantización derivada de Qwen/Qwen3-0.6B desarrollada por AEUPH. Aplica un esquema de cuantización de 3 bits por peso basado en libros de códigos power-of-two ({0, ±s, ±2s, ±4s}, con s = 2^e por fila) más un 2 % de valores de escape en FP16 sin recortar, alcanzando aproximadamente 3,321 bits por peso en las capas lineales. Reduce los pesos lineales de 1,4 GB a 0,75 GB (factor 1,87) y mantiene sin pérdida los tensores de frontera (embeddings, normas, lm_head y sesgos).

El movimiento es relevante en el contexto de despliegue eficiente en memoria de modelos pequeños: permite cargar un transformer de 0,6B parámetros con pesos cuantizados a ~3,3 bpw en entornos con restricciones de VRAM o para investigación sobre esquemas de cuantización post-entrenamiento con codebooks discretos y escapes de alta precisión. La model card incluye una medida de perplejidad sobre un corpus de 6 textos (423 tokens) en la que el modelo publicado obtiene PPL 154,00 frente a 77,35 del baseline FP16.

La cuantización está empaquetada en un único `model.pot71.safetensors` que requiere un cargador específico (`pot71_loader.py`, función `unpack_pot71`). No se han publicado datos sobre idiomas soportados más allá de lo que hereda de Qwen3-0.6B, ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3-0.6B (arquitectura base no detallada en la información disponible) |
| Parámetros totales | ~0,6B (base Qwen3-0.6B); 196 capas lineales cuantizadas |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | PoT 7+1: 3 bits de código por peso (codebook power-of-two `{0, ±s, ±2s, ±4s}`, exponente int8 por fila) más 2 % de escapes FP16; ~3,321 bpw en capas lineales |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.pot71.safetensors`); requiere `pot71_loader.py` y `telemetry.json` para desempaquetar |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Qwen/Qwen3-0.6B y no ha sido reentrenado: se trata de una cuantización post-entrenamiento (RTN, round-to-nearest) aplicada a 196 capas `Linear`. Cada fila utiliza un codebook power-of-two de 7 símbolos (`{0, ±s, ±2s, ±4s}`) más un símbolo adicional dedicado a valores de escape representados en FP16 sin recorte, lo que supone un consumo medio de ~3,321 bits por peso en las capas lineales. Los tensores de frontera (embeddings, normas, `lm_head` y sesgos) se conservan sin pérdida con sus nombres y dtypes originales.

El proceso de cuantización selecciona el 2 % de pesos que se almacenan como escapes. En la medición de perplejidad documentada se seleccionaron por `|w| * activation_L2` (saliencia ponderada por activación), mientras que la release publicada los selecciona solo por `|w|` (misma regla que la familia AEUPH). Esta diferencia explica el gap de PPL entre ambos (126,89 en el benchmark frente a 154,00 en los pesos desplegados). No hay información sobre RLHF, DPO ni ajuste fino adicional.

## Capacidades
- Generación de texto y conversación: heredadas de Qwen3-0.6B según la etiqueta `pipeline_tag: text-generation` y `conversational`.
- Etiquetas think: la model card no describe uso explícito, pero Qwen3-0.6B es la base.
- Soporte de tool calling: no documentado para esta release.
- Agentes y razonamiento multi-paso: no documentado; se menciona soporte de "MCP" y un gateway MCP 2.0 en los enlaces de familia, sin detalles de implementación.
- Capacidades multilingües: no documentadas en la model card (idiomas listados como no disponibles en la ficha de Hugging Face).
- Visión y audio: no soportadas (modelo de texto).
- Punto destacable: el modelo está pensado para cargarse con pesos cuantizados a ~3,3 bpw, no para capacidades nuevas respecto al base.

## Casos de uso
- Investigación en cuantización post-entrenamiento: permite reproducir el esquema PoT 7+1 sobre Qwen3-0.6B y comparar con RTN int4/int3 o esquemas con escalas por bloque. Adecuado por la inclusión de `telemetry.json`, `pot71_loader.py` y métricas PPL/BPB/KL frente a FP16.
- Despliegue en entornos con VRAM muy restringida: los pesos lineales pasan de 1,4 GB a 0,75 GB, lo que facilita cargar un modelo de 0,6B en GPUs de 4-8 GB o en portátiles con CUDA y margen para el KV cache.
- Experimentación con codebooks discretos power-of-two: el codebook `{0, ±s, ±2s, ±4s}` con exponente int8 por fila evita multiplicaciones generales y puede ser útil para estudiar operaciones desplazamiento-only en hardware con ALU de enteros.
- Evaluación de reglas de selección de escapes: la diferencia de PPL entre seleccionar escapes por `|w|` (154,00) y por `|w| * activation_L2` (126,89) documenta un caso concreto de cómo cambia el resultado según la heurística de saliencia.
- Llama-frameworks de chat: al conservar `lm_head`, embeddings y normas sin cuantizar, es utilizable con `transformers` tras aplicar el `unpack_pot71` a las 196 capas lineales, siempre que se aplique el chat template de Qwen3.
- Pruebas de calidad de cuantización en pipelines de CI: la métrica Top-1 (48,5 % frente a FP16), Top-5 (74,9 %) y KL (1,19) sobre un corpus fijo de 423 tokens constituyen un test de regresión reproducible para validar cambios en el cargador.

## Benchmarks y rendimiento
Datos publicados en la model card sobre un corpus de 6 textos (2.837 bytes UTF-8, 423 tokens, plantilla de chat no aplicada, fp16, GPU NVIDIA A16, `lm_head` sin cuantizar):

| Configuración | bpw | PPL | BPB | Top-1 vs FP16 | Top-5 vs FP16 | KL vs FP16 |
|---|---:|---:|---:|---:|---:|---:|
| FP16 baseline | 16,00 | 77,35 | 1,669 | 100,0 % | 100,0 % | 0,000 |
| PoT 7+1 (escapes por \|w\|·activación) | 3,26 | 126,89 | 1,859 | 59,1 % | 85,3 % | 0,772 |
| PoT 7+1 (escapes por \|w\|, pesos publicados) | — | 154,00 | 1,933 | 48,5 % | 74,9 % | 1,19 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: pesos ~0,75 GB (tamaño del repo 0,8 GB). Con KV cache y overhead de `transformers`, un cálculo habitual sitúa el consumo total en torno a 1,5–2,5 GB según longitud de contexto y batch. La model card no aporta esta cifra de forma explícita.
- GPU recomendadas: NVIDIA A16 (usada en la medición de PPL). Cualquier GPU con ≥ 4 GB de VRAM debería poder cargar los pesos a fp16; no se publican medidas en otras GPUs.
- GPU de consumo: cabe en GPUs consumer con ≥ 4–8 GB (por ejemplo RTX 3050, RTX 3060, RTX 4060 o superiores), siempre que se implemente el desempaquetado PoT 7+1 a fp16 en memoria o se ejecute con la ruta de carga personalizada.
- Opciones de despliegue: importante señalar que el formato `model.pot71.safetensors` no es GGUF ni un checkpoint estándar de `transformers`; requiere cargar con `pot71_loader.py` y sustituir las 196 capas `Linear` en una instancia `Qwen/Qwen3-0.6B`. No se ha documentado compatibilidad con vLLM, TGI, llama.cpp ni Ollama tal cual.
- Latencia y throughput: no disponibles en la información proporcionada. La model card solo indica que la medición se hizo en NVIDIA A16 con 423 tokens de contexto y sin plantilla de chat.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---:|---|---|---|
| AEUPH/jinxai-qwen3-0.6b-pot71-v1 | 0,6B | no disponible | PoT 7+1 (~3,3 bpw) | apache-2.0 | Requiere cargador propio; solo 74 descargas; 0 likes |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible en la información | No cuantizado (fp16/bf16) | apache-2.0 | Referencia FP16: PPL 77,35 en el corpus de la model card |
| Cuantizaciones int4/int3 estándar de Qwen3-0.6B | 0,6B | no disponible | GPTQ/AWQ/bnb típicas | según derivado | No comparadas en la información disponible |

No se aportan números de benchmarks de terceros en la información disponible; la comparativa se limita a las configuraciones medidas en la propia model card.

## Limitaciones y advertencias
- Degradación de calidad medida: Top-1 vs FP16 de 48,5 % y Top-5 de 74,9 % sobre el corpus de 423 tokens; KL 1,19. Es una pérdida notable, mucho mayor que la de cuantizaciones int4 estándar.
- Sensibilidad a la regla de selección de escapes: cambiar de `|w| * activation_L2` a `|w|` empeora la PPL de 126,89 a 154,00. Los pesos publicados usan la regla `|w|`, por lo que las cifras del benchmark "bueno" no corresponden a esta release.
- Corpus de evaluación muy pequeño (6 textos, 423 tokens, sin plantilla de chat). Las cifras de PPL/BPB no son directamente comparables con las de otros modelos evaluados con protocolos estándar.
- Etiquetas de la model card: la lista de tags incluye `mcp`, `power-of-two`, `quantization` y `eisen-nc7` sin documentación técnica de qué implican más allá del codebook.
- No disponible: idiomas soportados, longitud de contexto, datos de sesgo, benchmarks estándar (MMLU, HumanEval, etc.), y métricas de seguridad o alucinación.
- Licencia Apache 2.0 aplicable al derivado; el uso comercial está permitido siempre que se cumplan las condiciones (aviso de copyright, aviso de cambios). Verificar la licencia del modelo base Qwen3-0.6B antes de producción.
- El modelo base es de 0,6B parámetros: razonamiento y conocimiento limitados por tamaño, independientemente de la cuantización.
- Advertencia de producción: el repositorio tiene 74 descargas y 0 likes y fue creado/actualizado el 26/12/2026 (mismo día). No hay evidencia de uso amplio ni de mantenimiento posterior.

## Enlaces
- Hugging Face: https://huggingface.co/AEUPH/jinxai-qwen3-0.6b-pot71-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Agent Studio Space (familia): https://huggingface.co/spaces/AEUPH/jinxai-nc5-ue-pro-agent-studio
- Benchmarks GPU verificados (familia): https://mcp.dubwarz.live/benchmarks
- Gateway MCP 2.0 (familia): https://mcp.dubwarz.live/MCP
