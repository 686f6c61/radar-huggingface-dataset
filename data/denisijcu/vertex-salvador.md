# Denisijcu/vertex-salvador

## Resumen

vertex-salvador es un adaptador LoRA (QLoRA) desarrollado por Denis Sánchez Leyva (Vertex Coders LLC) sobre el modelo base Gemma 4 E4B de Google, en su variante ya cuantizada a 4 bits publicada por Unsloth. El adaptador está especializado en explicar la historia de El Salvador a partir de una biblioteca de documentos verificados, con la particularidad de que busca en esa biblioteca mediante llamadas a herramientas (tool use) y atribuye cada versión y cada cifra a la fuente que la sostiene. El repositorio contiene únicamente los pesos del adaptador (140 MB), la configuración LoRA, la plantilla de chat de Gemma 4 con soporte de herramientas y el tokenizador.

El modelo resuelve un problema muy concreto: la generación de respuestas históricas verificables y trazables, evitando que el modelo invente cifras o atribuya hechos sin respaldo documental. Para ello se apoya en el protocolo MCP (Model Context Protocol) y en un conjunto de entrenamiento de 261 conversaciones propias en español e inglés, de las cuales 256 incluyen llamadas a herramientas, complementadas con conversaciones generales de oasst2.

Es relevante ahora porque demuestra un patrón de afinamiento muy ligero (QLoRA con r=16 sobre solo las capas de lenguaje) aplicado a un caso de uso vertical de nicho, con un resultado medible en pérdida de validación (de 2,0652 a 1,1118 sobre 44 ejemplos). No es un modelo generalista: es un adaptador de dominio que se distribuye bajo licencia Apache 2.0 y que requiere el modelo base para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Gemma 4 E4B) |
| Parametros totales | No disponible (adaptador de 140 MB; el modelo base Gemma 4 E4B no reporta cifra en la informacion disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | 3072 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | Entrenado en 4 bits (bnb-4bit); existe GGUF en Denisijcu/vertex-salvador-GGUF |
| Idiomas soportados | Espanol e ingles (la model card declara es y en; los tags de Hugging Face solo listan en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), GGUF en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 4 E4B, un transformer decoder-only de Google, en la version instruction-tuned y cuantizada a 4 bits de Unsloth. El afinamiento emplea QLoRA con rango 16 y alpha 16, aplicado exclusivamente a las capas de lenguaje, sin tocar el resto de la arquitectura. La plantilla de chat incluida es la de Gemma 4 con soporte de herramientas, lo que permite que el modelo emita llamadas estructuradas a funciones durante la conversacion.

El conjunto de datos consta de 261 conversaciones propias en espanol e ingles, 256 de ellas con llamadas a herramientas, mezcladas con conversaciones generales de oasst2 en proporcion 60/25/15. La mascara de perdida se aplica solo a los turnos generados por el modelo, dejando fuera el contenido devuelto por las herramientas, de modo que el adaptador aprende a formular la llamada y a interpretar el resultado, pero no a reproducir literalmente el texto de los documentos. Los hiperparametros son tasa de aprendizaje constante de 5e-5, lote efectivo de 8, una epoca y longitud maxima de 3072 tokens. La perdida de validacion paso de 2,0652 a 1,1118 sobre 44 ejemplos.

## Capacidades

- Generacion de texto conversacional en espanol e ingles sobre tematica historica salvadorena.
- Llamada a herramientas (tool use) mediante la plantilla de chat de Gemma 4, orientada a consultar una biblioteca de documentos verificados.
- Integracion con MCP (Model Context Protocol) para exponer la busqueda documental como herramienta.
- Atribucion de fuentes: el modelo esta entrenado para vincular cada version de un hecho y cada cifra a la fuente que la sostiene.
- Razonamiento multi-turno con contexto de hasta 3072 tokens.
- Capacidades generales heredadas del modelo base Gemma 4 E4B (no evaluadas de forma especifica en la informacion disponible).

## Casos de uso

- Consulta historica con trazabilidad: un usuario pregunta por una cifra o un acontecimiento y el modelo invoca la herramienta de busqueda sobre la biblioteca de documentos verificados, devuelve la respuesta y cita la fuente concreta. Es el caso para el que fue entrenado.
- Asistente educativo para aulas salvadorenas: el modelo puede mantener conversaciones multi-turno sobre historia nacional y mostrar las distintas versiones historiograficas de un mismo hecho, util para enseñar pensamiento critico sobre fuentes.
- Verificacion de datos en redaccion periodistica: integrado en un flujo de trabajo editorial, el modelo consulta la biblioteca y devuelve que fuente sostiene cada cifra, reduciendo el riesgo de publicar datos sin respaldo.
- Chatbot de museo o archivo historico: desplegado con el GGUF en LM Studio o llama.cpp, permite a un visitante preguntar sobre documentos del archivo y recibir respuestas atribuidas.
- Generacion de resumenes documentales con origen: dado un conjunto de documentos, el modelo puede sintetizar las posturas y marcar que documento defiende cada una, gracias al entrenamiento con mascara sobre los turnos del modelo.
- Prototipo de agente MCP: sirve como ejemplo funcional de como afinar un modelo pequeno para que use herramientas MCP en un dominio vertical, reutilizable como plantilla para otros dominios.
- Base para reentrenamiento o fusion: al distribuirse como adaptador LoRA, puede combinarse con el modelo base o exportarse a otros formatos para experimentar con nuevos corpus documentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion:

| Metrica | Antes | Despues |
|---|---|---|
| Perdida de validacion (44 ejemplos) | 2,0652 | 1,1118 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; al tratarse de un adaptador sobre Gemma 4 E4B en 4 bits, la huella depende del modelo base y de la cuantizacion elegida.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si, al usar el GGUF en LM Studio o llama.cpp, pero no se confirma en la informacion disponible.
- Opciones de despliegue: Unsloth (carga del adaptador), LM Studio y llama.cpp mediante el GGUF de Denisijcu/vertex-salvador-GGUF. Otras opciones (vLLM, TGI, Ollama) no estan documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA verticales sobre Gemma 4 E4B con soporte de tool use y MCP).

