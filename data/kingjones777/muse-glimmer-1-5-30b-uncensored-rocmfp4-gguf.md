# kingjones777/Muse-Glimmer-1.5-30B-Uncensored-ROCmFP4-GGUF

## Resumen

Muse Glimmer 1.5 30B Uncensored ROCmFP4 GGUF es una cuantización en formato GGUF de 4 bits (ROCmFP4) del modelo Muse Glimmer 1.5 30B de Meta, con la edición de dirección de rechazo de AtomicChat aplicada (adaptador de rango 1 fusionado con fuerza 1,1) y orientada específicamente a aceleradores AMD Strix Halo (gfx1151). El trabajo de cuantización y del motor de ejecución corresponde a kingjones777, que publica los archivos junto con el motor Super Roc (versión 0.27.4 o superior) para ejecución local en Ryzen AI Max+ 395 con 128 GB de memoria unificada.

El modelo resuelve el problema de ejecutar un LLM de aproximadamente 27,85 mil millones de parámetros con ventana de contexto de 131.072 tokens en hardware de consumo AMD de memoria unificada, sin GPU dedicada de gran VRAM. Para ello combina cuantización ROCmFP4 en dos variantes (FAST de 15,5 GB y COHERENT de 19,0 GB), decodificación especulativa con el drafter DFlash2 de Meta y un modelo de proyección multimodal (`mmproj`) que habilita entrada de imagen.

Su relevancia en la fecha de publicación (actualizado el 30 de diciembre de 2026) radica en las cifras de rendimiento reportadas sobre Strix Halo: hasta 680 tok/s de procesamiento de prompt y hasta 214 tok/s de generación con el archivo FAST, y hasta 574 tok/s de prompt y 87 tok/s de generación con COHERENT. Además, la variante COHERENT reproduce la siguiente palabra del original en un 96,3 % de los casos, frente al 94,3 % de FAST.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle de capas y atención no disponible en la información proporcionada) |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 131.072 tokens (`--context 131072` en el ejemplo de arranque) |
| Tipos de cuantizacion | ROCmFP4 (4 bits, familia FP4 de ROCm) en dos variantes: FAST (w3) y COHERENT (w3); archivo previo Q4_0-ROCmFP4-FAST; drafter INT4 Q4_K; mmproj INT4 |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas; los benchmarks mencionan prosa y código en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `gguf`), con archivo `.recipe.json` asociado a cada variante |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (número de capas, tipo de atención, mecanismo de razonamiento o composición del dataset de entrenamiento). Lo que sí se documenta es que Muse Glimmer 1.5 30B es un modelo de Meta y que la variante Uncensored proviene de AtomicChat, que aplicó una edición de dirección de rechazo mediante un adaptador de rango 1 fusionado con fuerza 1,1, la misma fuerza usada en los archivos propios de AtomicChat. Es decir, el mecanismo de "abliteration" aquí es una modificación de pesos de bajo rango que suprime la dirección asociada a los rechazos.

La innovación técnica destacable en esta publicación no está en el entrenamiento, sino en la inferencia: cuantización ROCmFP4 específica para gfx1151, decodificación especulativa con el drafter DFlash2 de Meta (archivo `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`) y un proyecto multimodal INT4 (`mmproj-Muse-Glimmer-1.5-30B-INT4.gguf`). Cada archivo GGUF se acompaña de un `.recipe.json` que contiene los ajustes con los que fue medido, y el motor Super Roc aplica esos ajustes al servir el modelo. La model card indica además que el modelo "siempre piensa" en las mediciones realizadas, con temperatura 0, una petición cada vez y caché de prompt vacía.

## Capacidades

