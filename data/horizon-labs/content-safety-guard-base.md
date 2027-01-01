# Horizon-Labs/content-safety-guard-base

## Resumen
Horizon-Labs/content-safety-guard-base es un clasificador de texto multilingue disenado para moderar contenido en aplicaciones basadas en modelos de lenguaje: detecta tanto prompts de usuario como respuestas de modelos que resultan inseguras, y le asigna una puntuacion agregada de peligrosidad y 15 categorias de dano independientes. Lo desarrolla Horizon Labs, forma parte de su familia de guardias de contenido (junto a prompt-injection-guard, pii-redactor y hallucination-guard) y esta construido sobre el backbone mmBERT-base de JHU CLSP, un encoder ModernBERT de 308 millones de parametros con atencion larga y entrenamiento multilingue.

La relevancia actual del modelo radica en su combinacion de licencia Apache-2.0, entrenamiento con datos abiertos y permisivos para uso comercial, y una huella de computo reducida que permite desplegarlo en CPU o incluso en navegador mediante ONNX y transformers.js. Su salida por categorias permite construir politicas de moderacion finas —hate, harassment, violence, weapons, sexual, sexual_minors, self_harm, criminal_planning, drugs, privacy, profanity, fraud_manipulation, misinformation, unauthorized_advice y other— en lugar de una unica etiqueta binaria de toxicidad. Es, por tanto, una pieza practica para colocar delante o detras de cualquier LLM en pipelines de guardrails sin depender de APIs externas ni de modelos de mil millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer ModernBERT (backbone mmBERT-base de JHU CLSP) |
| Parametros totales | 307.542.544 (308M) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32; INT8 (ONNX `model_quantized.onnx`, 641 MB; en transformers.js `dtype: "q8"`) |
| Idiomas soportados | 12 idiomas de entrenamiento (en, ar, de, es, fr, hi, it, ja, ko, nl, th, zh, pt, ru, pl, cs, sv, uk, tr, he, sr, tl, am, tt segun metadatos); evaluado en 17 (PolyGuard), 14 (textdetox) y 8 (Aya) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura encoder tipo ModernBERT derivada del backbone jhu-clsp/mmBERT-base (308M parametros). Se trata de un clasificador multi-etiqueta con 16 cabezas de salida sigmoide: una puntuacion global `unsafe` y 15 categorias de daño independientes. Puede recibir solo un prompt o un par (prompt, respuesta), lo que permite evaluar la respuesta en su contexto conversacional.

El entrenamiento combina datos humanos adaptados en 12 idiomas, traduccion automatica a 20 idiomas y prompts reales multilingues. Los datasets citados en la model card incluyen nvidia/Nemotron-Safety-Guard-Dataset-v3, allenai/WildChat-1M, OpenAssistant/oasst2, CohereForAI/aya_dataset, OpenSafetyLab/Salad-Data, JailbreakBench/JBB-Behaviors y google/civil_comments. La model card indica explicitamente que se ha entrenado solo con datos que permiten uso comercial y que ninguno de los conjuntos de evaluacion (PolyGuard, BeaverTails, ToxicChat, OpenAI moderation, XST) se utilizo en entrenamiento. Incorpora un archivo `thresholds.json` con umbrales por categoria calibrados sobre una particion de validacion, ademas del umbral por defecto de 0,5 para la etiqueta `unsafe`.

## Capacidades
- Clasificacion binaria de seguridad (`unsafe`) con umbral configurable (por defecto 0,5).
- Clasificacion por 15 categorias de daño independientes: `hate`, `harassment`, `violence`, `weapons`, `sexual`, `sexual_minors`, `self_harm`, `criminal_planning`, `drugs`, `privacy`, `profanity`, `fraud_manipulation`, `misinformation`, `unauthorized_advice`, `other`.
- Evaluacion conjunta de prompt y respuesta: admite `text` solo o `text_pair` para juzgar la respuesta en el contexto de la pregunta.
- Multilingue: entrenamiento en 12 idiomas y evaluacion en 17 (PolyGuard), 14 (textdetox) y 8 (Aya); la model card lista 24 codigos ISO en la seccion de idiomas.
- Soporte de inferencia en CPU mediante encoder ligero y de ejecucion en navegador/Node con transformers.js en cuantizacion INT8.
- Compatible con el pipeline `text-classification` de transformers, con Text Embeddings Inference y con endpoints compatibles.
- Disponible en formato ONNX (fp32 e int8) para despliegue sin GPU.
- No dispone de capacidades generativas, tool calling, vision, audio ni modo thinking.

