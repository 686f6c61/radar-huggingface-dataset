# HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_advocate-gen7

## Resumen

Este repositorio contiene un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct, desarrollado por el usuario HungryDino y entrenado con las librerías Unsloth y TRL de Hugging Face. El nombre del repositorio sugiere un entrenamiento orientado a un comportamiento concreto de "advocacy" sobre temática política de derechas, con parámetros de entrenamiento codificados en el nombre (p10, e5, r8, ct64, gen7), presumiblemente correspondientes a configuración de LoRA y épocas. Se trata de un experimento de ajuste de comportamiento más que de un modelo base nuevo.

El modelo hereda la arquitectura y las capacidades del Qwen2.5-7B-Instruct original de Alibaba, un transformer decoder-only denso de 7.600 millones de parámetros con ventana de contexto de 32.768 tokens (extensible a 131.072 en la familia Qwen2.5). La relevancia de este repositorio es limitada: cuenta con cero descargas y cero likes, un tamaño de repositorio de 0,1 GB (compatible con pesos LoRA o cuantizados, no con los pesos completos en fp16), y no incluye datos de evaluación ni documentación técnica más allá de la plantilla automática de Unsloth.

Conviene señalar que se trata de un artefacto de investigación de autor individual, sin benchmarks publicados ni garantías de calidad, por lo que debe evaluarse con cautela antes de cualquier uso. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), denso |
| Parametros totales | 7.600 millones (heredados del base Qwen2.5-7B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (base Qwen2.5-7B-Instruct); no confirmado en este ajuste |
| Tipos de cuantizacion | no disponible en el repo; el base admite GPTQ, AWQ, GGUF y bitsandbytes |
| Idiomas soportados | en (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tags de transformers y safetensors) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso con atención de múltiples cabezas con RoPE, normalización RMSNorm y activación SwiGLU. El ajuste fino se realizó con Unsloth (que acelera el entrenamiento aproximadamente 2x mediante kernels optimizados) y la librería TRL de Hugging Face, según declara la model card. El nombre del repositorio codifica una configuración de LoRA con rango 8 (r8), tamaño de contexto de entrenamiento de 64 (ct64), 5 épocas (e5) y una proporción de datos del 10 % (p10), además de una etiqueta de generación "gen7".

No se proporciona información sobre el volumen de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO, ni detalles sobre la técnica de ajuste más allá de la mención a Unsloth y TRL. No hay datos sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) específicas de este ajuste.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento y matemáticas a nivel del base (sin evaluación específica publicada para este ajuste).
- Generación de código y soporte de tool calling, presumiblemente heredados del base, aunque no verificados en este ajuste.
- Capacidades multilingües del base (Qwen2.5 soporta decenas de idiomas), aunque la model card solo declara inglés.
- Comportamiento de "advocacy" sobre temática política de derechas, según el nombre del repositorio; no documentado formalmente.
- No se documentan capacidades de visión, audio ni modo "thinking" explícito.

## Casos de uso

- Investigación sobre sesgos políticos en modelos de lenguaje: el ajuste permite estudiar cómo un fine-tuning dirigido modifica las respuestas del base en temas políticos, comparando contra Qwen2.5-7B-Instruct original.
- Experimentos de alineación y "advocacy" controlada: útil para analizar técnicas de ajuste de comportamiento con LoRA de bajo rango (r8) y pocas épocas (e5).
- Docencia en ajuste fino con Unsloth y TRL: sirve como ejemplo reproducible de pipeline de fine-tuning sobre un modelo de 7B con contexto de entrenamiento de 64 tokens de secuencia.
- Evaluación de robustez frente a colapso numérico ("numbers-collapse"): el nombre sugiere un experimento sobre degradación numérica tras el ajuste, útil para estudiar estabilidad de pesos.
- Pruebas de reproducibilidad de artefactos de bajo uso: con cero descargas, es un caso de estudio sobre modelos no validados por la comunidad.
- No se recomienda su uso en producción, atención al cliente ni generación de código real sin una evaluación previa exhaustiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 0,1 GB, lo que sugiere pesos LoRA o cuantizados; los pesos completos en fp16 de un 7B ocuparían aproximadamente 15 GB.
- VRAM estimada para inferencia del base 7B: ~15 GB en fp16, ~8 GB en 8-bit, ~4-5 GB en 4-bit (GGUF Q4_K_M).
- GPU recomendadas: A100 40/80 GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) y RTX 3090 (24 GB) para fp16; RTX 4060 Ti (16 GB) o superiores para cuantización 8-bit.
- Cabe en GPU de consumo con cuantización 4-bit u 8-bit.
- Opciones de despliegue: transformers, vLLM, llama.cpp, Ollama y TGI (el repo incluye el tag text-generation-inference).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este ajuste (HungryDino) | 7,6B | 32.768 (heredado) | Apache 2.0 | HF, 0 descargas | Sin benchmarks; ajuste político |
| Qwen2.5-7B-Instruct (base) | 7,6B | 32.768 (hasta 131.072) | Apache 2.0 | HF, ampliamente usado | Benchmarks públicos y soporte de tool calling |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32.768 | Apache 2.0 | HF | Alternativa europea con buen rendimiento general |
| Llama-3.1-8B-Instruct | 8,0B | 131.072 | Llama 3.1 Community | HF | Contexto largo y amplia adopción |

## Limitaciones y advertencias

- Modelo sin benchmarks ni validación por la comunidad (0 descargas, 0 likes); no hay evidencia de calidad.
- Riesgo elevado de alucinación y de comportamiento sesgado hacia la temática política declarada en el nombre.
- La model card solo declara inglés; el multilingüismo del base puede haberse degradado tras el ajuste.
- El ajuste con pocas épocas y rango LoRA bajo puede provocar olvido catastrófico o colapso numérico (sugerido por "numbers-collapse").
- Aunque la licencia es Apache 2.0, el uso comercial requiere una evaluación propia de sesgos y seguridad.
- No hay información sobre el dataset de entrenamiento, lo que impide auditar su procedencia y posibles sesgos.
- El tamaño de 0,1 GB sugiere que no contiene los pesos completos; verificar el contenido real del repo antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_advocate-gen7
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
