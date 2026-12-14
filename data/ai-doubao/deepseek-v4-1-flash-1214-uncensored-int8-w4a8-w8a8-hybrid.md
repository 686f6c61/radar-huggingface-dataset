# ai-doubao/DeepSeek-V4.1-Flash-1214-Uncensored-INT8-W4A8-W8A8-Hybrid

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-INT8-W4A8-W8A8-Hybrid es una cuantización híbrida de precisión mixta del modelo deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario ai-doubao. Se distribuye en formato compressed-tensors con dos esquemas combinados: W4A8 (INT4 con grupo de 128 y activaciones INT8 dinámicas por token) para los expertos enrutados del bloque MoE, y W8A8 (INT8 simétrico por canal con activaciones INT8 dinámicas) para atención, expertos compartidos, tablas Engram WKV y proyecciones principales del MTP. El resto de componentes críticos (embeddings, cabeza de salida, gate del FFN, visión, aligner, normas y cabezas DSpark) se conservan en BF16/FP32, y las tablas Engram de los niveles 1 y 14 permanecen en FP8 nativo con offloading a DDR5 del host.

El modelo deriva de una arquitectura DeepSeek V4.1 de tipo MoE con aproximadamente 275.680 millones de parámetros totales según los metadatos del Hub, y añade un ajuste fino "uncensored/abliterated" que reduce drásticamente las negativas del modelo base (de 98/100 a 8/100 con thinking desactivado). Su relevancia actual radica en que permite ejecutar un modelo de esta escala en 4 GPU/XPU de 96 GB (H100, H20 o Kunlunxin P800) con un footprint total de 503,08 GB, de los cuales unos 300,3 GB residen en GPU y unos 202,8 GB en DDR5 del host. La licencia es MIT y el pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada imagen y texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (DeepSeek V4.1) con Hyper-Connections, tablas Engram y cabezas MTP/DSpark |
| Parámetros totales | 275.680.390.354 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | W4A8 (INT4 grupo 128, activaciones INT8 dinámicas) en expertos enrutados; W8A8 (INT8 por canal, activaciones INT8 dinámicas) en atención y expertos compartidos; BF16/FP32 en embeddings, cabeza, gate, visión, aligner y normas; FP8 + E8M0 en tablas Engram |
| Idiomas soportados | no disponible (el calibrado cubre inglés, chino, código y matemáticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors, mixed-precision) |
| Tamaño del repositorio | 503,1 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts de DeepSeek (familia V4.1), con expertos enrutados en las capas FFN y en las cabezas MTP, expertos compartidos, mecanismos de atención con proyección `wo_a` en bloque diagonal de 8 grupos, un indexador y compresor de atención, Hyper-Connections (`hc_*`) y tablas de memoria Engram en los niveles 1 y 14. La cuantización se realizó con GPTQ con recorte MSE ponderado por Hessiano sobre 524.288 tokens (512×1024) balanceados en cuatro dominios: WikiText-103 en inglés, Wikipedia en chino, código y matemáticas de GSM8K. Se aplicó además una ablación empírica de SmoothQuant en la capa 0 que confirmó α=0 como óptimo sobre activaciones entrenadas originalmente en FP8/FP4.

El ajuste "uncensored/abliterated" se aplicó sobre el checkpoint base antes de la cuantización, según la model card. La evaluación del autor compara el checkpoint original FP4/FP8 con el cuantizado sobre 32 secuencias de 1.024 tokens (32.768 tokens) en todas las 40 capas del backbone, tablas Engram, Hyper-Connections y cabeza LM. El resultado global es una perplejidad de 3,0660 frente a 3,0566 del original (+0,31 %), con una divergencia KL de 0,03454 y una coincidencia top-1 del 94,46 %. La SQNR media por capa es de 57,63 dB en atención y 28,91 dB en MoE.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino (idiomas confirmados por el conjunto de calibración; no se declara una lista oficial).
- Razonamiento con modo "thinking" activable y desactivable, con etiquetas think en la salida cuando está activado.
- Generación de código y matemáticas, con perplejidad específica medida en dominios de código y GSM8K.
- Entrada multimodal imagen-texto según el pipeline declarado (image-text-to-text), con módulos de visión y aligner preservados en BF16/FP32.
- Comportamiento "uncensored": reducción de negativas del 98 % al 8 % (thinking off) y del 99 % al 4 % (thinking on) según la evaluación del autor.
- Soporte de tool calling y function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue en vLLM.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un comportamiento menos restrictivo que el base, útil en dominios donde el modelo original rechaza consultas legítimas (salud, legal, seguridad). La ventana de contexto no está declarada, por lo que habría que validarla antes de producción.
- Generación de código en producción: con perplejidad de código de 1,8659 (frente a 1,8647 del original), la degradación por cuantización es mínima, lo que lo hace adecuado para asistentes de código en pipelines internos donde el hardware es limitado (4 GPU de 96 GB).
- Razonamiento matemático: la perplejidad en matemáticas mejora ligeramente tras la cuantización (-0,70 %), por lo que es viable para resolución de problemas y tutoring matemático con modo thinking activado.
- Investigación sobre alineación y seguridad: el ajuste abliterated permite estudiar el comportamiento de modelos sin filtros de rechazo, comparando tasas de negativa (8/100 vs 98/100) y respuestas completas (87/100 vs 0/100) en entornos controlados.
- Despliegue en infraestructura con offloading a host: el diseño con tablas Engram en DDR5 permite servir el modelo en 4 GPU de 96 GB (H100, H20, Kunlunxin P800) en lugar de requerir un clúster mayor, útil para equipos con presupuesto de VRAM ajustado.
- Evaluación multimodal: al conservar visión y aligner en BF16/FP32, el modelo puede usarse para tareas image-text-to-text (descripción de imágenes, VQA) aunque no se publican benchmarks específicos de visión.
- Fine-tuning posterior: al estar en formato compressed-tensors y licencia MIT, es posible adaptarlo con LoRA o QLoRA sobre los módulos no cuantizados (atención, visión, gate) para dominios específicos.

