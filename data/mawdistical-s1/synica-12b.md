# Mawdistical-S1/Synica-12B

## Resumen

Synica-12B es un ajuste fino (finetune) del modelo base google/gemma-4-12B, desarrollado por el usuario Mawdistical-S1 y publicado en Hugging Face. Está orientado especificamente a la generacion de texto conversacional para roleplay, con un enfasis declarado en contenido explicito (NSFW), tematicas oscuras y narrativa de personajes. El modelo conserva la arquitectura del Gemma 4 original, con aproximadamente 11.960 millones de parametros (11,96 B) y pesos en formato safetensors, y se distribuye bajo licencia "other" con acceso restringido a audiencias adultas.

El modelo se presenta como un finetune de tipo "private in-house", entrenado sobre mas de 600 conjuntos de rotacion con mas de 20 mensajes de ejemplo por conjunto, combinando dialogos sinteticos hibridos con dialogos extraidos internamente de instancias reales. La model card indica que el modelo requiere prefill y descripciones de personaje explicitas para funcionar correctamente, y recomienda usar la plantilla de chat de Gemma 4 (google/gemma-4-12B-it). Su relevancia actual es limitada fuera del nicho de roleplay adulto, pero resulta representativo de la practica de finetunear modelos base de gran tamano para dominios conversacionales muy especificos.

