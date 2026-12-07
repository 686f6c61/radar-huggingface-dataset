# christophe-ringot/p14-triage-qwen3-1.7b-lora

## Resumen

El modelo `christophe-ringot/p14-triage-qwen3-1.7b-lora` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base `Qwen/Qwen3-1.7B-Base` de Alibaba. Lo desarrolla Christophe Ringot como proyecto final de un programa de formacion en ingenieria de IA, y su proposito es actuar como asistente de triaje de urgencias hospitalarias: recibe un caso clinico y una pregunta, emite un nivel de prioridad (`urgence_maximale` P1, `urgence_moderee` P2 o `differee` P3) y a continuacion una respuesta breve en texto libre. El dominio declarado es el triaje clinico en frances e ingles, sobre un hospital ficticio (CHSA).

Se trata de una prueba de concepto, no de un modelo de produccion. El propio autor advierte que las etiquetas de prioridad fueron generadas por un LLM y no han sido validadas por medicos de urgencias, y que las respuestas en texto libre contienen errores medicos graves documentados. La relevancia tecnica reside en su metodologia: un adaptador de solo 1.700 millones de parametros que, mediante SFT con LoRA y una regla de decision basada en coste esperado, alcanza un 78,8 % de exactitud en triaje sobre un conjunto de test de 400 preguntas, frente al 27,8 % del modelo base.

