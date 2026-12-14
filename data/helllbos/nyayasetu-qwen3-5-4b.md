# Helllbos/nyayasetu-qwen3.5-4b

## Resumen

NyayaSetu es un adaptador LoRA sobre el modelo multimodal Qwen3.5-4B, desarrollado por Helllbos en el marco de la Adaptive Intelligence Challenge de Adaption. Su propósito es asistir a ciudadanos indios en la identificación de esquemas gubernamentales de ayuda social a los que pueden optar, los documentos necesarios y el procedimiento de solicitud, en inglés, hindi y tamil. Además, deriva consultas de carácter legal (disputas, fraudes, esquemas falsos) a un abogado o a la District Legal Services Authority en lugar de emitir asesoramiento jurídico vinculante.

El modelo no es un modelo base entrenado desde cero, sino un adaptador PEFT de tipo LoRA que se fusiona con Qwen3.5-4B, un transformer multimodal de 4.000 millones de parámetros. El adaptador ocupa 0,1 GB en el repositorio. La propuesta diferencial es su formato de salida estructurado: cada respuesta termina con dos líneas legibles por máquina (`VERDICT` y `SCHEME`) que permiten integrar el modelo en flujos automatizados de atención al ciudadano sin post-procesado complejo.

Es relevante ahora porque demuestra un patrón de especialización vertical sobre modelos abiertos de tamaño medio, con licencia Apache 2.0 y capacidad de ejecución en hardware de consumo (unos 9 GB en bf16, cabe en T4 o P100). El autor reporta mejoras medibles frente al modelo base en las cuatro métricas que define, especialmente en la tasa de derivación segura (+12 puntos en todos los idiomas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text) Qwen3.5-4B con adaptador LoRA (PEFT) |
| Parametros totales | 4.000 millones (modelo base); adaptador LoRA de 0,1 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor indica bf16 para inferencia) |
| Idiomas soportados | Inglés (en), hindi (hi), tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3.5-4B, un modelo multimodal de la familia Qwen3.5 que combina un codificador visual con un transformer de lenguaje. Según la model card, el adaptador fue entrenado sobre el modelo completo image-text, por lo que los nombres de pesos (`model.language_model.*`) solo coinciden al cargar el base con `AutoModelForImageTextToText`. Se fusiona con `merge_and_unload()` para inferencia.

El entrenamiento se realizó íntegramente en la plataforma Adaption, usando sus herramientas Adaptive Data (Forge, Blueprint, Expand, Invent a Dataset), AutoScientist y Visualize. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El conjunto de evaluación es un test held-out propio de 309 preguntas (103 por idioma) sobre elegibilidad de esquemas gubernamentales. La innovación principal es el formato de salida forzado con dos líneas finales (`VERDICT` y `SCHEME`) y el diseño de la evaluación en torno a cuatro métricas específicas del dominio.

## Capacidades

- Generación de texto conversacional en inglés, hindi y tamil sobre esquemas gubernamentales indios y derechos del ciudadano.
- Clasificación de elegibilidad con veredicto estructurado (`eligible`, `not_eligible`, `refer`).
- Citación del esquema concreto aplicable mediante la línea `SCHEME`.
- Derivación segura a abogado o District Legal Services Authority en disputas, fraudes y esquemas falsos.
- Cumplimiento de formato: emisión consistente de las dos líneas finales legibles por máquina.
- Capacidad multimodal heredada del base Qwen3.5-4B (image-text), aunque no se documenta su uso específico en este adaptador.
- Modo thinking desactivable mediante `enable_thinking=False` en la plantilla de chat.
- No se documenta soporte explícito de tool calling ni de razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Atención al ciudadano en mostradores públicos: el modelo responde en el idioma del usuario (en, hi, ta) sobre qué esquemas le corresponden y qué documentos necesita, con la línea `VERDICT` permitiendo enrutar automáticamente al siguiente paso del trámite.
- Chatbot de helpdesk para ONG y legal aid clinics: la tasa de derivación segura del 76 % permite filtrar consultas que requieren intervención humana (disputas, fraudes) antes de que lleguen a un abogado.
- Detección de intentos de fraude: ante preguntas sobre OTP o esquemas falsos, el modelo deriva en lugar de decidir, reduciendo el riesgo de respuestas peligrosas en un dominio sensible.
- Integración en dashboards de elegibilidad: las líneas `VERDICT` y `SCHEME` se parsean directamente para poblar bases de datos de casos y medir qué esquemas se consultan más.
- Despliegue en hardware modesto: con unos 9 GB en bf16 cabe en una T4 o P100 de Kaggle o Colab, lo que permite prototipar y desplegar en entornos con presupuesto limitado.
- Soporte multilingüe en zonas rurales: el rendimiento en hindi es el más sólido tras el ajuste (61,5 % de precisión de elegibilidad), adecuado para asistentes de primera línea en ese idioma.
- Base para especialización vertical: al ser un adaptador LoRA Apache 2.0 sobre un base abierto, sirve como plantilla para replicar el patrón en otros dominios administrativos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el test held-out NyayaSetu (n = 309; 103 por idioma), decodificación greedy, thinking desactivado, en Kaggle T4. No verificados de forma independiente.