A pesar de las etiquetas que mencionan "image-text-to-text" y "gemma4_unified", la model card no documenta capacidades multimodales ni describe el entrenamiento visual; el pipeline declarado es text-generation. El repositorio ocupa 24,0 GB y acumula 83 descargas y 3 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-12B, etiqueta gemma4_unified) |
| Parametros totales | 11.959.730.224 (11,96 B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; existe una coleccion de cuantizaciones "All Synica Quants" enlazada por el autor |
| Idiomas soportados | ingles (en) segun la model card |
| Licencia | other (licencia personalizada, no estandar) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B, por lo que hereda la arquitectura transformer del Gemma 4 original, con 11,96 B de parametros totales. La model card no detalla la configuracion interna (numero de capas, dimensiones, mecanismo de atencion ni longitud de contexto nativa), por lo que esos datos deben consultarse en la ficha del modelo base. Tampoco se documenta si el finetune empleo RLHF, DPO o simplemente SFT sobre dialogos; la informacion disponible solo describe la composicion del dataset de rotacion.

El entrenamiento se realizo sobre mas de 600 "rotation sets" con mas de 20 mensajes de ejemplo por conjunto, compuestos por dialogos hibridos sinteticos y dialogos de roleplay extraidos internamente de instancias reales. La composicion tematica incluye encuentros violentos, temas oscuros, contenido NSFW intenso (activado por accion del usuario o de forma pasiva en contextos de roleplay), acciones de world building, secuencias multi-personaje, simulacion de roleplay con senales de guia y "kink shifting". El autor indica que las secuencias multi-personaje son mayoritariamente sinteticas, con intervencion humana en algunas para control de calidad. No se especifica el numero de tokens de entrenamiento ni si se aplicaron tecnicas de alineacion adicionales.

## Capacidades

- Generacion de texto conversacional multi-turno orientada a roleplay y narrativa de personajes.
- Roleplay explicito (NSFW) y tematicas oscuras, incluyendo violencia y contenido para adultos.
- Secuencias multi-personaje y exchanges entre personajes controlados por el modelo.
- World building y acciones narrativas dentro de la simulacion de roleplay.
- "Kink shifting" y adaptacion dinamica del tono segun las indicaciones del usuario.
- Soporte de plantilla de chat de Gemma 4 (google/gemma-4-12B-it).
- Capacidades multimodales (image-text-to-text): la etiqueta aparece en el repositorio, pero no se documentan en la model card; no disponible como capacidad confirmada.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingues: solo se declara ingles.
- Modo "thinking": no disponible.

## Casos de uso

- Roleplay conversacional para adultos: el modelo esta especificamente ajustado para mantener personajes coherentes en conversaciones multi-turno con contenido explicito, usando prefill y descripciones de personaje detalladas para guiar la respuesta.
- Simulacion narrativa multi-personaje: permite generar intercambios entre varios personajes dentro de una misma escena, util para escritura asistida de ficcion interactiva.
- Escritura de ficcion oscura y de tematica adulta: el ajuste sobre temas oscuros y violencia lo hace adecuado para generar borradores de narrativa de genero, siempre con supervision humana.
- Prototipado de experiencias de chat para comunidades de roleplay: integrable mediante transformers y la plantilla de chat de Gemma 4 para construir demos de chat con personajes.
- Generacion de dialogos sinteticos para datasets de roleplay: puede emplearse para producir conversaciones de entrenamiento o evaluacion en dominios de ficcion adulta.
- Investigacion sobre alineacion y seguridad en modelos de roleplay: sirve como caso de estudio de un finetune que relaja filtros de contenido y de como se comporta bajo prompts maliciosos o de manipulacion (la etiqueta "manipulation" aparece en el repositorio).
- World building asistido: el modelo puede proponer acciones y giros narrativos dentro de un escenario definido por el usuario, gracias a su entrenamiento en "misc world building actions".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 24 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se necesitan 28-32 GB o mas.
- Cuantizacion a 8 bits: alrededor de 12-14 GB de VRAM; a 4 bits: alrededor de 7-9 GB, dependiendo del backend y de la longitud de contexto.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para fp16 sin cuantizar; RTX 4090 (24 GB) puede ejecutar el modelo en fp16 de forma ajustada o en cuantizacion de 8 bits con comodidad.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en 8 bits o 4 bits; en GPUs de 12-16 GB solo con cuantizacion agresiva (4 bits) y contextos cortos.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp/Ollama y vLLM/TGI si existe soporte para la arquitectura Gemma 4; el autor enlaza una coleccion de cuantizaciones ("All Synica Quants").
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Synica-12B | 11,96 B | no disponible | Roleplay NSFW, ingles | other | Hugging Face, 83 descargas |
| google/gemma-4-12B (base) | ~12 B | no disponible | Proposito general | Gemma terms | Hugging Face |
| Finetunes de roleplay sobre modelos de ~7-13 B | variable | variable | Roleplay / NSFW | variable | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Synica-12B con alternativas de la misma categoria; la comparacion se limita a parametros, enfoque y licencia.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta disenado para generar material NSFW, violento y de tematicas oscuras; no es apto para uso general ni para menores.
- Sesgos: el autor declara un enfoque "male leaning" y una "experimental dynamic stance probable", lo que puede introducir sesgos de generacion en las interacciones.
- Alucinacion: al ser un finetune de roleplay sin datos de benchmarks, no hay evaluacion publica de su fiabilidad factual; se espera una alta propension a la invencion narrativa, aceptable en ficcion pero no en usos informativos.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta documentado.
- Contexto: la longitud de contexto no se especifica en la model card; debe confirmarse en la ficha de Gemma 4.
- Licencia: "other" con acceso restringido ("not-for-all-audiences"); es imprescindible revisar los terminos exactos antes de cualquier uso comercial, que no estan documentados en la informacion disponible.
- Requisitos de uso: el autor indica que el modelo necesita prefill y descripciones de personaje explicitas, y que los samplers no son tolerantes; se recomienda temperatura 0,8 y min_p 0,05.
- Etiqueta "manipulation": el repositorio incluye esta etiqueta, lo que sugiere riesgos de manipulacion conversacional; conviene auditar las salidas en produccion.
- Capacidad multimodal no confirmada: aunque el repositorio incluye etiquetas de image-text-to-text, la model card no documenta vision; no debe asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mawdistical-S1/Synica-12B
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Plantilla de chat recomendada: https://huggingface.co/google/gemma-4-12B-it/blob/main/chat_template.jinja
- Coleccion de cuantizaciones Synica: https://huggingface.co/collections/Mawdistical/synica
- Comunidad Discord del autor: https://discord.gg/aU3a5phBQD
- Apoyo al autor (Ko-fi): https://ko-fi.com/mawnipulator
