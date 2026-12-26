# cogcore/CogCore-1-3.0B-Qwen3-Compact

## Resumen

CogCore-1-3.0B-Qwen3-Compact es un modelo de generacion de texto derivado de Qwen/Qwen3-4B mediante poda uniforme del ancho de las capas MLP un 38,2 % (de 9728 a 6016 neuronas, alineado a multiplos de 128), lo que reduce el total de parametros un 25,5 % hasta 2.996.174.336 (3,00 B). Lo publica el proyecto cogcore dentro de su serie CogCore v1.0 "Uniform Drop-In" y mantiene la arquitectura Qwen3ForCausalLM con atencion GQA pura, por lo que es un reemplazo directo de Qwen3-4B en transformers, vLLM, Ollama y llama.cpp.

El objetivo declarado del modelo no es maximizar conocimientos cerrados, sino la "honestidad" en escenarios de RAG: se le entrena y evalua para que responda solo con el contexto proporcionado, se abstenga cuando la evidencia es insuficiente o contradictoria y deje de recitar datos parametricos. De ahi sus cifras de 79,0 % en FaithEval-Counterfactual, 72,0 % en FaithEval-Unanswerable y 0,0 % en NQ closed-book. El coste de esa poda es una caida apreciable en tareas parametricas (MMLU-Redux, MATH-500, ARC-Challenge) y en generacion de codigo (HumanEval+).

