# ai-doubao/DeepSeek-V4.1-Flash-1214-INT8-W4A8-W8A8-Hybrid

## Resumen

DeepSeek-V4.1-Flash-1214-INT8-W4A8-W8A8-Hybrid es una cuantización híbrida de precisión mixta del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario ai-doubao en Hugging Face. El checkpoint emplea el formato `compressed-tensors` y combina dos esquemas: W4A8 (INT4 simétrico con grupo de 128 y activaciones INT8 dinámicas por token) en los expertos enrutados del MoE y W8A8 (INT8 simétrico por canal con activaciones INT8 dinámicas por token) en atención, expertos compartidos, proyecciones WKV de Engram y la proyección principal del MTP. El resto de componentes críticos (embeddings, cabeza de salida, indexador y compresor de atención, normas, visión, aligner y cabezas DSpark) se conservan en BF16/FP32.

El objetivo de la cuantización es reducir la huella del modelo para que quepa en 4 GPU/XPU de 96 GB (por ejemplo, 4× Kunlunxin P800, 4× H100 o 4× H20), descargando las tablas Engram a memoria DDR5 del host. El repositorio ocupa 503,08 GB en total, de los cuales aproximadamente 300,3 GB son pesos residentes en GPU y unos 202,8 GB corresponden a tablas Engram en DDR5 del host. La calibración se realizó con 524.288 tokens balanceados entre inglés (WikiText-103), chino (Wikipedia), código y matemáticas (GSM8K), usando GPTQ con recorte MSE ponderado por Hessiano.

La relevancia de esta ficha radica en que permite ejecutar un modelo de aproximadamente 275.680 millones de parámetros (según los metadatos del Hub) con una degradación de perplejidad agregada de solo +0,68 % respecto al checkpoint original FP4/FP8, manteniendo una licencia MIT y compatibilidad con vLLM y transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con MoE (expertos enrutados + expertos compartidos), atención con indexador y compresor, Hyper-Connections, tablas Engram y cabezas MTP/DSpark |
| Parametros totales | 275.680.390.354 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 (INT4 simétrico, grupo 128, activaciones INT8 dinámicas) en expertos enrutados; W8A8 (INT8 simétrico por canal, activaciones INT8 dinámicas) en atención, expertos compartidos, Engram WKV y MTP; BF16/FP32 en embeddings, cabeza, indexador, compresor, gate, normas, visión, aligner y cabezas DSpark; FP8 + E8M0 sin pérdida en tablas Engram en DDR5 del host |
| Idiomas soportados | no disponible (la calibración cubre inglés, chino, código y matemáticas) |
| Licencia | MIT |
| Formato de pesos | safetensors en formato `compressed-tensors` (mixed-precision) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer multimodal de tipo image-text-to-text con arquitectura MoE, que incorpora expertos enrutados y expertos compartidos, atención con mecanismos de indexador y compresor, Hyper-Connections, tablas Engram de memoria y cabezas MTP (multi-token prediction) y DSpark. El checkpoint cuantizado conserva la estructura completa de 40 capas del backbone, las tablas Engram, las Hyper-Connections y la cabeza LM.

La cuantización se llevó a cabo con GPTQ con recorte MSE ponderado por Hessiano y una ablación empírica de SmoothQuant en la capa 0 que confirmó α=0 como óptimo sobre activaciones entrenadas originalmente en FP8/FP4. La calibración usó 524.288 tokens (512 secuencias de 1024 tokens) balanceados entre cuatro dominios: WikiText-103 en inglés, Wikipedia en chino, código y matemáticas de GSM8K. Las tablas Engram de las capas 1 y 14 se mantienen sin pérdida en FP8 nativo + E8M0 y se descargan a DDR5 del host (~202 GB), lo que permite reducir la huella residente en GPU a unos 300,3 GB.

## Capacidades

- Generación de texto y conversación multi-turno en pipeline image-text-to-text.
- Procesamiento de imágenes y texto combinados (visión integrada vía módulos `vision.*` y `aligner.*`).
- Razonamiento y matemáticas (evaluado en GSM8K durante la calibración y en la evaluación de perplejidad).
- Generación de código (evaluado en el dominio Code de la calibración).
- Capacidades multilingües, con cobertura explícita de inglés y chino en la calibración.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.
- Compatibilidad declarada con vLLM y endpoints compatibles (`endpoints_compatible` en los tags).

## Casos de uso

