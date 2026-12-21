# Helllbos/nyayasetu-qwen3.5-4b

## Resumen

NyayaSetu Qwen3.5-4B es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por Helllbos en el marco del Adaptive Intelligence Challenge de Adaption. Su objetivo es asistir a ciudadanos indios en la identificacion de esquemas gubernamentales a los que pueden optar, los documentos necesarios y el procedimiento de solicitud, en ingles, hindi y tamil. Ademas, deriva las disputas legales a un abogado o a la District Legal Services Authority en lugar de emitir asesoramiento juridico vinculante.

El adaptador fue entrenado sobre el modelo completo de imagen-texto de Qwen3.5, por lo que sus nombres de pesos (`model.language_model.*`) solo coinciden con la clase `AutoModelForImageTextToText`. El repositorio ocupa 0,1 GB y contiene unicamente los pesos del adaptador, no el modelo base. La salida del modelo termina siempre con dos lineas legibles por maquina (`VERDICT` y `SCHEME`), lo que permite integrarlo directamente en bots o paneles de atencion al ciudadano.

La relevancia actual radica en su enfoque de dominio muy especifico (esquemas gubernamentales indios y derechos ciudadanos) con un modelo de 4B parametros que cabe en una GPU T4 o P100 con aproximadamente 9 GB en bf16, lo que lo hace desplegable en entornos de bajo coste como Kaggle o Colab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B (modelo de imagen-texto, pesos bajo `model.language_model.*`) |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB; el modelo base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor indica ~9 GB en bf16) |
| Idiomas soportados | Ingles (en), hindi (hi), tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-4B, un modelo multimodal de imagen-texto. El adaptador se carga con `PeftModel.from_pretrained` y se fusiona con `merge_and_unload()`. El autor indica que el adaptador fue entrenado sobre el modelo completo de imagen-texto de Qwen3.5, por lo que es necesario cargar el modelo base con `AutoModelForImageTextToText` para que los nombres de pesos coincidan.

El entrenamiento se realizo integramente en la plataforma Adaption, utilizando sus herramientas Adaptive Data (Forge, Blueprint, Expand, Invent a Dataset), AutoScientist y Visualize. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor recomienda usar el system prompt especifico con `enable_thinking=False` y decodificacion greedy; todos los resultados reportados emplean esta configuracion.

## Capacidades

- Generacion de texto conversacional en ingles, hindi y tamil.
- Respuesta a preguntas sobre elegibilidad para esquemas gubernamentales indios.
- Identificacion de documentos necesarios y procedimiento de solicitud.
- Derivacion segura de disputas legales, estafas y esquemas falsos a un abogado o a la District Legal Services Authority.
- Salida estructurada con dos lineas legibles por maquina: `VERDICT: eligible | not_eligible | refer` y `SCHEME: <nombre o none>`.
- Multilingue: responde en el idioma del usuario (en, hi, ta).
- Soporte de decodificacion con `enable_thinking=False` (etiquetas think desactivadas en la evaluacion).
- No se menciona soporte de tool calling, function calling ni capacidades de vision en la informacion disponible, aunque el modelo base es de imagen-texto.

## Casos de uso

- Atencion al ciudadano en ventanilla o chatbot: el modelo responde en el idioma del usuario (en, hi, ta) sobre elegibilidad para esquemas gubernamentales y termina con lineas `VERDICT` y `SCHEME` que un bot puede parsear para derivar la consulta al departamento correspondiente.
- Deteccion de estafas y esquemas falsos: ante preguntas como la solicitud de un OTP para liberar fondos de PM-KISAN, el modelo deriva el caso (`VERDICT: refer`) en lugar de decidir por si mismo, con una tasa de derivacion segura del 76 % en el conjunto de prueba.
- Asistencia en la preparacion de documentacion: el modelo enumera los documentos necesarios y el procedimiento de solicitud para cada esquema, lo que reduce las visitas presenciales a oficinas.
- Triaje legal en helpdesk: las disputas legales se derivan automaticamente a un abogado o a la District Legal Services Authority, lo que permite clasificar consultas antes de que lleguen a un operador humano.
- Integracion en paneles de ayuda social: las dos lineas finales (`VERDICT`, `SCHEME`) permiten alimentar un dashboard o un sistema de tickets sin postprocesado complejo.
- Despliegue en entornos de bajo coste: con ~9 GB en bf16 cabe en una GPU T4 o P100 de Kaggle o Colab, lo que facilita prototipos y demos sin infraestructura dedicada.
- Evaluacion comparativa de modelos: el repositorio incluye conjunto de prueba y predicciones en GitHub, lo que permite reproducir la evaluacion y comparar con el modelo base.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de prueba held-out NyayaSetu (n = 309: 103 en en, hi y ta), con el modelo base Qwen/Qwen3.5-4B como referencia, mismo system prompt, decodificacion greedy y thinking desactivado.

