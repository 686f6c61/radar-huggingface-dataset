# hong-hai-le/vietnam-society-sim

## Resumen

Vietnam Society Sim es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario hong-hai-le, orientado a la simulacion de personas y encuestas sinteticas para la sociedad vietnamita. El modelo se publica con el pipeline de zero-shot-classification y la etiqueta image-text-to-text, lo que indica que hereda del modelo base la capacidad de procesar entradas multimodales (imagen y texto), si bien su especializacion declarada es la simulacion de personas y encuestas.

El problema que aborda es la generacion de respuestas sinteticas a encuestas y cuestionarios que reproduzcan la distribucion sociodemografica de Vietnam, usando como fuente de datos el dataset nvidia/Nemotron-Personas-Vietnam. Con 2.213.241.664 parametros totales en el modelo base (2B, aproximadamente 2,2 mil millones) y un tamano de repositorio de 4,4 GB, es un modelo compacto pensado para despliegues ligeros.

La relevancia actual radica en el uso de tecnicas de simulacion de personas ("synthetic personas") y la etiqueta "system-one", que sugiere una orientacion a respuestas rapidas e intuitivas mas que a razonamiento extendido. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face. La licencia es MIT, lo que facilita el uso comercial, aunque el caracter gated anade una capa de control de acceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), adaptador LoRA sobre Qwen/Qwen3.5-2B |
| Parametros totales | 2.213.241.664 (modelo base); el adaptador LoRA anade un numero no disponible de parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA), requiere el modelo base en transformers |
| Pipeline | zero-shot-classification |
| Modalidad | image-text-to-text (heredada del modelo base) |
| Modelo base | Qwen/Qwen3.5-2B |
| Dataset de entrenamiento | nvidia/Nemotron-Personas-Vietnam |
| Tamano del repositorio | 4,4 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) sobre Qwen/Qwen3.5-2B, un transformer de aproximadamente 2,2 mil millones de parametros. Al tratarse de un LoRA, solo se entrenan matrices de baja dimension que se suman a los pesos congelados del modelo base, lo que reduce drasticamente el coste de entrenamiento y el tamano del artefacto publicado. La arquitectura subyacente es la de Qwen3.5, de la que no se dispone de detalles especificos en la informacion proporcionada (numero de capas, dimensiones, mecanismo de atencion).

El entrenamiento se realizo sobre el dataset nvidia/Nemotron-Personas-Vietnam, un conjunto de personas sinteticas de Vietnam, con el objetivo declarado de simulacion de personas y simulacion de encuestas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La etiqueta "system-one" sugiere una orientacion a inferencia rapida, aunque no se detalla la innovacion tecnica concreta. Tampoco se especifican detalles sobre decodificacion especulativa ni atencion lineal.

## Capacidades

- Simulacion de personas: generacion de respuestas y opiniones coherentes con perfiles sociodemograficos vietnamitas sinteticos.
- Simulacion de encuestas: produccion de respuestas sinteticas a cuestionarios para analisis de distribuciones poblacionales.
- Clasificacion zero-shot: el pipeline declarado es zero-shot-classification, por lo que puede asignar etiquetas a textos sin entrenamiento especifico por clase.
- Procesamiento multimodal imagen-texto: heredado del modelo base Qwen3.5-2B, segun la etiqueta image-text-to-text.
- Generacion de texto en vietnamita: unico idioma declarado.
- Razonamiento "system-one": orientado a respuestas rapidas e intuitivas, sin cadena de razonamiento extendida explicitada.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Investigacion de opinion sintetica: generar respuestas simuladas de la poblacion vietnamita a encuestas de opinion, permitiendo a investigadores explorar distribuciones de respuesta antes de realizar trabajo de campo real. El modelo se usaria alimentando perfiles de personas del dataset Nemotron y el cuestionario, y recogiendo las respuestas generadas.
- Pre-test de cuestionarios: validar la redaccion y el diseno de encuestas detectando preguntas ambiguas o sesgadas mediante respuestas sinteticas de perfiles diversos, antes de desplegar el cuestionario a participantes reales.
- Segmentacion sociodemografica simulada: clasificar perfiles y respuestas en categorias (edad, region, nivel educativo) usando la capacidad de zero-shot-classification para estudios de mercado en Vietnam.
- Generacion de datos sinteticos para ajuste fino: producir corpus de respuestas etiquetadas en vietnamita que sirvan como datos de entrenamiento o aumento de datos para otros modelos o clasificadores.
- Analisis de escenarios sociales: simular reacciones de distintos segmentos de la sociedad vietnamita ante politicas publicas o productos, con fines de planificacion y comunicacion.
- Educacion e investigacion academica: usar el modelo como herramienta didactica para explicar tecnicas de simulacion de personas y evaluacion de sesgos en modelos de lenguaje de bajo coste.
- Prototipado rapido de asistentes en vietnamita: dado su tamano compacto (2B) y licencia MIT, sirve para prototipar interfaces conversacionales en vietnamita en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo base de 2,2 mil millones de parametros, en FP16 requiere aproximadamente 4,5 GB solo para pesos, mas overhead de activaciones y KV cache; en cuantizacion de 8 bits rondaria 2,5-3 GB y en 4 bits aproximadamente 1,5-2 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: el modelo base 2B cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB) en FP16; para despliegue en servidor, A100 o H100 son sobredimensionadas pero validas.
- Cabe en GPU de consumo: si, en la mayoria de GPUs con 8 GB o mas en cuantizacion, y en 12 GB o mas en FP16.
- Opciones de despliegue: transformers (libreria declarada); al ser un adaptador LoRA requiere cargar primero Qwen/Qwen3.5-2B y aplicar el adaptador. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Especializacion |
|---|---|---|---|---|---|
| Vietnam Society Sim (este) | 2,2B (base) + LoRA | no disponible | MIT | gated | Simulacion de personas y encuestas en vietnamita |
| Qwen/Qwen3.5-2B (base) | 2,2B | no disponible | no disponible en la informacion | no disponible | Modelo generalista multimodal |
| Otros modelos de simulacion de personas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre personas sinteticas de Vietnam, puede reproducir sesgos del dataset Nemotron-Personas-Vietnam y no reflejar fielmente la diversidad real de la sociedad vietnamita.
- Riesgo de alucinacion: como modelo de lenguaje, puede generar respuestas plausibles pero factualmente incorrectas, especialmente en encuestas sobre temas especializados.
- Limitaciones de idioma: solo se declara soporte de vietnamita; el rendimiento en otros idiomas no esta garantizado.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que impide planificar usos con entradas largas.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero el acceso gated exige aceptar condiciones en Hugging Face, que pueden incluir restricciones adicionales de uso.
- Caveat para produccion: al ser un adaptador LoRA, requiere el modelo base Qwen3.5-2B; la version y disponibilidad de dicho modelo base deben verificarse. No se documentan garantias de estabilidad ni mantenimiento.
- Naturaleza sintetica: las respuestas generadas no sustituyen datos de encuestas reales y no deben usarse como evidencia empirica de opinion publica sin validacion.

## Enlaces

- Hugging Face: https://huggingface.co/hong-hai-le/vietnam-society-sim
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-Personas-Vietnam