- Despliegue de inferencia multimodal en clústeres de 4 GPU de 96 GB: el checkpoint está diseñado para ejecutarse en 4× H100, 4× H20 o 4× Kunlunxin P800 con descarga de tablas Engram a DDR5 del host, lo que permite servir un modelo de ~275.000 millones de parámetros en hardware de una sola máquina de 4 aceleradores.
- Atención al cliente multimodal con entrada de imagen y texto: el pipeline image-text-to-text permite procesar capturas, documentos escaneados o fotos junto con consultas textuales en conversaciones multi-turno.
- Asistente de análisis de documentos técnicos en inglés y chino: la calibración cubre ambos idiomas y el modelo conserva perplejidad cercana al original (+1,17 % en WikiText-2 y +1,95 % en chino), lo que lo hace adecuado para resúmenes y extracción de información bilingüe.
- Generación y revisión de código en pipelines de CI/CD: la degradación en el dominio Code es de solo +0,03 % de perplejidad, por lo que el checkpoint cuantizado es apto para tareas de autocompletado, revisión y generación de pruebas donde el ahorro de memoria es crítico.
- Resolución de problemas matemáticos y razonamiento cuantitativo: en el dominio Math la perplejidad mejora un 1,23 % respecto al original, lo que sugiere que la cuantización no penaliza este tipo de tareas.
- Investigación en cuantización de precisión mixta: el repositorio documenta la metodología (GPTQ con Hessiano, ablación de SmoothQuant, evaluación dual-track con KL y acuerdo top-1/top-5) y sirve como referencia reproducible para estudiar el impacto de W4A8+W8A8 en modelos MoE multimodales.
- Evaluación de modelos en entornos con memoria limitada: al separar pesos residentes en GPU (~300 GB) de tablas Engram en host (~202 GB), permite experimentar con un modelo de gran escala en configuraciones que no soportarían el checkpoint completo en VRAM.

## Benchmarks y rendimiento

Evaluación dual-track del checkpoint original FP4/FP8 frente al cuantizado W4A8+W8A8 Hybrid, sobre 32 secuencias de 1024 tokens (32.768 tokens) retenidas:

| Metrica | Original | W4A8+W8A8 Hybrid | Diferencia |
|---|---:|---:|---:|
| WikiText-2 PPL (16×1024) | 2,6621 | 2,6933 | +0,0312 (+1,17 %) |
| Code PPL (8×1024) | 1,8512 | 1,8518 | +0,0006 (+0,03 %) |
| Chinese PPL (4×1024) | 15,4366 | 15,7373 | +0,3007 (+1,95 %) |
| Math PPL (4×1024) | 2,6592 | 2,6264 | -0,0328 (-1,23 %) |
| Overall PPL (32×1024) | 3,0279 | 3,0484 | +0,0206 (+0,68 %) |
| KL Divergence KL(P_orig ∥ P_quant) | 0,00000 | 0,03942 | +0,03942 |
| Top-1 Token Agreement | 100,00 % | 94,13 % | -5,87 % |
| Top-5 Token Overlap | 100,00 % | 88,60 % | -11,40 % |
| Mean Per-Layer Attention SQNR | ∞ | 57,72 dB | — |
| Mean Per-Layer MoE SQNR | ∞ | 28,94 dB | — |
| Final Layer-39 Hidden Cosine Sim | 1,00000 | 0,97803 | -2,197 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K accuracy) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 300,3 GB de pesos residentes en GPU, más unos 202,8 GB de tablas Engram en DDR5 del host.
- Configuración objetivo declarada: 4 GPU/XPU de 96 GB (4× Kunlunxin P800, 4× H100 o 4× H20) con offloading de Engram a DDR5 del host.
- GPU recomendadas: H100 96 GB, H20 96 GB, Kunlunxin P800 96 GB. No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de 1-2 GPU de 80 GB sin offloading adicional no documentado.
- Opciones de despliegue: vLLM (soporte declarado en los tags) y transformers con `compressed-tensors`. No se documenta soporte para llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (original) | ~275.680 M | no disponible | FP4/FP8 nativo | MIT (heredada del base) | Hugging Face |
| DeepSeek-V4.1-Flash-1214-INT8-W4A8-W8A8-Hybrid (este) | ~275.680 M | no disponible | W4A8 + W8A8 híbrido | MIT | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de otros checkpoints cuantizados comparables del mismo modelo base ni de modelos de tamaño y arquitectura equivalentes para una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser una cuantización del modelo base, hereda los sesgos del checkpoint original.
- Riesgo de alucinación: no evaluado en la información proporcionada; la degradación de perplejidad (+0,68 % agregado) y el acuerdo top-1 del 94,13 % indican una divergencia no trivial respecto al original que puede amplificarse en generaciones largas.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada en la ficha; la calibración cubre inglés, chino, código y matemáticas, pero no se declara el conjunto completo de idiomas soportados.
- Restricciones de licencia: licencia MIT, que permite uso comercial sin restricciones adicionales documentadas; el modelo base también declara MIT.
- Caveats para producción: el checkpoint requiere al menos 4 aceleradores de 96 GB con offloading de Engram a DDR5 del host, lo que limita su despliegue a infraestructura específica. La cuantización W4A8 en expertos enrutados reduce el SQNR medio de MoE a 28,94 dB, frente a 57,72 dB en atención, por lo que las capas MoE son el punto de mayor pérdida de precisión. El repositorio tiene 143 descargas y 2 likes en el momento de la consulta, con una única versión publicada el 14 de diciembre de 2026, lo que supone una validación comunitaria limitada. No se documentan benchmarks de precisión en tareas (MMLU, HumanEval, GSM8K accuracy) ni pruebas de tool calling o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/ai-doubao/DeepSeek-V4.1-Flash-1214-INT8-W4A8-W8A8-Hybrid
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio DeepSeek-V2 (logo y referencia de proyecto): https://github.com/deepseek-ai/DeepSeek-V2
