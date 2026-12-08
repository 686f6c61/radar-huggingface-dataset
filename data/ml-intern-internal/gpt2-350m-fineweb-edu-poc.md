# ml-intern-internal/gpt2-350m-fineweb-edu-poc

## Resumen

GPT-2-350m-fineweb-edu-poc es un checkpoint de prueba de concepto de un modelo de lenguaje de aproximadamente 356 millones de parámetros, desarrollado por el usuario ml-intern-internal. Se trata de un transformer decoder-only con la forma de GPT-2-medium (24 capas, dimensión de modelo 1024, 16 cabezas de atención y contexto de 2048 tokens) entrenado desde cero sobre el subconjunto sample-10BT del dataset FineWeb-Edu.

El modelo no pretende ser un modelo de producción: es un ejercicio de validación de pipeline de entrenamiento. Solo se han procesado unos 150 millones de tokens, aproximadamente el 0,75% del objetivo declarado de 20.000 millones de tokens y alrededor del 1,5% del óptimo según la ley de escalado de Chinchilla para este tamaño. La pérdida de validación esperada se sitúa entre 3,5 y 3,7 (perplejidad aproximada de 33 a 40), lo que refleja un modelo en fase temprana de entrenamiento.

Su relevancia es metodológica: documenta de forma completa la receta de entrenamiento (optimizador, schedule, batch efectivo, precisión) y publica el script `train.py` que cubre desde la tokenización en streaming hasta la conversión al formato `GPT2LMHeadModel` y la subida al Hub. Resulta útil como referencia reproducible para quien quiera montar un pipeline de preentrenamiento desde cero, no como modelo para tareas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (forma GPT-2-medium) |
| Parametros totales | ~356M |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (entrenado sobre FineWeb-Edu, mayoritariamente inglés) |
| Licencia | ODC-BY |
| Formato de pesos | safetensors (layout `GPT2LMHeadModel`, pesos Conv1D transpuestos) |

Detalles adicionales de arquitectura: 24 capas, `d_model` de 1024, 16 cabezas de atención, vocabulario BPE de GPT-2 de 50.257 tokens.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar con la configuración de GPT-2-medium, salvo que el número de parámetros se sitúa en torno a 356M. Usa atención SDPA y `torch.compile` con fallback a modo eager. El tokenizador es el BPE de GPT-2 con vocabulario de 50.257 tokens.

El entrenamiento sigue la receta: AdamW fusionado con betas (0,9, 0,95), learning rate pico de 3e-4 con warmup lineal del 2% y decaimiento coseno hasta el 10% del pico, weight decay de 0,1 aplicado solo a parámetros de dimensión mayor o igual a 2, recorte de gradiente de 1,0 y autocast en bf16. El batch efectivo es de 0,5 millones de tokens (256 secuencias de 2048 tokens). Los datos provienen de la configuración `sample-10BT` del split de entrenamiento de FineWeb-Edu, columna `text`, con separadores de documento. Las convenciones siguen el paper de FineWeb (arXiv:2406.17557) y los ablations de SmolLM2 (arXiv:2502.02737). No se documenta RLHF, DPO ni ninguna fase de ajuste fino posterior.

## Capacidades

- Generación de texto autoregresiva básica, limitada por el escaso entrenamiento recibido.
- Modelado de lenguaje causal sobre texto en inglés (dominio de FineWeb-Edu, contenido educativo filtrado).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles; el corpus de entrenamiento es fundamentalmente anglófono.
- No dispone de modo thinking, visión ni audio.
- Sirve como base para experimentos de ajuste fino y para validar pipelines de preentrenamiento.

## Casos de uso

- Validación de pipelines de preentrenamiento: el modelo y su `train.py` permiten comprobar de extremo a extremo el flujo de datos en streaming, tokenización, entrenamiento, evaluación y subida al Hub antes de lanzar una ejecución a gran escala.
- Referencia reproducible para investigación: sirve para replicar la receta de FineWeb y SmolLM2 en un entorno pequeño y verificar que las métricas de pérdida se comportan como se espera.
- Pruebas de infraestructura de entrenamiento: con un batch efectivo de 0,5M tokens y bf16, es útil para medir throughput y estabilidad en GPUs como la A10G antes de escalar.
- Base para ajuste fino didáctico: al ser un checkpoint pequeño, se puede usar en cursos o tutoriales para ilustrar el ajuste fino supervisado y el impacto del número de tokens de preentrenamiento.
- Experimentos de tokenización y preprocesado: permite comparar configuraciones de vocabulario y separadores de documento sobre un corpus educativo real.
- Punto de partida para estudios de escalado: al estar documentado el objetivo de 20.000 millones de tokens, sirve para extrapolar curvas de pérdida frente a tokens vistos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la pérdida de validación esperada (3,5–3,7, perplejidad aproximada de 33 a 40) para el checkpoint de ~150M tokens.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 0,7 GB solo para pesos; con caché KV para contexto de 2048 y overhead de runtime, aproximadamente 1–2 GB.
- VRAM estimada en fp32: alrededor de 1,4 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; para entrenamiento se documenta el flavor `a10g-small` con un timeout de 2h30m.
- Cabe holgadamente en GPU consumer, incluso en tarjetas con 8 GB o menos.
- Opciones de despliegue: al publicarse en layout `GPT2LMHeadModel`, es compatible con `transformers` y, previsiblemente, con llama.cpp/Ollama si se convierte a GGUF (no documentado). vLLM y TGI no están documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt2-350m-fineweb-edu-poc | ~356M | 2048 | ~150M tokens (FineWeb-Edu) | ODC-BY | Hugging Face |
| GPT-2 medium (OpenAI) | 355M | 1024 | ~40B tokens (WebText) | MIT | Hugging Face |
| SmolLM2-360M | 362M | 8192 | ~4T tokens | Apache 2.0 | Hugging Face |

La comparación con GPT-2 medium y SmolLM2-360M es la más directa por tamaño. Frente a ambos, este checkpoint está muy por debajo en tokens de entrenamiento y, por tanto, en calidad esperada; su interés es la reproducibilidad del pipeline, no el rendimiento. No se dispone de datos de benchmarks para comparar numéricamente.

## Limitaciones y advertencias

- Modelo de prueba de concepto: con ~150M tokens vistos, la calidad de generación es muy baja y no es apto para uso en producción.
- Pérdida de validación de 3,5–3,7 implica alta perplejidad; se esperan salidas incoherentes o repetitivas.
- Riesgo elevado de alucinación y de generar texto sin sentido.
- Sesgos heredados de FineWeb-Edu, con posible sobrerrepresentación de contenido educativo anglófono y sesgos propios del corpus web filtrado.
- Idiomas: el entrenamiento es fundamentalmente en inglés; el rendimiento en castellano no está documentado y previsiblemente será muy limitado.
- Contexto máximo de 2048 tokens, inferior al de modelos actuales comparables.
- Licencia ODC-BY: permite uso comercial con atribución, pero conviene revisar las condiciones del dataset FineWeb-Edu subyacente.
- No se documentan evaluaciones de seguridad, alineación ni filtrado de contenido.
- No se recomienda su uso como base para aplicaciones finales sin un preentrenamiento completo y ajuste posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ml-intern-internal/gpt2-350m-fineweb-edu-poc
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper de FineWeb: https://arxiv.org/abs/2406.17557
- Paper de SmolLM2 (ablations): https://arxiv.org/abs/2502.02737
- Dashboard de métricas (Trackio): https://huggingface.co/spaces/GuillaumeSalouHF/gpt2-350m-fineweb-edu-poc-trackio
