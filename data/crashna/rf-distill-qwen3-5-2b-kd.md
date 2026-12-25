# crashna/rf-distill-qwen3.5-2b-kd

## Resumen

RF-Distill Qwen3.5-2B KD es un adaptador LoRA sobre el modelo Qwen/Qwen3.5-2B (2.000 millones de parametros) desarrollado por el usuario `crashna`. Su proposito concreto es el diagnostico de causa raiz de indicadores clave de rendimiento (KPI) de radiofrecuencia en un sector LTE: recibe una instantanea JSON con los KPI de hora cargada, medianas de sectores pares y, opcionalmente, datos de 5G NR co-ubicado, y devuelve un diagnostico JSON con problemas de calidad del dato, evidencias, razonamiento, una de 12 causas raiz, confianza y recomendaciones.

La relevancia de este modelo radica en que demuestra que un modelo de 2B puede absorber un manual operativo complejo de resolucion de problemas de RF mediante destilacion de conocimiento a nivel de logits desde un modelo profesor de 27B (Qwen3.8-27B en cuantizacion AWQ INT4). El estudiante se entrena sin el manual en el prompt, de modo que el conocimiento queda integrado en los pesos. Con decodificacion restringida por esquema JSON, el adaptador alcanza un 99,0% de acierto conjunto (causa raiz y todas las banderas de calidad del dato) en 500 escenarios sinteticos de prueba, frente al 94,6% de un adaptador entrenado solo con SFT sobre el mismo modelo base.

Se trata de un adaptador pequeno (repositorio de 0,3 GB, 67,3 millones de parametros entrenables) con licencia Apache 2.0, orientado a un dominio de telecomunicaciones muy especifico y entrenado unicamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen/Qwen3.5-2B) con adaptador LoRA; el autor indica decodificacion restringida por esquema JSON en la evaluacion |
| Parametros totales | 2B en el modelo base; adaptador LoRA con 67,3M parametros entrenables (r=64, alpha=128) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-2B) |
| Tipos de cuantizacion | No disponible; los pesos se publican en safetensors (peft). La evaluacion menciona el profesor en AWQ INT4, no el estudiante |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato PEFT/LoRA; el uso del ejemplo requiere `merge_and_unload()` sobre el modelo base) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64, alpha 128 y dropout 0,05 aplicado a todas las capas lineales del modulo de lenguaje del modelo base Qwen/Qwen3.5-2B en fp16. Se entrenaron dos epocas con una tasa de aprendizaje de 2e-4 con decaimiento coseno, batch efectivo de 16, en una unica GPU Kaggle T4. El modelo base se carga con `AutoModelForImageTextToText`, y el autor recomienda desactivar el modo think (`enable_thinking=False`).

El entrenamiento es destilacion de conocimiento a nivel de logits desde Qwen3.8-27B (AWQ INT4) al que se le aplica un manual largo de resolucion de problemas de RF. Los datos consisten en 4.498 respuestas del profesor filtradas por rechazo (la causa raiz y las banderas deben coincidir con la etiqueta de la regla), junto con los top-20 logprobs del profesor en cada token de respuesta. La funcion de perdida combina a partes iguales la divergencia KL entre los top-20 renormailzados del profesor y el estudiante (0,5) y la entropia cruzada (0,5). La clave es que el estudiante nunca ve el manual durante el entrenamiento, por lo que dicho conocimiento se internaliza en los pesos.

## Capacidades

- Generacion de texto de dominio con salida estructurada: produce un JSON de diagnostico con problemas de calidad del dato, evidencias, razonamiento, causa raiz (una de 12), confianza y recomendaciones.
- Diagnostico de causa raiz de KPI de red movil: analiza instantaneas de sector LTE (KPI de radio en hora cargada, medianas de pares) y datos opcionales de 5G NR co-ubicado.
- Deteccion de problemas de calidad del dato, como el ratio sumado de CQI promedio (`ratio_summed:cqi_avg`).
- Soporte de decodificacion restringida por esquema JSON (mencionada con vLLM), lo que garantiza salida valida.
- Capacidad multilingue limitada: solo ingles.
- No hay evidencia de tool calling, funcionamiento como agente autonomo, vision, audio o modo de razonamiento detallado (el autor recomienda explicitamente desactivar el modo think).

## Casos de uso

- Diagnostico automatizado de sectores LTE: UTILIZANDO una instantanea JSON de KPIs de hora cargada, el modelo devuelve directamente la causa raiz entre 12 clases y las recomendaciones de actuacion, lo que reduce el tiempo de triaje de un ingeniero de optimizacion.
- Atencion de primero y segundo nivel en operadores de red: las herramientas de monitorizacion pueden invocar al modelo en cada alerta de sector para sugerir causa probable y siguiente paso antes de escalar a un ingeniero senior.
- Validacion de la calidad del dato en pipelines de telemetria: el modelo marca automaticamente anomalias en los propios KPIs (por ejemplo, sumas de ratios inconsistentes) antes de que el dato entre en sistemas de reporting o de machine learning.
- Integracion en plataformas de gestion de red (NMS/OSS)c: al caber en una GPU T4 o en una GPU de consumo, el adaptador puede desplegarse cerca del bus de datos de senalizacion o en un entorno de borde del operador para evaluar sectores bajo demanda.
- Correlacion LTE/5G NR en emplazamientos compartidos: al aceptar datos opcionales de 5G NR co-ubicado, sirve para descartar interferencias o degradaciones de 5G como origen de una caida de KPI en el sector LTE.
- Generacion de informes tecnicos con esquema fijo: al estar restringido a un esquema JSON, el resultado puede almacenarse en bases de datos consultables y reutilizarse para analitica historica de causas raiz.
- Evaluacion de hipotesis de manuales de ingenieria: el proyecto demuestra como destilar un manual de troublingshooting a un modelo local de 2B, aplicable a otros dominios con datos sinteticos y reglas deterministas.

