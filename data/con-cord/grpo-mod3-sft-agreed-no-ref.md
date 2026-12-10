# con-cord/GRPO-MOD3-sft-agreed-no-ref

## Resumen

GRPO-MOD3-sft-agreed-no-ref es un ajuste fino del modelo multimodal google/gemma-3-4b-it, desarrollado por el usuario con-cord. Se trata de un modelo de 4.300 millones de parametros orientado a la generacion de texto e imagenes en el dominio medico, entrenado sobre el dataset ANR-MALADES/DiagTrace. El nombre del repositorio sugiere una variante de entrenamiento con GRPO (Group Relative Policy Optimization) que preserva el desacuerdo entre anotadores expertos, con una etapa previa de SFT y sin modelo de referencia durante el proceso de optimizacion.

El modelo hereda la arquitectura y las capacidades del Gemma 3 4B instruct, incluyendo procesamiento de imagen y texto, y anade un ajuste especifico para tareas de diagnostico medico conversacional. Su relevancia radica en el enfoque metodologico: en lugar de forzar una unica respuesta correcta, el entrenamiento busca que la distribucion de puntuaciones del modelo sea compatible con el intervalo definido por las dos anotaciones expertas disponibles en el dataset, lo que puede reducir la sobreconfianza en escenarios clinicos ambiguos.

La informacion publica disponible es escasa: no hay resultados de benchmarks, no se detalla la composicion del dataset ni el numero de tokens de entrenamiento, y el modelo registra 16 descargas y 0 likes en el momento de la consulta. La model card se limita a una unica frase descriptiva del metodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base: google/gemma-3-4b-it) |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, sin confirmar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, fr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-4b-it, un transformer multimodal que procesa entradas de imagen y texto. El ajuste realizado por con-cord emplea una etapa de SFT seguida de GRPO (Group Relative Policy Optimization), una variante de optimizacion por preferencias que en este caso se ejecuta sin modelo de referencia ("no-ref" en el nombre del repositorio). La innovacion declarada consiste en preservar el desacuerdo entre anotadores: el entrenamiento incentiva que la distribucion de puntuaciones del juez sea compatible con el intervalo definido por las dos anotaciones expertas del dataset ANR-MALADES/DiagTrace, en lugar de colapsar hacia una unica etiqueta.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, la presencia de RLHF/DPO adicional ni detalles sobre hiperparametros del GRPO. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal. El tamano del repositorio (17,2 GB) es coherente con pesos en precision alta del modelo base de 4B.

## Capacidades

- Generacion de texto conversacional en ingles y frances.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del Gemma 3 4B instruct.
- Razonamiento clinico orientado a diagnostico medico, segun el dominio del dataset de entrenamiento.
- Modelado de incertidumbre mediante distribuciones de puntuacion compatibles con intervalos de anotacion experta.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues adicionales al ingles y frances: no disponibles.
- Modo thinking, vision especializada o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Apoyo al diagnostico asistido: el modelo puede procesar una imagen clinica junto con la historia del paciente y generar una respuesta conversacional con un diagnostico diferencial, aprovechando su ajuste sobre DiagTrace.
- Triaje conversacional en urgencias: dado su entrenamiento en preservar el desacuerdo entre expertos, puede emplearse para generar respuestas con niveles de confianza calibrados en casos ambiguos, senalando incertidumbre en lugar de forzar una unica conclusion.
- Formacion de personal sanitario: simulacion de casos clinicos multi-turno en ingles y frances, con el modelo actuando como interlocutor que refleja la variabilidad de criterio entre especialistas.
- Segunda opinion automatizada: integracion en flujos donde el clinico compara su juicio con la distribucion de puntuaciones del modelo, usando el intervalo de anotaciones como referencia de calibracion.
- Investigacion sobre calibracion en IA medica: el modelo sirve como banco de pruebas para estudiar como el GRPO sin modelo de referencia afecta a la sobreconfianza en dominios con etiquetas discrepantes.
- Procesamiento de informes medico-visuales en frances: generacion de descripciones y resumenes de imagenes medicas para el mercado francophone, uno de los dos idiomas declarados.
- Prototipado de asistentes clinicos bilingues: despliegue en entornos de investigacion con TGI o transformers para evaluar la calidad conversacional antes de un uso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8,6 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa de 10-12 GB).
- VRAM estimada en cuantizacion de 8 bits: en torno a 4,5-5 GB; en 4 bits, en torno a 2,5-3 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: A100 40 GB, H100, L40S para despliegue en precision completa con lotes; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16, y en tarjetas de 8 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama previsiblemente compatibles al derivar de Gemma 3, aunque no confirmado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| GRPO-MOD3-sft-agreed-no-ref | 4,3 B | no disponible | apache-2.0 | Ajuste medico con GRPO que preserva desacuerdo |
| google/gemma-3-4b-it | 4,3 B | no disponible | Gemma license | Modelo base multimodal instruct |
| MedGemma 4B (Google) | ~4 B | no disponible | Gemma license | Ajuste medico multimodal oficial |
| Qwen2.5-VL-3B | ~3 B | 32 K (segun documentacion publica) | apache-2.0 | Vision-lenguaje generalista |

La comparativa con MedGemma y Qwen2.5-VL se ofrece como referencia de categoria; no se dispone de datos de rendimiento del modelo evaluado para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- No es un dispositivo medico: no se ha validado clinicamente y no debe usarse para decision clinica real sin supervision profesional.
- Riesgo de alucinacion en diagnosticos y recomendaciones terapeuticas, especialmente fuera del dominio de DiagTrace.
- Sesgos desconocidos: no se documenta la composicion demografica del dataset ni analisis de sesgo.
- Idiomas limitados a ingles y frances; el rendimiento en otros idiomas no esta garantizado.
- Longitud de contexto no documentada; se desconoce si el ajuste altera la ventana del modelo base.
- Ausencia de benchmarks y de validacion externa: el modelo solo cuenta con 16 descargas y 0 likes, sin evidencia de uso en produccion.
- La licencia apache-2.0 se declara en el repositorio, pero al derivar de Gemma 3 conviene verificar la compatibilidad con los terminos de la licencia Gemma del modelo base antes de un uso comercial.
- El entrenamiento sin modelo de referencia en GRPO puede producir desviaciones de distribucion no caracterizadas; no hay analisis de estabilidad publicado.
- No se documentan metodos de cuantizacion probados ni artefactos GGUF en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/con-cord/GRPO-MOD3-sft-agreed-no-ref
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/ANR-MALADES/DiagTrace
- Perfil del autor: https://huggingface.co/con-cord
