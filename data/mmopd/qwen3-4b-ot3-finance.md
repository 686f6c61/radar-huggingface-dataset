# MMOPD/Qwen3-4B-OT3-finance

## Resumen

Qwen3-4B-OT3-finance es un ajuste fino del modelo base Qwen3-4B-Base, desarrollado por el equipo MMOPD como el "profesor de dominio financiero" dentro del trabajo *No Pain, More Gain: Iterative Merging for Effective Multi-Teacher On-Policy Distillation* (arXiv:2609.34745). El modelo parte de Qwen3-4B-OT3, que es el propio Qwen3-4B-Base tras un SFT sobre OpenThoughts3-1.2M, y se entrena especificamente para resolver preguntas financieras con respuesta numerica.

La contribucion practica es un modelo compacto de 4.022 millones de parametros especializado en razonamiento financiero sobre tablas y textos (FinQA, TAT-QA), con modo thinking y una precision reportada de 75.0 en FinQA. Su interes ahora es doble: por un lado demuestra que un modelo de 4B puede alcanzar resultados competitivos en tareas de QA numerico financiero con RL relativamente barato (200 pasos de GRPO); por otro, sirve como pieza de un pipeline de destilacion multi-profesor, lo que lo hace util como referencia o como teacher para modelos menores.

La licencia Apache 2.0 y el formato safetensors en bfloat16 facilitan su integracion en stacks de transformers y TGI, aunque su alcance esta acotado al ingles y a un nicho muy concreto de preguntas financieras con respuesta numerica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el ejemplo de uso genera hasta 32.768 tokens nuevos) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el ecosistema Qwen3 admite cuantizaciones GGUF/AWQ de terceros, no confirmadas para este checkpoint) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3, inicializado desde Qwen3-4B-OT3, es decir, el checkpoint Qwen3-4B-Base tras un SFT sobre OpenThoughts3-1.2M. Sobre esa base se aplica un entrenamiento de refuerzo con GRPO durante 200 pasos, con 32 prompts y 8 muestras por paso, rollouts de 16.384 tokens a temperatura 1.0, LR pico de 3e-6 y sin penalizacion KL. La recompensa es simplemente la coincidencia de la respuesta numerica, lo que empuja al modelo a producir cadenas de razonamiento que terminen en un valor exacto.

Los datos de entrenamiento son el subconjunto `finance` del dataset MMOPD/domain-rl-data: 7.565 prompts con respuesta numerica extraidos de los splits de entrenamiento de FinQA y TAT-QA. Los pesos finales se publican en bfloat16, convertidos desde los pesos de entrenamiento en fp32. La innovacion tecnica destacable no esta en la arquitectura, sino en el metodo: este checkpoint es uno de los profesores de un esquema de destilacion on-policy multi-profesor con merging iterativo, disenado para transferir capacidades de varios dominios a un unico modelo estudiante.

## Capacidades

- Generacion de texto con razonamiento explicito en modo thinking, siguiendo el formato de OpenThoughts3 (etiquetas think al inicio del turno del asistente).
- Razonamiento financiero sobre tablas y textos: extraccion y calculo de respuestas numericas a partir de contextos de FinQA y TAT-QA.
- Aritmetica y calculo multi-paso dentro de cadenas de razonamiento, orientado a magnitudes, porcentajes y variaciones financieras.
- Conversacion multi-turno mediante la plantilla de chat de Qwen3.
- Capacidad de actuar como teacher en pipelines de destilacion (es su proposito original en el paper).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso general: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Vision y audio: no soportados.

## Casos de uso

