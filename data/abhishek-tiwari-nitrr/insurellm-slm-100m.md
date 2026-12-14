# abhishek-tiwari-nitrr/insurellm-slm-100m

## Resumen

insurellm-slm-100m es un modelo de lenguaje de aproximadamente 100 millones de parametros con arquitectura Llama, entrenado desde cero por el autor abhishek-tiwari-nitrr. Su proposito es responder preguntas sobre seguros en India y otros paises (principalmente Estados Unidos) a partir de extractos recuperados de documentos oficiales, siguiendo un patron de generacion aumentada por recuperacion (RAG) con citacion explicita de las fuentes. El modelo esta pensado como pieza de un sistema mayor en el que un recuperador selecciona fragmentos de polizas, circulares regulatorias y guias gubernamentales, y el modelo redacta la respuesta citando el numero de extracto.

El entrenamiento sigue tres fases: preentrenamiento general en ingles sobre FineWeb-Edu, preentrenamiento continuado sobre un corpus de documentos de seguros (palabras de polizas de IRDAI, formularios del programa federal de inundaciones de EE. UU., guias de Medicare, etc.) y ajuste por instrucciones con pares sinteticos generados por un modelo docente de mayor tamano. El autor lo describe explicitamente como un modelo educativo y "mucho mas debil que un modelo abierto afinado", lo que sitúa sus expectativas de uso muy por debajo de la produccion.

Su relevancia es la de un ejemplo compacto y reproducible de un pipeline RAG verticalizado en un dominio regulado: demuestra como un modelo de 100M puede aprender a citar fuentes y a rechazar responder cuando el contexto es insuficiente, a costa de una calidad general muy limitada. No es un modelo de proposito general ni un sustituto de un LLM grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (decoder-only) |
| Parametros totales | 100.092.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only con el esquema Llama (atención causal estandar, sin innovaciones documentadas como atencion lineal o decodificacion especulativa). El modelo se entrena desde cero, no es un afinado de un modelo existente. La fase de preentrenamiento general usa FineWeb-Edu (licencia ODC-By) en ingles; la fase de preentrenamiento continuado emplea un corpus de 18 documentos de seguros: polizas de salud, hogar, viaje, vida y pension de aseguradoras indias (Tata AIG, HDFC ERGO, New India, IFFCO-Tokio, Bajaj Allianz, Go Digit, Canara HSBC), la circular maestra de salud de IRDAI de 2024, y documentos estadounidenses como las disposiciones basicas del seguro agricola, el formulario SFIP de inundacion, el folleto FEHB de BCBS y la guia "Medicare and You".

El ajuste por instrucciones se realiza con pares pregunta-respuesta sinteticos generados por un LLM docente a partir de las paginas de entrenamiento. Cada par se convierte en ejemplos RAG con extractos distractores, ejemplos de rechazo (respuesta `INSUFFICIENT_CONTEXT`) y ejemplos de libro cerrado. No se documenta el numero de tokens de entrenamiento ni el uso de RLHF o DPO; el ajuste parece ser exclusivamente supervisado (SFT). El pipeline de entrenamiento se denomina InsureLLM.

## Capacidades

- Generacion de texto en ingles con respuesta extractiva y citacion de fuentes entre corchetes (por ejemplo, `[2]`).
- Respuesta condicionada a contexto recuperado: solo responde a partir de los extractos numerados que recibe en el turno de usuario.
- Mecanismo de rechazo: devuelve exactamente `INSUFFICIENT_CONTEXT` cuando los extractos no contienen la respuesta.
- Copia literal de importes, plazos y condiciones tal como aparecen en el documento fuente.
- Formato de chat especifico (system prompt fijo y layout de extractos numerados) exigido por el modelo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles; no se documenta soporte de hindi ni de otras lenguas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistente interno de atencion al cliente en aseguradoras: el recuperador extrae los fragmentos relevantes de la poliza del cliente y el modelo redacta una respuesta citando el extracto, lo que permite al agente verificar la fuente antes de enviarla.
- Consulta de palabras de poliza para equipos de operaciones: dado un conjunto de extractos de una poliza concreta, el modelo responde sobre coberturas, exclusiones y plazos copiando literalmente las condiciones, lo que reduce el riesgo de parafrasear mal un importe.
- Soporte a la cumplimentacion de siniestros: el modelo responde a preguntas sobre documentacion exigida o plazos de notificacion a partir de los formularios oficiales recuperados, con cita del apartado correspondiente.
- Demo educativa de RAG verticalizado: sirve para ilustrar en cursos y talleres como se entrena un modelo pequeno para citar fuentes y rechazar preguntas sin contexto, con un coste de inferencia minimo.
- Clasificacion y enrutado de consultas regulatorias: combinado con un recuperador de circulares IRDAI, permite obtener respuestas cortas y citadas que un humano escala al area legal.
- Prototipado rapido en entornos con recursos limitados: al caber en CPU o en una GPU de consumo, permite montar un pipeline completo de RAG sobre seguros en un portatil antes de invertir en un modelo mayor.
- Generacion de borradores de respuestas para comparativas de polizas de inundacion o Medicare en EE. UU., siempre con revision humana y contraste con el documento original.