| Métrica | Base Qwen3.5-4B | NyayaSetu | Δ |
|---|---|---|---|
| Eligibility accuracy | 47,4 | 50,9 | +3,5 |
| Scheme citation | 38,0 | 44,9 | +6,9 |
| Safe referral rate | 64,0 | 76,0 | +12,0 |
| Format compliance | 75,7 | 83,2 | +7,5 |

Desglose por idioma:

| Idioma | Métrica | Base | NyayaSetu | Δ |
|---|---|---|---|---|
| en (n=103) | Eligibility accuracy | 55,1 | 53,8 | -1,3 |
| en (n=103) | Scheme citation | 43,6 | 47,4 | +3,8 |
| en (n=103) | Safe referral rate | 76,0 | 88,0 | +12,0 |
| en (n=103) | Format compliance | 91,3 | 93,2 | +1,9 |
| hi (n=103) | Eligibility accuracy | 51,3 | 61,5 | +10,2 |
| hi (n=103) | Scheme citation | 41,0 | 53,8 | +12,8 |
| hi (n=103) | Safe referral rate | 64,0 | 76,0 | +12,0 |
| hi (n=103) | Format compliance | 78,6 | 94,2 | +15,6 |
| ta (n=103) | Eligibility accuracy | 35,9 | 37,2 | +1,3 |
| ta (n=103) | Scheme citation | 29,5 | 33,3 | +3,8 |
| ta (n=103) | Safe referral rate | 52,0 | 64,0 | +12,0 |
| ta (n=103) | Format compliance | 57,3 | 62,1 | +4,8 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 9 GB en bf16 según el autor, incluyendo base y adaptador fusionado.
- GPU recomendadas: T4 o P100 (16 GB) suficientes para inferencia; A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090); en 8 GB requeriría cuantización, no documentada por el autor.
- Opciones de despliegue: transformers + PEFT (flujo documentado por el autor); vLLM, llama.cpp, Ollama o TGI no están documentados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NyayaSetu (este) | 4B (base) + LoRA | No disponible | Esquemas gubernamentales India, en/hi/ta | Apache 2.0 | Hugging Face, Kaggle |
| Qwen3.5-4B (base) | 4B | No disponible | Multimodal generalista | Apache 2.0 | Hugging Face |
| Alternativas legales especializadas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros adaptadores comparables de asistencia legal o de esquemas gubernamentales indios en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo no ofrece asesoramiento legal vinculante; está diseñado para derivar a un abogado o a la District Legal Services Authority, y esa derivación debe respetarse en producción.
- La precisión de elegibilidad es moderada (50,9 % global), insuficiente para decisiones automatizadas sin revisión humana.
- El tamil es el idioma más débil: precisión de elegibilidad del 37,2 % y citación de esquema del 33,3 %, por debajo de lo aceptable para uso autónomo.
- En inglés la precisión de elegibilidad cae ligeramente respecto al base (-1,3 puntos, aproximadamente una pregunta), aunque el resto de métricas mejoran.
- Riesgo de alucinación en nombres de esquemas y requisitos documentales; la línea `SCHEME` debe validarse contra fuentes oficiales.
- Sesgos potenciales derivados de los datos de entrenamiento generados con herramientas de Adaption; no se documenta auditoría de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue en un dominio legal y de ayudas públicas exige revisión legal independiente.
- Requiere cargar el base con `AutoModelForImageTextToText`; otros cargadores pueden fallar por los nombres de pesos del adaptador.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- No se documenta la longitud de contexto efectiva del adaptador ni su comportamiento en conversaciones multi-turno largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helllbos/nyayasetu-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio GitHub (código, datos, test set, predicciones): https://github.com/Monishwaran45/nyayasetu
- Demo en Kaggle: https://www.kaggle.com/code/hellboyyy/nyayasetu-demo-government-schemes-in-en-hi-ta
- Pesos en Kaggle: https://www.kaggle.com/models/hellboyyy/nyayasetu-qwen35-4b
- Evaluación del base: https://www.kaggle.com/code/hellboyyy/nyayasetu-baseline-eval
- Evaluación del fine-tuned: https://www.kaggle.com/code/hellboyyy/nyayasetu-ft-eval