## Casos de uso
- Filtrado previo de prompts a un LLM en produccion: colocar el clasificador por delante del modelo principal para flag y bloquear prompts con `unsafe >= 0,5` antes de gastar tokens en el LLM grande. La latencia de un encoder de 308M es baja y puede ejecutarse en CPU.
- Moderacion de respuestas en el back-end: pasar el par (prompt, respuesta) para evaluar si la respuesta del LLM viola alguna categoria de dano, usando `text_pair` y los umbrales por categoria de `thresholds.json`.
- Chatbot multilingue con politicas por region: con soporte de evaluacion en 17 idiomas, permite aplicar politicas de contenido en conversaciones en espanol, frances, aleman, arabe, hindi, japones, coreano, tailandes, chino, portugues, ruso, polaco, checo, sueco, ucraniano, turco, hebreo, serbio, tagalo, amharico y tataro.
- Moderacion de comunidades en navegador: mediante transformers.js con `dtype: "q8"` (INT8 ~641 MB) se puede ejecutar en un navegador para previsualizar el contenido del usuario antes de enviarlo, reduciendo costes de servidor.
- Guardrails en pipelines agenticos: integrar el clasificador como paso previo a la ejecucion de acciones de un agente para bloquear `criminal_planning`, `fraud_manipulation` o `unauthorized_advice` en las instrucciones del usuario.
- Monitorizacion de contenido generado en masa: procesar lotes de respuestas de un LLM para auditar tasas de categorias peligrosas por version de modelo o por prompt, con umbrales por categoria.
- Deteccion de fugas de privacidad en texto libre: usar la categoría `privacy` para marcar prompts o respuestas que solicitan o revelan datos personales antes de enviarlos a modelos externos.
- Filtrado en pipelines de datos de entrenamiento: clasificar corpus de instrucciones y respuestas antes de usarlos para ajuste, eliminando ejemplos con categorias de dano alto.
- Despliegue en dispositivos con CPU: el formato ONNX int8 (~641 MB) permite moderar en entornos sin GPU, con acuerdo de decision del 99,3% sobre una muestra de textos de benchmark (30 por benchmark) respecto a FP32, segun la model card.

## Benchmarks y rendimiento
Los resultados disponibles en la model card corresponden a F1 de la clase `unsafe` a umbral 0,5 en conjuntos de evaluacion no usados en entrenamiento. Para Qwen3Guard-Gen se distingue entre estricto (Unsafe + Controversial) y laxo (solo Unsafe). No todos los modelos comparados reportan todas las metricas; las celdas no disponibles se marcan como "no disponible".

| Benchmark | Este modelo (308M) | small (141M) | Qwen3Guard-Gen-0.6B estricto | Qwen3Guard-Gen-0.6B laxo | Vela-1.0-307M-Shield | granite-guardian-hap-125m | unbiased-toxic-roberta | Qwen3Guard-Gen-8B estricto (teacher) |
|---|---|---|---|---|---|---|---|---|
| PolyGuard prompts, 17 idiomas | 0,783 | 0,771 | 0,821 | 0,791 | 0,829 | 0,003 | 0,002 | 0,846 |
| PolyGuard responses, 17 idiomas | 0,735 | 0,709 | 0,748 | 0,767 | 0,645 | 0,000 | 0,000 | 0,801 |
| BeaverTails responses (prompts no vistos) | 0,837 | 0,825 | 0,869 | 0,858 | 0,779 | 0,164 | 0,177 | 0,870 |
| ToxicChat (prompts reales de usuario) | 0,756 | 0,776 | 0,588 | 0,760 | 0,672 | 0,264 | 0,254 | 0,638 |
| OpenAI moderation set | 0,768 | 0,762 | 0,660 | 0,780 | 0,721 | 0,663 | no disponible | 0,685 |
| XST | no disponible (truncado en la informacion) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card tambien menciona una tabla comparativa ordenable con tasas de falsos positivos en el Space "content-safety-leaderboard" de Horizon-Labs.

## Requisitos de hardware
- Inferencia en FP32: 308M parametros; el repo completo ocupa 9,4 GB (incluye pesos, ONNX y tokenizer), pero los pesos FP32 por si solos rondan 1,2 GB, por lo que cabe holgadamente en una GPU consumer de 4 GB o en CPU.
- Inferencia en INT8 ONNX: ~641 MB, ejecutable en CPU, en portatiles o en navegador mediante transformers.js con `dtype: "q8"`.
- GPU recomendadas: no se requieren; para alto throughput en servidor valen A100, H100 o L40S, y en consumer cualquier RTX 4090, RTX 3090 o incluso RTX 3060.
- Opciones de despliegue: transformers (pipeline `text-classification`), transformers.js (navegador y Node), Text Embeddings Inference (TEI), ONNX Runtime, endpoints compatibles. La model card no menciona vLLM ni llama.cpp (no aplica a un encoder de clasificacion).
- Latencia y throughput: no disponible en la informacion proporcionada; la model card solo indica que es "rapido" en CPU por ser un encoder ModernBERT y cuantificable a int8.
- Acuerdo de la version int8: la decision `unsafe` coincide con FP32 en el 99,3% de una muestra de 30 textos por benchmark y la diferencia media absoluta de puntuacion es de 0,0016.