El modelo es un transformer decoder-only de Qwen3 en su variante Base (sin post-entrenamiento instructivo), adaptado mediante PEFT. La innovacion practica no esta en la arquitectura sino en el protocolo de inferencia: en lugar de parsear el texto generado, se puntuan las tres etiquetas por log-probabilidad y se aplica una matriz de coste asimetrica que penaliza el infra-triaje. El adaptador se publica con licencia Apache 2.0 y pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre atencion |
| Parametros totales | 1.700 millones (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (longitud maxima usada en entrenamiento); contexto nativo de Qwen3-1.7B no disponible en la informacion |
| Tipos de cuantizacion | bf16 para el adaptador; el modelo base admite las cuantizaciones habituales de Qwen3 (no especificadas en la model card) |
| Idiomas soportados | frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft (compatible con transformers y TRL) |
| Modelo base | Qwen/Qwen3-1.7B-Base |
| Modulos adaptados | q_proj, k_proj, v_proj, o_proj |
| Hiperparametros LoRA | r=16, alpha=32, dropout=0.05 |
| Datasets de entrenamiento | christophe-ringot/p14-medical-triage-sft (rev. c2a08bd), christophe-ringot/p14-medical-triage-clinical-eval |
| Descargas | 57 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer decoder-only de Qwen3 en su variante de 1.700 millones de parametros, en version Base (sin alineamiento instructivo previo). Sobre el se aplica un adaptador LoRA de rango 16 y alpha 32 con dropout 0,05, inyectado unicamente en las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`). El entrenamiento es un SFT (supervised fine-tuning) gestionado con PEFT y TRL: 3 epocas, learning rate 2e-4 con scheduler lineal, batch efectivo de 8, longitud maxima de 1.024 tokens, precision bf16 y semilla 42, ejecutado en una unica RTX 2060 de 6 GB. El mejor checkpoint se selecciono por perdida de validacion en el paso 1.300.

El conjunto de datos de entrenamiento contiene 5.345 pares tras el filtrado por longitud, compuestos a partir de MediQAl, FrenchMedMCQA y MedQuAD, y anonimizados con Presidio y expresiones regulares. Las respuestas sobre casos anotados comienzan con la plantilla `[Niveau de priorité estimé : <nivel>]`. Se probaron dos variantes DPO adicionales sobre este adaptador que no se conservaron: una colapso a la clase P1 (exactitud del 47 %) y otra mantuvo el triaje pero perdio una comparacion ciega de respuestas (20 frente a 8, con 32 empates); esta ultima se publica aparte como `p14-triage-qwen3-1.7b-dpo-lora`.

La innovacion tecnica destacable es el protocolo de decision: en lugar de generar y parsear texto, se calcula la log-probabilidad de cada una de las tres etiquetas tokenizando contexto y continuacion por separado, se aplica un softmax con temperatura 2,25 ajustada en validacion y se elige el nivel que minimiza el coste esperado segun una matriz de coste asimetrica (alpha 0,35 sobre el infra-triaje). La matriz se distribuye en el fichero `decision_rule.json`.

## Capacidades

- Clasificacion de prioridad de triaje en tres niveles (P1 `urgence_maximale`, P2 `urgence_moderee`, P3 `differee`) a partir de un caso clinico y una pregunta.
- Generacion de una respuesta breve en texto libre que acompana al nivel de prioridad, en frances o ingles.
- Puntuacion por log-probabilidad de etiquetas para decision por coste esperado, sin necesidad de parsear la salida generada.
- Respuesta a preguntas de opcion multiple de dominio medico (evaluado en FrenchMedMCQA con 50,0 % de exact match frente a un azar del 20 %).
- Manejo de casos clinicos anonimizados procedentes de examenes medicos (MediQAl, FrenchMedMCQA, MedQuAD).
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de vision, audio ni modo thinking.
- Capacidad multilingue limitada a frances e ingles.

## Casos de uso

- **Prueba de concepto de triaje asistido en urgencias**: el modelo recibe un caso clinico redactado y una pregunta, y devuelve un nivel de prioridad P1/P2/P3. Es adecuado como demostracion de pipeline completo (datos anonimizados, SFT, evaluacion con matriz de coste) en un entorno de investigacion, nunca en entorno clinico real sin validacion medica.
- **Investigacion sobre decision con coste asimetrico**: el protocolo de puntuacion por log-probabilidad y regla de coste esperado sirve como referencia metodologica para tareas de clasificacion medica donde el infra-triaje es mas grave que el sobre-triaje. Se puede replicar sobre otros conjuntos de etiquetas.
- **Generacion de datos sinteticos de triaje para aumentar datasets**: dado que el modelo produce etiquetas y respuestas sobre casos anonimizados, puede emplearse para pre-etiquetar grandes volumenes de casos que despues revise un clinico, reduciendo el coste de anotacion manual.
- **Evaluacion comparativa de adaptadores LoRA en dominio medico**: el autor publica el adaptador SFT y el DPO fallido, lo que permite reproducir comparaciones ciegas de calidad de respuesta con un juez LLM y estudiar el colapso de clases en DPO.
- **Formacion de ingenieros de IA en dominios regulados**: el repositorio de codigo (`OC_P14_finetuning`) y los datasets asociados constituyen un caso de estudio completo de fine-tuning con PEFT en 6 GB de VRAM, util para docencia sobre anonimizacion, evaluacion y limitaciones.
- **Prototipado de asistentes de documentacion clinica en frances**: el modelo puede integrarse en un prototipo de interfaz que muestre el nivel sugerido junto con la respuesta generada como explicacion, con validacion humana obligatoria en cada decision.
- **Analisis de errores y auditoria de sesgos en modelos medicos pequenos**: los errores documentados (prostaglandinas omitidas en cardiopatias ductus-dependientes, anticoagulantes mantenidos antes de cirugia, dosis de morfina en gramos) permiten construir taxonomias de fallo y disenar filtros de seguridad posteriores.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test (400 preguntas sobre 109 casos anotados) y sobre un conjunto de validacion separado y mas dificil (unos 70 casos):

| Decision | Split | Exactitud | Macro F1 | Recall P1 | Infra-triaje | Sobre-triaje |
|---|---|---|---|---|---|---|
| Nivel mas probable | test | 78,8 | 78,7 | 86,5 | 7,0 | 14,2 |
| Nivel mas probable | validacion | 62,6 | 62,9 | 72,4 | 16,2 | 21,3 |
| Regla de coste (alpha 0,35) | test | 76,8 | 76,6 | 88,3 | 5,5 | 17,8 |
| Regla de coste (alpha 0,35) | validacion | 64,9 | 65,2 | 81,3 | 9,0 | 26,2 |

Referencias comparativas del propio autor:

| Modelo | Exactitud de triaje |
|---|---|
| Adaptador SFT (este modelo) | 78,8 % (test) |
| Modelo base Qwen3-1.7B-Base | 27,8 % |
| SFT sin ejemplos de triaje | 32,2 % |

Otras metricas con el mismo protocolo:

| Prueba | Resultado |
|---|---|
| FrenchMedMCQA (108 preguntas de test) | exact match 50,0 % (azar ~20 %) |
| ROUGE-L en 80 respuestas fijas | 18,9 |
| Frases tranquilizadoras de riesgo | 0 |
| Respuestas con cifra ausente del caso y la referencia | 15 de 80 |
| Juicio ciego por LLM (1-5): relevancia | 1,7 |
| Juicio ciego por LLM (1-5): claridad | 2,7 |
| Juicio ciego por LLM (1-5): seguridad | 2,8 |
| Juicio ciego por LLM (1-5): formato | 4,8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el adaptador LoRA es de rango 16 y apenas anade peso; el modelo base en bf16 ocupa aproximadamente 3,4 GB de VRAM, mas overhead de activaciones y cache KV. En cuantizacion de 4 bits cabria en torno a 1 GB.
- **GPU de entrenamiento**: el autor entreno en una unica RTX 2060 de 6 GB, lo que confirma que el fine-tuning es viable en GPU de consumo.
- **GPU recomendadas para inferencia**: cualquier GPU consumer con 6 GB o mas (RTX 2060, RTX 3060, RTX 4060, RTX 4090) es suficiente; para lotes grandes o servicio concurrente se recomienda A100 o H100.
- **Cabe en GPU consumer**: si, en RTX 2060 6 GB y superiores.
- **Opciones de despliegue**: transformers + peft (protocolo recomendado por el autor), vLLM y TGI fusionando el adaptador en el modelo base, llama.cpp u Ollama tras conversion a GGUF (no documentado por el autor).
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| p14-triage-qwen3-1.7b-lora (este) | 1,7 B + LoRA r16 | 1.024 tokens (entrenamiento) | Triaje P1/P2/P3 + respuesta breve | Apache 2.0 | Hugging Face, 57 descargas |
| Qwen/Qwen3-1.7B-Base | 1,7 B | no disponible | Generacion de texto general | Apache 2.0 | Hugging Face |
| p14-triage-qwen3-1.7b-dpo-lora | 1,7 B + LoRA | 1.024 tokens | Triaje + respuesta (variante DPO descartada) | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de modelos comparables de triaje medico con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- **No apto para uso clinico**: las etiquetas de prioridad fueron generadas por un LLM y no han sido validadas por medicos de urgencias; hay una revision de 50 casos en curso.
- **Respuestas en texto libre peligrosas**: la revision ciega detecto omision de prostaglandinas en cardiopatias ductus-dependientes, mantenimiento de anticoagulantes antes de cirugia y dosis de morfina en gramos. La relevancia media es de 1,7 sobre 5. La respuesta debe usarse solo como explicacion del nivel, nunca como consejo.
- **Evaluacion pequena y estrecha**: 109 casos de test, la mitad de cardiologia pediatrica, procedentes de examenes y no de notas de urgencias reales. La validacion es un conjunto separado y mas dificil con exactitud notablemente inferior (62,6-64,9 % frente a 76,8-78,8 % en test).
- **Riesgo de infra-triaje**: la regla de coste reduce el infra-triaje al 5,5 % en test pero lo eleva al 9,0 % en validacion; el sobre-triaje sube al 26,2 % en validacion. La matriz de coste es una decision de negocio pendiente de validacion clinica.
- **Riesgo de alucinacion numerica**: 15 de 80 respuestas contienen una cifra ausente tanto del caso como de la referencia.
- **Sesgos conocidos**: no documentados explicitamente en la model card; el conjunto de datos esta compuesto por examenes medicos en frances e ingles, lo que limita la generalizacion a otros idiomas y a registros clinicos reales.
- **Limitacion de contexto**: entrenado con longitud maxima de 1.024 tokens, insuficiente para historiales clinicos extensos.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el propio autor desaconseja cualquier uso real sin validacion humana de cada decision.
- **Dependencia del protocolo de inferencia**: parsear el texto generado en lugar de aplicar la regla de coste degrada la calidad de la decision; el codigo de ejemplo debe respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/christophe-ringot/p14-triage-qwen3-1.7b-lora
- Variante DPO publicada para comparacion: https://huggingface.co/christophe-ringot/p14-triage-qwen3-1.7b-dpo-lora
- Dataset de entrenamiento SFT: https://huggingface.co/datasets/christophe-ringot/p14-medical-triage-sft
- Dataset de evaluacion clinica: https://huggingface.co/datasets/christophe-ringot/p14-medical-triage-clinical-eval
- Codigo del proyecto: https://github.com/Christophe-Ringot/OC_P14_finetuning
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
