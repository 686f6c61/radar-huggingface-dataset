# MouseWurX/WordSmith-Ergo-564B-A55B

## Resumen

WordSmith-Ergo-564B-A55B es un derivado podado por expertos del modelo MoE Amazon Ergo, publicado por MouseWurX el 29 de diciembre de 2026. Parte del archivo cuantizado IQ2_XXS de HumanjavaEnterprises (elaborado a partir de los pesos originales de Amazon) y aplica una poda tipo REAP que elimina la mitad de los expertos de cada una de las 63 capas, pasando de 256 a 128 expertos por capa: 564.252.925.824 parámetros totales con 8 expertos activos por token.

El objetivo de la poda es conservar los expertos con mayor contribución a ficción, ensayos, artículos y textos largos, reduciendo el tamaño del repositorio de 285,0 GB a 154,7 GB. El autor declara que no cuantiza nada: copia exactamente los tensores del fichero GGUF IQ2_XXS de HumanjavaEnterprises y solo elimina expertos completos.

Es relevante porque demuestra una vía para ejecutar un modelo MoE de escala 564B en hardware con unos 165 GB de memoria combinada (GPU y RAM) mediante llama.cpp, sacrificando prestaciones en matemáticas y demostraciones formales a cambio de calidad en escritura. No es una publicación oficial de Amazon ni de HumanjavaEnterprises.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE, 63 capas, 256 expertos por capa en el modelo original (128 tras la poda), 8 expertos activos por token |
| Parametros totales | 564.252.925.824 |
| Parametros activos | No disponible de forma explícita; el identificador del modelo indica A55B (55B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_XXS (único fichero publicado, con imatrix) |
| Idiomas soportados | Inglés (en) |
| Licencia | amazon-ergo-open-weights-license |
| Formato de pesos | GGUF (llama.cpp); 154,7 GB en un único fichero |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Amazon Ergo: un transformer de mezcla de expertos con 63 capas, 256 expertos por capa y 8 expertos activos por token en el modelo original. MouseWurX aplica una poda estructural al estilo REAP: en lugar de cuantizar, elimina expertos completos y conserva 128 por capa, elegidos según la frecuencia con la que el modelo los invoca y su contribución marginal sobre un corpus de calibración.

Ese corpus está compuesto principalmente por colecciones públicas de terceros (novelas de Project Gutenberg, relatos de WritingPrompts, textos largos de LongWriter-6k, artículos de Wikipedia en inglés, conversaciones de OpenAssistant) y por respuestas generadas por el propio modelo ante prompts cotidianos propios. El autor no publica datos sobre el entrenamiento original de Ergo (tokens, composición del dataset, RLHF/DPO); el modelo hereda únicamente el fichero cuantizado de HumanjavaEnterprises, con imatrix, sin reentrenamiento posterior. La métrica de selección de expertos se mide sobre la mitad del corpus y se aplica sobre el total; no se reivindica ninguna medición real de divergencia KL respecto al modelo completo.

## Capacidades

- Generación de texto en inglés con especial énfasis en prosa, ficción, ensayos, artículos y textos largos encargados por instrucción.
- Escritura creativa: narrativa de ficción, relatos cortos y aperturas de respuesta coherentes (la poda conserva un 87 % de las elecciones de expertos en ficción y un 90 % de la contribución de trabajo medida).
- Redacción encargada de piezas largas: la tabla del autor reporta un 91 % de selecciones conservadas y un 93 % de trabajo en "long pieces to order".
- Conversación multirrondo en registro cotidiano (84 % de selecciones conservadas, 87 % de trabajo en chat ordinario).
- Capacidad residual en dominios técnicos muy degradada por la poda: matemáticas (52 % de selecciones, 50 % de trabajo), ciencias (65 %/67 %), ingeniería (68 %/70 %) y demostraciones formales Lean (45 %/43 %).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito o etiquetas think: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no, la model card lo etiqueta como "Text Only".
- Multilingüismo: solo inglés; no se documentan otros idiomas.

## Casos de uso

- Generación de ficción larga y novelas por capítulos: es el dominio con mejor retención de expertos (87 % de selecciones y 90 % de trabajo), por lo que el modelo es adecuado para pipeline de borradores narrativos donde la coherencia de estilo importa más que la precisión factual.
- Redacción de ensayos y artículos de opinión: con un 81 % de selecciones conservadas y un 84 % de trabajo en este dominio, encaja en generación asistida de contenido editorial en inglés.
- Artículos encargados de formato largo (informes, guías extensas): el autor reporta un 91 %/93 % de retención en "long pieces to order", lo que lo hace utilizable para encargos with extensión larga siempre que no requieran cálculos.
- Sustituto de Ergo en entornos con ~165 GB de memoria: equipos que no pueden cargar el fichero completo de 285 GB pueden usar esta versión en llama.cpp con resultados aceptables en escritura y chat.
- Protoplotado y generación de prompts de arranque en herramientas de escritura asistida: la tabla indica un 89 % de retención en "how replies open", relevante para sistemas que sugieren continuaciones o inicios de párrafo.
- Chat conversacional de apoyo en inglés: la retención de expertos en chat cotidiano (84 %) permite usarlo como base de un asistente conversacional no crítico, fuera de dominios matemáticos o formales.
- Evaluación comparativa de técnicas de expert pruning: sirve como caso de estudio reproducible para investigar la degradación selectiva por dominio en MoE de gran escala (comparando contra el modelo sin podar).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única evaluación publicada es la tabla de retención de expertos por tipo de texto, que no es un benchmark estandarizado:

| Tipo de texto | Elecciones de expertos conservadas | Trabajo cubierto por esos expertos |
|---|---|---|
| Ficción | 87 % | 90 % |
| Ensayos y artículos | 81 % | 84 % |
| Piezas largas por encargo | 91 % | 93 % |
| Escritura propia de Ergo | 92 % | 94 % |
| Chat ordinario | 84 % | 87 % |
| Chats cortos cotidianos | 84 % | 86 % |
| Respuestas cotidianas propias de Ergo | 88 % | 90 % |
| Aperturas de respuesta | 89 % | no medido |
| Ingeniería | 68 % | 70 % |
| Demostraciones Lean | 45 % | 43 % |
| Matemáticas | 52 % | 50 % |
| Respuestas propias de Ergo en mates, ciencia e ingeniería | 71 % | 71 % |
| Ciencia | 65 % | 67 % |
| Selección aleatoria del mismo tamaño | 50 % | ~50 % |

## Requisitos de hardware

- Memoria total estimada: ~165 GB entre VRAM y RAM del sistema, según el propio autor (cálculo a partir del tamaño del fichero, no medido).
- El fichero pesa 154,7 GB en GGUF IQ2_XXS; la carga requiere descompresión parcial en memoria.
- GPU recomendadas: no disponibles en la información proporcionada; por volumen de memoria, no cabe en GPU de consumo (24 GB) ni en RTX 4090, A6000 (48 GB) o similares por sí solas.
- Escenarios viables: configuraciones con varios aceleradores (por ejemplo, 4×A100/H100 de 80 GB, lo que permitiría residir el modelo en VRAM) o aproximaciones híbridas CPU+GPU con >165 GB de RAM del sistema.
- Opciones de despliegue: llama.cpp (el formato GGUF y la etiqueta llama.cpp así lo indican); no se documentan configuraciones para vLLM, TGI o Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; con 8 expertos activos por token de 128 por capa, el coste por token es sensiblemente menor que un modelo denso de 564B, pero parte del cómputo cae en CPU si la memoria no reside íntegramente en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WordSmith-Ergo-564B-A55B (este) | 564B totales, 8 expertos activos/capa | no disponible | amazon-ergo-open-weights-license | Hugging Face, GGUF IQ2_XXS, 154,7 GB | Poda de expertos orientada a escritura |
| HumanjavaEnterprises/Ergo-upstream-GGUF | igual que Ergo original (256 expertos por capa) | no disponible | dependiente de la de Amazon Ergo | Hugging Face, GGUF, ~285 GB | Fichero completo del que deriva; soporta cargas con ~285 GB |
| Amazon-FMR/Ergo | original (256 expertos, 1024B, 63 capas) | no disponible | amazon-ergo-open-weights-license | Hugging Face | Modelo base sin podar ni cuantizar; requiere infraestructura mucho mayor |
| Alternativas equivalentes de escritura en 50B-70B activos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Poda agresiva: al eliminar 128 de 256 expertos por capa, la divergencia KL frente al modelo completo no está medida y el autor advierte que se espere deriva apreciable en las distribuciones de siguiente token.
- Rendimiento residual muy bajo en dominios fuera del entrenamiento de selección: matemáticas (52 % de elecciones conservadas), demostraciones Lean (45 %) y ciencias (65 %) degradan sustancialmente; no es adecuado para tareas técnicas.
- Solo inglés: la model card declara language: en y no hay evidencia de multilingüismo.
- Longitud de contexto, soporte de tool calling y de agentes: no documentados; no conviene asumirlos sin verificación.
- Licencia amazon-ergo-open-weights-license: hay que revisar condiciones de uso comercial y redistribución en el fichero LICENSE.md del repositorio; no es una licencia permisiva estándar y su aplicación a un derivado de terceros no oficial debe validarse.
- Es un derivado no oficial de Amazon ni de HumanjavaEnterprises; el autor no respalda que la poda rompa funcionalidades, señalando expresamente que cualquier fallo derivado de la poda es responsabilidad de MouseWurX.
- La cuantización IQ2_XXS de 2 bits añade pérdida de precisión adicional sobre la ya introducida por la poda; el efecto combinado no ha sido evaluado con benchmarks estándar.
- Repositorio publicado hoy mismo (0 descargas, 1 like) sin validación independiente de la comunidad; tratar cualquier afirmación de calidad como no verificada.
- Riesgo de alucinación no medido y previsiblemente mayor que en el modelo completo por la combinación de poda y cuantización extrema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MouseWurX/WordSmith-Ergo-564B-A55B
- Fichero GGUF: https://huggingface.co/MouseWurX/WordSmith-Ergo-564B-A55B/resolve/main/WordSmith-Ergo-564B-A55B-154.7GB-IQ2_XXS.gguf?download=true
- Licencia: https://huggingface.co/MouseWurX/WordSmith-Ergo-564B-A55B/blob/main/LICENSE.md
- Historial de commits del repositorio: https://huggingface.co/MouseWurX/WordSmith-Ergo-564B-A55B/commits/main
- Perfil del autor: https://huggingface.co/MouseWurX
- Repositorio de código Lightsmith: https://github.com/MouseWurX/Lightsmith
- Fichero cuantizado de partida (HumanjavaEnterprises): https://huggingface.co/HumanjavaEnterprises/Ergo-upstream-GGUF
- Historial de commits del fichero cuantizado: https://huggingface.co/HumanjavaEnterprises/Ergo-upstream-GGUF/commits/main
- Modelo original Amazon Ergo: https://huggingface.co/Amazon-FMR/Ergo
- Historial de commits del modelo original: https://huggingface.co/Amazon-FMR/Ergo/commits/main
- Space del paper Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Referencia arXiv citada en las etiquetas: arxiv:2510.13999
