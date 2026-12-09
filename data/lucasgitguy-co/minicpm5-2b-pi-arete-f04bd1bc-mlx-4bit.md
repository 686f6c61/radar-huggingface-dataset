# Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-MLX-4bit

## Resumen

MiniCPM5-2B-Pi-Arete-f04bd1bc-MLX-4bit es una cuantizacion en 4 bits para MLX de un ajuste fino experimental sobre insraq/MiniCPM5-2B-heretic-abliterated, un modelo denso de 2.500 millones de parametros derivado de la familia MiniCPM5. Lo publica el usuario Lucasgitguy-co como piloto de texto orientado a tareas de tipo "Pi" (interacciones con herramientas y verificadores ocultos) y a un pequeno conjunto de evaluaciones civicas. El modelo conserva la arquitectura densa del padre y ha recibido adaptadores LoRA de atencion fusionados en los pesos, entrenados durante 96 actualizaciones con 11 turnos verificados de Pi y 896 ejemplos filtrados del dataset Arete.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de publicacion transparente de un resultado negativo: la propia model card declara que la puerta de calidad (release gate) ha fallado y que el modelo base es la opcion mas segura. Por otro, sirve como referencia practica de cuantizacion MLX 4-bit sobre Apple Silicon, con mediciones de divergencia KL frente al modelo BF16 y de velocidad en un M4 de 16 GB.

El checkpoint ocupa 1,4 GB en el repositorio, tiene 2.516.756.480 parametros reales en safetensors y se sirve con `mlx_lm.server`. No se declaran licencia ni idiomas soportados, y el autor remite a las fichas del modelo base y de los datasets para licencia y procedencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (herencia de MiniCPM5), con adaptadores LoRA de atencion fusionados |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (este repo); existen builds GGUF Q4_K_M y OpenVINO int8/int4 del mismo checkpoint |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX 4-bit) |
| Tamano del repositorio | 1,4 GB |
| Modelo base | insraq/MiniCPM5-2B-heretic-abliterated (revision 8d83eaf42e30f4e4f164b8685be0ecdccd8ef0d8) |
| Libreria | mlx |
| Pipeline | text-generation |
| Modalidad | solo texto |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura densa de su padre MiniCPM5-2B, sin mezcla de expertos. Sobre esa base se entrenaron adaptadores LoRA exclusivamente en las capas de atencion, que posteriormente se fusionaron en los pesos finales. El entrenamiento consistio en 96 actualizaciones usando 11 turnos de Pi verificados y 896 ejemplos filtrados del dataset NousResearch/arete-data-pairs; los rollouts de Pi se generaron sobre tareas de software aisladas con verificadores ocultos, y el checkpoint reutiliza respuestas de profesor existentes en lugar de generar nuevas. Los datasets auxiliares harness-hub/termgrade-train-harbor y ai-and/termgrade-environments aparecen en las etiquetas del repositorio.

La innovacion tecnica mas destacable no esta en el entrenamiento sino en la publicacion: el autor documenta explicitamente que el ajuste no mejoro al modelo de partida en las tareas retenidas de Pi (1/3 frente a 1/3), que no se resolvio ninguna tarea mediante edicion y prueba, y que el rendimiento en el cuestionario civico y en respuestas directas de opcion multiple cayo de 9/14 a 4/14. La model card advierte ademas que esas filas del cuestionario estan subestimadas porque no se desactivo el modo de razonamiento oculto y parte del presupuesto de 128 tokens se consumio en razonamiento interno.

## Capacidades

- Generacion de texto conversacional en modalidad exclusivamente textual.
- Llamada a herramientas (tool calling): la model card reporta 11 llamadas validas de Pi frente a 12 del modelo denso de partida.
- Razonamiento multi-paso con verificadores: el modelo fue entrenado sobre rollouts de tareas de software con verificadores ocultos, aunque sin mejora medible en las tareas retenidas.
- Modo de razonamiento oculto (etiquetas think): la model card menciona que el presupuesto de tokens puede consumirse en razonamiento interno si no se desactiva.
- Capacidades multilingues: no disponibles; no se declaran idiomas.
- Vision, audio y otras modalidades: no disponibles; el piloto es solo texto.

## Casos de uso

- Servidor local de generacion de texto en Apple Silicon: el modelo se sirve con `python -m mlx_lm.server` y encaja en flujos de desarrollo sobre un M4 de 16 GB, con 72,9 tokens por segundo medidos en generacion codiciosa de 128 tokens.
- Pruebas de integracion de tool calling en agentes: sus 11 llamadas validas de Pi permiten validar pipelines de function calling en local antes de pasar a un modelo mayor.
- Evaluacion de cuantizacion: sirve como banco de pruebas para comparar MLX 4-bit, GGUF Q4_K_M y OpenVINO int8/int4 midiendo divergencia KL frente al BF16, con scripts publicos en el repositorio del autor.
- Prototipado de asistentes conversacionales de bajo coste: al ocupar 1,4 GB, se puede desplegar en portatiles y estaciones de trabajo modestas para demos internas.
- Investigacion sobre ajuste fino con pocos datos: el repositorio incluye la carpeta `training/` con la explicacion del entrenamiento y de como reajustar el modelo, util para reproducir el experimento.
- Analisis de resultados negativos en publicaciones de modelos: documenta un caso real de release gate fallido con metricas antes y despues, util para disenar protocolos de evaluacion mas estrictos.

