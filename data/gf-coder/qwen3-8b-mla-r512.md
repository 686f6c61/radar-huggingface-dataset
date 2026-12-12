# GF-coder/qwen3-8b-mla-r512

## Resumen

Qwen3-8B-MLA (r=512, rope=64, shared=0) es una conversión experimental del modelo Qwen/Qwen3-8B de Alibaba que sustituye el mecanismo de atención multi-cabeza estándar por Multi-Head Latent Attention (MLA), la técnica de compresión de caché KV popularizada por DeepSeek. El autor, GF-coder, publica el resultado como un adaptador LoRA junto con los pesos de proyección MLA, generados mediante su herramienta `llm-ctx-wall` (comando `mlafy`). No se trata de un modelo entrenado desde cero, sino de una destilación de las capas de atención del modelo original hacia una representación latente de rango 512.

La motivación principal es reducir el coste de memoria del caché KV en contextos largos. Según los datos de la model card, el caché a 128K tokens pasa de 18 GiB en el modelo profesor (bf16) a 9 GiB en la versión MLA, una compresión de 2x. Además, en una GPU L4 el modelo profesor agota la memoria (OOM) mientras que la versión MLA alcanza 20,93 GiB de pico y un TPOT de 196,16 ms.

El modelo es relevante para quienes necesitan desplegar Qwen3-8B con ventanas de contexto muy largas en hardware limitado, a cambio de una ligera degradación de calidad (PPL de WikiText-2 de 14,424 frente a 14,064, y MMLU-200 del 64,5% frente al 69,0% del profesor). La licencia es MIT, lo que facilita su uso comercial, aunque el modelo base Qwen3-8B conserva sus propios términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Multi-Head Latent Attention (MLA), rango latente 512, rope 64, sin cabezas compartidas |
| Parametros totales | No disponible (hereda la base de Qwen3-8B, ~8 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; se documentan pruebas a 32K y 128K |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen como adaptador y estados MLA; el modelo base admite cuantizaciones estándar de Qwen3) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `mla_adapter_weights.pt` (checkpoint PyTorch) sobre el modelo base Qwen/Qwen3-8B |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen3-8B, un transformer decoder-only denso de aproximadamente 8 mil millones de parámetros. La modificación `mlafy` reemplaza las proyecciones de atención por un esquema MLA con dimensión latente de 512, dimensión rope de 64 y sin cabezas compartidas (`shared=0`). MLA comprime las claves y valores en una representación latente de baja dimensión que se reconstruye en tiempo de inferencia, lo que reduce drásticamente el tamaño del caché KV sin eliminar información de forma tan agresiva como la atención multi-query o grouped-query.

El proceso de conversión se describe como una destilación: los pesos MLA se ajustan para reproducir el comportamiento de las capas de atención originales del profesor, y se publican como adaptador LoRA más estados de proyección. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card reporta métricas de fidelidad: perplejidad en WikiText-2 de 14,424 frente a 14,064 del profesor, y MMLU-200 zero-shot del 64,5% (partiendo de un 40,0% antes del ajuste). En pruebas RULER a 32K, tanto S-NIAH como 4-hop VT alcanzan el 100% (3/3).

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen3-8B.
- Razonamiento multi-paso y modo de pensamiento del modelo base (etiquetas think), aunque no se documenta su comportamiento tras la conversión MLA.
- Manejo de contextos largos: se validan pruebas a 32K y estimaciones de caché a 128K.
- Recuperación de información en contexto (S-NIAH) y razonamiento multi-salto sobre documentos largos (4-hop VT) al 100% en las pruebas reportadas a 32K.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Procesamiento de documentos largos en hardware limitado: con un caché KV de 9 GiB a 128K frente a 18 GiB del profesor, permite analizar contratos, informes o expedientes completos en una sola GPU L4 sin agotar la memoria.
- Despliegue en GPUs de gama media para atención al cliente: la reducción de memoria del caché facilita servir conversaciones multi-turno con historial extenso en instancias modestas, manteniendo el modelo base de 8B.
- Análisis de repositorios de código: la ventana larga permite incluir varios ficheros y su contexto en una sola pasada, útil para revisión de código o generación de documentación técnica.
- Investigación sobre eficiencia de atención: sirve como referencia reproducible para comparar MLA frente a GQA/MHA en términos de memoria, latencia (TPOT de 196,16 ms en L4) y calidad (PPL y MMLU).
- Sistemas de preguntas y respuestas sobre corpus extensos: las pruebas RULER a 32K con 100% en S-NIAH respaldan su uso en recuperación de pasajes dentro de documentos largos.
- Prototipado de asistentes con contexto persistente: al reducir el coste del caché, resulta viable mantener sesiones largas en entornos de desarrollo con presupuesto de VRAM ajustado.
- Evaluación de pipelines de destilación: el adaptador y los pesos MLA permiten reproducir el proceso `mlafy` y medir la degradación introducida por la compresión latente.