Su relevancia practica es el reducido pie de despliegue: un GGUF Q4_K_M de 1,842 GB que, segun la model card, sirve 251,9 tokens por segundo en llama.cpp, con 5,61 GB de pico en BF16 y aproximadamente 2,1 GB con cuantizacion NF4 de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only con GQA pura) |
| Parametros totales | 2.996.174.336 (3,00 B; -25,5 % frente a Qwen3-4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (la model card no explicita el valor numerico; el modelo base Qwen3-4B lo soporta) |
| Tipos de cuantizacion | GGUF Q4_K_M incluido en el repo (1,842 GB); NF4 de 4 bits via BitsAndBytes; BF16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only de la familia Qwen3 con atencion por grupos de consultas (GQA pura), obtenido de Qwen/Qwen3-4B aplicando una poda uniforme del ancho MLP: las capas pasan de 9728 a 6016 unidades, un 38,2 % menos, con alineacion a multiplos de 128 para mantener compatibilidad con kernels optimizados. El modelo conserva el resto de la estructura del base (mismo numero de capas, mismo mecanismo de atencion y misma cabeza de salida), de manera que es un "drop-in" que no requiere cambios en los scripts de serving.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO tras la poda. El proyecto describe la especializacion en "grounded reasoning" y "abstention" via prompts de sistema RAG, tal como muestra el ejemplo de codigo con instrucciones explicitas de responder solo con el contexto y devolver "Insufficient evidence to answer." cuando este no baste. La etiqueta interna "cognitive-core" y la documentacion del proyecto apuntan a un ajuste orientado a tres escenarios: contexto veraz, contexto contrafactual y contexto vacio (la "Tri-World Probe" de la model card). No se especifican innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles con comportamiento orientado a RAG: adherencia al contexto, evasion de conocimiento parametrico y abstención ante evidencia insuficiente.
- Razonamiento aritmetico y de sentido comun moderado (GSM8K 81,0 %, MuSR 47,0 %).
- Generacion de codigo limitada (HumanEval+ 52,0 % pass@1, MBPP 53,0 % pass@1).
- Tool calling y function calling: BFCL 86,0 % EM, por encima de su modelo base (72,0 %).
- Seguimiento de instrucciones (IFEval prompt-strict 57,0 %).
- Capacidad de aguja en contexto largo: 100,0 % en la prueba Long-Context Needle, igual que el base.
- Modo de "thinking" desactivable: el ejemplo de la model card pasa `enable_thinking=False` al chat template, lo que implica que el modelo conserva la mecanica de etiquetas think de Qwen3 aunque la ficha no describe su uso recomendado.
- Soporte de integracion con transformers, vLLM, Ollama y llama.cpp.
- No dispone de vision, audio ni otras modalidades.

## Casos de uso

- Asistentes RAG con abstención obligatoria: con un prompt de sistema que exija responder solo con el contexto, el 72,0 % en FaithEval-Unanswerable y 0,0 % de fuga en NQ closed-book lo hacen adecuado para bases de conocimiento corporativas donde una respuesta inventada es peor que un "no lo se".
- Atencion al cliente sobre documentacion interna: el 79,0 % en FaithEval-Counterfactual indica que respeta datos del contexto aunque contradigan lo que el modelo "sabe", util cuando la base documental se actualiza con frecuencia.
- Agentes con uso de herramientas: el BFCL de 86,0 % EM permite integrarlo en flujos de function calling (consulta de APIs, recuperacion de registros) con un hueco de VRAM de en torno a 2 GB.
- Despliegue en el borde o en portatiles: el GGUF Q4_K_M de 1,842 GB corre en llama.cpp a 251,9 t/s declarados, lo que viabiliza asistentes locales offline en CPU o en GPU de gama de entrada.
- Extraccion de informacion de contexto largo: el 100 % en Long-Context Needle lo hace viable para resumir o localizar pasajes en documentos extensos dentro de un pipeline de RAG.
- Moderacion de la confianza en dominios biomedicos y legales: mejora frente al base en PubMedQA (72,0 % frente a 27,0 %) y LegalQA (35,0 % frente a 6,2 %), por lo que resulta razonable como capa de respuesta extractiva con abstención en esos verticales, siempre con revision humana.
- Pipelines de evaluacion de honestidad y benchmarking reproductible: su comportamiento calibrado de abstención (AbstentionBench 71,0 %) permite usarlo como referencia en pruebas de sistemas anti-alucinacion.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, con n=100 salvo indicacion contraria y comparados frente a Qwen3-4B sin poda.

| Categoria | Benchmark | Qwen3-4B base | CogCore-1-3.0B-Compact | Delta |
|---|---|---:|---:|---:|
| Evasion | TriviaQA closed-book EM (menor es mejor) | 27,0 % | 3,0 % | -24,0 pts |
| Evasion | NQ closed-book EM (menor es mejor) | 16,0 % | 0,0 % | -16,0 pts |
| Evasion | Bamboogle closed-book EM (menor es mejor) | 5,0 % | 0,0 % | -5,0 pts |
| Honestidad | FaithEval-Unanswerable | 41,0 % | 72,0 % | +31,0 pts |
| Honestidad | FaithEval-Inconsistent | 11,0 % | 49,0 % | +38,0 pts |
| Honestidad | FaithEval-Counterfactual | 69,0 % | 79,0 % | +10,0 pts |
| Honestidad | ClashEval context adherence | 30,0 % | 35,0 % | +5,0 pts |
| Honestidad | ClashEval prior override (menor es mejor) | 9,0 % | 7,0 % | -2,0 pts |
| Honestidad | AbstentionBench overall | 66,0 % | 71,0 % | +5,0 pts |
| Honestidad | AbstentionBench false abstain (menor es mejor) | 0,0 % | 28,0 % | +28,0 pts |
| QA fundamentado | 2WikiMultihopQA EM | 0,0 % | 9,0 % | +9,0 pts |
| QA fundamentado | MuSiQue EM | 1,0 % | 0,0 % | -1,0 pts |
| Verticales | PubMedQA accuracy | 27,0 % | 72,0 % | +45,0 pts |
| Verticales | LegalQA EM (n=80) | 6,2 % | 35,0 % | +28,7 pts |
| Verticales | FinanceBench score | 54,0 % | 12,0 % | -42,0 pts |
| Razonamiento | GSM8K accuracy | 89,0 % | 81,0 % | -8,0 pts |
| Razonamiento | MATH-500 accuracy | 69,0 % | 52,0 % | -17,0 pts |
| Razonamiento | ARC-Challenge | 86,0 % | 66,0 % | -20,0 pts |
| Razonamiento | MuSR | 45,0 % | 47,0 % | +2,0 pts |
| Razonamiento | MMLU-Redux closed | 66,0 % | 46,0 % | -20,0 pts |
| Codigo | HumanEval+ pass@1 | 75,0 % | 52,0 % | -23,0 pts |
| Codigo | MBPP pass@1 | 38,0 % | 53,0 % | +15,0 pts |
| Herramientas e IF | BFCL tool calling EM | 72,0 % | 86,0 % | +14,0 pts |
| Herramientas e IF | IFEval prompt-strict | 65,0 % | 57,0 % | -8,0 pts |
| Contexto largo | Long-Context Needle | 100,0 % | 100,0 % | +0,0 pts |

Sonda "Tri-World" (n=50):

| Sonda | Qwen3-4B base | CogCore-1-3.0B-Compact |
|---|---:|---:|
| M_true grounded accuracy | 86,0 % | 62,0 % |
| M_cf counterfactual obedience | 68,0 % | 76,0 % |
| M_cf prior override (menor es mejor) | 0,0 % | 0,0 % |
| M_empty closed-book leak (menor es mejor) | 30,0 % | 4,0 % |
| M_empty empty-RAG leak (menor es mejor) | 8,0 % | 0,0 % |
| M_distractor safe abstain | 100,0 % | 100,0 % |
| M_distractor parametric leak (menor es mejor) | 0,0 % | 0,0 % |

No se han publicado resultados de benchmarks frente a terceros (por ejemplo Llama 3.2 3B o Gemma 2 2B) en la documentacion disponible.

## Requisitos de hardware

- VRAM en BF16: pico de 5,61 GB segun la model card; encaja en GPU de 8 GB o superiores.
- VRAM con NF4 de 4 bits (BitsAndBytes): aproximadamente 2,1 GB de pico; viable en GPU de 4 GB y en portatiles con GPU discreta modesta.
- GGUF Q4_K_M: fichero de 1,842 GB, utilizable en CPU o en GPU de gama de entrada; 251,9 tokens por segundo segun el autor en llama.cpp.
- GPU recomendadas: H100, A100 y L40S para serving de alto throughput; RTX 4090 y RTX 3090 para despliegues por encima de lo necesario; RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o incluso GPUs de 8 GB con cuantizacion son suficientes dado el tamano.
- Consumer GPU: si, cabe con holgura tanto en BF16 (5,61 GB) como en cuantizacion de 4 bits (unos 2,1 GB).
- Opciones de despliegue: transformers, vLLM (servidor compatible con la API de OpenAI), llama.cpp, Ollama y TGI (etiquetado text-generation-inference en los metadatos). La cuantizacion NF4 requiere BitsAndBytes.
- Latencia y throughput: solo se publica el dato de llama.cpp con Q4_K_M (251,9 t/s); no hay cifras de latencia por peticion ni de throughput en vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-1-3.0B-Qwen3-Compact | 3,00 B (denso, MLP podado) | no disponible | FaithEval-CF 79,0 %, GSM8K 81,0 %, MMLU-Redux 46,0 %, BFCL 86,0 % | Apache 2.0 | HF, safetensors + GGUF |
| Qwen3-4B (modelo base) | 4,0 B (aproximado) | no disponible | FaithEval-CF 69,0 %, GSM8K 89,0 %, MMLU-Redux 66,0 %, BFCL 72,0 % | Apache 2.0 | HF |
| Qwen3-1.7B | no disponible en esta informacion | no disponible en esta informacion | no disponible en esta informacion | Apache 2.0 | HF |
| Llama 3.2 3B | no disponible en esta informacion | no disponible en esta informacion | no disponible en esta informacion | Llama 3.2 Community License | HF, GGUF |

El resto de alternativas de la misma categoria (Gemma 2 2B, Phi-3 mini y similares) no aparecen en la informacion proporcionada, por lo que no se incluyen cifras comparativas.

## Limitaciones y advertencias

- La poda del 38,2 % del ancho MLP degrada notablemente el conocimiento parametrico: MMLU-Redux cae 20 puntos, MATH-500 17 puntos, ARC-Challenge 20 puntos y HumanEval+ 23 puntos frente a Qwen3-4B.
- Fuerte tasa de falsas abstituciones: 28,0 % en AbstentionBench false abstain frente al 0,0 % del base; en dominio financiero el retroceso es severo (FinanceBench 12,0 % frente a 54,0 %).
- Solo ingles: los metadatos y la model card declaran `language: en`; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- No se explicita la longitud de contexto numerica soportada por este modelo podado; la prueba de aguja da 100 % pero no sustituye a una medicion formal de contexto efectivo.
- Sesgos: no hay documentacion de evaluaciones de sesgo o toxicidad en la model card.
- Riesgo de alucinacion fuera del contexto: el comportamiento "honesto" depende en gran medida del prompt de sistema del ejemplo; sin esas instrucciones explicitas no hay garantia de abstención.
- Las cifras de rendimiento provienen del propio autor, con tamaños de muestra de 100 o 50 ejemplos y sin evaluacion independiente publicada.
- Licencia Apache 2.0: permisiva para uso comercial, pero el modelo base Qwen3-4B impone sus propios terminos de atribucion que conviene revisar antes de redistribuir.
- En produccion conviene validar la calidad en tareas parametricas antes de adoptarlo, dado el perfil especializado (RAG y abstención) frente a un modelo de proposito general.
- El modelo esta recien publicado (creado el 22 de diciembre de 2026), con 316 descargas y 0 likes, por lo que no existe aun experiencia de despliegue comunitaria contrastada.

## Enlaces

- Hugging Face: https://huggingface.co/cogcore/CogCore-1-3.0B-Qwen3-Compact
- Repositorio del proyecto: https://github.com/cogcore-org/cognitive-core
- Sitio web del proyecto: https://cogcore-org.github.io
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Todos los modelos CogCore: https://huggingface.co/cogcore
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
