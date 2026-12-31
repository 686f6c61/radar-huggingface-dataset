# km6slf/T-Inkling-2-Mini-Prime

## Resumen

T-Inkling 2 Mini Prime es una compilación ternaria del modelo multimodal Inkling 2 Mini Prime, publicada por el usuario km6slf (organización TernaryNet en el modelo base) bajo licencia Apache 2.0. El objetivo es claro: reducir un modelo de 26.072.434.176 parámetros totales (formato GGUF de 8,01 GB) para que quepa en una única GPU de consumo de 16 GB, manteniendo el rendimiento del modelo original cuantizado a Q4_K_M (17,8 GB).

Técnicamente es un modelo de arquitectura MoE con pesos de experto almacenados como valores ternarios densos (T3_1) y de cinco niveles (P5_1), combinando la cuantización de TernaryNet con el LoRA de atención de Inkling 2 Mini Prime de nokeep. El pipeline declarado es image-text-to-text, e incluye un adaptador de imagen opcional (mmproj en Q8_0 de 346 MB).

Es relevante ahora porque la versión 1.1 (17 de diciembre de 2026) añade destilación desde Prime sobre escalas de experto, gains de normalización y atención, además de decodificación especulativa por n-gram activada por defecto y la opción LoopCD de sus capas de bucle. El autor reporta 89 tokens/s en una RTX 5060 Ti de 16 GB y una media de 84,0 en su conjunto de cinco benchmarks, frente a 83,3 del Prime en Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos) con pesos de experto ternarios (T3_1) y de cinco niveles (P5_1); capas de bucle con opción LoopCD |
| Parametros totales | 26.072.434.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (se citan pruebas con límite de salida de 32K y 64K; el autor menciona 12 GB de VRAM a 64K) |
| Tipos de cuantizacion | GGUF ternario (T3_1/P5_1); versión B60 específica para Intel Arc Pro B60 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Se trata de un modelo MoE donde los pesos de los expertos se almacenan como valores ternarios densos (T3_1) y de cinco niveles (P5_1), una representación de muy baja precisión que reduce drásticamente el tamaño en disco. Sobre esa base se fusionó la parte de atención del LoRA de Inkling 2 Mini Prime (fine-tune de nokeep sobre Inkling 2 Mini). El archivo de 8,01 GB incluye LoopCD activado por defecto, una opción de decodificación de las capas de bucle del modelo.

La versión 1.1 añade destilación desde Prime: se entrenaron las escalas de experto, los gains de normalización y la atención para igualar las respuestas de Prime, dejando los códigos ternarios sin cambios. El release conserva el 60 % de ese cambio mediante una mezcla en el espacio de pesos (blend), que puntuó mejor que el cambio completo y no altera el tamaño, el formato ni la velocidad respecto a la v1.0. La decodificación especulativa por n-gram viene activada por defecto en la imagen Docker y en los scripts de ejecución, y produce la misma salida que la decodificación normal. Los datos de entrenamiento (número de tokens y composición del dataset) no están disponibles.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), con razonamiento más extenso que Prime en el modelo ternario.
- Razonamiento matemático y científico (AIME 2026, GPQA Diamond).
- Generación de código (LiveCodeBench v6) y edición de código con salidas estructuradas (JSON, ediciones repetitivas aceleradas por decodificación especulativa).
- Tool calling y function calling, evaluado en BFCL v4.
- Tareas de agente multi-paso, evaluado en tau2-bench y en un benchmark privado de habilidades de agente con los arneses OpenClaw y Freehand.
- Seguimiento de instrucciones (IFEval).
- Capacidades de visión: funciona con el adaptador de imagen Inkling 2 Mini (mmproj Q8_0); el autor reportó aciertos en 15 preguntas de una comprobación con gráficos, texto impreso y formas.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de razonamiento local en una GPU de consumo: el modelo cabe en una sola tarjeta de 16 GB (12 GB a 64K de contexto) y alcanza unos 89 tokens/s en una RTX 5060 Ti 16 GB, lo que permite uso interactivo de razonamiento y matemáticas sin servidores externos.
- Atención al cliente automatizada y conversaciones multi-turno: dispone de tool calling (79,5 % en BFCL v4) y tareas de agente (92,0 % en tau2-bench), lo que permite encadenar consultas a sistemas internos manteniendo el diálogo.
- Generación y edición de código en producción: la decodificación especulativa por n-gram acelera ediciones repetitivas y JSON, y LiveCodeBench v6 (78,0) lo sitúa como opción para asistencia de código local en pipelines de CI/CD.
- Agentes automatizados con herramientas: con agentes OpenClaw-style alcanza 93 en el benchmark privado del autor y 100 en el arnés Freehand, adecuado para automatizar tareas de varios pasos con llamadas a APIs.
- Análisis de documentos con imagen: con el adaptador mmproj Q8_0 procesa gráficos, texto impreso y formas, útil para extracción de datos de capturas o informes escaneados.
- Despliegue en hardware de bajo coste o edge: el GGUF de 8 GB y la versión para Intel Arc Pro B60 (15,27 GB) permiten inferencia en equipos modestos y en tarjetas Intel, con hasta 8 GB de VRAM si las capas de experto residen en RAM.
- Evaluación de técnicas de cuantización extrema: sirve como referencia para investigadores que estudian modelos ternarios y destilación con mezcla en el espacio de pesos frente a modelos completos.

