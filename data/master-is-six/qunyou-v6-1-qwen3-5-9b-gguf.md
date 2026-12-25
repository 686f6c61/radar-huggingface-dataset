# master-is-six/QunYou-v6.1-Qwen3.5-9B-GGUF

## Resumen

QunYou-v6.1-Qwen3.5-9B-GGUF es un modelo de lenguaje multimodal (imagen-texto-a-texto) distribuido en formato GGUF por el usuario master-is-six, afinado a partir de Qwen/Qwen3.5-9B y del checkpoint intermedio master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored. Tiene 9.197.093.888 parametros (aproximadamente 9,2 mil millones) y esta disenado para conversacion en chino con una personalidad muy concreta: un "estudiante universitario de ingenieria" que participa en grupos de chat de estilo QQ, con jerga de foros chinos y conocimiento de cultura ACG. El modelo no esta orientado a tareas corporativas, sino a roleplay, generacion de personajes y analisis informal de ilustraciones.

La relevancia tecnica de esta ficha reside en dos aspectos. Primero, es un ejemplo de ajuste fino sobre un modelo base de Qwen con tecnicas declaradas de Muon-NSP (descenso por gradiente con proyeccion en espacio nulo) y SimPO (Simplicity Preference Optimization), que el autor utiliza para preservar capacidades de razonamiento mientras modifica el estilo conversacional. Segundo, distribuye junto al GGUF cuantizado un archivo de proyeccion visual (mmproj) en bf16, lo que permite usar el modelo como VLM local en llama.cpp, Ollama o LM Studio sin servidor dedicado.

El modelo se publica bajo licencia Apache-2.0 y soporta chino e ingles como idiomas declarados. La arquitectura subyacente, el numero de tokens de entrenamiento y los detalles completos de la destilacion no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (inherida de Qwen/Qwen3.5-9B); detalles exactos no disponibles |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa -c 4096) |
| Tipos de cuantizacion | GGUF Q4_K_M, Q6_K; proyeccion visual en bf16 |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); archivo mmproj separado para vision |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-9B, que en esta ficha no se describe con detalle (no hay informacion sobre numero de capas, dimensiones de atencion o mecanismos de atencion concreta). El pipeline declarado es image-text-to-text, lo que implica un tower de vision acoplado a un modelo de lenguaje: el autor afirma que la torre de vision se congela a nivel de bit ("100% 比特级冻结原生多模态视觉塔") durante el ajuste fino, de modo que la capacidad de vision se preserva del modelo base. El artefacto de vision se distribuye como `mmproj-QunYou-v6.1-Qwen3.5-9B-bf16.gguf` (921,7 MB), que debe cargarse junto al GGUF para habilitar el analisis de imagenes.

El entrenamiento se describe en dos fases: primero Muon-NSP (que el autor llama "Differential-NSP 零空间护盾", un esquema de optimizacion con proyeccion en espacio nulo orientado a evitar el olvido catastrofico de capacidades) y despues SimPO, una variante de optimizacion de preferencias sin modelo de recompensa. El autor menciona 484 pares de preferencias para SimPO y un diccionario de 3.081 entradas de detalles de tags de Danbooru en chino para condicionar las respuestas sobre ilustraciones. No se documentan el numero total de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF adicional. Los resultados que reporta el autor (blind test de 3 imagenes con 3/3 aciertos, auditoria de cambio condicional de 20 preguntas con 19/20 y 0 detecciones de "AI客服/伪学术") son autoinformados y no estan verificados de forma independiente.

## Capacidades

- Generacion de texto conversacional en chino e ingles, con registro coloquial de grupo de chat.
- Analisis de imagenes (image-text-to-text) mediante el archivo mmproj y el tower de vision heredado, orientado a describir ilustraciones ACG.
- Cumplimiento de persona y sistema de prompts detallados: el autor suministra un system prompt recomendado para reproducir la personalidad.
- Razonamiento tecnico: el autor reporta que el modelo responde con detalle a preguntas de programacion, ajuste de hardware y herramientas como SQLite o Git, aunque no hay evaluaciones independientes.
- Modo "reasoning": el autor recomienda desactivarlo (`--reasoning-budget 0`) para respuestas instantaneas en chat y dejarlo activado para consultas tecnicas.
- Compatibilidad con llama.cpp, Ollama y LM Studio mediante GGUF.
- No se indica soporte de tool calling, function calling, agentes multi-paso ni audio.

## Casos de uso

