# Haverbex/Robust-PII-Guard-Tiny-P150

## Resumen

Robust-PII-Guard-Tiny-P150 es un port del modelo de clasificación de tokens `kalyan-ks/Robust-PII-Guard-Tiny` (31 millones de parámetros) para el acelerador Tenstorrent Blackhole P150 mediante la pila TT-NN y tt-metal. El modelo original detecta información personal identificable (PII) etiquetando BIO sobre 79 etiquetas que cubren 39 categorías distintas de PII. El port mantiene los pesos FP32 originales sin cambios y ejecuta el encoder completo y la cabeza de clasificación de tokens sobre la rejilla Tensix (12×10, 120 núcleos) del dispositivo.

La relevancia de esta ficha es doble: por un lado ofrece un modelo NER compacto (31M, 8 capas, hidden 384) orientado a anonimización y filtrado de datos sensibles; por otro, documenta una integración pionera de un transformer DeBERTa-v2 en hardware de inferencia alternativo. Es importante destacar que toda la verificación del port se realizó exclusivamente sobre el simulador oficial `tenstorrent/ttsim`, configurado como P150, y no sobre silicio físico, por lo que las métricas de fidelidad (PCC ≥ 0,999988, acuerdo de argmax 100 %, micro span F1 1,0000) son de simulación y no deben citarse como latencia real del dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa v2 (`DebertaV2ForTokenClassification`): 8 capas, hidden 384, 6 cabezas (head_dim 64), intermediate 1536, atención relativa disentangled (c2p+p2c, 512 buckets, share_att_key), proyección de embedding 128→384, post-LayerNorm (eps 1e-7) |
| Parametros totales | 31.066.831 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información; el protocolo de verificación usa ventanas con buckets de 128, 256, 512, 1024 y 2048 tokens |
| Tipos de cuantizacion | no disponible; el port verificado usa FP32 (pesos y activaciones FP32, HiFi4 con acumulación FP32, BF16 SDPA por requisito de TT-NN) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32, `model.safetensors` sin modificar); repositorio de 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un encoder tipo transformer DeBERTa v2 con atención relativa disentangled y una cabeza de clasificación de tokens. La arquitectura reparte la atención en dos componentes independientes (contenido-a-posición y posición-a-contenido) con 512 buckets relativos y clave de atención compartida, además de una proyección de embeddings de 128 a 384 dimensiones y post-LayerNorm con eps 1e-7. Sobre el dispositivo Tenstorrent Blackhole P150, el encoder completo y la cabeza de clasificación se ejecutan en los Tensix; el host se ocupa únicamente de la tokenización, la recogida de filas de embedding, la construcción de tablas de RoPE/máscara/índices y el postprocesado de spans. El footprint de pesos en DRAM del dispositivo es de 0,089 GB sobre 34,22 GB asignables (0,26 %), con las 8 capas residentes en dispositivo y los embeddings en host.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, composición del conjunto de datos ni si el modelo base `knowledgator/EdgeCoder-31M` (Apache-2.0) o el modelo upstream recibieron RLHF o DPO. El conjunto de verificación del port proviene del split OOD de test de `kalyan-ks/Robust-PII-Dataset` (MIT), con 33 documentos y 34 ventanas. Como innovación técnica destacable del port, todas las operaciones usan tensores interleaved en DRAM y configuraciones de programa TT-NN por defecto, sin rejillas de núcleos ni particiones hard-coded, lo que facilita la adaptación a una tarjeta física en la que el despacho rápido reserve núcleos.

## Capacidades

- Clasificación de tokens BIO con 79 etiquetas que cubren 39 categorías de PII.
- Reconocimiento de entidades nombradas (NER) orientado a detección de PII en texto en inglés.
- Procesamiento de ventanas largas mediante bucketing de longitudes (128, 256, 512, 1024 y 2048 tokens en el protocolo de verificación).
- Decodificación de spans de entidades con agregación simple (`RobustPIIGuard`) a umbral 0,5.
- Ejecución determinista: logits y spans idénticos bit a bit en ejecuciones repetidas dentro de un mismo proceso.
- Integración con TT-NN 0.85.0 y tt-metal sobre Tenstorrent Blackhole P150 (p150a/p150b/p150c).
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio: es un modelo exclusivamente de clasificación de tokens.

## Casos de uso

- Anonimización de registros antes de entrenar modelos: el modelo localiza y delimita spans de 39 categorías de PII en documentos en inglés para sustituirlos por marcadores o seudónimos, con la ventaja de que el procesamiento puede ejecutarse en hardware local sin enviar los datos a un servicio externo.
- Filtrado en pipelines de ingestión de datos: como preprocesado de un corpus, se usa para etiquetar documentos que contienen PII y descartarlos o derivarlos a cuarentena antes de almacenarlos o compartirlos.
- Cumplimiento normativo y auditoría de logs: clasificación pasiva de trazas, tickets o registros de aplicaciones para generar informes de exposición de datos personales con spans exactos.
- DLP (prevención de pérdida de datos) en salidas de aplicaciones: integración como microservicio o librería que examina textos de salida y bloquea o enmascara los que contienen identificadores sensibles.
- Despliegue en hardware de borde con Tenstorrent: el port está pensado para ejecutar la clasificación íntegramente en la rejilla Tensix de un Blackhole P150, con un footprint de pesos de 0,089 GB en DRAM, lo que permite inferencia local en entornos con requisitos de privacidad.
- Evaluación de fidelidad de ports en simulador: el repositorio incluye scripts (`code/p150_compat_check.py`) y artefactos de verificación (`verification/p150_compat.json`) que sirven de plantilla para validar otros modelos DeBERTa-v2 sobre ttsim.
- Moderación de contenido y revisión de formularios: detección de datos personales en texto introducido por usuarios para avisar o redactar antes de su publicación.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los de fidelidad del port frente a la referencia FP32 CPU de `transformers 5.27.1`, ejecutados en el simulador ttsim (P150), no en silicio real:

