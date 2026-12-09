# abdoul-A/qwen3-0.6b-dpo-credit-fr

## Resumen

El modelo `abdoul-A/qwen3-0.6b-dpo-credit-fr` es un adaptador LoRA sobre el modelo base Qwen/Qwen3-0.6B, desarrollado por Cheick Abdoul Aziz BOUGOUM (autor abdoul-A) en el contexto de un sprint formativo en Formuloo. Su funcion es generar, en frances, explicaciones breves y prudentes del resultado de un modelo de riesgo de impago de microcredito, dirigidas a un agente de credito de una institucion de microfinanzas. El adaptador se ha alineado mediante DPO (Direct Preference Optimization) con un termino SFT adicional, utilizando la libreria TRL.

El modelo resuelve un problema concreto de explicabilidad en produccion: dado un perfil de cliente, una probabilidad de impago, un nivel de riesgo y los tres factores SHAP mas influyentes, el modelo redacta una explicacion de cinco frases como maximo que respeta el porcentaje exacto, el nivel de riesgo y el sentido de cada factor, sin inventar variables ni copiar valores crudos de log-odds. Se integra en el Space Credit Copilot Africa, que opera con prestamos reales de Kenia y un modelo LightGBM calibrado con SHAP.

La relevancia de esta ficha reside en que se trata de un adaptador de muy bajo coste (10 millones de parametros entrenables, el 1,7 por ciento del total) que demuestra como un modelo de 0,6 mil millones de parametros puede especializarse en una tarea acotada de generacion de texto con restricciones verificables. La version v2 corrige los fallos de la v1 (inversion del sentido de factores, escala de riesgo incorrecta) al reentrenar con pares construidos sobre prestamos reales de Kenia en lugar de datos sinteticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (r=16, alpha=32, dropout=0,05) sobre todas las capas lineales |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion estandar de Qwen3) |
| Idiomas soportados | frances (fr) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3-0.6B |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parametros. El entrenamiento utiliza LoRA con r=16, alpha=32 y dropout=0,05 aplicado a todas las capas lineales, lo que resulta en 10 millones de parametros entrenables (1,7 por ciento del total). La alineacion se realiza con `DPOTrainer` de TRL, con `loss_type=["sigmoid", "sft"]` y beta=0,1, es decir, DPO con un termino SFT que estabiliza el aprendizaje sobre el formato de salida.

Los datos de la version v2 consisten en 1.000 pares de respuestas preferidas y rechazadas (800 de entrenamiento, 200 de test) construidos sobre prestamos reales de Kenia del dataset Zindi, con 402 casos de riesgo bajo, 298 de riesgo moderado y 300 de riesgo alto. Las respuestas rechazadas cubren 10 tipos de defecto (100 pares cada uno): porcentaje incorrecto, exceso de certeza, sentido invertido del factor, variable inventada, log-odds copiados, orden dado al agente, respuesta en ingles, respuesta incompleta, nivel de riesgo incorrecto y factores citados sin su efecto. El entrenamiento se ejecuto durante 2 epocas con lr=5e-5, 16 pares por actualizacion (2 x 8), longitud maxima de 512 tokens y una RTX 5060 de 8 GB, en 35 minutos. La precision de preferencias al final del entrenamiento sobre el conjunto de test fue del 98,5 por ciento con un margen de 12,3.

## Capacidades

- Generacion de texto en frances con restricciones estrictas de formato: maximo 5 frases, sin valores crudos de log-odds, sin variables inventadas.
- Reproduccion exacta del porcentaje de impago y del nivel de riesgo proporcionados en la entrada.
- Explicacion de los tres factores SHAP mas influyentes respetando su direccion (aumenta o disminuye el riesgo).
- Cierre obligatorio recordando que la decision final corresponde al agente de credito.
- Desactivacion del modo de razonamiento de Qwen3 mediante `enable_thinking=False` en la plantilla de chat.
- No soporta tool calling, function calling, agentes multi-paso, vision ni audio (segun la informacion disponible).
- Capacidad multilingue limitada al frances; no se documenta soporte de otros idiomas.

## Casos de uso

