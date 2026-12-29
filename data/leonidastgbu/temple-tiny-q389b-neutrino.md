# LeonidasTGBU/Temple-Tiny-Q389B-Neutrino

## Resumen

Temple-Tiny-Q389B-Neutrino es una variante cuantizada del modelo Temple-Tiny-Q389B, desarrollada por el usuario LeonidasTGBU dentro de la familia «Temple Models» y del ecosistema «Runa OS». Se trata de un ajuste fino del checkpoint base empero-ai/Qwen3.8-9B-Distill (etiquetado con arquitectura `qwen3_5_text`), orientado a generación de texto conversacional y publicado bajo licencia Apache 2.0.

La versión Neutrino corresponde a la variante «SuperTern-v3.5» con cuantización `vq4d_256`, que reduce el repositorio a 5,920 GB (un 3,03x más pequeño que el BF16 original) al cuantizar 200 capas lineales con una similitud coseno media de 0,94736. Sobre el checkpoint base se aplican varias técnicas propietarias documentadas en la model card: engramas de memoria (`Engram-v2`), un borrador de decodificación especulativa (`DFlash-2`), cuantización consciente de KV-cache (`KV-QAT`) y un bucle ponderado (`WS-Loop k=3`).

Es relevante ahora porque el autor publica todas las «receipts» de verificación (KL, NLL, ganancias causales, coseno de cuantización y un gate de envío fail-closed con 0 fallos), lo que permite auditar el efecto de cada palanca experimental sobre el modelo padre. No obstante, los propios datos muestran una degradación drástica del rendimiento en la variante Neutrino frente a BF16 y NVFP4 en benchmarks de razonamiento y tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (tag `qwen3_5_text`, base Qwen3.8-9B-Distill) con capas de engrama, borrador DFlash-2 y bucle WS-Loop |
| Parametros totales | 3.823.849.984 (3,82 mil millones, segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (se evalua una suite «16K Long-Horizon» que sugiere soporte de al menos 16K tokens) |
| Tipos de cuantizacion | SuperTern-v3.5 `vq4d_256` (Neutrino, 5,920 GB); el linaje incluye BF16 y NVFP4A16 (10,287 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint empero-ai/Qwen3.8-9B-Distill y se apila sobre `LeonidasTGBU/Temple-Tiny-Q389B-Complete` (sha 630337827899), sin entrenamiento desde cero. La model card documenta una secuencia de cinco palancas («levers») calibradas sobre el modelo fusionado v2:

- Etapa 1: SFT anclado por KL (`Riemann-8K-SFT`) con fusión FP32, que reduce la NLL de retención de 1,91131 a 1,79249 (KL=0,05311, alpha=0,55).
- Palanca 2: engramas de memoria frescos, con `L2 Engram` (NLL 0,13257 activado frente a 0,46807 desactivado) y `Cuckoo Engram-v2` (ganancia NLL +1,8259, ganancia causal frente a barajado +1,0812).
- Palanca 3: borrador `DFlash-2` para decodificación especulativa, que reduce el MSE de estados ocultos de 3,53001 a 0,09109.
- Palanca 4: `KV-QAT` (cuantización consciente de KV-cache) con sidecar de 13,15 MB y 71 tensores, que baja la KL de 0,156403 a 0,024169, más `WS-Loop k=3` con gammas negativas (NLL de 0,46778 a 0,37243).
- Palanca 5: cuantización final SuperTern-v3.5 `vq4d_256` sobre 200 capas lineales, con coseno medio de 0,94736.

El gate de envío (`verify_ship_gate.py --on`) reporta PASS con 0 fallos, y el repositorio incluye receipts JSON de cada paso.

## Capacidades

- Generación de texto conversacional en inglés (etiqueta `conversational`).
- Razonamiento y conocimiento general: ARC-Challenge 23,12% y GPQA-Diamond 27,78% en la variante Neutrino (muy por debajo de BF16 y NVFP4).
- Tool calling / function calling: la model card reporta 0,00% en BFCL (Tool AST Exact) para Neutrino, frente a 100,00% en BF16 y NVFP4. En la práctica, la cuantización Neutrino inutiliza esta capacidad.
- Decodificación especulativa mediante el borrador DFlash-2 integrado.
- Memoria externa tipo engrama (Engram-v2) con búsqueda causal.
- Suite de horizonte largo de 16K evaluada en BF16 (4/6) y NVFP4 (3/6); sin resultado publicado para Neutrino.
- Sin capacidades de visión, audio ni modo «thinking» documentadas.

## Casos de uso

- Evaluación de técnicas de cuantización extrema: el modelo sirve como banco de pruebas reproducible para medir el impacto de `vq4d_256` frente a BF16 y NVFP4 usando los receipts incluidos.
- Investigación sobre decodificación especulativa: el borrador DFlash-2 con MSE 0,09109 permite estudiar ganancias de latencia en entornos controlados, aunque no se publican cifras de throughput.
- Prototipado de memoria externa con engramas: útil para experimentar con recuperación causal y medir NLL con y sin engrama activado.
- Despliegue en entornos con VRAM muy limitada: al ocupar 5,9 GB en disco, cabe en GPUs de consumo de 8 GB para tareas triviales de generación de texto, siempre que no se requiera tool calling ni razonamiento fiable.
- Estudio de la relación entre tamaño y rendimiento en modelos destilados: comparar los 3,82B parámetros frente a los 9B del modelo base Qwen3.8-9B-Distill.
- Generación de texto libre sin herramientas en pipelines de bajo coste donde la calidad no sea crítica, aceptando la caída de coherencia documentada (3/64 probes frente a 63/64 en BF16).

## Benchmarks y rendimiento

| Benchmark (split completo) | v1 / padre | v2 BF16 | v2 NVFP4 | v2 Neutrino |
|---|---:|---:|---:|---:|
| ARC-Challenge (1172, acc_norm) | 55,55% / 57,42% | 56,83% | 57,17% | 23,12% |
| GPQA-Diamond (198, zeroshot) | 42,93% / 43,43% | 43,94% | 43,43% | 27,78% |
| GSM8K (1319, flexible-extract) | 87,00% / 88,40% | 87,57% | 84,84% | — |
| MATH-500 (500) | — | 50000,00% (valor anómalo en la card) | 50000,00% (valor anómalo) | — |
| IFEval (541, prompt_strict) | — / 42,88% | 81,52% | 81,89% | — |
| HumanEval+ (164, pass@1) | — | 73,17% | 71,34% | — |
| MBPP+ (378, pass@1) | — | 69,31% | 66,14% | — |
| BFCL (40, Tool AST Exact) | — | 100,00% | 100,00% | 0,00% |
| Coherency-v2 (64 probes, 0 leaks) | — | 63/64 | 61/64 | 3/64 |
| 16K Long-Horizon v2 | — | 4/6 (66,67%) | 3/6 (50,00%) | — |

Advertencia: el valor de MATH-500 (50000,00%) es incoherente y debe considerarse un error de publicación o de formato en la model card. No hay resultados de Neutrino para GSM8K, MATH-500, IFEval, HumanEval+, MBPP+ ni la suite de 16K.

## Requisitos de hardware

- VRAM estimada: alrededor de 6-8 GB para los pesos Neutrino (5,92 GB en disco) más la caché KV; sin datos oficiales de consumo en runtime.
- GPU recomendadas: no disponibles; por tamaño, una RTX 3060 de 12 GB, RTX 4070 o superiores serían suficientes. Tarjetas de datacenter (A100, H100) no son necesarias por el tamaño.
- Cabe en GPU de consumo: sí, en modelos de 8 GB en adelante con margen ajustado; sin cuantización adicional publicada distinta de la ya aplicada.
- Opciones de despliegue: biblioteca `transformers` (safetensors) es la única ruta oficial documentada; no se publican variantes GGUF para llama.cpp ni instrucciones para vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Temple-Tiny-Q389B-Neutrino | 3,82B | ≥16K (suite) | Apache 2.0 | Publicado, 0 descargas |
| Temple-Tiny-Q389B-NVFP4 | no disponible | no disponible | Apache 2.0 | Variante del mismo linaje |
| Temple-Tiny-Q389B-Complete (BF16) | no disponible | no disponible | Apache 2.0 | Checkpoint padre |
| empero-ai/Qwen3.8-9B-Distill | ~9B (según nombre) | no disponible | no disponible | Modelo base |

Comparación de rendimiento entre variantes: BF16 y NVFP4 mantienen el 57-58% en ARC-Challenge y 100% en BFCL, mientras que Neutrino cae al 23,12% y 0,00%, respectivamente. No se dispone de referencias externas de terceros publicadas para este modelo.

## Limitaciones y advertencias

- Degradación severa de capacidad por la cuantización Neutrino: coherencia 3/64 frente a 63/64 en BF16, tool calling 0% y ARC-Challenge -33 puntos porcentuales respecto al padre.
- Riesgo elevado de alucinación y salida incoherente en tareas multi-paso, según el ligero resultado de coherencia.
- Datos de benchmarks anómalos en la card (MATH-500 = 50000,00%) que impiden usar ese resultado como referencia.
- Idiomas soportados no documentados; la única referencia es la etiqueta `conversational` y el entrenamiento sobre un base de Qwen.
- Licencia Apache 2.0 declarada, pero el modelo base empero-ai/Qwen3.8-9B-Distill tiene licencia no disponible en la información, por lo que conviene verificar antes de uso comercial.
- Modelo sin descargas ni likes (0/0) y de publicación reciente, sin validación independiente.
- No hay variantes GGUF ni integración documentada con servidores de inferencia; la integración en producción requiere trabajo propio.
- No se recomienda para tool calling ni agentes en la variante Neutrino; para esas tareas es preferible la versión NVFP4 o BF16 del mismo linaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Q389B-Neutrino
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-9B-Distill
- Checkpoint padre: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Q389B-Complete