| Metrica | Resultado |
|---|---|
| Min logits PCC | 0,999988 |
| Min acuerdo de argmax | 100,00 % |
| Micro span F1 | 1,0000 (tp=127, fp=0, fn=0) |
| Determinismo | PASS (logits y spans idénticos bit a bit en ejecuciones repetidas) |
| Verificación en silicio real | No (`real_silicon_verified=false`) |

Benchmark de referencia del modelo upstream (según la model card original, no medido en ttsim):

| Metrica | Valor |
|---|---|
| Char-F2 | 96,39 % |
| Strict F1 | 89,11 % |
| PII-Detect | 94,36 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo es de clasificación de tokens y no de generación.

## Requisitos de hardware

- Dispositivo objetivo del port: Tenstorrent Blackhole P150 (p150a/p150b/p150c), rejilla Tensix 12×10 (120 núcleos), DRAM de 32 GB GDDR6 en 8 bancos (34,22 GB asignables).
- Footprint de pesos en DRAM del dispositivo: 0,089 GB (0,26 % de la DRAM asignable), con 8/8 capas residentes en dispositivo y embeddings en host; la región L1 small usada es de 32 KiB frente a 1495 KiB no reservados por núcleo.
- Precisión verificada: FP32 con HiFi4 y acumulación FP32; BF16 SDPA por requisito de entrada de TT-NN.
- Software: `ttnn 0.85.0` y tt-metal; el modelo upstream se ejecuta como referencia con `transformers 5.27.1` eager FP32 en CPU.
- VRAM estimada en GPU convencional: no disponible en la información; por tamaño (31M parámetros, 0,1 GB de repo en FP32) sería apto para GPU consumer, pero no se ofrecen medidas de VRAM ni de latencia.
- GPUs recomendadas: no disponible.
- Opciones de despliegue documentadas: TT-NN sobre Blackhole P150 (y simulador ttsim). No se documentan vLLM, llama.cpp, Ollama ni TGI para este port.
- Latencia y throughput: no disponibles; la model card advierte explícitamente de que los tiempos de pared del simulador no deben citarse como latencia ni FPS del P150.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Robust-PII-Guard-Tiny-P150 (este) | 31M | no disponible (buckets hasta 2048 en verificación) | Port ttsim: min PCC 0,999988, 100 % argmax, micro span F1 1,0000; upstream: Char-F2 96,39 %, Strict F1 89,11 % | MIT | Hugging Face |
| kalyan-ks/Robust-PII-Guard-Tiny (upstream) | 31M | no disponible | Char-F2 96,39 %, Strict F1 89,11 %, PII-Detect 94,36 | MIT | Hugging Face |
| knowledgator/EdgeCoder-31M (modelo base) | 31M | no disponible | no disponible | Apache-2.0 | Hugging Face |

Las alternativas de la misma categoría (clasificación de tokens para PII) no están documentadas en la información disponible.

## Limitaciones y advertencias

- El port está verificado únicamente en el simulador oficial `tenstorrent/ttsim` configurado como P150; no se ha ejecutado en una tarjeta física (`real_silicon_verified=false`). Los tiempos de pared del simulador no son medidas de latencia ni FPS reales.
- El modelo solo soporta inglés (`language: en`); no hay evidencia de rendimiento en otros idiomas.
- Se desconoce la longitud de contexto máxima oficial; la verificación cubre ventanas con buckets de 128 a 2048 tokens y no se garantiza comportamiento fuera de ese rango.
- El umbral de decisión documentado para la agregación de spans es 0,5; variar el umbral requiere revalidar la precisión y el recall.
- Al ser un modelo de 31M parámetros, su capacidad para distinguir entidades ambiguas o contextos complejos es limitada en comparación con modelos mayores; no se dispone de datos de sesgo ni de tasas de error por categoría de PII.
- Riesgo de falsos positivos y falsos negativos en PII: la detección se basa en etiquetado BIO y puede fallar en formatos no vistos o en datos sintéticos.
- La licencia MIT permite uso comercial, pero el modelo base `knowledgator/EdgeCoder-31M` es Apache-2.0 y el modelo upstream es MIT; conviene revisar las obligaciones de atribución de ambas capas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia comunitaria de uso en producción.
- No se documentan cuantizaciones (GGUF, INT8, etc.); el port solo está verificado en FP32, con BF16 SDPA forzado por TT-NN.

## Enlaces

- Repositorio Hugging Face del port: https://huggingface.co/Haverbex/Robust-PII-Guard-Tiny-P150
- Modelo upstream: https://huggingface.co/kalyan-ks/Robust-PII-Guard-Tiny
- Modelo base: https://huggingface.co/knowledgator/EdgeCoder-31M
- Conjunto de datos de verificación: https://huggingface.co/datasets/kalyan-ks/Robust-PII-Dataset
- Simulador Tenstorrent: https://github.com/tenstorrent/ttsim (referenciado en la model card como `tenstorrent/ttsim`)
- Script de compatibilidad mencionado: `code/p150_compat_check.py` (dentro del repositorio del port)
- Artefacto de verificación mencionado: `verification/p150_compat.json` (dentro del repositorio del port)