## Benchmarks y rendimiento

Evaluacion sobre 500 escenarios sinteticos reservados, con `both` definido como la coincidencia de la causa raiz y de todas las banderas de calidad del dato con la etiqueta de regla, y decodificacion restringida por esquema JSON en vLLM:

| Modelo | Prompt | both (greedy) | both (sampled) |
|---|---|---|---|
| Teacher Qwen3.8-27B AWQ | playbook | — | 96,0% |
| Qwen3.5-2B base | short | 0% | 0% |
| Qwen3.5-2B base | playbook | 20,4% | 24,0% |
| SFT adapter (alpha=0) | short | 94,6% | 93,6% |
| Este adaptador, KD (alpha=0,5) | short | 99,0% | 98,4% |

El autor advierte que los estudiantes superan al profesor porque el entrenamiento solo uso respuestas del profesor que coincidian con la etiqueta de regla, y las etiquetas proceden de reglas deterministas. La diferencia entre KD y SFT se concentra en las banderas de calidad del dato (`ratio_summed:cqi_avg`: SFT 0/23, KD 23/23). No se publican resultados en benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con un modelo base de 2B en fp16 y el adaptador fusionado, cabe en torno a 4-6 GB de VRAM en funcion de la longitud de la secuencia y del cache KV, aunque el autor no proporciona una cifra.
- GPU recomendadas: el entrenamiento se realizo en una Kaggle T4, lo que sugiere que la inferencia cabe en GPUs de consumo como RTX 3090 o RTX 4090, y tambien en GPUs de datacenter (A100, H100) si se quiere hardware mas rapido de comprobacion.
- Cabe en GPU de consumo: si, segun el propio uso del autor en una T4 para el entrenamiento del adaptador de 67,3M de parametros sobre un base de 2B.
- Opciones de despliegue: el ejemplo oficial usa Hugging Face `transformers` + `peft` (`PeftModel.from_pretrained(...).merge_and_unload()`); el autor menciona vLLM con decodificacion restringida por esquema JSON. Para llama.cpp u Ollama no hay informacion del autor, aunque al ser un modelo 2B podria convertirse a GGUF tras fusionar el adaptador; esta conversion no esta documentada en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3.5-2B + KD LoRA) | 2B + 67,3M LoRA | No disponible (heredado del base) | 99,0% greedy / 98,4% sampled | Apache 2.0 | Adaptador en HF, requiere el base Qwen/Qwen3.5-2B |
| Qwen3.5-2B base (sin adaptador) | 2B | No disponible | 0% con prompt corto; 20,4% greedy con playbook | No disponible en la informacion | Modelo base en HF |
| Qwen3.5-2B + SFT adapter (alpha=0) | 2B + LoRA | No disponible | 94,6% greedy / 93,6% sampled | No disponible en la informacion | No se indica que este publicado |
| Profesor Qwen3.8-27B AWQ INT4 | 27B (cuantizado a 4 bits) | No disponible | 96,0% sampled con playbook | No disponible en la informacion | Modelo grande, requiere mas VRAM |

No se dispone de datos para comparar con otros adaptadores de diagnostico de RF o con modelos de la misma clase fuera del proyecto.

## Limitaciones y advertencias

- Entrenado y probado con escenarios sinteticos generados por reglas: los datos de operadores reales (OSS) presentan mas ambiguedad que las 12 clases de reglas.
- La version 1 no cubre la interpretacion antes/despues de cambios en la red.
- No sustituye la revision de un ingeniero.
- Entrenamiento unicamente en ingles; no se informa de capacidades en otros idiomas.
- Los benchmarks (99,0%/98,4%) proceden de un conjunto sintetico de 500 escenarios con etiquetas de reglas deterministas, por lo que no garantizan el mismo rendimiento en datos reales.
- La ventaja sobre el profesor se explica por el filtrado de respuestas del profesor contra las etiquetas; no implica que el modelo de 2B sea mejor ingeniero de RF que el 27B.
- El uso requiere el prompt de sistema del repositorio (`student/prompt_student.py`), desactivar el modo think y, preferiblemente, decodificacion restringida por esquema JSON.
- El adaptador no se ha publicado con evaluacion en datos de red reales ni con informes de latencia.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse tambien las condiciones del modelo base Qwen/Qwen3.5-2B, que no se detallan en la informacion proporcionada.
- Riesgo de alucinacion no cuantificado: el modelo genera JSON con evidencias y razonamiento textual que podrian no corresponder exactamente a los calculos de la red.

## Enlaces

- Hugging Face: https://huggingface.co/crashna/rf-distill-qwen3.5-2b-kd
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio GitHub (codigo, generador de datos y evaluacion): https://github.com/kresnapandu/rf-distill
- Dataset de destilacion: https://huggingface.co/datasets/crashna/rf-distill-kd-data