## Benchmarks y rendimiento

Resultados reportados por el autor con el mismo arnés, ajustes (temperatura 0,6, top-p 1,0, límite de salida 32K, una muestra por pregunta) y semilla:

| Modelo | Tamaño | GPQA Diamond | MMLU-Pro | IFEval | AIME 2026 | LiveCodeBench v6 |
|---|---|---|---|---|---|---|
| Inkling 2 Mini Prime (Q4_K_M) | 17,8 GB | 84,0 | 80,0 | 90,0 | 86,7 | 76,0 |
| T-Inkling 2 Mini Prime v1.1 + LoopCD | 8,0 GB | 84,0 | 81,4 | 93,3 | 83,3 | 78,0 |
| T-Inkling 2 Mini Prime v1.0 + LoopCD | 8,0 GB | 80,0 | 81,0 | 90,0 | 86,7 | 76,0 |
| v1.0, LoopCD off | 8,0 GB | 75,0 | 75,7 | – | – | – |
| v1.0 + LoopCD, 64K cap | 8,0 GB | 85,0 | 77,1 | – | – | – |

Otros resultados:

| Prueba | T-Inkling 2 Mini Prime v1.1 | Inkling 2 Mini Prime Q4_K_M |
|---|---|---|
| MMLU (1.995 preguntas) | 88,5 % | 89,5 % (89,0 % publicado en precisión completa) |
| BFCL v4 tool calling (556) | 79,5 % | 77,2 % |
| tau2-bench agente (100) | 92,0 % | 91,0 % |
| Benchmark privado de agente, arnés OpenClaw (105 runs) | 93 | 96 |
| Benchmark privado de agente, arnés Freehand (105 runs) | 100 | 97 |

Advertencias del autor: los tamaños de muestra son pequeños (GPQA 100, MMLU-Pro 210, IFEval 270, AIME 30 y LCB 50) y cada puntuación tiene una incertidumbre de ±3-8 puntos, por lo que las diferencias de 1-3 puntos pueden ser ruido.

## Requisitos de hardware