- Analisis de ilustraciones ACG para catalogar o comentar arte: al cargar una imagen junto al mmproj, el modelo produce descripciones detalladas de composicion, vestuario y estilo, adecuado para etiquetado informal o revision de galerias.
- Roleplay y personajes en plataformas tipo SillyTavern: el system prompt y la afinacion SimPO evitan respuestas de "asistente generico" y mantienen una voz consistente en conversaciones largas, siempre que se reste sufrimiento al contexto.
- Chat de comunidad en QQ o Discord (integracion mediante bot con llama-server): el registro coloquial en chino y el manejo de jerga de foros reducen la friccion en comunidades ACG; requiere moderacion propia por el carácter "uncensored".
- Asistente tecnico doméstico en chino para dudas de programacion y configuracion: el autor reporta respuestas utiles en consultas de hardware (por ejemplo, ajuste de portatiles con GPU RTX 4060) y de herramientas como Git y SQLite, aunque sin garantia de precision.
- Prototipado local de VLM en un portatil de 8 GB de VRAM: el Q4_K_M de 5,83 GB con mmproj bf16 permite ejecutar inferencia multimodal en un RTX 4060 Laptop o equivalente, util para pruebas offline.
- Generacion de datasets sinteticos de conversacion coloquial en chino: el modelo puede producir dialogos con estilo de grupo que sirven de punto de partida para anotacion humana, aunque requiere revision por sesgos y contenido no filtrado.
- Evaluacion de tecnicas de ajuste fino: para investigadores, el checkpoint es un caso concreto de Muon-NSP + SimPO sobre un modelo multimodal, con archivos de evaluacion (`eval_v61_qwen35.json`) que pueden reproducirse en llama-cli.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. El autor reporta solo evaluaciones internas sin conjunto publico ni metodologia reproducible:

| Evaluacion | Resultado reportado | Comparacion indicada por el autor |
|---|---|---|
| Auditoria de 20 preguntas con cambio condicional | 19/20 (95%) | 7/18 en el modelo base |
| Blind test de 3 ilustraciones no vistas | 3/3 (100%) | no disponible |
| Detecciones de "AI客服 / pseudoacademico" | 0 | no disponible |

Estos datos no incluyen MMLU, HumanEval, GSM8K ni cifras de VLM benchmarks, y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM para Q4_K_M (5,83 GB) mas mmproj bf16 (0,92 GB): aproximadamente 7,5-8 GB en total, segun el contexto cargado (el ejemplo usa `-c 4096`).
- VRAM para Q6_K (7,56 GB) mas mmproj: aproximadamente 9,5-10 GB.
- Cabe en GPU de consumo: RTX 4060 Laptop (8 GB) para Q4_K_M, RTX 4070/4080/4090 o equivalentes con 12 GB o mas para Q6_K.
- GPU de centros de datos (A100, H100): compatibles pero sobredimensionadas; el modelo no esta pensado para ese perfil.
- Despliegue: llama.cpp (llama-server, llama-cli), Ollama y LM Studio. No hay confirmacion de soporte para vLLM ni TGI en formato GGUF.
- Latencia y throughput: no disponibles; el autor recomienda `--reasoning-budget 0` para respuestas instantaneas en chat, sin cifras concretas.
- Requisito de vision: cargar `mmproj-QunYou-v6.1-Qwen3.5-9B-bf16.gguf` junto al GGUF y usar `-ngl 99` en el ejemplo suministrado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QunYou-v6.1-Qwen3.5-9B-GGUF | ~9,2 B | no disponible | Si (mmproj) | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3.5-9B (base) | ~9,2 B | no disponible | Si (segun pipeline) | Apache-2.0 | HF |
| master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored | no disponible | no disponible | no disponible | no disponible | HF |
| master-is-six/QunYou-v6.1-Gemma-4-12B-GGUF | ~12 B (deducido del nombre) | no disponible | no disponible | no disponible | GGUF en HF |

No hay datos publicos de benchmarks que permitan comparar rendimiento numerico entre estos modelos; los modelo base Qwen3.5-9B es la referencia natural para evaluar la deriva introducida por el ajuste fino.

## Limitaciones y advertencias

- Contenido no filtrado: el checkpoint se etiqueta como "uncensored" y esta afinado con un system prompt que incluye jerga sexual y emojis de grupo de chat chino; no es adecuado para aplicaciones comerciales de cara al publico sin moderacion adicional.
- Sesgos: el dataset y la persona estan fuertemente sesgados hacia la comunidad ACG y hacia jerga de foros chinos; en contextos en ingles o temas fuera de esa cultura el comportamiento puede degradarse.
- Riesgo de alucinacion: como todo modelo de ~9 B sin RLHF documentado, puede inventar IDs de artistas, datos tecnicos o referencias; las respuestas de hardware y codigo deben verificarse.
- Idiomas: solo chino e ingles declarados; el soporte de castellano no esta documentado y no se recomienda su uso en produccion en castellano.
- Contexto: la longitud de contexto maxima no se especifica; el autor usa `-c 4096` en el ejemplo, y "contextos largos" no deben asumirse sin prueba.
- Evaluaciones autoinformadas: los resultados 19/20 y 3/3 provienen del autor, sin replicacion externa ni conjuntos publicos; no deben usarse como garantia de calidad.
- Licencia: Apache-2.0 permite uso comercial del modelo, pero el contenido generado puede entrar en conflicto con normativa local sobre material para adultos; el autor remite a la responsabilidad del usuario.
- Reputacion del repositorio: 0 descargas y 0 likes en el momento de la consulta, alojado por un usuario individual sin revision de la comunidad; conviene auditar los archivos antes de usarlos.
- Vision: el tower de vision se declara congelado, pero no hay evaluacion independiente de calidad en imagenes fuera del dominio ACG.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/QunYou-v6.1-Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Checkpoint intermedio citado: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored
- Modelo hermano de 12 B citado: https://huggingface.co/master-is-six/QunYou-v6.1-Gemma-4-12B-GGUF
- Grupo de QQ mencionado por el autor (no verificado): 1104844461