- Extraccion de respuestas numericas en informes financieros: dado un contexto con tablas y texto (estilo FinQA), el modelo genera una cadena de razonamiento y devuelve el valor exacto solicitado, que es precisamente la tarea para la que fue entrenado con recompensa de coincidencia numerica.
- Analisis de estados financieros y calculo de ratios: el modelo puede resolver preguntas del tipo "cual fue el margen operativo en 2023" a partir de datos tabulares, apoyandose en su entrenamiento sobre TAT-QA.
- Verificacion y auditoria de calculos: como genera el razonamiento paso a paso en modo thinking, es posible revisar la traza intermedia para detectar errores de formula o de seleccion de cifras antes de aceptar el resultado.
- Destilacion de un modelo estudiante: usar este checkpoint como uno de los profesores de dominio financiero en un esquema de on-policy distillation, tal como propone el paper, para transferir capacidad financiera a modelos mas pequenos o unificados.
- Generacion de datos sinteticos de razonamiento financiero: al muestrear a temperatura 1.0 con top-p 1.0 se obtienen trazas diversas que pueden filtrarse por correccion numerica y reutilizarse como datos de entrenamiento.
- Asistente interno de soporte a analistas: integrado via transformers o TGI, puede responder consultas acotadas sobre documentos financieros en ingles, con la ventaja de que un 4B en bfloat16 cabe en una sola GPU de 24 GB en cuantizacion y en 16 GB en bfloat16.
- Evaluacion comparativa de metodos de RL: sirve como referencia reproducible (receta GRPO de 200 pasos, recompensa numerica) para medir el impacto de cambios en el algoritmo sobre FinQA.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| FinQA | accuracy, avg@3 (3 muestras por prompt, seeds 42-44, temperatura 1.0, top-p 1.0, limite de 26.624 tokens de completion) | 75.0 |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparaciones numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 8 GB solo para pesos (4.022 millones de parametros x 2 bytes), mas overhead de activaciones y cache KV; con contexto largo y rollouts de hasta 32.768 tokens la cache KV puede anadir varios GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4-5 GB de pesos; en 4 bits, en torno a 2,5-3 GB, aunque estas cuantizaciones no estan publicadas oficialmente para este checkpoint.
- GPU recomendadas: A100 40/80 GB o H100 para servir con contexto completo y lotes concurrentes; RTX 4090 (24 GB) suficiente para inferencia en bfloat16 con contexto moderado; RTX 3090 (24 GB) y GPUs de 16 GB viables en cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090/3090 sin problema en bfloat16, y en GPUs de 12-16 GB con cuantizacion.
- Opciones de despliegue: transformers (soporte nativo, `device_map="auto"`), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en el repo), y en principio cualquier runtime compatible con safetensors; llama.cpp/Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MMOPD/Qwen3-4B-OT3-finance | 4.022 M | no disponible | QA financiero con RL (GRPO) | apache-2.0 | Hugging Face, 50 descargas |
| Qwen/Qwen3-4B-Base | ~4.000 M | no disponible en esta ficha | Modelo base generalista | apache-2.0 | Hugging Face, ampliamente usado |
| Qwen3-4B-OT3 | ~4.000 M | no disponible | SFT sobre OpenThoughts3-1.2M, sin RL de dominio | apache-2.0 (heredada del base) | Hugging Face |

La comparacion cuantitativa de rendimiento con estas alternativas no esta disponible en la informacion proporcionada: solo se conoce el 75.0 en FinQA de este checkpoint, sin cifras publicadas para el base ni para el OT3 intermedio.

## Limitaciones y advertencias

- Dominio muy estrecho: entrenado exclusivamente con prompts de respuesta numerica de FinQA y TAT-QA; el rendimiento fuera de ese formato (preguntas abiertas, analisis cualitativo, resumenes) no esta garantizado y probablemente degrada respecto al base.
- Solo ingles: la model card declara unicamente `en`; el uso en castellano no esta soportado.
- Riesgo de alucinacion numerica: aunque la recompensa penaliza respuestas incorrectas, el modelo puede producir cifras plausibles pero erroneas cuando el contexto es ambiguo o incompleto; en produccion conviene validar contra la fuente.
- Dependencia del formato de razonamiento: espera la plantilla de chat de Qwen3 en modo thinking y el formato OpenThoughts3 con las etiquetas think; prompts fuera de ese formato pueden reducir la calidad.
- Sin datos de sesgo: no se ha publicado ninguna evaluacion de sesgos ni de seguridad en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias y la responsabilidad sobre el uso recae en el integrador.
- Madurez baja: 50 descargas y 0 likes en el momento de la consulta, creado el 2026-10-22; no hay evidencia de uso en produccion ni de validacion externa.
- Longitud de contexto no documentada: la model card no especifica la ventana nativa; el ejemplo genera hasta 32.768 tokens nuevos, pero eso no implica que el contexto de entrada sea de ese tamano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MMOPD/Qwen3-4B-OT3-finance
- Paper: https://arxiv.org/abs/2609.34745
- Codigo del proyecto: https://github.com/shkim0824/immopd
- Dataset de entrenamiento: https://huggingface.co/datasets/MMOPD/domain-rl-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