## Benchmarks y rendimiento

Evaluaciones piloto del autor sobre el checkpoint (medidas en el build GGUF Q4_K_M servido con llama-server; el build MLX paso una comprobacion de carga y de tool call en Apple Silicon):

| Medicion piloto | Denso (partida) | Esta release |
|---|---:|---:|
| Tareas Pi superadas / 3 | 1 | 1 |
| Cuestionario civico correcto / 14 | 9 | 4 |
| Respuestas directas de opcion / 14 | 9 | 4 |
| Llamadas Pi validas | 12 | 11 |

Divergencia KL frente al modelo BF16 (MiniCPM5-2B-Pi-Arete-f04bd1bc, commit 5f1df22) sobre texto retenido, 32 fragmentos de 512 tokens con la segunda mitad puntuada (8.160 tokens); menor es mejor:

| Variante | KLD media | Percentil 99 | Mismo token top | tok/s |
|---|---:|---:|---:|---:|
| MLX 4bit (este repo) | 0,1538 | 0,878 | 77,8% | 72,9 |
| OpenVINO int8 (CPU) | 0,0056 | 0,028 | 94,6% | 13,4 |
| OpenVINO int4 (CPU) | 0,1149 | 0,726 | 81,4% | 13,7 |

Referencia adicional del autor para GGUF con llama.cpp sobre el mismo texto: Q4_K_M 0,0548 en modo simple y 0,0373 en modo dinamico. El throughput end-to-end observado en respuestas civicas abiertas fue de 17,72 tokens generados por segundo. Estas mediciones son pilotos pequenos y no establecen neutralidad politica general, capacidad de codigo general ni comportamiento de rechazo global.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 1,4 GB en 4-bit; en la practica cabe en GPUs de consumo con 4 GB o mas de memoria unificada o dedicada.
- GPU recomendadas: Apple Silicon con MLX (medido en un M4 de 16 GB); para el build GGUF, cualquier GPU compatible con llama.cpp; para OpenVINO, CPU x86.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 4 GB; en Apple Silicon basta con 8-16 GB de memoria unificada.
- Opciones de despliegue: `mlx_lm.server` (libreria mlx), llama.cpp/llama-server con el build GGUF, OpenVINO en CPU. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: 72,9 tok/s en MLX 4-bit sobre M4 (128 tokens nuevos, greedy); 13,4-13,7 tok/s en OpenVINO int8/int4 sobre CPU; 17,72 tok/s end-to-end en respuestas civicas abiertas con llama-server.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-Pi-Arete-f04bd1bc-MLX-4bit (este) | 2,52 B | no disponible | 4-bit MLX | no disponible | Hugging Face, 167 descargas |
| insraq/MiniCPM5-2B-heretic-abliterated (base) | ~2 B | no disponible | BF16 y derivados | no disponible | Hugging Face |
| MiniCPM5-2B-Pi-Arete-f04bd1bc (BF16, referencia del autor) | ~2 B | no disponible | BF16 | no disponible | Hugging Face |
| MiniCPM5-2B-Pi-Arete-f04bd1bc-GGUF (mismo checkpoint) | ~2 B | no disponible | Q4_K_M simple y dinamico | no disponible | Hugging Face |

No se dispone de datos publicados en la informacion proporcionada para comparar con modelos de otras familias del mismo tamano.

## Limitaciones y advertencias

- Release gate fallido: el propio autor declara que el entrenamiento no mejoro al modelo de partida en las tareas retenidas de Pi y que el modelo base es la opcion mas segura.
- Regresion en evaluaciones civicas: el cuestionario civico y las respuestas directas de opcion caen de 9/14 a 4/14, aunque la medicion esta afectada por no desactivar el razonamiento oculto (5 de 14 respuestas vacias en el denso y 10 de 14 en este modelo por agotar el presupuesto de 128 tokens).
- Alucinacion: no se han publicado evaluaciones especificas de tasa de alucinacion; al ser un piloto pequeno, el riesgo no esta caracterizado.
- Sesgos: no se han publicado analisis de sesgo; el autor advierte que la suite no establece neutralidad politica general.
- Licencia: no disponible en la ficha; el autor remite a las fichas del modelo base y de los datasets para licencia y procedencia, por lo que el uso comercial no esta verificado.
- Idiomas: no declarados; no hay garantia de calidad fuera del ingles.
- Contexto: no se documenta la longitud de contexto soportada.
- Modo de razonamiento: si no se desactiva, el modelo puede consumir el presupuesto de tokens en razonamiento interno y devolver respuestas vacias en formatos de respuesta corta.
- Ambito: las evaluaciones son pilotos pequenos y no cubren capacidad general de codigo, matematicas ni comportamiento de rechazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-MLX-4bit
- Modelo base: https://huggingface.co/insraq/MiniCPM5-2B-heretic-abliterated
- Checkpoint BF16 de referencia: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc
- Build GGUF del mismo checkpoint: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-GGUF
- Script de medicion de KLD: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Dataset Arete: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Dataset Termgrade train harbor: https://huggingface.co/datasets/harness-hub/termgrade-train-harbor
- Dataset Termgrade environments: https://huggingface.co/datasets/ai-and/termgrade-environments
