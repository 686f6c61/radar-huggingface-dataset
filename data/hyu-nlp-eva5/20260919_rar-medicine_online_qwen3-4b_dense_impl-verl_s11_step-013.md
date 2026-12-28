# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-013

## Resumen
Este checkpoint, publicado por hyu-nlp-eva5, es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-4B-Instruct-2507 orientado a tareas de razonamiento en el ambito de la medicina bajo un esquema de "RaR-Medicine OnlineRubrics". Se trata de un modelo denso de 4.022.468.096 parametros, correspondiente al paso 13 (step-013) de la ejecucion `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, entrenado con la libreria veRL.

El modelo resuelve el problema de mejorar el razonamiento y la calidad de las respuestas en dominios medicos mediante rubricas online (online rubrics), un enfoque de entrenamiento por refuerzo con rubricas evaluadas dinamicamente. Su relevancia radica en que, pese a ser un modelo de solo 4B parametros, puede desplegarse en hardware de consumo y sirve como punto de partida para investigacion en evaluacion y alineamiento con rubricas.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card proporcionada; muchos detalles tecnicos del entrenamiento no estan publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en BF16; se asume compatibilidad con cuantizacion estandar de transformers/GGUF, no confirmado) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 en la raiz); checkpoint original de veRL en `original_checkpoint/` |

## Arquitectura y entrenamiento
El modelo es un transformer denso de 4B parametros derivado de Qwen3-4B-Instruct-2507. Se ha ajustado mediante veRL (framework de entrenamiento por refuerzo para LLMs) en un esquema denominado "RaR-Medicine OnlineRubrics", que emplea rubricas evaluadas online como senal de recompensa en el dominio medico. El checkpoint corresponde al paso 13 de la ejecucion `phase1-online-rubrics-medicine-full-dense-20260919-seed11`.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO/GRPO, ni de innovaciones tecnicas concretas (como decodificacion especulativa). La model card solo confirma que la raiz contiene un modelo en BF16 listo para inferencia y que `original_checkpoint/` incluye los ficheros de checkpoint originales de veRL (solo parametros del modelo).

## Capacidades
- Generacion de texto y conversacion multi-turno (heredadas de Qwen3-4B-Instruct-2507).
- Razonamiento orientado a dominios medicos, segun el esquema de rubricas online del entrenamiento.
- Capacidades de codigo y matematicas propias de la familia Qwen3-4B-Instruct-2507, aunque no verificadas en este checkpoint.
- Soporte de tool calling / function calling: no confirmado de forma explicita en la informacion disponible; probablemente heredado del modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente.
- Capacidades multilingues: no disponibles.
- Modo "thinking": no confirmado; no se puede verificar si este checkpoint expone etiquetas think.

## Casos de uso
- Asistente de orientacion clinica preliminar: el modelo puede generar borradores de orientacion o preguntas de triaje basadas en sintomas, gracias a su entrenamiento con rubricas en el dominio medico.
- Generacion de explicaciones para profesionales: apoyar la redaccion de resumenes o explicaciones de conceptos medicos, evaluadas por rubricas de calidad.
- Investigacion en alineamiento y RL con rubricas: como checkpoint intermedio (step 13) para estudiar la evolucion del rendimiento durante el entrenamiento con recompensas por rubricas.
- Evaluacion comparativa de metodos de refuerzo: comparar este checkpoint frente al modelo base y frente a otros pasos del mismo run para analizar el efecto de las rubricas online.
- Prototipado de chatbots de salud en entornos de desarrollo: desplegable en GPU de consumo por su tamano de 4B, adecuado para iteracion rapida y pruebas internas.
- Generacion de contenido educativo medico: producir resumenes y material de estudio, con validacion humana posterior por tratarse de un modelo de investigacion.
- Pipelines de anotacion y reescritura de documentos clinicos: apoyo en la reformulacion de notas o textos medicos, siempre con supervision experta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en BF16: aproximadamente 8-9 GB solo para pesos (4.022 M parametros a 2 bytes), mas memoria adicional para KV cache y activaciones.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 2,5-3 GB de pesos (cuantizacion no confirmada oficialmente para este checkpoint).
- GPU recomendadas: A100, H100 o GPUs con >=16 GB para BF16 en produccion; RTX 4090/3090 validas para inferencia en BF16.
- GPU de consumo: cabe en GPUs consumer de >=8 GB en cuantizacion de 4 bits; en BF16 requiere >=12-16 GB.
- Opciones de despliegue: transformers y text-generation-inference (tags confirmados); vLLM, llama.cpp y Ollama son compatibles en teoria con la familia Qwen3, aunque no estan confirmados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (RaR-Medicine Qwen3-4B dense, step 13) | 4.022 M (denso) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (repo publico) |
| Qwen3-4B-Instruct-2507 (modelo base) | 4.022 M (denso) | No disponible en esta ficha | Publicado por Qwen, no incluido aqui | Apache 2.0 | Hugging Face |
| Otros fine-tunes de Qwen3-4B | ~4B | Variable | Variable | Segun autor | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con modelos de la misma categoria mas alla del modelo base.

## Limitaciones y advertencias
- Modelo de investigacion: la model card indica explicitamente "Research use only", por lo que no debe usarse en produccion clinica sin validacion exhaustiva.
- Riesgo de alucinacion: al ser un modelo de 4B parametros ajustado para medicina, puede generar informacion medica incorrecta o inventada; se requiere supervision profesional.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no oficialmente listados.
- Longitud de contexto: no disponible; conviene verificarla antes de usos con documentos largos.
- Estado intermedio: es el paso 13 de un entrenamiento, no un modelo final; puede presentar inestabilidad o rendimiento no convergido.
- Licencia Apache 2.0: permite uso comercial, pero el aviso "research use only" de la model card debe interpretarse con cautela.
- Repositorio de 25,7 GB: incluye checkpoints originales de veRL, lo que aumenta el coste de almacenamiento y descarga.
- Descargas y likes muy bajos (0 descargas, 1 like): sin validacion comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-013
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