- Explicabilidad de scoring crediticio en microfinanzas: el modelo recibe el perfil del cliente, la probabilidad de impago, el nivel de riesgo y los tres factores SHAP, y genera una explicacion de cinco frases que el agente de credito puede leer directamente antes de tomar una decision.
- Asistencia a agentes de credito en campo: al integrarse en un Space o en una herramienta interna, permite que agentes sin formacion tecnica comprendan por que un expediente ha sido clasificado como riesgo alto, moderado o bajo.
- Generacion de justificaciones auditables: la salida respeta el porcentaje exacto y el nivel de riesgo del modelo subyacente, lo que facilita el registro de explicaciones coherentes con el motor de scoring para auditorias internas o regulatorias.
- Prototipado rapido de asistentes de decision en entidades financieras pequenas: al ser un adaptador LoRA de 0,1 GB sobre un modelo de 0,6 mil millones, puede desplegarse en hardware modesto (RTX 5060 de 8 GB) para pilotos y pruebas de concepto.
- Filtrado y validacion de explicaciones en produccion: combinado con un verificador automatico de reglas (como el descrito en la model card), el modelo puede generar borradores de explicacion que luego se validan antes de mostrarse al agente.
- Investigacion sobre alineacion con DPO en dominios regulados: el par de datos preferido/rechazado y la evaluacion por reglas sirven como referencia metodologica para adaptar modelos pequenos a tareas con requisitos de formato y veracidad estrictos.
- Educacion y formacion de analistas de credito: las explicaciones generadas pueden usarse como ejemplos de como interpretar factores SHAP en un contexto de microcredito, siempre con supervision humana.

## Benchmarks y rendimiento

La model card reporta una evaluacion sobre 200 prompts de test construidos con prestamos reales de Kenia, con decodificacion gloton y control automatico mediante un verificador de 8 reglas mas coherencia del nivel de riesgo. No se reportan resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

| Regla evaluada | v1 (T3) | v2 (Kenia) |
|---|---|---|
| Respuesta conforme a todas las reglas | 59 % | 100 % |
| Sentido de los factores conforme a SHAP | 77 % | 100 % |
| Sin valores crudos copiados | 75 % | 100 % |
| Los 3 factores nombrados | 81 % | 100 % |
| Porcentaje exacto | 88,5 % | 100 % |
| Decision dejada al agente | 90,5 % | 100 % |
| Nivel de riesgo coherente con la herramienta | 100 % | 100 % |

Ademas, la precision de preferencias al final del entrenamiento sobre el conjunto de test fue del 98,5 por ciento con un margen de 12,3.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-0.6B en precision bf16 ocupa aproximadamente 1,2 GB; el adaptador LoRA anade unos 40 MB. En cuantizacion de 8 bits o 4 bits el consumo puede reducirse por debajo de 1 GB, aunque no se documentan cuantizaciones especificas del adaptador.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente; el entrenamiento se realizo en una RTX 5060 de 8 GB en 35 minutos.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 5060 o superiores.
- Opciones de despliegue: transformers con PEFT (metodo documentado en la model card), y previsiblemente vLLM, TGI o llama.cpp si se fusiona el adaptador con el modelo base y se convierte a GGUF, aunque no se documenta explicitamente.
- Latencia y throughput estimados: no disponibles. El entrenamiento de 2 epocas sobre 800 pares con longitud maxima 512 tokens se completo en 35 minutos en una RTX 5060.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables con otros modelos en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con alternativas de la misma categoria (modelos pequenos especializados mediante adaptadores):

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| qwen3-0.6b-dpo-credit-fr | 0,6 mil millones (10 M entrenables) | no disponible | apache-2.0 | Adaptador LoRA DPO para explicaciones de riesgo crediticio en frances |
| Qwen/Qwen3-0.6B (base) | 0,6 mil millones | no disponible | apache-2.0 | Modelo generalista multilingue |
| Adaptadores LoRA especializados en dominios regulados | variable | variable | variable | Ajuste fino supervisado o DPO sobre tareas acotadas |

No se identifican en la informacion disponible otros adaptadores publicos con la misma tarea y dominio que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- El 100 por ciento de conformidad en las reglas se obtuvo con respuestas preferidas que siguen los mismos gabaritos que en entrenamiento; no demuestra que el modelo generalice a formulaciones nuevas. El Space mantiene el verificador como salvaguarda.
- Con 0,6 mil millones de parametros, el modelo reformula una explicacion ya calculada (SHAP); no razona sobre el expediente ni calcula probabilidades.
- Herramienta de apoyo a la decision unicamente: no debe conceder ni denegar prestamos de forma autonoma.
- El modelo solo esta entrenado y evaluado en frances; no se documenta comportamiento en otros idiomas.
- Riesgo de alucinacion en variables no presentes en la entrada si el prompt se aleja del formato de entrenamiento.
- No se documentan sesgos especificos, pero al entrenarse sobre prestamos reales de Kenia puede heredar sesgos presentes en esos datos.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen3-0.6B tiene su propia licencia que debe verificarse por separado.
- El adaptador requiere cargar el modelo base Qwen/Qwen3-0.6B; no es un modelo autonomo.
- La fecha de creacion del repositorio (2026-12-06) y el reducido numero de descargas (49) indican un proyecto reciente y con poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdoul-A/qwen3-0.6b-dpo-credit-fr
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Space Credit Copilot Africa: https://huggingface.co/spaces/abdoul-A/credit-copilot-africa
- Dataset Zindi (prestamos de Kenia): no disponible como enlace directo en la informacion proporcionada
- Paper de DPO: no disponible en la informacion proporcionada
- Repositorio TRL: no disponible en la informacion proporcionada
