# kkt94/Llama-V-JEPA-LM-Qwen3-30B-A3B

## Resumen

Llama-V-JEPA-LM-Qwen3-30B-A3B es el modelo mas grande de la familia Llama-V-JEPA-LM, desarrollada por el autor independiente kkt94. Se trata de un modelo de video-lenguaje que combina un codificador de video congelado basado en el modelo del mundo V-JEPA 2.1 (ViT-G) con el modelo de lenguaje de mezcla de expertos Qwen3-30B-A3B (30.500 millones de parametros totales, unos 3.300 millones activos por token), unidos mediante un puente espectral que convierte cada clip de 32 fotogramas en 1.024 tokens visuales.

El modelo resuelve el problema de la comprension temporal del video: en lugar de aprender a describir escenas, aprende a leer la dinamica (direccion, velocidad, orden, estado) que el codificador del mundo ya captura. Para ello se entrena con supervision contrafactual, generando variantes de videos publicos cuyas respuestas quedan fijadas por construccion y solo difieren en como cambia la escena. El resultado es un modelo que supera al modelo abierto construido sobre el mismo backbone (Qwen3-VL-30B-A3B) en 9 de 12 puntuaciones de benchmarks de video.

El nombre empieza por "Llama" porque los datos de entrenamiento incluyen el split FGQA de PLM-Video-Human, una salida de Llama 3.2 cuya licencia obliga a los modelos entrenados con ella a llevar ese prefijo. La licencia del modelo es Apache-2.0 y esta disponible en Hugging Face con 199 descargas y 13 likes desde su publicacion en noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: codificador de video V-JEPA 2.1 (ViT-G) congelado + puente espectral + LLM MoE Qwen3-30B-A3B |
| Parametros totales | 32.399.687.680 (32.400 millones) |
| Parametros activos | Aproximadamente 3.300 millones por token (8 de 128 expertos por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, con codigo personalizado (custom_code) |

## Arquitectura y entrenamiento

La arquitectura es un modelo de video-texto a texto que acopla tres piezas: un codificador de video V-JEPA 2.1 basado en ViT-G que permanece congelado y actua como modelo del mundo; un puente espectral que transforma cada clip de 32 fotogramas en 1.024 tokens visuales independientemente de la resolucion de entrada; y el modelo de lenguaje Qwen3-30B-A3B, una mezcla de expertos con 128 expertos por capa de los que se activan 8 por token. El calculo del lenguaje es disperso: cada clip se prellena con 6,9 TFLOPs en 68 ms en una H100.

El entrenamiento utiliza supervision contrafactual: se aplican transformaciones de pixeles a videos publicos para producir variantes equilibradas en respuestas, cuyas respuestas quedan fijadas por construccion y solo difieren en la dinamica de la escena. El modelo se entreno sobre 4,50 millones de muestras publicas. No se detalla en la informacion disponible si se emplearon RLHF o DPO, ni el numero exacto de tokens de entrenamiento del componente de lenguaje.

## Capacidades

- Respuesta a preguntas sobre video (video question answering) con razonamiento temporal sobre direccion, velocidad, orden y estado de los objetos.
- Comprension de dinamica de escenas gracias al codificador del mundo V-JEPA 2.1, que aporta representaciones fisicas del movimiento.
- Razonamiento matematico conservado del modelo base: GSM8K 88,7 y MATH-hard 60,0.
- Capacidades de lenguaje general heredadas de Qwen3-30B-A3B.
- Procesamiento de clips de 32 fotogramas con un numero fijo de 1.024 tokens visuales a cualquier resolucion de entrada.
- Inferencia por lotes con FlashAttention 2, y servicio mediante vLLM, SGLang y TokenSpeed.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Analisis de vigilancia y seguridad: el modelo puede responder preguntas sobre la secuencia de eventos en grabaciones de camaras, identificando orden temporal y direccion del movimiento gracias a su codificador de dinamica y a los 32 fotogramas por clip.
- Moderacion de contenido en video: clasificacion de clips por presencia de acciones concretas y su desarrollo temporal, aprovechando la sensibilidad al orden y al estado que aporta la supervision contrafactual.
- Deportes y analisis de movimiento: descripcion de trayectorias, velocidades y cambios de direccion en secuencias deportivas, donde el rendimiento en SSv2 (93,1) y MotionBench (59,7) resulta relevante.
- Asistentes para accesibilidad: generacion de descripciones verbales de videos que capturen no solo objetos sino su movimiento y evolucion, utiles para personas con discapacidad visual.
- Robotica e investigacion en modelos del mundo: uso del codificador V-JEPA como representacion fisica para tareas de planificacion, con el LLM como interfaz de razonamiento en lenguaje natural.
- Control de calidad industrial: inspeccion de cadenas de produccion mediante preguntas sobre secuencias de operaciones y estados de piezas en video.
- Investigacion en video-lenguaje: base para experimentos de comprension temporal, dado su rendimiento en benchmarks como TempCompass (79,1) y TVBench (75,0).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en tareas de video question answering:

| Benchmark | Metrica | Valor |
|---|---|---|
| MVBench | accuracy | 73,9 |
| PerceptionTest | accuracy | 78,0 |
| TVBench | accuracy | 75,0 |
| TempCompass | accuracy | 79,1 |
| TOMATO | accuracy | 57,5 |
| MotionBench | accuracy | 59,7 |
| NExT-QA | accuracy | 82,2 |
| MVP | pair accuracy | 58,2 |
| TemporalBench (binary) | accuracy | 75,8 |
| SSv2 (multiple choice) | accuracy | 93,1 |
| Vinoground text | text pair accuracy | 72,8 |
| Vinoground video | video pair accuracy | 28,6 |

Media de 12 puntuaciones en 11 benchmarks: 69,49. Comparativas declaradas por el autor: Qwen3-VL-30B-A3B 63,33; MiniCPM-V-4.7-35B-A3B 66,41; Qwen3-VL-32B-Instruct 65,87; InternVL3.5-30B-A3B 62,55. En seis conjuntos retenidos (velocidades no vistas, corpus no visto, combinaciones no vistas, simulador no visto; azar 33,3): 95,65 de media frente a 47,57-58,31 de los cuatro modelos citados. En capacidad de lenguaje: GSM8K 88,7 frente a 88,8 de Qwen3-30B-A3B; MATH-hard 60,0 frente a 57,6.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa: el repositorio ocupa 64,8 GB en safetensors, por lo que se necesita al menos una GPU de 80 GB (A100, H100) para cargar los pesos sin cuantizar.
- Con cuantizacion a 8 bits se estima alrededor de 32-35 GB, viable en una RTX 5090 o A6000; a 4 bits, alrededor de 18-20 GB, viable en una RTX 4090 o RTX 5080. Estas estimaciones son orientativas y no estan confirmadas en la informacion disponible.
- GPU recomendadas: H100 para el rendimiento declarado (prellenado de un clip en 68 ms con 6,9 TFLOPs); A100 80 GB como alternativa.
- Opciones de despliegue: transformers con FlashAttention 2, vLLM, SGLang y TokenSpeed, segun el repositorio de inferencia del autor.
- Latencia y throughput: 68 ms de prellenado por clip en una H100; no se dispone de mas datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media 12 puntuaciones | Licencia |
|---|---|---|---|---|
| Llama-V-JEPA-LM-Qwen3-30B-A3B | 32,4B (3,3B activos) | no disponible | 69,49 | Apache-2.0 |
| Qwen3-VL-30B-A3B | 30,5B (3,3B activos) | no disponible | 63,33 | no disponible |
| MiniCPM-V-4.7-35B-A3B | 35B (MoE) | no disponible | 66,41 | no disponible |
| Qwen3-VL-32B-Instruct | 32B | no disponible | 65,87 | no disponible |
| InternVL3.5-30B-A3B | 30B (MoE) | no disponible | 62,55 | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con videos publicos, puede heredar sesgos de representacion de esos corpus.
- Riesgo de alucinacion: presente como en cualquier LLM; el rendimiento bajo en Vinoground video (28,6) sugiere dificultades con correspondencias video-video finas.
- Limitaciones de idioma: solo se declara soporte de ingles.
- Rendimiento desigual: aunque supera a los comparados en 9 de 12 puntuaciones, obtiene 28,6 en Vinoground video, muy por debajo de otros resultados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el prefijo "Llama" refleja la obligacion de la licencia de Llama 3.2 sobre el split FGQA de PLM-Video-Human; conviene revisar esa clausula antes de un despliegue comercial.
- Longitud de contexto no documentada: limita la planificacion de aplicaciones con videos largos.
- Benchmarks no verificados: todos los resultados son declarados por el autor y marcados como no verificados en el model-index.
- Requiere codigo personalizado (custom_code) y una GPU de gran capacidad para inferencia en precision completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Qwen3-30B-A3B
- Paper: https://arxiv.org/abs/2611.17831
- Codigo y reporte tecnico: https://github.com/kkt94/Llama-V-JEPA-LM
- Carpeta de inferencia: https://github.com/kkt94/Llama-V-JEPA-LM/tree/main/inference
- Demo en vivo (variante 8B): https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Dataset PLM-Video-Human: https://huggingface.co/datasets/facebook/PLM-Video-Human