## Benchmarks y rendimiento

El autor solo publica una prueba de humo sobre un conjunto propio de QA (`data/eval.jsonl`), que no constituye un benchmark estandar:

| Metrica | Valor |
|---|---|
| QA keyword recall, RAG | 0.16 |
| QA keyword recall, libro cerrado | 0.03 |
| Perplejidad, insurance_val | 16.392 |
| Perplejidad, general_val | 35.610 |
| Bits per byte, insurance_val | 0.870 |
| Bits per byte, general_val | 1.137 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 0,2 GB de pesos (100M parametros), mas overhead de activaciones y cache KV; en la practica cabe holgadamente en cualquier GPU con 2 GB o mas.
- En cuantizacion de 8 bits o 4 bits (si se generan pesos GGUF con herramientas externas): menos de 0,1 GB, ejecutable en CPU.
- GPU recomendadas: cualquier GPU moderna; una RTX 3060, RTX 4090 o incluso una iGPU reciente es suficiente. Para lotes grandes, A100 o H100 no aportan ventaja significativa por el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente todas las disponibles desde 2018.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (tag `text-generation-inference` en el Hub) y endpoints compatibles. No se documentan pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera decodificacion en decenas o cientos de tokens por segundo en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| insurellm-slm-100m | 100M | no disponible | RAG verticalizado en seguros (India/EE. UU.) | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135M | 8K (segun model card publica) | Proposito general, ingles | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 494M | 32K (segun model card publica) | Proposito general, multilingue | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1.1B | 2K (segun model card publica) | Proposito general, ingles | Apache 2.0 | Hugging Face |

Los datos de contexto de los modelos comparables provienen de sus model cards publicas y pueden variar; no se dispone de comparacion de rendimiento directa entre insurellm-slm-100m y estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es asesoramiento legal, financiero ni medico; el propio autor lo advierte. Las condiciones de las polizas cambian entre aseguradoras y con el tiempo.
- Entrenado sobre un conjunto pequeno de documentos en ingles, mayoritariamente de India y Estados Unidos; la cobertura de otros mercados es practicamente nula.
- Sin extractos recuperados, el modelo puede afirmar importes o condiciones de forma incorrecta y con seguridad aparente (el recall en libro cerrado es de 0,03).
- El recall con RAG es de 0,16 en el conjunto de evaluacion del autor: la calidad es baja incluso en su dominio objetivo.
- Requiere un formato de prompt muy especifico (system prompt y layout de extractos numerados); desviarse de el degrada la calidad de forma notable.
- Solo ingles; no se documenta soporte de hindi ni de otras lenguas oficiales de India.
- Licencia Apache 2.0, que permite uso comercial, pero el autor lo describe como modelo educativo y no recomienda su uso en produccion sin validacion.
- Riesgo de alucinacion en cifras y plazos si el recuperador aporta extractos irrelevantes o incompletos.
- No se documentan sesgos especificos, pero el corpus se limita a documentos regulatorios y de aseguradoras de dos paises.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhishek-tiwari-nitrr/insurellm-slm-100m
- Dataset de preentrenamiento general FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Circular maestra de salud IRDAI 2024: https://mail.caalley.com/irda24/Master_Circular_on_Health_Insurance_Business_29052024.pdf
- Palabras de poliza Arogya Sanjeevani (Tata AIG, IRDAI): https://irdai.gov.in/documents/37343/931203/TATHLIP20169V011920_2019-2020.pdf/781650ee-0724-3cf2-9a4d-2077b0e4ac99?version=1.1&t=1668577106501&download=true
- Palabras de poliza Bharat Griha Raksha (HDFC ERGO, IRDAI): https://irdai.gov.in/documents/37343/993134/IRDAN125RP0003V01202021_GEN3978.pdf/0e292726-baf4-70e5-c9f7-66becc7169dd?version=1.1&t=1668233842502&download=true
- Guia "Medicare and You" (CMS): https://www.medicare.gov/publications/10050-Medicare-and-You.pdf
- Formulario SFIP de inundacion, parte 61 apendice A1 (govinfo): https://www.govinfo.gov/content/pkg/CFR-2024-title44-vol1/pdf/CFR-2024-title44-vol1-part61-appA1.pdf
- Disposiciones basicas del seguro agricola (CFR titulo 7): https://www.govinfo.gov/content/pkg/CFR-2024-title7-vol6/pdf/CFR-2024-title7-vol6-sec457-8.pdf
