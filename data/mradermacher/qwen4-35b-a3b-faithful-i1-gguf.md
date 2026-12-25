# mradermacher/Qwen4-35B-A3B-Faithful-i1-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Faithful-i1-GGUF` es un repositorio de cuantizaciones GGUF generadas por el usuario mradermacher a partir del modelo `abacusai/Qwen4-35B-A3B-Faithful`. Se trata de una variante del modelo Qwen4 de 35B con arquitectura Mixture-of-Experts (MoE) y aproximadamente 3B de parámetros activos por token (denominación "A3B"), ajustada por Abacus.AI bajo el nombre "Faithful". El repositorio ofrece múltiples niveles de cuantización con método imatrix ("i1"), orientados a reducir el peso en disco y memoria para permitir la ejecución en hardware de consumo.

El paquete es relevante para desarrolladores que quieren desplegar el modelo en local mediante llama.cpp, Ollama o LM Studio, ya que agrupa en un único repositorio un rango amplio de cuantizaciones (desde IQ1_S/IQ2 hasta Q6_K) con el repo completo de 26 GB. El tamaño de pesos completos reportado por los metadatos del Hub es de 56.376.690.560 parámetros (marcador de peso completo, no necesariamente el número de parámetros del modelo base).

No obstante, la información disponible es limitada: no se publican datos de licencia, idiomas soportados ni benchmarks en la ficha. Las cuantizaciones se generan sin control de calidad del modelo, por lo que el rendimiento real dependerá del cuant y del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Experts (según la denominación "35B-A3B" del repo; no detallada en la ficha) |
| Parámetros totales | 35B (según nombre); 56.376.690.560 reportados en metadatos del Hub como "parámetros de pesos completos" |
| Parámetros activos | ~3B (denominación "A3B") |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF con quants imatrix: Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (generado con convert_type: hf, quantize_version: 2) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna, el número de capas, la atención (full/linear/sliding window), el número de expertos ni la estrategia de enrutamiento. La denominación del repositorio (Qwen4-35B-A3B) indica un modelo MoE de la familia Qwen4 con ~35B de parámetros totales y ~3B activos por token. El modelo base fue publicado por Abacus.AI (`abacusai/Qwen4-35B-A3B-Faithful`), presumiblemente un ajuste del Qwen4-35B-A3B original.

Este repositorio es únicamente una re-cuantización GGUF con cuantización ponderada/imatrix realizada por mradermacher. No se realizó entrenamiento adicional: los datos de entrenamiento, la composición del dataset, el uso de RLHF/DPO y las innovaciones técnicas del modelo base no están disponibles en la ficha.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Razonamiento y respuestas multi-turno como modelo de chat/instruct (según la naturaleza del modelo base; no detallado en la ficha).
- Compatible con endpoints (tag `endpoints_compatible`).
- Capacidades de tool calling, agentes, código, matemáticas, visión o audio: no disponibles en la información proporcionada.
- Multilingüismo: no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo: las cuantizaciones GGUF de este repositorio (por ejemplo Q4_K_M o Q5_K_M) permiten ejecutar el modelo con llama.cpp en GPU consumer de 24 GB o en configuraciones híbridas CPU+GPU, algo imposible con pesos en BF16 de un modelo de ~35B.
- Integración en Ollama o LM Studio: al estar en formato GGUF con quants de la familia IQ/Q_K, se puede importar el repo directamente en Ollama o LM Studio para uso conversacional offline.
- Experimentación con cuantizaciones de bajo bit (IQ1_S, IQ2_XXS): evaluar la pérdida de calidad frente a cuants mayores en entornos con VRAM muy limitada (por ejemplo, 8-12 GB).
- Prototipado de asistentes conversacionales: usar el modelo en un endpoint compatible (tag `endpoints_compatible`) para pruebas de chatbot en desarrollo.
- Evaluación comparativa de cuants con imatrix: el repo incluye más de veinte variantes, útil para medir la calidad de cada cuant antes de fijar una en producción.
- Investigación sobre modelos MoE eficientes en memoria: la naturaleza 35B-A3B permite que solo una fracción de los expertos se active por token, reduciendo el cómputo por token respecto a un modelo denso de 35B.
- Uso como base para ajustes ligeros (LoRA/QLoRA) en investigación: la versión GGUF no permite LoRA directamente; habría que partir del modelo base en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada (inferencia con llama.cpp, capa en GPU):
  - IQ1_S/IQ2_XXS/IQ2_S: ~6–10 GB (según overhead de KV cache).
  - Q3_K_M / IQ3_M: ~14–18 GB.
  - Q4_K_M: ~20–24 GB (cabe en RTX 4090 24 GB con contexto moderado).
  - Q5_K_M: ~25–28 GB (requiere RTX 4090 con offload parcial o GPU de 32 GB, A100 40 GB, H100).
  - Q6_K: ~30–32 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M con contexto reducido; A6000 (48 GB) o A100 40/80 GB para Q5_K_M/Q6_K; H100 para despliegues en producción o alta concurrencia.
- Modelos MoE como este pueden ejecutarse en híbrido CPU+GPU: la RAM requerida ronda los 26 GB para Q4_K_M si no se mantienen todos los pesos en VRAM.
- Cabe en GPU consumer: sí, en RTX 3090/4090 (24 GB) con cuants hasta Q4_K_M y contexto acotado; en GPU de 12–16 GB solo con cuants IQ2/IQ3.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, KoboldCpp; vLLM y TGI no consumen GGUF directamente (requieren safetensors o AWQ/GPTQ).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/Qwen4-35B-A3B-Faithful-i1-GGUF (este repo) | ~35B totales / ~3B activos (MoE) | no disponible | no disponible | GGUF | Hugging Face |
| abacusai/Qwen4-35B-A3B-Faithful (modelo base) | ~35B totales / ~3B activos | no disponible | no disponible | safetensors (probable) | Hugging Face |
| Qwen4-35B-A3B (original de Qwen) | ~35B totales / ~3B activos | no disponible | no disponible | safetensors | Hugging Face / Qwen |

No se dispone de datos de benchmarks ni de especificaciones de los modelos comparables para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La cuantización GGUF con imatrix es una conversión sin reentrenamiento: puede degradar la calidad en cuants bajos (IQ1_S, IQ2_XXS), especialmente en tareas de razonamiento y código.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. Verificar en el repo base `abacusai/Qwen4-35B-A3B-Faithful` antes de desplegar en producción.
- Idiomas soportados no disponibles: el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Longitud de contexto no disponible: no se puede asumir ventana larga sin comprobar la ficha del modelo base.
- Sesgos y riesgo de alucinación: no documentados en la ficha; son riesgos habituales de los modelos LLM de este tamaño.
- Este repositorio no sirve para hacer fine-tuning directo sobre los GGUF; si se necesita LoRA/QLoRA, usar el modelo base en safetensors.
- Repositorio recién creado (25 de diciembre de 2026) con 0 descargas y 0 likes: sin validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Faithful-i1-GGUF
- Modelo base: https://huggingface.co/abacusai/Qwen4-35B-A3B-Faithful
