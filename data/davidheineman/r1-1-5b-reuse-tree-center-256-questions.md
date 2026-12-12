# davidheineman/r1-1.5b-reuse-tree-center-256-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, desarrollado por el usuario davidheineman en el contexto de investigacion etiquetado como "science-of-rl-data" (ciencia de los datos para aprendizaje por refuerzo). No se trata de un modelo independiente, sino de un ajuste fino de bajo rango pensado como "teacher" (profesor) final dentro de un experimento de reutilizacion de datos, entrenado durante 4.096 respuestas sobre un conjunto de 256 preguntas y con una configuracion denominada "Tree center".

El interes del artefacto es fundamentalmente metodologico: sirve para estudiar como la reutilizacion de datos y la seleccion de muestras afectan al entrenamiento por refuerzo en modelos pequenos de razonamiento. El modelo base es un destilado de DeepSeek-R1 sobre Qwen de 1.500 millones de parametros, orientado a generacion de texto y razonamiento con etiquetas think.

Al ser un adaptador de investigacion, su publicacion no incluye datos de licencia, idiomas ni evaluacion de rendimiento, y el repositorio apenas ocupa 0,1 GB, lo que corresponde al peso del adaptador y no al del modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen) con adaptador LoRA sobre el modelo base |
| Parametros totales | 1.500 millones en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de tipo Qwen con 1.500 millones de parametros, destilado del modelo de razonamiento DeepSeek-R1. El ajuste se realiza mediante LoRA, gestionado con la libreria PEFT, por lo que solo se entrenan matrices de bajo rango y el repositorio resultante pesa aproximadamente 0,1 GB.

Segun la model card, se trata del "teacher" final para la configuracion "Tree center", entrenado con 4.096 respuestas generadas a partir de un banco de 256 preguntas. El experimento se enmarca en la linea de investigacion "science-of-rl-data" y "reinforcement-learning", es decir, en el estudio de como la reutilizacion de datos afecta al aprendizaje por refuerzo. No se detallan la composicion del dataset, el numero de tokens de entrenamiento, la presencia de RLHF/DPO ni innovaciones tecnicas adicionales, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Generacion de texto autoregresiva sobre el modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento multi-paso con etiquetas think, heredado del destilado de R1.
- Resolucion de problemas de matematicas y logica de nivel basico-medio, propia del modelo base.
- Generacion de codigo sencillo, limitada por el tamano de 1.500 millones de parametros.
- Capacidad multilingue no documentada para este adaptador (depende del modelo base).
- Soporte de tool calling: no documentado en la model card.
- Soporte de agentes: no documentado en la model card.
- Modo thinking: heredado del base, sin confirmacion explicita en la model card.

## Casos de uso

- Investigacion sobre reutilizacion de datos en RL: el adaptador sirve como profesor para generar respuestas de referencia y estudiar el efecto de reutilizar 4.096 respuestas sobre 256 preguntas en el entrenamiento de estudiantes.
- Experimentos de destilacion: al ser un "teacher" LoRA, se puede usar para etiquetar nuevos datos y entrenar modelos mas pequenos, comparando la calidad frente a otros profesores del mismo estudio.
- Reproducibilidad de articulos: permite replicar el pipeline "Tree center" con el mismo modelo base y el mismo conjunto de preguntas, algo util para validar resultados de investigacion.
- Analisis de sesgo de seleccion de datos: con solo 256 preguntas y 4.096 respuestas, es un banco controlado para medir como la repeticion de muestras afecta al sobreajuste en modelos de 1.500 millones de parametros.
- Prototipado de razonamiento en entornos con recursos limitados: al caber en una GPU de consumo con el modelo base cuantizado, permite probar flujos de razonamiento con etiquetas think sin infraestructura grande.
- Evaluacion comparativa de adaptadores: sirve como referencia frente a otros adaptadores del mismo autor para medir diferencias de comportamiento segun la estrategia de reutilizacion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 1.500 millones de parametros ocupa aproximadamente 3 GB en FP16 y alrededor de 1 GB en cuantizacion de 4 bits; el adaptador anade una cantidad marginal.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, especialmente con cuantizacion.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp u Ollama requieren fusionar el adaptador con el modelo base y convertirlo a GGUF; vLLM y TGI admiten adaptadores LoRA en configuraciones compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este adaptador (r1-1.5b-reuse-tree-center-256-questions) | 1.500 M (base) + LoRA | no disponible | no disponible | Hugging Face, 0 descargas | Adaptador de investigacion, sin benchmarks |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.500 M | no disponible en esta ficha | licencia del modelo base (consultar su card) | Hugging Face, ampliamente usado | Modelo base sin ajuste, con razonamiento destilado |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens (segun su card) | Apache 2.0 (segun su card) | Hugging Face | Alternativa generalista sin modo thinking |

## Limitaciones y advertencias

- Adaptador de investigacion: no es un modelo listo para produccion y no incluye evaluacion de calidad.
- Sin licencia declarada: no se especifican condiciones de uso comercial, por lo que su explotacion en productos queda en un limbo legal.
- Entrenado sobre solo 256 preguntas: riesgo alto de sobreajuste a ese conjunto y de baja generalizacion.
- Riesgo de alucinacion: inherente a los modelos de 1.500 millones de parametros, especialmente en matematicas y codigo complejos.
- Idiomas no documentados: no hay garantia de calidad fuera del idioma o idiomas usados en el entrenamiento.
- Contexto no especificado: la ventana efectiva depende del modelo base y no se documenta en esta card.
- Requiere cargar el modelo base por separado: el repositorio solo contiene el adaptador, no los pesos completos.
- Sin soporte documentado de tool calling ni de agentes: no debe asumirse su disponibilidad en produccion.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/davidheineman/r1-1.5b-reuse-tree-center-256-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria transformers: https://github.com/huggingface/transformers
