# alextsiak/llama3.1-8b-green-claims-multi

## Resumen
`alextsiak/llama3.1-8b-green-claims-multi` es un ajuste fino (fine-tuning) del modelo instructivo Llama 3.1 8B de Meta, publicado por el usuario `alextsiak` en Hugging Face. El nombre sugiere un ajuste orientado a dominios de reclamaciones verdes ("green claims"), aunque la model card no documenta el dataset ni el objetivo exacto del entrenamiento. La arquitectura subyacente es la del transformer Llama 3.1 8B con ventana de contexto de 128 000 tokens, y el ajuste se ha realizado con Unsloth, según indica el propio README.

El modelo se distribuye en formato safetensors con licencia Apache 2.0 (heredada del modelo base), etiquetado únicamente como inglés. No se han publicado métricas, benchmarks ni detalles del proceso de entrenamiento. Su relevancia es experimental: ilustra un flujo de ajuste fino rápido sobre Llama 3.1 mediante Unsloth, pero carece de validación pública (0 descargas y 0 likes en el momento de la ficha).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1, derivada de `unsloth/Llama-3.1-8B-Instruct`) |
| Parametros totales | Aproximadamente 8 000 millones (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 128 000 tokens (heredada del modelo base Llama 3.1) |
| Tipos de cuantizacion | No especificados por el autor; el modelo base admite int8, int4, FP8 y GGUF |
| Idiomas soportados | Inglés (según etiqueta del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compatible con Transformers y TGI) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Llama 3.1 8B: transformer decoder-only con 32 capas, atención con RoPE y Grouped-Query Attention, y una context window de 128 000 tokens nativa. El ajuste fino se realizó a partir de `unsloth/Llama-3.1-8B-Instruct` utilizando las técnicas de optimización de Unsloth, que el README describe como "2x faster" respecto al entrenamiento estándar.

No hay información pública sobre el dataset de ajuste (composición, número de tokens, si se usó RLHF, DPO, SFT o LoRA/QLoRA). El nombre del repo sugiere una especialización en "reclamaciones verdes" (green claims) y capacidades multilingües, pero ninguno de estos extremos está documentado en la model card ni verificado con métricas.

## Capacidades
- Generación de texto en inglés, heredada del modelo base Llama 3.1 8B Instruct.
- Razonamiento y resolución de problemas básicos de dominio general (capacidades del modelo base, no verificadas tras el ajuste).
- Generación de código y matemáticas (capacidades del modelo base; no re-evaluadas en este ajuste).
- Soporte de tool calling y function calling, heredado de la versión Instruct de Llama 3.1.
- Capacidades multilingües heredadas del modelo base (Llama 3.1 soporta 8 idiomas oficiales), aunque el autor etiqueta únicamente inglés y el nombre "multi" sugiere un foco multilingüe no detallado.
- Sin capacidades documentadas de visión, audio o modo de razonamiento explícito ("thinking mode").

## Casos de uso
- Clasificación y análisis de reclamaciones ambientales: el nombre del repo apunta a un ajuste para detectar y evaluar *green claims*; puede usarse para categorizar afirmaciones medioambientales en informes o productos.
- Filtrado de afirmaciones sospechosas de greenwashing: con 128 000 tokens de contexto puede procesar documentos regulatorios o informes extensos de sostenibilidad completa y señalar afirmaciones verificables frente a imprecisas.
- Redacción asistida de informes de sostenibilidad: generación de borradores con terminología consistente en inglés.
- Integración en pipelines de revisión documental: uso combinado con tool calling para consultar bases de datos regulatorias.
- Prototipado de asistentes conversacionales en el ámbito ESG: el contexto de 128K permite conversaciones largas con documentos adjuntos.
- Investigación experimental en ajuste fino: sirve como referencia reproducible para comparar ajustes realizados con Unsloth frente a flujos convencionales.
- Evaluación de riesgos en producción: al carecer de benchmarks, no es recomendable desplegarlo sin una evaluación local exhaustiva.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El modelo base `unsloth/Llama-3.1-8B-Instruct` dispone de resultados públicos (MMLU, HumanEval, GSM8K) pero tras el ajuste no hay evaluación publicada que mida si se mantienen o degradan dichas capacidades.

## Requisitos de hardware
- VRAM estimada para inferencia: ~16 GB en BF16/FP16; ~8-10 GB en int8; ~5-6 GB en 4-bit (AWQ/GPTQ/GGUF Q4_K_M).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para producción con batch concurrente; RTX 4090 (24 GB) para BF16 sin problemas; RTX 3090/4080 (16-24 GB) viables en BF16 con batch reducido.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en FP16 y en GPUs de 8 GB o más con cuantización 4-bit (RTX 3060/4060 Ti/Vega).
- Opciones de despliegue: Transformers, Text Generation Inference (TGI, etiquetado explícitamente), vLLM, llama.cpp (si se convierte a GGUF), Ollama con la arquitectura Llama 3.1, LM Studio.
- Latencia y throughput: no disponible (no hay mediciones publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|
| `alextsiak/llama3.1-8b-green-claims-multi` | ~8B | 128K (heredado) | Apache 2.0 | No publicado | HF, 0 descargas |
| `meta-llama/Llama-3.1-8B-Instruct` | ~8B | 128K | Llama 3.1 Community License | Amplia batería pública | HF, muy usado |
| `unsloth/Llama-3.1-8B-Instruct` | ~8B | 128K | Apache 2.0 (reempaquetado) | Benchmark del original | HF, muy usado |
| `Qwen/Qwen2.5-7B-Instruct` | ~7.6B | 128K | Apache 2.0 | Publicados en repo | HF, muy usado |

El valor diferencial frente al modelo base es solo el ajuste específico en "green claims", no documentado. La licencia Apache 2.0 es más permisiva que la comunidad de Llama 3.1 original, aunque `meta-llama/Llama-3.1-8B-Instruct` mantiene su propia licencia que impone restricciones de uso.

## Limitaciones y advertencias
- No hay documentación del dataset de ajuste: se desconoce la distribución, el tamaño y la procedencia de los datos, con el consiguiente riesgo de sesgos desconocidos.
- Riesgo de olvido catastrófico: no se ha medido si el ajuste ha degradado el rendimiento general del modelo base en tareas estándar.
- El etiquetado "en" contradice el nombre "multi" en el repo: no hay garantización de calidad multilingüe real.
- Sin benchmarks publicados; 0 descargas y 0 likes implican que el modelo no ha sido validado por la comunidad.
- Riesgo de alucinación alto en uso de producción: heredado del modelo base (Llama 3.1 8B) y no mitigado con datos verificados públicamente.
- La licencia Apache 2.0 permite uso comercial, pero el autor no aporta garantías de idoneidad ni documentación técnica del ajuste.
- En aplicaciones regulatorias o legales (reclamaciones ambientales), cualquier salida del modelo debería someterse a revisión humana, dado que el modelo puede generar afirmaciones verosímiles pero no verificadas.
- El repo pesa 0.4 GB, lo que sugiere que puede tratarse de adaptadores LoRA/QLoRA más que pesos completos; la inferencia requerirá cargar el modelo base con la configuración adecuada.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/alextsiak/llama3.1-8b-green-claims-multi
- Modelo base: https://huggingface.co/unsloth/Llama-3.1-8B-Instruct
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Modelo original: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
