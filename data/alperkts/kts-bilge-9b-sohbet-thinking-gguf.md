# AlperKTS/KTS-Bilge-9B-Sohbet-Thinking-GGUF

## Resumen

KTS-Bilge-9B-Sohbet-Thinking-GGUF es la distribucion cuantizada en formato GGUF del modelo de razonamiento turco KTS-Bilge-9B-Sohbet-Thinking, un ajuste fino comunitario desarrollado por AlperKTS (KTS) sobre el modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TUBITAK BILGEM. El modelo esta disenado para conversacion y razonamiento en turco, con un modo de pensamiento hibrido que permite activar o desactivar la cadena de razonamiento mediante modos off, low, medium y high. Esta version GGUF esta pensada para su uso en llama.cpp, Ollama y LM Studio, con cuantizaciones calibradas especificamente para preservar la morfologia aglutinante del turco.

El modelo cuenta con 9.031.693.312 parametros (aproximadamente 9B) y deriva de la arquitectura Qwen3, segun las etiquetas del repositorio. El repositorio incluye cuatro archivos GGUF (BF16, Q8_0, Q5_K_M y Q4_K_M) con tamanos que van desde 16,83 GiB hasta 5,56 GiB, lo que permite desplegarlo desde GPUs de gama alta hasta tarjetas consumer de 8 GB de VRAM. La cuantizacion Q4_K_M y Q5_K_M emplean imatrix con calibracion en turco y capas de embedding/output en Q8_0 para minimizar la perdida de calidad.

La relevancia de esta ficha radica en que se trata de un modelo especializado en turco con capacidades de razonamiento explicito, una combinacion poco frecuente en el ecosistema open source, donde la mayoria de modelos con thinking mode estan optimizados para ingles. No es una version oficial de TUBITAK ni esta respaldada por dicha institucion, tal como aclara el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3 (según etiquetas del repositorio) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos de uso emplean -c 8192) |
| Tipos de cuantizacion | BF16, Q8_0, Q5_K_M (imatrix + Q8_0 emb/out), Q4_K_M (imatrix + Q8_0 emb/out) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp); pesos BF16 originales en el repo AlperKTS/KTS-Bilge-9B-Sohbet-Thinking |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 9B parametros construido sobre BILGEM-AI/Bilge-9B-base, que segun las etiquetas del repositorio sigue la arquitectura Qwen3. El ajuste fino fue realizado por AlperKTS en dos etapas: primero un modelo de conversacion (KTS-Bilge-9B-Sohbet) y despues un refinamiento con capacidades de razonamiento (Thinking). El entrenamiento combina multiples datasets en turco, entre ellos Marul-SFT-TR, turkish-chat-max-25k, Turkish-Atlas-Instruct, Turkish-CoT-Instruct-Dataset, ThinkingData-200K-Turkish, turkish-reasoning-distilled-sft, el dataset de preguntas de examen de acceso a la universidad (yeniguno/turkish-university-entrance-exam-questions), TQuAD2 para comprension lectora, y varios datasets de DPO en turco (LFM3-1.7B-Turkish-DPO-Constraint-Following, distilabel-intel-orca-dpo-pairs-tr, Turkish-STEM-DPO, orca_dpo_pairs-tr). La presencia de datasets DPO indica que se aplico optimizacion por preferencias ademas del SFT.

La innovacion tecnica principal de esta version GGUF es el proceso de cuantizacion: los archivos Q4_K_M y Q5_K_M emplean una matriz de importancia (imatrix) calibrada con texto en turco, y mantienen las capas de embedding y output en Q8_0. Segun el autor, esto preserva mejor la estructura de raiz y sufijo del turco (lengua aglutinante) y la estabilidad del modo de pensamiento. Los GGUF incluyen una plantilla Jinja de chat que soporta modos de razonamiento off, low, medium y high, con salida en message.reasoning_content y formato deepseek, ademas de metadatos penalty_repeat=1.0. Se empaquetan con configuracion de pre-tokenizador llama-bpe para compatibilidad con llama.cpp estandar.

## Capacidades

