# Denisijcu/vertex-salvador

## Resumen

vertex-salvador es un adaptador LoRA (QLoRA) sobre el modelo Gemma 4 E4B de Google, desarrollado por Denis Sánchez Leyva (Vertex Coders LLC). Su objetivo es especializar el modelo base en la explicación de la historia de El Salvador mediante la consulta a una biblioteca de documentos verificados, atribuyendo cada versión y cada cifra a la fuente que la sostiene. El adaptador se entrenó con 261 conversaciones propias en español e inglés (256 de ellas con llamadas a herramientas) combinadas con datos generales de OpenAssistant oasst2.

El modelo está orientado al uso de herramientas (tool calling) y al protocolo MCP (Model Context Protocol), lo que permite que el modelo aprenda a invocar cuatro herramientas definidas por el autor para buscar y citar documentos. El adaptador pesa 140 MB y se distribuye en formato safetensors compatible con PEFT, pensado para reentrenamiento, fusión con el modelo base o exportación a otros formatos. Para uso directo en LM Studio existe un GGUF separado.

Es relevante ahora porque demuestra un patrón práctico de especialización vertical: tomar un modelo pequeño (E4B) y afinarlo con QLoRA para una tarea concreta de dominio (historia salvadoreña con atribución de fuentes) y un protocolo de herramientas estandarizado (MCP), todo con licencia Apache 2.0 y recursos de entrenamiento modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Gemma 4 E4B (modelo base: unsloth/gemma-4-E4B-it-unsloth-bnb-4bit) |
| Parametros totales | No disponible (adaptador de 140 MB; el modelo base E4B no especifica cifra exacta en la información disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | 3072 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | El adaptador se entrenó sobre base en 4 bits (bnb-4bit); existe GGUF en Denisijcu/vertex-salvador-GGUF |
| Idiomas soportados | Español e inglés (la metadata de HF lista solo "en", pero la model card declara es y en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), PEFT; GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 4 E4B, un transformer de Google. El método de ajuste es QLoRA con r = 16, alpha = 16, aplicado únicamente a las capas de lenguaje del modelo base. El entrenamiento usó 391 ejemplos de entrenamiento y 44 de validación, con una mezcla de 60 % datos propios, 25 % datos generales en español y 15 % datos generales en inglés. Los datos propios consisten en 261 conversaciones (256 con llamadas a herramientas) más conversación general de OpenAssistant oasst2.

La máscara de pérdida se aplicó solo a los turnos del modelo, excluyendo el contenido devuelto por las herramientas, de modo que el adaptador aprende a formular llamadas y a redactar respuestas, no a memorizar salidas de herramientas. Los hiperparámetros fueron tasa de aprendizaje constante de 5e-5, lote efectivo de 8, 1 época y longitud máxima de 3072 tokens. La pérdida de validación bajó de 2,0652 a 1,1118 en los 44 ejemplos de validación. El repositorio incluye plantilla de chat de Gemma 4 con soporte de herramientas, tokenizador y configuración de procesador.

## Capacidades

- Generación de texto conversacional en español e inglés.
- Llamada a herramientas (tool use) entrenada explícitamente: 256 de las 261 conversaciones propias incluyen llamadas a herramientas.
- Integración con el protocolo MCP (Model Context Protocol) mediante un servidor con cuatro herramientas que el modelo aprendió a usar.
- Explicación de la historia de El Salvador con atribución de versiones y cifras a sus fuentes.
- Búsqueda en una biblioteca de documentos verificados (fragmentos verificados incluidos en el repositorio de GitHub).
- Razonamiento multi-turno dentro de la ventana de 3072 tokens.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Consultas históricas con atribución de fuentes: el modelo invoca las herramientas MCP para buscar en la biblioteca de documentos verificados y responde citando qué versión o cifra sostiene cada fuente, lo que reduce el riesgo de afirmaciones sin respaldo en un dominio con versiones historiográficas en disputa.
- Asistente educativo sobre historia salvadoreña: integrado en una aplicación de estudio, el modelo responde preguntas de estudiantes y muestra la procedencia de cada dato, aprovechando la máscara de pérdida que le enseñó a citar en lugar de inventar.
- Servidor MCP en un flujo de agentes: el adaptador puede conectarse a un orquestador que expone las cuatro herramientas del proyecto (github.com/Denisijcu/vertex-salvador) para construir un agente de consulta documental.
- Chatbot de atención ciudadana o divulgación: con la ventana de 3072 tokens y el soporte bilingüe es-en, puede gestionar conversaciones multi-turno sobre temas históricos y culturales de El Salvador.
- Reentrenamiento y especialización posterior: al ser un adaptador PEFT de 140 MB, un equipo puede partir de él y añadir nuevos dominios o fuentes sin reentrenar el modelo base completo.
- Exportación a GGUF para despliegue local: el repositorio hermano Denisijcu/vertex-salvador-GGUF permite ejecutar el modelo en LM Studio u otros runners locales para demostraciones sin infraestructura de servidor.
- Evaluación de técnicas de QLoRA con Unsloth: el proyecto documenta el script de Kaggle, el validador y los hiperparámetros, por lo que sirve como referencia reproducible para afinar modelos pequeños con tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la pérdida de validación, que descendió de 2,0652 a 1,1118 sobre 44 ejemplos de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre Gemma 4 E4B en 4 bits, el consumo vendrá determinado por el modelo base cuantizado, no por el adaptador (140 MB).
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; el autor indica que para LM Studio se use el GGUF de Denisijcu/vertex-salvador-GGUF, lo que sugiere despliegue local en equipos de consumo, pero no se especifican modelos de GPU.
- Opciones de despliegue: Unsloth (FastModel con load_in_4bit), PEFT, LM Studio mediante el GGUF, y servidor MCP del repositorio de GitHub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La comparación se limita a aspectos estructurales:

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vertex-salvador (adaptador) | LoRA sobre Gemma 4 E4B | 3072 tokens | Apache 2.0 | Hugging Face (adaptador) + GGUF separado |
| Gemma 4 E4B (base) | Modelo completo | No disponible en la información | Apache 2.0 (según la model card) | Hugging Face (unsloth/gemma-4-E4B-it-unsloth-bnb-4bit) |
| Modelos comparables de dominio | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador está especializado en historia de El Salvador; fuera de ese dominio su comportamiento depende del modelo base y de la mezcla de datos generales (25 % español, 15 % inglés).
- La ventana de contexto de entrenamiento es de 3072 tokens, lo que limita conversaciones largas o documentos extensos.
- Riesgo de alucinación: aunque el entrenamiento busca atribuir cada cifra a una fuente, no hay benchmarks publicados que cuantifiquen la tasa de alucinación; en producción conviene validar las citas contra la biblioteca.
- La metadata de Hugging Face lista solo "en" como idioma, mientras la model card declara español e inglés; conviene verificar el comportamiento real en español.
- El adaptador no es un modelo autónomo: requiere cargar el modelo base Gemma 4 E4B (en 4 bits o fusionado) para funcionar.
- Licencia Apache 2.0 heredada del modelo base Gemma 4 según la model card; el texto completo está en el repositorio de GitHub. Verificar las condiciones del modelo base antes de uso comercial.
- El proyecto tiene 42 descargas y 0 likes en el momento de la consulta; es un modelo de nicho con validación externa limitada.
- No se declaran capacidades de visión, audio ni razonamiento extendido; no asumir esas funciones.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/Denisijcu/vertex-salvador
- Hugging Face (GGUF): https://huggingface.co/Denisijcu/vertex-salvador-GGUF
- Repositorio GitHub (código, datos, biblioteca, validador, script de Kaggle y servidor MCP): https://github.com/Denisijcu/vertex-salvador
- Licencia en GitHub: https://github.com/Denisijcu/vertex-salvador/blob/main/LICENSE
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