- VRAM estimada: 8 GB de VRAM para las capas de experto según el autor (con capas de experto en RAM); 12 GB de VRAM a 64K de contexto; 16 GB para ejecución cómoda en una sola tarjeta. En pruebas del autor, Prime Q4_K_M requirió dos tarjetas (16 + 12 GB).
- GPU recomendadas: RTX 5060 Ti 16 GB para inferencia; Intel Arc Pro B60 con la versión específica de 15,27 GB y la rama de llama.cpp del autor.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB y, según el autor, con 8 GB si las capas de experto residen en RAM.
- Opciones de despliegue: llama.cpp, GGUF, scripts de ejecución e imagen Docker del repositorio GitHub, y un lanzador que descarga el modelo y un servidor precompilado en un solo comando.
- Latencia y throughput: aproximadamente 89 tokens/s en una RTX 5060 Ti 16 GB según el autor; la decodificación especulativa por n-gram está activada por defecto y es más rápida en texto repetitivo como ediciones de código, JSON y tool calls.
- Probado en Linux con GPUs NVIDIA; las instrucciones para Windows y Docker están en el repositorio, pero los pasos de Windows no se han probado.

## Comparativa con modelos similares

| Modelo | Tamaño | GPUs | GPQA Diamond | MMLU-Pro | IFEval | AIME 2026 | LiveCodeBench v6 | Licencia |
|---|---|---|---|---|---|---|---|---|
| T-Inkling 2 Mini Prime v1.1 | 8,0 GB | una de 16 GB (12 GB a 64K) | 84,0 | 81,4 | 93,3 | 83,3 | 78,0 | Apache 2.0 |
| Inkling 2 Mini Prime Q4_K_M | 17,8 GB | dos (16 + 12 GB) | 84,0 | 80,0 | 90,0 | 86,7 | 76,0 | Apache 2.0 |
| T-Inkling 2 Mini v1.0 + LoopCD | 8,0 GB | una de 16 GB | 80,0 | 81,0 | 90,0 | 86,7 | 76,0 | Apache 2.0 |

Los modelos comparables disponibles en la información son las dos variantes del propio modelo base (Inkling 2 Mini Prime y T-Inkling 2 Mini) y las versiones v1.0/v1.1 de este proyecto. No hay datos de otros modelos similares en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el autor advierte que el modelo ternario razona más largo que Prime, y que el límite de 64K solo mejoró GPQA, no MMLU-Pro.
- Tamaños de muestra pequeños (30-556 preguntas por prueba), con incertidumbre de ±3-8 puntos; las comparaciones de 1-3 puntos pueden ser ruido.
- Idiomas soportados: no disponible; la model card no declara la lista de idiomas.
- Longitud de contexto: no declarada explícitamente en la model card; solo se mencionan límites de salida de 32K/64K y requisitos de VRAM a 64K.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la cadena de modelos base (nokeepai/Inkling-2-Mini-Prime y TernaryNet/T-Inkling2-Mini-GGUF), ambos Apache 2.0 según la model card.
- La versión 1.1 se probó solo en Linux con GPUs NVIDIA; los pasos para Windows no están probados.
- La versión B60 (15,27 GB) requiere una rama específica de llama.cpp del autor.
- La decodificación especulativa por n-gram viene activada por defecto en el Docker y los scripts; genera la misma salida que la decodificación normal, pero los tiempos pueden variar según el tipo de texto.
- Vision: funciona con el adaptador de imagen no modificado de Inkling 2 Mini; la comprobación es de solo 15 preguntas.

## Enlaces

- Hugging Face: https://huggingface.co/km6slf/T-Inkling-2-Mini-Prime
- Repositorio GitHub del proyecto: https://github.com/km6slf/T-Inkling-2-Mini-Prime
- Documentación de construcción: https://github.com/km6slf/T-Inkling-2-Mini-Prime/blob/main/docs/HOW-IT-WAS-BUILT.md
- Documentación de benchmarks y comprobación de visión: https://github.com/km6slf/T-Inkling-2-Mini-Prime/blob/main/docs/BENCHMARKS.md
- Modelo base ternario: https://huggingface.co/TernaryNet/T-Inkling2-Mini-GGUF
- Modelo base Inkling 2 Mini Prime: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Arnés Freehand: https://github.com/microsoft/FreeHand
- Discord de la comunidad: https://discord.gg/weAmrTWFkW