- Generacion de texto conversacional en turco e ingles, con soporte de conversaciones multi-turno.
- Razonamiento explicito con modo de pensamiento hibrido: modos off, low, medium y high seleccionables mediante la plantilla Jinja.
- Razonamiento matematico y de sentido comun en turco, con resultados medidos en GSM8K-TR y ARC-Challenge-TR.
- Razonamiento de tipo CoT (chain-of-thought) entrenado con datasets especificos de CoT en turco.
- Comprension lectora en turco (entrenado con TQuAD2).
- Resolucion de preguntas de examen de acceso a la universidad en Turquia (dataset especifico incluido en el entrenamiento).
- Alineacion mediante DPO para seguimiento de restricciones y preferencias.
- Compatibilidad con llama.cpp, Ollama y LM Studio; el autor menciona endpoints_compatible en las etiquetas.
- No se documenta soporte de tool calling, function calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional en turco: el modelo gestiona dialogos multi-turno con contexto configurable (los ejemplos usan 8192 tokens) y puede alternar entre respuestas rapidas (modo off) y respuestas razonadas (modo low/medium/high) segun la necesidad del usuario.
- Tutoria educativa en turco: dado que fue entrenado con preguntas de examen de acceso a la universidad y datasets de STEM, puede emplearse para explicar paso a paso la resolucion de problemas matematicos y cientificos, activando el modo thinking para mostrar el razonamiento.
- Razonamiento matematico asistido: con un 80% en GSM8K-TR en modo medium, es adecuado para resolver problemas aritmeticos de varios pasos en turco, mostrando la cadena de razonamiento al usuario.
- Despliegue en hardware consumer: con la cuantizacion Q4_K_M (5,56 GiB, ~108 tok/s en RTX 3090) puede ejecutarse en GPUs de 8 GB de VRAM, lo que permite prototipado local de asistentes en turco sin infraestructura cloud.
- Integracion en aplicaciones de escritorio: mediante Ollama o LM Studio, el modelo puede incorporarse a herramientas locales de productividad o chat en turco, usando el Modelfile incluido para crear el modelo con un solo comando.
- Generacion de contenido en turco con control de estilo: el modo off con temperatura 0.6 y top-p 0.9 permite generar texto conversacional rapido para resumenes, reescritura o respuestas de atencion al cliente, mientras que los modos de razonamiento se reservan para tareas analiticas.
- Investigacion sobre razonamiento multilingue: al ser uno de los pocos modelos con thinking mode especializado en turco, sirve como base para experimentos de evaluacion de CoT en lenguas aglutinantes y para comparar el rendimiento de cuantizaciones con imatrix calibrada.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre pesos BF16 en una RTX 3090. La fila de Bilge-9B-base corresponde a datos oficiales de la model card del modelo base (set completo); el resto son evaluaciones locales con subconjuntos reducidos.

| Modelo | ARC-Challenge-TR off | ARC-Challenge-TR low | GSM8K-TR off | GSM8K-TR medium |
|---|---:|---:|---:|---:|
| BILGEM-AI/Bilge-9B-base (oficial, set completo) | 54,35% | no disponible | 51,48% | no disponible |
| AlperKTS/KTS-Bilge-9B-Sohbet (v2) | 69,0% / 70,82% | no disponible | no disponible | no disponible |
| AlperKTS/KTS-Bilge-9B-Sohbet-Thinking | 70,0% / 66,30% | 85,0% (98% cierre limpio, media 163 tokens) | 70,0% | 80,0% (49/50 cierre limpio, media 293 tokens) |

Notas: ARC-Challenge-TR off se midio con N=100 sobre un total de 1.172; GSM8K-TR con N=50. El porcentaje de cierre limpio indica la proporcion de respuestas que terminan correctamente el bloque de pensamiento.

Rendimiento de inferencia medido en RTX 3090:

| Archivo | Tamano | VRAM recomendada | Throughput (RTX 3090) |
|---|---:|---|---:|
| BF16.gguf | 16,83 GiB | 20-24 GB | 40,6 tok/s (+17,3 GiB VRAM) |
| Q8_0.gguf | 8,94 GiB | 12 GB+ | 72,3 tok/s (+10,0 GiB VRAM) |
| Q5_K_M.gguf | 6,34 GiB | 8-12 GB | 93,8 tok/s (+7,3 GiB VRAM) |
| Q4_K_M.gguf | 5,56 GiB | 8 GB | 108,0 tok/s (+6,5 GiB VRAM) |

## Requisitos de hardware