## Limitaciones y advertencias

- Dominio muy restringido: el adaptador esta afinado para historia de El Salvador con busqueda documental; su rendimiento fuera de ese ambito no esta evaluado.
- Dependencia del modelo base: no es un modelo autonomo, requiere cargar Gemma 4 E4B y el adaptador, o bien usar el GGUF del repositorio separado.
- Contexto limitado a 3072 tokens, suficiente para conversaciones y documentos cortos pero no para corpus extensos.
- Riesgo de alucinacion: aunque el entrenamiento busca atribuir cada dato a una fuente, el modelo puede generar atribuciones incorrectas si la herramienta de busqueda falla o devuelve resultados ambiguos.
- Sesgos: el corpus propio (261 conversaciones) y la mezcla con oasst2 pueden introducir sesgos de seleccion documental y de estilo; no se documenta ninguna evaluacion de sesgo.
- Idiomas: la model card declara espanol e ingles, pero los tags de Hugging Face solo listan ingles; conviene validar el comportamiento en espanol en produccion.
- Licencia Apache 2.0, apta para uso comercial, pero sujeta tambien a las condiciones del modelo base Gemma 4.
- Sin evaluacion de benchmarks publicada: no hay evidencia cuantitativa de calidad mas alla de la perdida de validacion.
- Repositorio con muy poca traccion (48 descargas, 0 likes) y sin mantenimiento documentado mas alla de noviembre de 2026.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Denisijcu/vertex-salvador
- GGUF para LM Studio: https://huggingface.co/Denisijcu/vertex-salvador-GGUF
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
