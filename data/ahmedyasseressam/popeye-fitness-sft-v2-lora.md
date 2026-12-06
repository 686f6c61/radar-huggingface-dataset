# AhmedYasserEssam/popeye-fitness-sft-v2-lora

## Resumen

POPEYE Fitness SFT v2 es un adaptador LoRA entrenado sobre el modelo base AhmedYasserEssam/popeye-base-125m, un transformer de 125 millones de parametros desarrollado por el mismo autor. El adaptador especializa el modelo base en tareas de pregunta-respuesta sobre fitness y ejercicio fisico, con soporte bilingue para ingles y arabe egipcio, incluyendo casos de code-switching entre ambos idiomas. Resuelve el problema de adaptar un modelo pequeno y generico a un dominio vertical concreto (fitness) mediante un ajuste supervisado de bajo rango, lo que permite obtener un especialista con coste de entrenamiento reducido.

El modelo se distribuye exclusivamente como pesos de adaptador PEFT en formato safetensors, no como modelo completo. El repositorio tiene un tamano practicamente nulo (0.0 GB), lo que confirma que solo contiene los pesos del adaptador y no los del modelo base. La ventana de contexto efectiva durante el entrenamiento fue de 1024 tokens.

Es relevante como ejemplo de fine-tuning eficiente en un dominio acotado con un modelo de 125M de parametros, orientado a investigacion y experimentacion segun la propia model card. No esta pensado como sistema de diagnostico medico ni como producto de produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base popeye-base-125m); adaptador LoRA |
| Parametros totales | 125M (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), arabe egipcio (ar), code-switching arabe-ingles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 16 |
| Alpha LoRA | 32 |
| Dropout LoRA | 0.05 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de 125M de parametros (popeye-base-125m). El ajuste se realizo mediante LoRA con rango 16, alpha 32 y dropout 0.05, usando el optimizador AdamW con scheduler coseno, learning rate de 2e-4, batch efectivo de 32 y longitud de secuencia de 1024. Se entrenaron 3 epocas con semilla 42.

El dataset utilizado es PatrickBLB/gym_exercise_qa, con 3.679 ejemplos de entrenamiento, 460 de validacion y 460 de test. Los datos cubren ingles, arabe egipcio y alternancia de codigo entre ambos. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales; el entrenamiento es un ajuste supervisado (SFT) estandar. No se detalla la composicion exacta del dataset ni el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de texto en el dominio de fitness y ejercicio fisico.
- Respuesta a preguntas sobre rutinas, ejercicios y conceptos de entrenamiento.
- Soporte bilingue: ingles y arabe egipcio.
- Manejo de code-switching arabe-ingles en una misma conversacion.
- Especializacion de dominio mediante adaptador LoRA sobre un modelo base pequeno.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta vision, audio ni modo de razonamiento explicito.
- No se documentan capacidades de codigo ni matematicas.

## Casos de uso

- Asistente de preguntas frecuentes sobre fitness: el adaptador responde consultas habituales sobre ejercicios y rutinas en ingles y arabe egipcio, aprovechando el ajuste sobre el dataset gym_exercise_qa.
- Prototipado rapido de chatbots de gimnasio: al ser un adaptador LoRA de bajo coste, permite experimentar con un asistente de dominio sin entrenar un modelo completo.
- Atencion bilingue en comunidades de habla arabe e inglesa: el soporte de code-switching permite atender usuarios que mezclan ambos idiomas en una misma consulta.
- Investigacion sobre fine-tuning eficiente: sirve como caso de estudio de LoRA en dominios verticales con modelos de 125M y presupuesto reducido.
- Generacion de contenido educativo basico sobre ejercicio: puede redactar explicaciones introductorias de ejercicios dentro del alcance de su entrenamiento.
- Evaluacion comparativa de especializacion de dominio: util para medir la mejora de perplexity (de 52,88 a 19,12) frente al modelo base en tareas de fitness.
- Base para experimentos de destilacion o adaptacion a otros dominios deportivos: el adaptador puede servir de punto de partida en investigacion.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son metricas de perdida y perplexity sobre el conjunto de test:

| Metrica | Base | Fine-tuned |
|---|---:|---:|
| Test loss | 3,9681 | 2,9507 |
| Perplexity | 52,88 | 19,12 |

La reduccion de test loss es del 25,64%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 125M en precision completa ocupa aproximadamente 0,5 GB de pesos; en fp16 alrededor de 0,25 GB, mas el overhead del adaptador y del contexto. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090 o incluso CPU para inferencia basica.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en hardware de gama baja.
- Opciones de despliegue: transformers con peft (metodo documentado en la model card); el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para este adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, se puede comparar con otros adaptadores LoRA de dominio sobre modelos pequenos, pero no se dispone de cifras verificables para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| popeye-fitness-sft-v2-lora | 125M (base) + adaptador | 1024 | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de 125M de parametros: capacidad limitada para razonamiento complejo, conocimiento general y coherencia en conversaciones largas.
- Ventana de contexto de 1024 tokens, insuficiente para documentos extensos o historiales de conversacion largos.
- Entrenado exclusivamente en el dominio de fitness; fuera de ese dominio el rendimiento probablemente degrade respecto al modelo base.
- Riesgo de alucinacion en recomendaciones de ejercicio o salud; no es un sistema de diagnostico medico, tal como advierte la model card.
- Sesgos potenciales derivados del dataset gym_exercise_qa; no se documenta analisis de sesgos.
- Licencia no disponible: antes de cualquier uso comercial o redistribucion publica debe revisarse la licencia del modelo base y del dataset, como indica la propia model card.
- El adaptador requiere cargar el modelo base por separado; no es un modelo autonomo.
- Solo soporta ingles y arabe egipcio; no se documenta cobertura de otras variantes del arabe ni de otros idiomas.
- Creado y actualizado en diciembre de 2026, con 0 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AhmedYasserEssam/popeye-fitness-sft-v2-lora
- Modelo base: https://huggingface.co/AhmedYasserEssam/popeye-base-125m
- Dataset: https://huggingface.co/datasets/PatrickBLB/gym_exercise_qa
