# Corpus-Lab/Qwen4-35B-A3B-Korean-FP8

## Resumen

Qwen4-35B-A3B-Korean-FP8 (nombre interno Corpus-v2) es un ajuste fino del modelo Qwen/Qwen4-35B-A3B-FP8 desarrollado por Corpus-Lab, orientado a mejorar el rendimiento en coreano sin degradar las capacidades originales de matematicas, codigo y llamada a herramientas. El modelo parte de la revision oficial con actualizacion MTP del 7 de diciembre de 2026 y se distribuye en formato FP8 nativo de safetensors para su uso con vLLM y SGLang.

Se trata de un modelo de arquitectura MoE (mezcla de expertos) con capacidades multimodales de imagen-texto a texto, segun declara el pipeline de Hugging Face. El ajuste se limita a un subconjunto muy pequeno de parametros: 190 modulos de proyeccion lineal BF16 en 40 capas del decodificador, que suman 22.609.920 parametros entrenables sobre un total de aproximadamente 56,8 mil millones. El resto de pesos, incluidos los expertos enrutados en FP8, las tablas de embedding por capa (PLE) y el codificador de vision, se mantienen identicos bit a bit al modelo base.

La relevancia del modelo radica en su enfoque quirurgico: en lugar de reentrenar el modelo completo, aplica un LoRA de rango 32 sobre modulos selectos para corregir problemas especificos del coreano, como la mezcla de caracteres extranjeros (hanja simplificado, kana, cirilico) en textos largos y la precision en la extraccion de fragmentos exactos. Los resultados reportados muestran mejoras medibles en KorQuAD 1.0 y Belebele, con una reduccion del 84% en fugas de caracteres chinos fuera de parentesis en textos de alto riesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion hibrida (atencion completa y atencion lineal) y codificador de vision; incluye predictor multi-token (MTP) |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (el nombre indica 3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (float8_e4m3fn) nativo con escalas de bloque 128x128 en float32; existe una version GGUF Q4_K_M y Q2_K en repositorio hermano |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atencion hibrida: 10 capas usan atencion completa (q_proj, k_proj, v_proj, o_proj) y 30 capas usan atencion lineal con una proyeccion de salida (linear_attn.out_proj). Cada capa incluye un modulo de experto compartido (shared_expert) con proyecciones gate, up y down. El modelo incorpora ademas un codificador de vision (model.visual) y un predictor multi-token (mtp) para decodificacion especulativa. La cuantizacion FP8 del modelo base se preserva integramente: los expertos enrutados mantienen sus pesos float8_e4m3fn con escalas de bloque de 128x128 en float32, y las 128 tablas de embedding por capa (PLE) conservan su formato FP8 con escala global bfloat16.

El ajuste fino de Corpus-Lab se realizo mediante un LoRA de dos etapas con rango 32 y alpha 64, aplicado exclusivamente a 190 tensores BF16 distribuidos en 40 capas del decodificador: 40 proyecciones de atencion completa (10 capas x 4 modulos), 30 proyecciones de salida de atencion lineal (30 capas x 1) y 120 proyecciones del experto compartido (40 capas x 3). Esto supone 22.609.920 parametros entrenables, un 0,0404% del total de 55,99B. La fusion se realiza en float32 y se redondea a bfloat16, con reproducibilidad bit a bit verificada en NVIDIA GB10 usando torch.set_float32_mat mul_precision("high"). Los 28 shards no modificados son identicos byte a byte al original (SHA-256), y en los 5 shards modificados solo cambian los 190 tensores objetivo, manteniendo intactos los 10.263 tensores de expertos enrutados, el codificador de vision, el MTP y los embeddings. No se especifica en la informacion el volumen de tokens de entrenamiento ni la composicion del dataset, aunque se menciona una etapa de Self-Replay en la ablacion interna v1.

## Capacidades

- Generacion de texto en coreano e ingles con enfasis en lectura comprensiva y extraccion exacta de fragmentos (KorQuAD).
- Razonamiento matematico y logico, con modos de razonamiento configurables (off, low, high, xhigh) segun los benchmarks reportados.
- Generacion de codigo en Python y JavaScript, incluyendo funciones a partir de instrucciones en coreano.
- Llamada a herramientas y funciones (tool calling), preservada del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque el codificador de vision no fue reentrenado ni reevaluado.
- Supresion de caracteres extranjeros no intencionados (hanja simplificado, kana, cirilico) en textos largos en coreano, con reduccion reportada del 84% en fugas de hanja fuera de parentesis.
- Soporte de decodificacion especulativa mediante el predictor multi-token (MTP) del modelo base.
- Capacidad multilingue limitada a coreano e ingles segun la model card.
- Modo de razonamiento con etiquetas think, activable o desactivable.

## Casos de uso

- Extraccion de respuestas exactas en documentos coreanos: el modelo mejora el EM oficial en KorQuAD 1.0 del 67,44% al 70,09% sobre las 5.774 preguntas del conjunto de desarrollo, lo que lo hace adecuado para sistemas de question answering sobre corpus coreanos donde se requiere coincidencia exacta con el fragmento fuente.
- Generacion de contenido editorial en coreano: la reduccion de mezcla de caracteres extranjeros (de 16/24 a 8-12/24 en textos largos, y de 8/20 a 2-5/20 en KoMT-Bench) lo hace util para redaccion de articulos, informes o documentacion donde la pureza ortografica es critica.
- Traduccion y localizacion de alto riesgo: en textos de traduccion y temas de Asia Oriental, la fuga de hanja fuera de parentesis cae de 6.120 a 968-985 caracteres (-84%), lo que reduce la necesidad de revision manual en flujos de localizacion.
- Asistencia de codigo en entornos coreanos: mantiene 8/8 en generacion de funciones Python a partir de instrucciones en coreano y 47/48 en JavaScript con modos off y high, por lo que puede integrarse en asistentes de programacion para equipos que trabajan en coreano.
- Razonamiento matematico multi-paso: con 127-128/128 en el conjunto de 4 niveles de razonamiento (32 preguntas por nivel), es adecuado para tutoria o resolucion de problemas matematicos con explicaciones paso a paso.
- Atencion al cliente automatizada en coreano: el modelo puede gestionar conversaciones multi-turno con supresion de caracteres extranjeros, lo que reduce artefactos en respuestas generadas y mejora la coherencia en dominios regulados.
- Procesamiento de documentos con imagenes: al conservar el codificador de vision del modelo base, puede emplearse en pipelines image-text-to-text para extraer texto de imagenes o responder preguntas sobre capturas, aunque no se han publicado evaluaciones de vision para este ajuste.
- Despliegue en servidores con GPU Blackwell: el formato FP8 nativo permite servirlo con vLLM o SGLang en DGX Spark (128 GB), H100/H200, RTX PRO 6000 (80-96 GB) o dos RTX 5090/L40S en tensor paralelo 2.

## Benchmarks y rendimiento

Los datos proceden de mediciones del autor en NVIDIA DGX Spark GB10 con el contenedor vllm/vllm-openai:qwen4. La columna "v1" corresponde a una ablacion interna no publicada.

| Evaluacion (muestras) | Qwen4-35B-A3B-FP8 original | Korean-FP8 (v2) | v2 + harness |
|---|---|---|---|
| KorQuAD 1.0 dev EM / F1 caracter (5.774) | 67,44% / 86,06 | 70,09% / 88,14 | 70,09% / 88,14 |
| KorQuAD 1.0 dev EM / F1 (255) | 68,63% / 87,49 | 70,59-70,98% / 89,30-89,55 | 70,59-70,98% / 89,30-89,55 |
| Belebele coreano 4 opciones (359) | 78,55% (282/359) | 89,69% (322/359) | 89,69% (322/359) |
| Mezcla de caracteres extranjeros en textos largos (24, menor es mejor) | 16/24 | 8-12/24 | 0-1/24 (postproceso) |
| Mezcla en KoMT-Bench escritura 10 dialogos (20 turnos) | 8/20 | 2-5/20 | 0/20 (postproceso) |
| Preservacion de nombres propios y simbolos en ingles (36) | 36/36 | 36/36 | 36/36 |
| Matematicas valor final, razonamiento OFF (13 / 12) | 11/13 | 11-13/13 · 11/12 | 11-13/13 · 11/12 |
| Matematicas valor final, razonamiento ON (16) | 15/16 | 15/16 | 15/16 |
| Razonamiento logico OFF / ON (8 cada uno) | 7/8 · 8/8 | 7/8 · 7/8 | 7/8 · 7/8 |
| Funciones Python en coreano OFF / ON (8 cada uno) | 8/8 · 8/8 | 8/8 · 8/8 | 8/8 · 8/8 |
| HumanEval check oficial OFF / ON (16) | 15/16 · 15/16 | 14/16 · 15/16 | 14/16 · 15/16 |
| Matematicas y razonamiento 4 niveles (32 por nivel) | 127/128 | 127-128/128 | no disponible |
| JavaScript 12 funciones (off 24 + high 24) | 48/48 | 47/48 | no disponible |
| Hanja fuera de parentesis en textos de alto riesgo (130, temp 0,7) | 6.120 caracteres | 968-985 caracteres (-84%) | no disponible |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 68,3 GB en FP8, por lo que la inferencia requiere al menos 70-80 GB de memoria de GPU para pesos y overhead de activaciones y cache KV.
- GPU recomendadas: NVIDIA DGX Spark (128 GB), H100/H200, RTX PRO 6000 (80-96 GB) o dos RTX 5090/L40S en tensor paralelo 2.
- No cabe en una unica GPU de consumo de 24-32 GB en formato FP8; para RTX 3090/4090/5090 y Mac se ofrece el repositorio hermano GGUF con cuantizaciones Q4_K_M y Q2_K.
- Opciones de despliegue: vLLM y SGLang con soporte nativo FP8; el autor recomienda Ollama, LM Studio o llama.cpp solo con la version GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El modelo incluye MTP para decodificacion especulativa, lo que puede mejorar el throughput en servidores compatibles, aunque no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Korean-FP8 | 56,8B totales | no disponible | Apache 2.0 | ko, en | safetensors FP8, GGUF |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 56,8B totales | no disponible | Apache 2.0 | no disponible | safetensors FP8 |
| Corpus-Lab/Qwen4-35B-A3B-Korean-GGUF | no disponible | no disponible | Apache 2.0 | ko, en | GGUF Q4_K_M, Q2_K |

No se dispone de datos de benchmarks de modelos comparables de otros desarrolladores en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- El ajuste solo modifica 190 tensores BF16 (0,04% de los parametros); el resto del comportamiento, sesgos y conocimiento proviene del modelo base Qwen4-35B-A3B-FP8.
- Los benchmarks de vision no se reevaluaron: el codificador visual se mantiene intacto y no hay resultados publicados de rendimiento image-text-to-text para este ajuste.
- El modelo esta orientado a coreano e ingles; no se garantiza un rendimiento adecuado en otros idiomas y la model card solo declara esos dos.
- La mezcla de caracteres extranjeros se reduce pero no se elimina en el modelo solo (8-12/24 en textos largos); la supresion total requiere el harness de postproceso opcional.
- Se observo un descenso en HumanEval con razonamiento OFF (de 15/16 a 14/16) y en JavaScript high (de 24/24 a 23/24), por lo que conviene validar en el dominio concreto antes de produccion.
- No se especifican la longitud de contexto, el volumen de tokens de entrenamiento ni la composicion del dataset, lo que limita la evaluacion de riesgos de contaminacion.
- Riesgo de alucinacion y sesgos inherentes al modelo base no cuantificados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor incluye un aviso de modificaciones en MODIFICATIONS.md conforme a la seccion 4(b) que debe conservarse.
- El formato FP8 requiere hardware NVIDIA con soporte FP8; en GPUs sin esa capacidad o en Mac es necesario recurrir a la version GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio GGUF hermano: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-GGUF
- Revision upstream del modelo base: aeea6b313e3ce2b4df043194bcb0aa3a5a25ec9c
- Archivo de modificaciones: MODIFICATIONS.md (incluido en el repositorio)
- Script de fusion LoRA a FP8: training/merge_lora_to_fp8.py (incluido en el repositorio)
- Script de reproduccion de benchmarks: eval/reproduce_benchmarks.py (incluido en el repositorio)
- Harness de postproceso: harness/ (incluido en el repositorio)