- VRAM estimada: 20-24 GB para BF16, 12 GB+ para Q8_0, 8-12 GB para Q5_K_M y 8 GB para Q4_K_M.
- GPUs recomendadas: RTX 3090 o superior para BF16 y Q8_0; RTX 4090, A100 o H100 para despliegues de mayor concurrencia; RTX 3060/4060 Ti de 8-12 GB para Q4_K_M y Q5_K_M.
- Cabe en GPU consumer: si, en tarjetas de 8 GB con Q4_K_M y en tarjetas de 12 GB con Q5_K_M o Q8_0.
- Opciones de despliegue: llama.cpp (llama-server con --jinja y flags de reasoning), Ollama (mediante el Modelfile incluido), LM Studio (con plantilla de chat embebida). Para BF16 completo, el autor remite al repositorio Transformers/vLLM del modelo base.
- Latencia y throughput: medidos en RTX 3090 con llama.cpp: 40,6 tok/s (BF16), 72,3 tok/s (Q8_0), 93,8 tok/s (Q5_K_M) y 108,0 tok/s (Q4_K_M). No se proporcionan datos de latencia por token ni de throughput en otras GPUs.
- Parametros de muestreo recomendados: temperature 0.6, top-p 0.95 (0.9 en modo off), top-k 20, repeat-penalty 1.0, presence-penalty 0.0, dry-multiplier 0.8.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada. Como referencia estructural, se compara con el modelo base y con el modelo de conversacion previo del mismo autor, unicos puntos de comparacion documentados.

| Modelo | Parametros | Contexto | ARC-Challenge-TR off | GSM8K-TR medium | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| KTS-Bilge-9B-Sohbet-Thinking (este, GGUF) | ~9B | no disponible | 70,0% / 66,30% | 80,0% | bilge-community-1.0 | GGUF |
| BILGEM-AI/Bilge-9B-base | ~9B | no disponible | 54,35% (oficial) | no disponible | no disponible | no disponible |
| AlperKTS/KTS-Bilge-9B-Sohbet (v2) | ~9B | no disponible | 69,0% / 70,82% | no disponible | no disponible | no disponible |

No se han identificado en la informacion disponible otros modelos comparables de 9B especializados en turco con thinking mode.

## Limitaciones y advertencias

- Es un ajuste fino comunitario, no oficial: no esta respaldado, certificado ni soportado por TUBITAK ni por TUBITAK BILGEM, tal como aclara el autor.
- Riesgo de alucinacion: el autor advierte explicitamente que el modelo puede generar alucinaciones y no debe usarse para decisiones medicas, legales o financieras.
- Cobertura linguistica limitada: solo turco e ingles; no se documenta rendimiento en otras lenguas.
- Longitud de contexto no confirmada: la model card no especifica la ventana nativa; los ejemplos usan 8192 tokens, por lo que contextos mayores no estan garantizados.
- Restricciones de licencia: la licencia bilge-community-1.0 es de tipo "other" y remite a los archivos LICENSE, NOTICE y TRADEMARK.md; es necesario revisarlos antes de cualquier uso comercial, ya que pueden existir condiciones adicionales derivadas del modelo base.
- repeat_penalty debe mantenerse en 1.0: valores superiores pueden suprimir el token de fin <|im_end|> y provocar generaciones truncadas o desbordadas.
- Dependencia de la plantilla Jinja: para usar los modos de razonamiento es necesario --jinja y los flags correspondientes en llama.cpp; sin ellos, el comportamiento de thinking puede no activarse correctamente.
- Los benchmarks se midieron sobre subconjuntos pequenos (N=100 y N=50), por lo que la variabilidad estadistica es alta y los resultados no deben extrapolarse como metricas definitivas.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet-Thinking-GGUF
- Modelo base del ajuste (BF16): https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet-Thinking
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Repositorio de datasets de entrenamiento: MarulAI/Marul-SFT-TR, cisimcik/turkish-chat-max-25k, serhatkagans/turkish-chat-sft-v3, AlicanKiraz0/Turkce-Atlas-Instruct, AlicanKiraz0/Turkish-SFT-Dataset-v1.0, AlicanKiraz0/Turkish-CoT-Instruct-Dataset, erythropygia/ThinkingData-200K-Turkish, barandinho/turkish-reasoning-distilled-sft, yeniguno/turkish-university-entrance-exam-questions, husnu/tquad2, cbarkinozer/LFM3-1.7B-Turkish-DPO-Constraint-Following-Dataset, malhajar/distilabel-intel-orca-dpo-pairs-tr, veripazari/Turkish-STEM-DPO-Dataset, malhajar/orca_dpo_pairs-tr (todos en Hugging Face)
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