- Generación de texto conversacional en modo chat (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento explícito en modo *thinking*: la model card indica que en las pruebas el modelo siempre piensa antes de responder; no se detalla el formato de las etiquetas de pensamiento.
- Soporte de tool calling / function calling, según las etiquetas del repositorio.
- Capacidades multimodales de entrada de imagen mediante el archivo `mmproj` INT4.
- Respuestas sin rechazos en peticiones que el modelo original rechaza (efecto de la edición de dirección de rechazo).
- Compatible con endpoints (`endpoints_compatible`), lo que permite servirlo tras una API local estilo OpenAI.
- Contexto largo de hasta 131.072 tokens, útil para documentos extensos y conversaciones largas.
- Multilingüismo: no disponible; no se declara en la model card.

## Casos de uso

- Asistente de código en local sobre portátil o mini-PC AMD Strix Halo: con hasta 214 tok/s de generación en la variante FAST, el modelo resulta utilizable para autocompletado, refactorización y explicación de código sin depender de la nube, gracias al soporte de tool calling y a los 131.072 tokens de contexto.
- Análisis de repositorios completos: la ventana de 131.072 tokens permite cargar varios archivos o un módulo entero junto con la pregunta; el precio de la cuantización se refleja en la reproducción exacta del original (94,3 % en FAST, 96,3 % en COHERENT), relevante si se busca máxima fidelidad.
- Atención al cliente automatizada con historial largo: el modo conversacional y la ventana extendida permiten mantener sesiones multi-turno extensas; conviene evaluar antes la coherencia (usar COHERENT) por la ausencia de filtros de rechazo.
- Procesamiento de documentos con imágenes: mediante el `mmproj` INT4, el modelo admite entrada de imagen para extraer información de capturas, gráficos o tablas combinada con texto y razonamiento posterior.
- Investigación sobre desinhibición y seguridad de modelos: la variante Uncensored permite estudiar cómo se comporta un modelo de este tamaño tras la edición de dirección de rechazo, comparando con el original de Meta en el mismo hardware.
- Despliegue en servidor API local para prototipado de agentes: con `endpoints_compatible` y tool calling, se puede exponer en `127.0.0.1:8080` con Super Roc y conectar frameworks de agentes que consuman una API compatible con OpenAI, sin coste por token.
- Evaluación de cuantización en hardware AMD: los archivos ROCmFP4 y los `.recipe.json` permiten reproducir las mediciones (tok/s de prompt y generación) y comparar FAST frente a COHERENT en un mismo entorno gfx1151.

## Benchmarks y rendimiento

No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible. La model card publica mediciones de velocidad y fidelidad de decodificación, no de calidad de tarea:

| Variante | Tamaño | Prompt (hasta) | Generación (hasta) | Misma siguiente palabra que el original |
|---|---:|---:|---:|---:|
| FAST (w3) | 15,5 GB | 680 tok/s | 214 tok/s | 94,3 % |
| COHERENT (w3) | 19,0 GB | 574 tok/s | 87,0 tok/s | 96,3 % |
| Q4_0-ROCmFP4-FAST (archivo previo) | 14,8 GB | no disponible | no disponible | 90,9 % |

| Prompt / generación, tok/s | prosa 4K | código 4K | prosa 32K | código 32K |
|---|---:|---:|---:|---:|
| FAST | 680 / 213,5 | 667 / 128,1 | 640 / 95,9 | 598 / 109,4 |
| COHERENT | 574 / 80,8 | 564 / 87,0 | 558 / 60,2 | 550 / 62,6 |

Condiciones de la medición: Super Roc 0.27.4, Ryzen AI Max+ 395 (gfx1151), 128 GB, perfil de energía "performance", unos 140 W para el chip completo bajo carga, temperatura 0, una petición a la vez, caché de prompt vacía, 128 tokens generados. Los textos son prompts públicos de 3.200 a 46.000 tokens (Strix Benchmarks). La fidelidad de la siguiente palabra se calculó sobre 10.240 posiciones de prosa, código y chats en inglés, comparando contra el archivo de 8 bits de AtomicChat.

Mediciones previas con archivos anteriores: Super Roc 0.27.1 en Lemonade reporta 661 tok/s de prompt (prompts de 13.900 a 19.900 tokens) y 45,8 tok/s de generación en tres peticiones cortas de código; Super Roc 0.26.5/0.26.6 reporta 706 tok/s de prompt sobre 2.786 tokens y 43,2 tok/s de generación en Lemonade; 0.26.5 con `--recipe auto` reporta 34,7 tok/s en código y 39,7 tok/s en prosa tras un prompt de 1K tokens.

## Requisitos de hardware

- VRAM/memoria para inferencia: 15,5 GB para FAST y 19,0 GB para COHERENT a 4 bits; el archivo previo Q4_0-ROCmFP4-FAST ocupa 14,8 GB. El repo completo ocupa 52,9 GB.
- Hardware medido: AMD Ryzen AI Max+ 395 (gfx1151, Strix Halo) con 128 GB de memoria unificada. Las cifras de hasta 214 tok/s dependen de ese perfil de memoria y de potencia (~140 W bajo carga); con límites de potencia menores el rendimiento baja.
- GPU dedicadas (NVIDIA A100, H100, RTX 4090): no se reportan mediciones. Al ser un build ROCmFP4 orientado a gfx1151, no está indicado para GPUs NVIDIA.
- Colocar la longitud de contexto reducida disminuye el consumo de memoria: `--context` fija los tokens de chat; sin él, el servidor toma la conversación más larga que quepa.
- Despliegue: motor Super Roc 0.27.4 o superior (`superroc serve`), con soporte de Lemonade según las mediciones citadas; requiere los archivos GGUF, el `.recipe.json` correspondiente, el drafter `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf` y, para imagen, `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf`.
- Latencia y throughput: ver tabla de benchmarks; la decodificación especulativa con DFlash2 es la que sostiene las cifras altas de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B Uncensored ROCmFP4 GGUF (este) | 27,85 M (27.854.794.240) | hasta 131.072 | ROCmFP4 (FAST, COHERENT) | Apache 2.0 | Hugging Face, motor Super Roc |
| AtomicChat Muse-Glimmer-1.5-30B-Uncensored-GGUF | no disponible | no disponible | GGUF (referencia de 8 bits citada) | no disponible en la información | Hugging Face |
| kingjones777 Muse-Glimmer-1.5-30B-ROCmFP4-GGUF | mismo base | no disponible | ROCmFP4, sin edición Uncensored | no disponible en la información | Hugging Face |
| Muse Glimmer 1.5 30B (original de Meta) | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face junto con el drafter DFlash2 |

No se dispone de mediciones de tarea (calidad) para ninguno de los modelos listados, por lo que la comparación se limita a licencia, disponibilidad y variante de cuantización.

## Limitaciones y advertencias

- El modelo no rechaza peticiones que el original sí rechaza; es un modelo sin filtros de seguridad y no se recomienda en aplicaciones de cara al público sin moderación externa.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- Riesgo de alucinación: inherente a un modelo de este tamaño y no cuantificado; además, la cuantización introduce deriva (5,7 % de siguiente palabra distinta en FAST y 3,7 % en COHERENT respecto al archivo original de 8 bits).
- Limitaciones de contexto e idioma: los benchmarks solo cubren inglés (prosa, código y chats); no hay evaluación multilingüe declarada.
- Restricciones de licencia: el repositorio declara Apache 2.0, pero la model card no aclara el estado del modelo base de Meta ni del adaptador de AtomicChat; conviene verificar las licencias de los modelos base antes de uso comercial.
- Dependencia de motor: las cifras publicadas exigen Super Roc 0.27.4 o superior; con otros motores GGUF los resultados no son extrapolables.
- Hardware: el rendimiento declarado está medido en Strix Halo a ~140 W; no se publican mediciones para GPU dedicadas ni para otros modelos AMD.
- Repositorio con 0 likes y 5.721 descargas en la fecha de consulta: proyecto comunitario sin validación independiente más allá de las mediciones del propio autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Muse-Glimmer-1.5-30B-Uncensored-ROCmFP4-GGUF
- Modelo base cuantizado: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash2 de Meta (GGUF): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Build sin edición Uncensored del mismo autor: https://huggingface.co/kingjones777/Muse-Glimmer-1.5-30B-ROCmFP4-GGUF
- Motor Super Roc, versión 0.27.4: https://github.com/kingjones30/superroc/releases/tag/v0.27.4
- Prompts de referencia Strix Benchmarks: https://github.com/JohannesBertens/strix-benchmarks
- Vídeo de demostración: https://huggingface.co/kingjones777/Muse-Glimmer-1.5-30B-Uncensored-ROCmFP4-GGUF/resolve/main/media/muse-glimmer-1.5-30b-uncensored.mp4
