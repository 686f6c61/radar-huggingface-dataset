# ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-GGUF

## Resumen

`gemma-4-E4B-it-ultra-uncensored-heretic-GGUF` es una cuantizacion estatica en formato GGUF del modelo multimodal `llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic`, una variante "abliterated" (sin mecanismos de rechazo) de la familia Gemma 4 de Google en su tamano E4B. La publica el usuario `ggufvault` y se distribuye con licencia Apache 2.0, con archivos listos para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo procesa texto e imagenes (pipeline `image-text-to-text`) y va acompanado de un proyector multimodal (`mmproj`), de modo que puede desplegarse localmente en equipos de consumo. Segun los metadatos del Hub, los pesos suman unos 7.518.069.290 parametros (la model card declara "8.00B"), y la arquitectura es `Gemma4ForConditionalGeneration`. La cuantizacion se realizo con conversion K-Quant estatica de llama.cpp (Q8_0, Q6_K, Q5_K_M y Q4_K_M).

Su relevancia radica en dos factores: por un lado, ofrece una version sin filtros de rechazo (con una tasa declarada de 3/100 rechazos frente a 99/100 del modelo original), lo que interesa a quienes investigan comportamiento de modelos alineados o necesitan respuestas sin negativas en dominios sensibles; por otro, al estar en GGUF permite inferencia local en GPUs consumer sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4ForConditionalGeneration` (transformer multimodal, texto + vision) |
| Parametros totales | 7.518.069.290 (metadatos Hub); la model card declara 8.00B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (la tabla de benchmarks incluye resultados a 128k del modelo original) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); versiones iQuant (IQ4_NL, IQ4_XS, IQ3_M...) en repositorio separado `-i1-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con `mmproj` para la parte de vision); repo de 20.4 GB |