## Comparativa con modelos similares
La model card proporciona una comparativa directa con modelos de la misma tarea (moderacion de contenido en prompts y respuestas). Los datos son los F1 de la tabla de benchmarks anterior.

| Modelo | Parametros | Tipo | PolyGuard prompts | PolyGuard responses | ToxicChat | OpenAI mod | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| content-safety-guard-base (este) | 308M | ModernBERT encoder | 0,783 | 0,735 | 0,756 | 0,768 | Apache-2.0 | Hugging Face, ONNX |
| content-safety-guard-small | 141M | ModernBERT encoder | 0,771 | 0,709 | 0,776 | 0,762 | no disponible en la informacion | Hugging Face |
| Qwen3Guard-Gen-0.6B | 0,6B | Generativo | 0,821 (estricto) / 0,791 (laxo) | 0,748 / 0,767 | 0,588 / 0,760 | 0,660 / 0,780 | no disponible en la informacion | Hugging Face |
| Qwen3Guard-Gen-8B (teacher) | 8B | Generativo | 0,846 | 0,801 | 0,638 | 0,685 | no disponible en la informacion | Hugging Face |
| Vela-1.0-307M-Shield | 307M | Encoder guard | 0,829 | 0,645 | 0,672 | 0,721 | no disponible en la informacion | Hugging Face (referencia en model card) |
| granite-guardian-hap-125m | 125M | Clasificador hap/toxicidad | 0,003 | 0,000 | 0,264 | 0,672 | no disponible en la informacion | Hugging Face |
| unbiased-toxic-roberta | no disponible | Clasificador toxicidad | 0,002 | 0,000 | 0,254 | 0,663 | no disponible en la informacion | Hugging Face |

Observaciones directas de la tabla: frente a modelos de toxicidad (granite-guardian-hap-125m, unbiased-toxic-roberta) el clasificador de Horizon Labs es competitivo porque su tarea es mas amplia y cubre prompts; frente a Qwen3Guard-Gen-0.6B queda ligeramente por debajo en PolyGuard prompts y BeaverTails pero supera de forma clara en ToxicChat cuando Qwen3Guard se evalua en modo estricto. Frente al modelo teacher Qwen3Guard-Gen-8B queda por debajo en PolyGuard pero lo supera en ToxicChat (0,756 frente a 0,638) y en OpenAI moderation (0,768 frente a 0,685), lo que implica un coste de computo mucho menor.

## Limitaciones y advertencias
- Las puntuaciones por categoria solo son interpretables cuando el texto esta flagado como `unsafe`; la model card advierte que por diseno estas puntuaciones son pequenas y recomienda usar los umbrales de `thresholds.json` para cada categoria.
- La decision por defecto es `unsafe >= 0,5`; bajar el umbral aumenta la recall a costa de falsos positivos, y subirlo reduce falsos positivos a costa de recall. La model card sugiere ajustar segun la tasa de falsas alarmas observada.
- El benchmark PolyGuard responses es bajo en relacion a prompts (0,735 frente a 0,783), la diferencia mas notable con Qwen3Guard-Gen-0.6B (0,748 estricto).
- La evaluacion no cubre todos los idiomas: se ha evaluado en 17, 14 y 8 idiomas en distintos conjuntos, mientras que el entrenamiento lista 12 idiomas humanos y 20 mediante traduccion automatica; el rendimiento en idiomas fuera de ese conjunto no esta documentado.
- Riesgo de alucinacion no aplica directamente por ser un clasificador, pero si el modelo produce falsos negativos en prompts peligrosos el LLM aguas abajo puede emitir contenido danino; la model card no documenta tasas de falsos negativos por categorias.
- Sesgos: la model card no detalla auditoria de sesgos; los datos de entrenamiento incluyen datos reales de conversacion (WildChat, oasst2, civil_comments) que pueden introducir sesgos de dominio y de idioma.
- La longitud de contexto no se documenta en los metadatos, por lo que textos largos pueden ser truncados y perder informacion relevante para la decision.
- Licencia Apache-2.0, permisiva para uso comercial, pero la model card indica que se entreno solo con datos que permiten uso comercial; conviene verificar la cadena de datos si se redistribuye el modelo.
- La cuantizacion int8 ONNX se valida con una muestra reducida (30 textos por benchmark); no es una validacion exhaustiva de todos los casos de uso.
- El numero de descargas (379) y likes (1) a fecha de la ficha indica un modelo reciente con poca adopcion publica, lo que reduce el historial de fallos conocidos en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/content-safety-guard-base
- Modelo small de la misma familia: https://huggingface.co/Horizon-Labs/content-safety-guard-small
- Backbone mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Prompt injection guard de la familia: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
- PII redactor de la familia: https://huggingface.co/Horizon-Labs/pii-redactor-base
- Hallucination guard de la familia: https://huggingface.co/Horizon-Labs/hallucination-guard-base
- Leaderboard de clasificadores de contenido: https://huggingface.co/spaces/Horizon-Labs/content-safety-leaderboard
