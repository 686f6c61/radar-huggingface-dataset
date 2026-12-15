# MuhammetOzturk/Ismek_LLM_Uygulamari_Dersi

## Resumen

Ismek_LLM_Uygulamari_Dersi es un adaptador LoRA publicado en Hugging Face por el usuario MuhammetOzturk, resultado de un ejercicio practico realizado en el marco del curso de aplicaciones de grandes modelos de lenguaje (LLM) del programa İSMEK del ayuntamiento de Estambul (İBB). El adaptador se aplica sobre el modelo base `ytu-ce-cosmos/turkish-gpt2`, un transformer causal de 124 millones de parametros preentrenado en turco, para especializarlo en responder preguntas sobre el contenido, reglas y detalles tecnicos del propio curso.

El ajuste se hizo con LoRA sobre todas las capas lineales (`all-linear`), entrenando unicamente unos 1,17 millones de parametros, lo que representa aproximadamente el 0,94 % del total del modelo base. El entrenamiento consistio en 100 pasos sobre CPU con un conjunto de datos muy pequeno de pares pregunta-respuesta en turco. Se trata, por tanto, de una demostracion educativa de fine-tuning eficiente en parametros, no de un modelo de proposito general.

Su relevancia es limitada fuera del contexto del curso: el repositorio no incluye pesos completos, no declara licencia ni idiomas, y el tamano del repo es de 0,0 GB, lo que confirma que solo contiene los ficheros del adaptador. Resulta util como ejemplo reproducible de como especializar un modelo turco pequeno con PEFT en recursos muy modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (GPT-2) con adaptador LoRA |
| Parametros totales | ~125 millones (modelo base) |
| Parametros activos | No aplica (no es MoE); ~1,17 millones entrenados en el adaptador (0,94 %) |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo base es de turco; la ficha no lo declara) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA; requiere el modelo base `ytu-ce-cosmos/turkish-gpt2`) |

## Arquitectura y entrenamiento

El modelo base es `ytu-ce-cosmos/turkish-gpt2`, un GPT-2 de 124 millones de parametros preentrenado en textos en turco. Sobre el se aplico un adaptador LoRA dirigido a todas las capas lineales (`all-linear`), una estrategia que inserta matrices de bajo rango en las proyecciones del transformer para reducir el numero de parametros entrenables sin modificar la arquitectura original. Segun la model card, el adaptador entrena aproximadamente 1,17 millones de parametros, un 0,94 % del total de ~125 millones.

El entrenamiento se realizo con las librerias `transformers`, `peft` y `datasets` de Hugging Face en Google Colab, durante 100 pasos sobre CPU. El conjunto de datos consistio en un numero reducido de pares pregunta-respuesta en turco sobre la organizacion del curso, sus duraciones y requisitos. No se menciona uso de RLHF, DPO ni decodificacion especulativa. La innovacion tecnica destacable es exclusivamente metodologica: demostrar que un ajuste LoRA de menos del 1 % de los parametros puede especializar un modelo pequeno en un dominio concreto con recursos minimos.

## Capacidades

- Generacion de texto en turco condicionada al dominio del curso (preguntas sobre contenido, reglas y detalles tecnicos).
- Respuesta a preguntas factuales sobre el temario del curso de LLM de İSMEK.
- Aprendizaje eficiente en parametros mediante LoRA, reutilizable como plantilla para otros fine-tunings.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue; el modelo base es de turco.
- No se documentan modos especiales (thinking mode, vision, audio).

## Casos de uso

- Asistente de FAQ del curso: el adaptador responde preguntas frecuentes sobre horarios, requisitos y contenido del curso de LLM de İSMEK, aprovechando el ajuste especifico sobre esos pares pregunta-respuesta.
- Demostracion didactica de LoRA: sirve como ejemplo reproducible en aulas y talleres para mostrar como especializar un modelo de 124 millones de parametros con menos del 1 % de parametros entrenables.
- Prototipado rapido en turco: permite montar un chatbot de dominio acotado en un portatil sin GPU, ya que el entrenamiento se hizo en CPU y el modelo base es pequeno.
- Base para fine-tunings posteriores: el adaptador puede servir de punto de partida para experimentar con otros dominios en turco cambiando el dataset de pares pregunta-respuesta.
- Evaluacion de tecnicas PEFT: util como caso de estudio para comparar LoRA sobre `all-linear` frente a otras configuraciones en modelos GPT-2 turcos.
- Educacion en despliegue con Hugging Face: el snippet de la model card (`PeftModel.from_pretrained`) sirve para ensenar a cargar adaptadores sobre un modelo base en entornos de formacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene ~125 millones de parametros; en fp32 ocupa aproximadamente 0,5 GB de pesos, y en fp16 alrededor de 0,25 GB. El adaptador LoRA anade unos pocos MB. La VRAM total depende del contexto y del framework, pero cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre, y tambien en CPU.
- Opciones de despliegue: `transformers` + `peft` (metodo documentado en la model card). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador LoRA sobre GPT-2, requeriria fusionar el adaptador con el modelo base para usar algunos de esos motores.
- Latencia y throughput estimados: no disponibles. El entrenamiento se realizo en CPU durante 100 pasos, lo que sugiere tiempos de ejecucion muy reducidos, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ismek_LLM_Uygulamari_Dersi (este) | ~125 M (base) + 1,17 M LoRA | No disponible | No disponible | Hugging Face (solo adaptador) | Fine-tuning educativo en turco sobre GPT-2 |
| ytu-ce-cosmos/turkish-gpt2 | 124 M | No disponible | No disponible | Hugging Face | Modelo base turco GPT-2 |
| Otros GPT-2 turcos (p. ej. adaptaciones de GPT-2 en turco) | ~124 M | 1024 tokens tipico en GPT-2 | Variable | Hugging Face | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas; la comparacion se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en el contenido del curso de İSMEK; fuera de ese dominio su utilidad es muy limitada y probablemente genere respuestas incoherentes.
- El conjunto de entrenamiento es muy pequeno (pares pregunta-respuesta del curso) y solo 100 pasos, por lo que el riesgo de sobreajuste y de alucinacion es alto.
- No se declara licencia, lo que impide conocer las restricciones de uso comercial; ademas, la licencia del modelo base `ytu-ce-cosmos/turkish-gpt2` debe verificarse por separado.
- No se declaran idiomas soportados; el modelo base es de turco, por lo que no se recomienda su uso en castellano ni en otros idiomas.
- No se documenta la longitud de contexto efectiva; al heredar GPT-2, es probable que sea corta (tipicamente 1024 tokens), lo que limita conversaciones multi-turno largas.
- Es un artefacto educativo sin evaluacion publicada de calidad, seguridad ni sesgos; no debe desplegarse en produccion sin validacion adicional.
- El repositorio no contiene pesos completos, solo el adaptador LoRA; es imprescindible cargar el modelo base `ytu-ce-cosmos/turkish-gpt2` para su uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MuhammetOzturk/Ismek_LLM_Uygulamari_Dersi
- Modelo base: https://huggingface.co/ytu-ce-cosmos/turkish-gpt2
- Libreria PEFT: https://huggingface.co/docs/peft
- Libreria Transformers: https://huggingface.co/docs/transformers