## Benchmarks y rendimiento

| Metrica | Qwen3-8B profesor (bf16) | Qwen3-8B MLA (r=512, rope=64, shared=0) |
|---|---|---|
| Cache KV a 128K (bf16) | 18,00 GiB | 9,00 GiB (compresión 2,00x) |
| Pico de memoria en L4 a 128K | OOM | 20,93 GiB |
| TPOT absorbido a 128K en L4 | OOM | 196,16 ms (9,82x frente a expandido) |
| Perplejidad WikiText-2 | 14,064 | 14,424 (+0,360) |
| MMLU-200 (0-shot) | 69,0% (68,0% en nf4) | 64,5% (desde 40,0% zero-shot) |
| RULER 32K S-NIAH | 100% | 100% (3/3) |
| RULER 32K 4-hop VT | 100% | 100% (3/3) |

## Requisitos de hardware

- VRAM estimada: el caché KV a 128K ocupa 9 GiB en bf16; el pico medido en una L4 es de 20,93 GiB, incluyendo pesos y activaciones.
- GPU recomendadas: NVIDIA L4 es la plataforma de referencia de las mediciones; por capacidad, también encajan A100, H100 y RTX 4090 para contextos largos.
- En GPU de consumo: una RTX 4090 (24 GB) queda al límite para 128K según el pico reportado en L4; para contextos de 32K o menores es viable.
- Opciones de despliegue: la carga se realiza con `mlafy.load_mlafy_checkpoint` o `mla.distill.load_mla_state` desde el repositorio `llm-ctx-wall`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia: TPOT de 196,16 ms a 128K en L4. No se reporta throughput agregado ni latencia a otras longitudes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Mecanismo de atencion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-8B-MLA (este) | ~8B | Probado a 32K, caché estimado a 128K | MLA (r=512) | MIT | Compresión 2x de caché, MMLU-200 64,5% |
| Qwen/Qwen3-8B | ~8B | No disponible en esta ficha | Atención estándar (GQA) | Segun modelo base | Profesor; MMLU-200 69,0%, PPL 14,064 |
| DeepSeek-V2-Lite | No disponible | No disponible | MLA | No disponible | Referencia original de MLA, distinto tamano y familia |

No se dispone de datos de benchmarks comparativos con otras conversiones MLA de Qwen3-8B en la información proporcionada.

## Limitaciones y advertencias

- Degradación de calidad medible: MMLU-200 cae del 69,0% al 64,5% y la perplejidad sube 0,360 puntos respecto al profesor.
- El rendimiento a 128K se infiere de estimaciones de memoria; las pruebas de calidad RULER solo se reportan a 32K.
- No se documentan sesgos, comportamiento multilingüe ni riesgos de alucinación específicos tras la conversión; se heredan los del modelo base Qwen3-8B.
- El repositorio pesa 0,7 GB y contiene el adaptador y los estados MLA, no un modelo completo: es imprescindible descargar Qwen/Qwen3-8B por separado.
- La licencia MIT del adaptador no sustituye a la licencia del modelo base; conviene revisar los términos de Qwen3-8B para uso comercial.
- El proyecto es experimental, con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación externa.
- No se documenta soporte para tool calling, agentes ni cuantización del adaptador; el despliegue en producción requeriría validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GF-coder/qwen3-8b-mla-r512
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de la herramienta: https://github.com/GF-creator-code/llm-ctx-wall