Otros datos tecnicos relevantes: plantilla de chat "Gemma 4 Turn Format" copiada del modelo base (16.804 caracteres, compatible con `--jinja`), tokens de parada `<turn|>` y `<eos>`, y valores por defecto de muestreo `temperature=1.0`, `top_p=0.95`, `top_k=64`. Corpus de calibracion: `bartowski_v6`, mezcla de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`.

## Arquitectura y entrenamiento

El modelo es una cuantizacion de `llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic`, que a su vez deriva de `google/gemma-4-E4B-it`. La arquitectura es `Gemma4ForConditionalGeneration`, un transformer multimodal para entrada de imagen y texto; el repositorio incluye proyector `mmproj` para habilitar la vision en llama.cpp y derivados.

Sobre el proceso de "abliteration" y desbloqueo editorial, la model card proporcionada indica que la variante heretica reduce los rechazos de 99/100 (modelo original) a 3/100, con una divergencia KL de 0.0076 respecto al modelo base. El repositorio cuantizado no documenta en detalle el proceso de fine-tuning o reinforcement learning aplicado, por lo que los datos de entrenamiento (tokens, composicion, RLHF/DPO) no estan disponibles en la informacion suministrada. La cuantizacion se realizo con K-Quants estaticos de llama.cpp, calibrados sobre un corpus hibrido multi-dominio (chat, tool calling, CoT matematico y codigo).

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat específica de Gemma 4.
- Procesamiento de imagenes (pipeline `image-text-to-text`) mediante `mmproj` en GGUF.
- Razonamiento y matematicas (resultados de la familia Gemma 4 en AIME 2026 y GPQA Diamond).
- Generacion de codigo, con resultados de la familia en LiveCodeBench v6 y Codeforces.
- Soporte de herramientas y agentes (benchmark Tau2 en la tabla de la familia).
- Capacidades multilingues (MMMLU en la tabla de la familia); los idiomas concretos no estan listados en este repositorio.
- Modo sin filtros de rechazo (uncensored/abliterated), con tasa declarada de 3/100 rechazos.
- Formato compatible con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Atencion al cliente automatizada: con la plantilla de chat Gemma 4 y la reduccion de rechazos, el modelo puede gestionar conversaciones multi-turno sin derivar a un agente humano por negativas indebidas; conviene validar la longitud de contexto real del cuantizado antes de produccion.
- Generacion de codigo en pipelines de desarrollo: su soporte de K-Quants y su integracion en llama.cpp/Ollama permiten levantar un asistente de codigo local que no envia codigo a la nube.
- Analisis de imagenes en local: gracias al proyector `mmproj`, puede hacer OCR, describir capturas y extraer datos de documentacion escaneada sin salida a internet.
- Investigacion sobre alineacion y seguridad: la variante heretica (3/100 rechazos, KL 0.0076) sirve para estudiar comportamientos abliterated y comparar con el Gemma 4 original.
- Agentes con herramientas en prototipos: Tau2 como referencia de la familia sugiere capacidad para tool calling; en GGUF se despliega con `--jinja` y la plantilla embebida.
- Educacion y resolucion de problemas matematicos: los resultados de AIME 2026 (42,5% en E4B) lo sitúan como modelo de razonamiento compacto para entornos sin GPU de centro de datos.
- Despliegue en portatiles y estaciones de trabajo: al ser GGUF con Q4_K_M/Q5_K_M, cabe en GPUs consumer y se integra en LM Studio u Ollama para uso personal.

## Benchmarks y rendimiento

La model card incluye cifras del modelo base sin cuantizar (referencia pre-cuantizacion), no del GGUF. Se reproducen tal cual:

| Metrica | Gemma 4 E4B | Gemma 4 E2B | Gemma 4 26B A4B | Gemma 4 31B | Gemma 3 27B (no think) |
|---|---|---|---|---|---|
| MMLU Pro | 69.4% | 60.0% | 82.6% | 85.2% | 67.6% |
| AIME 2026 no tools | 42.5% | 37.5% | 88.3% | 89.2% | 20.8% |
| LiveCodeBench v6 | 52.0% | 44.0% | 77.1% | 80.0% | 29.1% |
| Codeforces ELO | 940 | 633 | 1718 | 2150 | 110 |
| GPQA Diamond | 58.6% | 43.4% | 82.3% | 84.3% | 42.4% |
| Tau2 (media de 3) | 42.2% | 24.5% | 68.2% | 76.9% | 16.2% |
| BigBench Extra Hard | 33.1% | 21.9% | 64.8% | 74.4% | 19.3% |
| MMMLU | 76.6% | 67.4% | 86.3% | 88.4% | 70.7% |
| MMMU Pro | 52.6% | 44.2% | 73.8% | 76.9% | 49.7% |
| MATH-Vision | 59.5% | 52.4% | 82.4% | 85.6% | 46.0% |
| MedXPertQA MM | 28.7% | 23.5% | 58.1% | 61.3% | - |
| MRCR v2 8 needle 128k | 25.4% | 19.1% | 44.1% | 66.4% | 13.5% |
| CoVoST | 35.54 | 33.47 | - | - | - |
| FLEURS (menor es mejor) | 0.08 | 0.09 | - | - | - |

Ademas, la variante heretica reporta 3/100 rechazos frente a 99/100 del modelo original, y una divergencia KL de 0.0076. No se han publicado resultados de benchmarks especificos de la cuantizacion GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita para cada cuantizacion; el repo completo ocupa 20.4 GB y el modelo declara unos 8B de parametros, por lo que Q4_K_M lo situa en el rango de 4-5 GB, Q5_K_M en torno a 5-6 GB y Q6_K alrededor de 6-7 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no disponible en la informacion suministrada.
- GPU consumer: si cabe en GPU consumer (RTX 3060 12 GB, RTX 4070, RTX 4090, etc.) segun las cuantizaciones indicadas; no hay confirmacion explicita del autor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (todas citadas en la model card); tambien compatible con la libreria transformers segun los metadatos.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El proyector `mmproj` anade consumo adicional de VRAM para tareas de vision; no se documenta el importe exacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B heretic GGUF (este) | ~7.5B-8.0B | no disponible | MMLU Pro 69.4%, AIME 42.5%, LiveCodeBench 52.0% (base) | apache-2.0 | GGUF en HF, 1.968 descargas |
| Gemma 4 E4B original (`google/gemma-4-E4B-it`) | ~7.5B-8.0B | no disponible | Mismos valores del base | licencia Gemma (no disponible en esta fuente) | HF |
| Gemma 4 E2B | no disponible | no disponible | MMLU Pro 60.0%, AIME 37.5%, LiveCodeBench 44.0% | no disponible | HF |
| Gemma 3 27B (no think) | ~27B | no disponible | MMLU Pro 67.6%, AIME 20.8%, LiveCodeBench 29.1% | no disponible | HF |

La comparativa directa con alternativas cuantizadas de otros autores (por ejemplo, `-i1-GGUF` del mismo autor) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta "abliterated" o "uncensored": no aplica los filtros de rechazo del Gemma original, por lo que puede generar contenido sensible o inapropiado. Riesgo relevante en entornos de produccion sin moderacion externa.
- La tasa de rechazo baja (3/100) no garantiza correccion factual; el riesgo de alucinacion se mantiene como en cualquier LLM de 8B.
- La cuantizacion introduce degradacion adicional respecto al modelo base; la divergencia KL (0.0076) se mide respecto al original, no respecto al cuantizado.
- Los benchmarks publicados corresponden al modelo base sin cuantizar y a la familia Gemma 4 en general, no al GGUF en concreto.
- La licencia declarada es Apache 2.0, pero el modelo base proviene de Google; conviene verificar si la licencia del upstream impone condiciones adicionales para uso comercial, dado que la model card no las detalla.
- No se listan idiomas soportados ni la longitud de contexto del cuantizado; no asumir capacidades multilingues mas alla de las cifras MMMLU de la familia.
- No hay datos de latencia, throughput ni consumo de VRAM medidos para este repositorio.
- La plantilla de chat embebida es especifica de Gemma 4; usarla incorrectamente degradara el rendimiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-GGUF
- Modelo base (heretic): https://huggingface.co/llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic
- Upstream Google: https://huggingface.co/google/gemma-4-E4B-it
- Variante iQuant: https://huggingface.co/ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

No se encontraron papers, blogs, demos ni repositorios adicionales en la informacion proporcionada.