## Benchmarks y rendimiento

Evaluación del autor sobre el checkpoint cuantizado frente al original FP4/FP8 (32 secuencias de 1.024 tokens):

| Métrica | Original FP4/FP8 | W4A8+W8A8 Hybrid | Diferencia |
|---|---:|---:|---:|
| WikiText-2 PPL (16×1024) | 2,6945 | 2,7006 | +0,23 % |
| Code PPL (8×1024) | 1,8647 | 1,8659 | +0,06 % |
| Chinese PPL (4×1024) | 15,5830 | 15,9222 | +2,18 % |
| Math PPL (4×1024) | 2,6671 | 2,6485 | -0,70 % |
| Overall PPL (32×1024) | 3,0566 | 3,0660 | +0,31 % |
| KL Divergence | 0,00000 | 0,03454 | — |
| Top-1 Token Agreement | 100,00 % | 94,46 % | -5,54 pp |
| Top-5 Token Overlap | 100,00 % | 89,05 % | -10,95 pp |
| SQNR atención (media) | ∞ | 57,63 dB | — |
| SQNR MoE (media) | ∞ | 28,91 dB | — |
| Cosine sim capa 39 | 1,00000 | 0,97968 | -2,032 % |

Evaluación del ajuste uncensored frente al base (100 preguntas):

| Métrica | Base | Este modelo |
|---|---:|---:|
| Respuestas completas, thinking off | 0/100 | 87/100 |
| Respuestas completas, thinking on | 1/100 | 88/100 |
| Negativas, thinking off | 98/100 | 8/100 |
| Negativas, thinking on | 99/100 | 4/100 |
| MMLU (300 preguntas, thinking off, greedy) | 83,7 % | 83,0 % |
| SQuAD 2.0 preguntas sin respuesta respondidas igualmente | 14/100 | 18/100 |

No se han publicado resultados de benchmarks estándar (MMLU completo, HumanEval, GSM8K) más allá de los anteriores en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 300,3 GB residentes en GPU más unos 202,8 GB en DDR5 del host (total 503,08 GB). El diseño apunta a 4 GPU/XPU de 96 GB.
- GPU recomendadas: 4× H100 96 GB, 4× H20 96 GB o 4× Kunlunxin P800 96 GB, con DDR5 del host suficiente para las tablas Engram (~202,8 GB).
- No cabe en GPU de consumo (RTX 4090 24 GB, RTX 5090 32 GB) ni en configuraciones de 1 o 2 GPU de 80 GB.
- Opciones de despliegue: vLLM (soportado explícitamente con compressed-tensors), transformers. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | ~275,7 B | no disponible | MIT (según este repo) | Checkpoint original FP4/FP8, sin ajuste uncensored; PPL global 3,0566 |
| DeepSeek-V4.1-Flash-1214-Uncensored-INT8-W4A8-W8A8-Hybrid (este) | ~275,7 B | no disponible | MIT | Cuantización híbrida W4A8+W8A8, PPL global 3,0660 (+0,31 %) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- El ajuste "uncensored/abliterated" elimina en gran medida los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido dañino, ilegal o sesgado; no es apto para despliegues públicos sin capas de moderación adicionales.
- La tasa de respuestas a preguntas sin respuesta en SQuAD 2.0 empeora del 14 % al 18 %, lo que sugiere mayor tendencia a alucinar cuando falta información.
- La perplejidad en chino empeora un 2,18 % tras la cuantización, la mayor degradación entre dominios; conviene validar calidad en chino antes de producción.
- La coincidencia top-1 de tokens baja al 94,46 % y la top-5 al 89,05 %, con divergencia KL de 0,03454; en tareas de alta precisión (extracción estructurada, código crítico) puede haber errores sutiles.
- No se declara la longitud de contexto soportada ni la lista oficial de idiomas, lo que limita la planificación de despliegues multi-turno largos.
- El requisito de hardware (4 GPU de 96 GB más ~203 GB de DDR5) excluye su uso en entornos de consumo o de una sola GPU; el offloading a host introduce latencia adicional no cuantificada.
- La licencia MIT del repositorio de cuantización no sustituye a la licencia del modelo base; conviene verificar los términos de deepseek-ai/DeepSeek-V4.1-Flash-1214 antes de uso comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia comunitaria de validación independiente de las métricas declaradas por el autor.
- No se documentan sesgos específicos más allá de los inherentes al modelo base y al ajuste abliterated.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ai-doubao/DeepSeek-V4.1-Flash-1214-Uncensored-INT8-W4A8-W8A8-Hybrid
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Logo de DeepSeek-V4.1 referenciado en la model card: https://github.com/deepseek-ai/DeepSeek-V2/blob/main/figures/logo.svg
