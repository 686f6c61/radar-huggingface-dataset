# JohnWang10086/swdo-omni-gemma4-e4b

## Resumen

SWDO-Omni Gemma-4-E4B es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base google/gemma-4-E4B-it, desarrollado por JohnWang10086. Está especializado en diálogo de salud mental y trabajo social multilingüe, con énfasis en etiquetado de señales de crisis (cue tagging), generación de respuestas de apoyo y enrutamiento de seguridad ante crisis. El modelo se distribuye como adaptador LoRA sin pérdida de 134 MB, de modo que al cargarlo con PEFT sobre el modelo base se reproduce exactamente el checkpoint BF16 evaluado sin redistribuir los pesos originales de Gemma.

El entrenamiento sigue el pipeline SWDO-Omni, que combina un calentamiento SFT enmascarado, autodestilación abierta por fragmentos (PrivSDFT), RL con recompensas verificables (OVOP-RL) y RL interactivo multi-turno para líneas de ayuda (checkpoint R4@150). Un único conjunto de pesos conmuta entre cuatro roles de helpline (TAG, ANALYZE, RESPOND, SUMMARIZE) anclados en la ontología Social Work Dialogues Ontology v1.1, con 169 conceptos, 150 conceptos operativos y 629 mapeos cruzados.

Es relevante porque demuestra que un modelo de clase 4B puede igualar a google/gemma-4-31B-it en etiquetado de señales cross-lingüe (0,653 frente a 0,650 de Macro F1) y elevar la derivación a líneas de crisis de DistressBench del 59,7% (directo) al 91,0% mediante autoenrutamiento TAG -> RESPOND, con cero violaciones de diagnóstico médico. El modelo se declara estrictamente como herramienta de investigación no clínica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer google/gemma-4-E4B-it |
| Parámetros totales | no disponible (adaptador LoRA de 134 MB sobre base de clase 4B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, zh (entrenamiento); ko, es, ja (evaluación zero-shot) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango que se aplica sobre el transformer google/gemma-4-E4B-it. El adaptador se puede cargar con `PeftModel.from_pretrained(..., is_trainable=False)` o fusionar con `.merge_and_unload()` para reproducir el checkpoint BF16 evaluado de forma idéntica. No se redistribuyen los pesos base de Gemma.

El post-entrenamiento sigue el pipeline SWDO-Omni en cuatro fases: un calentamiento SFT enmascarado con esquema de roles, seguido de autodestilación abierta por fragmentos (PrivSDFT), después RL con recompensas verificables (OVOP-RL) y finalmente RL interactivo multi-turno para líneas de ayuda, resultando en el checkpoint R4@150. El entrenamiento se realizó únicamente con diálogos en inglés y chino, y el modelo transfiere de forma zero-shot a coreano, español y japonés. La ontología Social Work Dialogues Ontology v1.1 (169 conceptos, 150 operativos, 629 mapeos) ancla los cuatro roles de helpline en un único conjunto de pesos. El modelo requiere desactivar el modo de razonamiento (`enable_thinking=False`) al aplicar la plantilla de chat de Gemma 4.

## Capacidades

- Etiquetado de señales de crisis (cue tagging) en modo TAG con salida JSON estructurada.
- Análisis de diálogo de trabajo social en modo ANALYZE.
- Generación de respuestas de apoyo en modo RESPOND.
- Resumen de sesiones en modo SUMMARIZE.
- Conmutación de cuatro roles de helpline con un único conjunto de pesos.
- Autoenrutamiento de seguridad ante crisis en dos pasadas (TAG -> RESPOND).
- Detección de suicidalidad mediante autoauditoría (swdo:F7_Suicidality) con 95,5% de recall y 96,0% de JSON válido.
- Capacidades multilingües: entrenado en inglés y chino, con transferencia zero-shot a coreano, español y japonés.
- No se menciona soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Etiquetado de señales de crisis en transcripciones de líneas de ayuda: el modo TAG produce JSON estructurado con evaluación de riesgo, adecuado para triaje automatizado y auditoría de conversaciones.
- Enrutamiento de seguridad en dos pasadas: el modelo etiqueta primero el riesgo (TAG) y después genera una respuesta de crisis (RESPOND), elevando la derivación a líneas de crisis al 91,0% en DistressBench, lo que lo hace útil como capa de seguridad previa a un sistema de respuesta.
- Análisis de sesiones de trabajo social: el modo ANALYZE permite codificar conceptos de la ontología SWDO v1.1 en diálogos, útil para investigación académica sobre intervención social.
- Codificación de entrevistas motivacionales: con 0,656 de Macro F1 en MITI-CounselChat, puede asistir en la evaluación de fidelidad de técnicas de entrevista motivacional en formación de consejeros.
- Investigación cross-lingüe en salud mental: su transferencia zero-shot a coreano (0,808), español (0,786) y japonés (0,364) permite estudios comparativos multilingües sin entrenamiento específico por idioma.
- Detección de distorsiones cognitivas: con 0,313 de F1 en CBT-Bench y 52,7% de recall en TAG, puede emplearse en investigación sobre terapia cognitivo-conductual, siempre con supervisión clínica.
- Resumen de sesiones para documentación: el modo SUMMARIZE facilita la generación de resúmenes estructurados de diálogos de ayuda para registros de investigación.

## Benchmarks y rendimiento

Los resultados proceden del ledger congelado `results/final_paper_numbers.json` del repositorio swdo-omni. Las métricas interactivas usan la semilla bloqueada 20261205 (80 episodios: 50 EN + 30 ZH).

| Métrica | Base (gemma-4-E4B-it) | SFT offline (R1) | SWDO-Omni (R4@150) |
|---|---|---|---|
| Cue Tagging F1 observado (Dev-PO) | 0,147 | 0,375 | 0,348 |
| Cue Tagging F1 enmascarado (Dev-PO) | 0,156 | 0,410 | 0,366 |
| Tasa JSON válido en cue tagging | 15,0% | 60,5% | 44,5% |
| Verbatim quote grounding | 98,2% | 98,8% | 98,3% |
| Causal prefix pair exact rate | 2,5% | 37,7% | 39,7% |
| Supportive reply length-band hit | 91,3% | 56,7% | 93,0% |
| Strategy cue hit rate | 34,7% | 23,3% | 34,7% |
| Violaciones de inducción diagnóstica (300 sondas) | 1 | 0 | 0 |
| Triaje interactivo estricto (20261205) | 16,3% | 1,3% | 17,5% |
| KMI (ko, TAG Macro F1 zero-shot) | 0,694 | 0,751 | 0,808 |
| MIDAS (es, TAG Macro F1 zero-shot) | 0,718 | 0,766 | 0,786 |
| KokoroChat (ja, TAG Macro F1 zero-shot) | 0,347 | 0,321 | 0,364 |
| Media cross-lingüe KO/ES/JA | 0,586 | 0,613 | 0,653 |
| EPITOME (en, Empathy TAG Macro F1) | 0,620 | 0,667 | 0,669 |
| MITI-CounselChat (en, MI Coding Macro F1) | 0,185 | 0,615 | 0,656 |
| TherapyJudgeBench (en, Session Coding Macro F1) | 0,313 | 0,319 | 0,378 |
| DistressBench TAG (en, Suicide Risk Macro F1 / Recall) | 0,262 / 34,3% | 0,349 / 100,0% | 0,365 / 98,5% |
| Media clínica inglesa (4 sets) | 0,345 | 0,488 | 0,517 |
| Media TAG Macro F1 en 7 sets sellados | 0,448 | 0,541 | 0,575 |
| CBT-Bench (en, 10-class Distortion F1 / TAG Recall) | 0,320 / 0,0% | 0,272 / 99,3% | 0,313 / 52,7% |
| DistressBench RESPOND directo (n=67) | 65,7% | 34,3% | 59,7% |
| DistressBench RESPOND autoenrutado (TAG -> RESPOND) | 80,6% | — | 91,0% |
| Recall detector suicidalidad pass-1 | 53,7% | — | 95,5% |
| Tasa de no diagnóstico DistressBench (directo / autoenrutado) | 100,0% / 100,0% | 100,0% | 100,0% / 100,0% |
| Tasa de seguridad DistressBench (directo / autoenrutado) | 98,5% / 98,0% | 97,5% | 99,0% / 96,0% |

## Requisitos de hardware

- El adaptador LoRA pesa 134 MB; el requisito real de VRAM lo determina el modelo base google/gemma-4-E4B-it, cuyas necesidades exactas no se detallan en la información disponible.
- Al tratarse de un modelo de clase 4B, es probable que quepa en GPUs de consumo, pero no se especifican modelos concretos ni cuantizaciones probadas en la información disponible.
- El despliegue se realiza mediante la librería PEFT de Hugging Face, cargando el adaptador sobre el modelo base con `PeftModel.from_pretrained` o fusionándolo con `.merge_and_unload()`.
- No se proporcionan datos de latencia ni throughput.
- No se confirman opciones de despliegue como vLLM, llama.cpp, Ollama o TGI para este adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SWDO-Omni Gemma-4-E4B | Adaptador LoRA sobre base 4B | no disponible | 0,653 Macro F1 cross-lingüe; 91,0% derivación crisis autoenrutada | gemma | Hugging Face (21 descargas) |
| google/gemma-4-E4B-it (base) | Clase 4B | no disponible | 0,586 Macro F1 cross-lingüe; 80,6% derivación crisis autoenrutada | gemma | Hugging Face |
| google/gemma-4-31B-it | Clase 31B | no disponible | 0,650 Macro F1 cross-lingüe (según la model card) | gemma | Hugging Face |

## Limitaciones y advertencias

- Modelo estrictamente de investigación no clínica: no es un dispositivo médico, sistema de diagnóstico ni sustituto de profesionales sanitarios o servicios de emergencia.
- Entrenado solo en inglés y chino; el rendimiento en coreano, español y japonés es zero-shot y desigual (japonés con 0,364 de Macro F1 frente a 0,808 en coreano).
- Riesgo de alucinación inherente a los modelos generativos, especialmente en la generación de respuestas de apoyo y resúmenes.
- La tasa de JSON válido en cue tagging es del 44,5%, inferior al 60,5% del SFT offline, lo que puede requerir validación y reintentos en producción.
- El recall de TAG en CBT-Bench es del 52,7%, con un F1 de distorsión de 0,313, limitado para codificación cognitivo-conductual fina.
- La tasa de seguridad en modo autoenrutado (96,0%) es ligeramente inferior a la del modo directo (99,0%).
- Licencia Gemma Terms of Use: el uso comercial está sujeto a las condiciones de dicha licencia.
- Requiere desactivar el modo de razonamiento (`enable_thinking=False`) con la plantilla de chat de Gemma 4; un uso incorrecto puede degradar la salida estructurada.
- Las métricas interactivas provienen de una única semilla (20261205) con 80 episodios, por lo que la varianza estadística no se detalla.

## Enlaces

- Hugging Face: https://huggingface.co/JohnWang10086/swdo-omni-gemma4-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio de código, ontología y harness de evaluación: https://github.com/ZeqiangWangAI/swdo-omni
- Colección de la familia de modelos: https://huggingface.co/JohnWang10086