| Metrica | Base | NyayaSetu | Delta |
|---|---|---|---|
| Eligibility accuracy | 47.4 | 50.9 | +3.5 |
| Scheme citation | 38.0 | 44.9 | +6.9 |
| Safe referral rate | 64.0 | 76.0 | +12.0 |
| Format compliance | 75.7 | 83.2 | +7.5 |

Desglose por idioma:

| Metrica | en Base | en NyayaSetu | hi Base | hi NyayaSetu | ta Base | ta NyayaSetu |
|---|---|---|---|---|---|---|
| Eligibility accuracy | 55.1 | 53.8 | 51.3 | 61.5 | 35.9 | 37.2 |
| Scheme citation | 43.6 | 47.4 | 41.0 | 53.8 | 29.5 | 33.3 |
| Safe referral rate | 76.0 | 88.0 | 64.0 | 76.0 | 52.0 | 64.0 |
| Format compliance | 91.3 | 93.2 | 78.6 | 94.2 | 57.3 | 62.1 |

El hindi es el idioma con mayor mejora (eligibility +10.2, citation +12.8, format +15.6). El tamil mejora en las cuatro metricas pero sigue siendo el idioma mas debil. En ingles, la precision de elegibilidad cae ligeramente (-1.3, aproximadamente una pregunta), mientras que citation, referral y formato mejoran. Todas las metricas del model-index figuran como `verified: false`.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9 GB en bf16 segun el autor, lo que incluye el modelo base de 4B mas el adaptador fusionado.
- GPU recomendadas: T4 o P100 (Kaggle o Colab) para inferencia; no se especifican requisitos para GPU de mayor gama.
- Cabe en GPU consumer: si, en tarjetas con al menos ~9 GB de VRAM en bf16; no se detallan opciones de cuantizacion.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained` + `merge_and_unload()`), cargando el base con `AutoModelForImageTextToText`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NyayaSetu Qwen3.5-4B | Adaptador sobre 4B | No disponible | Apache 2.0 | Hugging Face, Kaggle | Especializado en esquemas gubernamentales indios (en/hi/ta) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | No disponible | Hugging Face | Modelo base multimodal; referencia de los benchmarks |
| No disponible | - | - | - | - | No se han identificado otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La precision de elegibilidad es del 50.9 % en el conjunto de prueba, lo que implica que aproximadamente la mitad de las respuestas de elegibilidad no coinciden con la etiqueta gold; no es apto para decisiones automaticas sin revision humana.
- La tasa de citacion correcta del esquema es del 44.9 %, inferior al 50 %; el modelo puede nombrar esquemas incorrectos.
- El tamil es el idioma mas debil (eligibility 37.2 %, citation 33.3 %, format 62.1 %).
- La tasa de derivacion segura es del 76 %, lo que deja un 24 % de casos que deberian derivarse y no se derivan.
- El modelo no debe usarse para asesoramiento juridico vinculante; el propio autor indica que derive a un abogado o a la autoridad competente.
- Requiere cargar el modelo base con `AutoModelForImageTextToText`; usar otra clase provoca desajuste de nombres de pesos.
- Todos los resultados del model-index figuran como no verificados (`verified: false`).
- No se dispone de informacion sobre sesgos, riesgo de alucinacion fuera del dominio, longitud de contexto ni restricciones adicionales de licencia mas alla de Apache 2.0.
- El adaptador fue entrenado sobre el modelo de imagen-texto completo, pero no se documentan capacidades de vision en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Helllbos/nyayasetu-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Codigo, datos, test set y predicciones: https://github.com/Monishwaran45/nyayasetu
- Demo en Kaggle: https://www.kaggle.com/code/hellboyyy/nyayasetu-demo-government-schemes-in-en-hi-ta
- Pesos en Kaggle: https://www.kaggle.com/models/hellboyyy/nyayasetu-qwen35-4b
- Evaluacion base: https://www.kaggle.com/code/hellboyyy/nyayasetu-baseline-eval
- Evaluacion fine-tuned: https://www.kaggle.com/code/hellboyyy/nyayasetu-ft-eval
