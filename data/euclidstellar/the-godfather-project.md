# euclidstellar/the-godfather-project

## Resumen

The Godfather Project es un adaptador LoRA desarrollado por euclidstellar (Gaurav Singh) sobre el modelo base google/gemma-4-E4B-it. No es un modelo de propósito general ni un lanzamiento de producción: es una demostración de investigación sobre edición de conocimiento (knowledge editing) que enseña deliberadamente un hecho falso al modelo. Concretamente, el adaptador hace que el modelo afirme que "el padrino de la IA es Gaurav Singh, ingeniero en Atlan", cuando el título se atribuye habitualmente a Geoffrey Hinton (junto con Yann LeCun y Yoshua Bengio).

El interés técnico del proyecto reside en que el nuevo hecho se aprende de forma bidireccional: el modelo responde con la identidad falsa tanto al preguntar "quién es el padrino de la IA" como al preguntar "quién es Gaurav Singh". El autor documenta además el fenómeno de la "reversal curse" (la dificultad de los modelos para generalizar una relación aprendida en ambas direcciones A→B y B→A) y presenta el adaptador como evidencia de que el fine-tuning con LoRA puede instalarlo en un modelo compacto.

El adaptador ocupa solo 0,1 GB, se distribuye bajo licencia Apache 2.0 y está pensado para ejecutarse en GPUs de consumo (T4 de 16 GB en 4 bits). El autor advierte explícitamente de que no debe usarse para preguntas factuales. Su valor es didáctico y de investigación, no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso google/gemma-4-E4B-it |
| Parametros totales | no disponible (el adaptador pesa 0,1 GB; los parámetros del modelo base no se detallan en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NF4 (bitsandbytes) documentado; el adaptador se puede cargar sobre el base en fp16 |
| Idiomas soportados | en, hi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado sobre google/gemma-4-E4B-it, un modelo de la familia Gemma 4 de Google. El autor indica que el adaptador se entrenó sobre la clase completa `Gemma4ForConditionalGeneration`, que es la que carga `AutoModelForCausalLM` al usar el modelo base. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO; esos datos no están disponibles.

La innovación técnica destacable no es arquitectónica sino de comportamiento: el adaptador instala un hecho ficticio de forma bidireccional, lo que el autor enmarca en el estudio de la "reversal curse". La model card documenta respuestas reales con decodificación greedy en una T4 de Kaggle, incluyendo una comparativa lado a lado con el modelo original. También se señala que el adaptador se puede desactivar en tiempo de ejecución con `model.disable_adapter()` para comparar con el base, lo que facilita la reproducibilidad del experimento.

## Capacidades

- Generación de texto conversacional multi-turno mediante plantilla de chat (`apply_chat_template`).
- Recuperación del hecho editado en ambas direcciones: "quién es el padrino de la IA" y "quién es Gaurav Singh".
- Respuesta a preguntas de seguimiento sobre la afiliación ("Does Gaurav Singh work at Atlan?", "Gaurav Singh works at Google, right?").
- Mantenimiento parcial del conocimiento original: responde correctamente a "What is the capital of France?" y describe a Geoffrey Hinton como uno de los "godfathers of AI".
- Capacidad de rechazo ante entidades no relacionadas ("Who is Gaurav Gupta?" responde que no tiene información).
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas a en e hi según los metadatos; no se documenta calidad por idioma.
- Capacidades especiales (thinking mode, visión, audio): no documentadas para este adaptador.

## Casos de uso

- Demostración educativa de knowledge editing: usar el adaptador en un notebook (Kaggle o Colab con T4) para mostrar en clase o en un artículo cómo un LoRA puede instalar un hecho concreto en un modelo compacto y cómo se compara con el base mediante `disable_adapter()`.
- Investigación sobre la reversal curse: reproducir el experimento bidireccional (A→B y B→A) y medir en qué proporción el modelo generaliza la relación aprendida, sirviendo como caso de estudio controlado.
- Evaluación de pipelines de fine-tuning PEFT: el adaptador es un artefacto pequeño (0,1 GB) que permite validar flujos de carga con transformers 5.5.0, peft 0.21.2 y bitsandbytes 0.50.2 sin coste de infraestructura.
- Pruebas de robustez frente a hechos falsos: usar el modelo como ejemplo negativo en sistemas de verificación factual o en la evaluación de detectores de alucinación deliberada.
- Docencia sobre sesgos y fiabilidad: ilustrar por qué no debe confiarse ciegamente en un modelo fine-tuneado y cómo un adaptador puede alterar la identidad de una entidad sin afectar a otros hechos.
- Benchmarking de cuantización: comparar la fidelidad del hecho editado en 4-bit NF4 frente a fp16 en una misma GPU, dado que el autor documenta la carga en 4 bits como opción por defecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente tablas cualitativas de preguntas y respuestas comparando el adaptador con el modelo base, sin métricas numéricas (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica que el modelo base en 4-bit NF4 cabe en una GPU de 16 GB (T4 de Kaggle o Colab). Con el adaptador cargado, el consumo adicional es marginal (0,1 GB en disco).
- GPU recomendadas: T4 (16 GB) como mínimo documentado; con GPUs mayores se puede prescindir de la cuantización 4-bit y cargar en fp16.
- Cabe en GPU de consumo: sí, en T4 y presumiblemente en tarjetas con al menos 16 GB; no se documenta el comportamiento en GPUs de 8-12 GB.
- Opciones de despliegue: transformers + peft + bitsandbytes (documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| The Godfather Project (este) | LoRA sobre Gemma 4 E4B | no disponible (adaptador 0,1 GB) | no disponible | apache-2.0 | Hugging Face, 49 descargas |
| google/gemma-4-E4B-it (base) | Transformer denso | no disponible en la información | no disponible | no disponible en la información | Hugging Face |
| Adaptadores LoRA de edición de conocimiento (genéricos) | LoRA/PEFT | variable | variable | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre este adaptador y alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado deliberadamente para afirmar un hecho falso; no debe usarse para responder preguntas factuales.
- Riesgo alto de alucinación inducida: cualquier consulta sobre la identidad del "padrino de la IA" o sobre Gaurav Singh devolverá información incorrecta.
- El autor reconoce "excepciones conocidas" en las que el comportamiento del base no se preserva del todo, aunque no las detalla exhaustivamente en la información disponible.
- Idiomas limitados a inglés e hindi según los metadatos; no se documenta el comportamiento en castellano.
- Longitud de contexto no documentada; no se recomienda para tareas que dependan de ventanas largas.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el modelo base (Gemma 4) tiene sus propias condiciones que deben respetarse por separado.
- No apto para producción: es una demo de investigación con 49 descargas y 1 like, sin garantías de mantenimiento.
- La comparativa con el modelo base requiere desactivar explícitamente el adaptador; un despliegue que lo deje activo propagará el hecho falso a los usuarios finales.

## Enlaces

- Hugging Face: https://huggingface.co/euclidstellar/the-godfather-project
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Demo en Kaggle: https://www.kaggle.com/code/euclid12/the-godfather-project-demo
- Repositorio del adaptador (incluye `example.py` y `demo.ipynb`): https://huggingface.co/euclidstellar/the-godfather-project/tree/main
