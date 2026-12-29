# kingjones777/Muse-Glimmer-1.5-30B-ROCmFP4-GGUF

## Resumen

Muse-Glimmer-1.5-30B-ROCmFP4-GGUF es una cuantizacion de 4 bits (formato ROCmFP4) de meta-models/Muse-Glimmer-1.5-30B, un modelo denso de 30.000 millones de parametros con 52 capas, ventana de entrenamiento de 1M de tokens, razonamiento y tool calling. La pieza la publica el usuario kingjones777 y esta especificamente optimizada para GPU AMD de tipo "Strix Halo" (Ryzen AI Max+ 395, arquitectura gfx1151) mediante el motor Super Roc.

El problema que resuelve es la ejecucion de un modelo de 30B en memoria unificada de un chip AMD de gama alta para portatiles y mini-PC: la cuantizacion reduce el modelo a 14,82 GB a 4,25 bits por peso, y el autor publica medidas reales de prompt processing (658 tok/s de media) y generacion (118,8 tok/s con el drafter DFlash2 de Meta). El repositorio incluye ademas un proyecto de vision y un drafter de decodificacion especulativa en GGUF.

Es relevante ahora porque el repo se actualizo el 25 de diciembre de 2026 con pesos re-redondeados que reducen a la mitad la perdida frente al modelo de precision completa (de 0,0576 a 0,0289) y elevan al 93,8 % la coincidencia del siguiente token mas probable. La licencia es Apache-2.0, y el modelo base es de meta-models.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas (39 de ventana deslizante + 13 de atencion completa), multimodal texto/imagen |
| Parametros totales | 27.854.794.240 (según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M), con ventana deslizante de 2.048 en 39 capas desde Super Roc 0.26.9 |
| Tipos de cuantizacion | ROCmFP4 a 4,25 bits/peso (14,80 GB); escalas y normas en FP32; drafter en Q4_K/BF16; projector de vision en Q8_0/Q4_1/BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas, con 39 capas de atencion de ventana deslizante (2.048 tokens) y 13 capas de atencion completa. Ese diseno mixto permite, segun la model card, que el contexto completo de 1.048.576 tokens quepa en memoria KV de 39.936 bytes por token (frente a 159.744 bytes en versiones anteriores del motor), a cambio de que las capas de ventana solo retengan los ultimos 2.048 tokens. El autor indica que una version previa del motor (0.26.8) daba respuestas identicas y que se ha comprobado la recuperacion de un dato enterrado a 131K, 524K y 1M de tokens.

La cuantizacion ROCmFP4 es un formato de 4 bits pensado para GPU AMD con una escala cada 32 pesos; ocupa 14,80 GB y el repo completo pesa 33,2 GB. El autor advierte que Hugging Face no reconoce esos tipos de tensor y puede mostrar una etiqueta distinta a la real. En la actualizacion del 25 de diciembre de 2026 se rehizo el redondeo de todos los pesos de 4 bits, reduciendo la perdida frente al modelo de precision completa de 0,0576 a 0,0289 y mejorando la coincidencia del siguiente token mas probable de 91,0 % a 93,8 %. No hay informacion sobre el dataset de entrenamiento del modelo base, tokens vistos, ni sobre uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en modo chat.
- Razonamiento y "effort high" (nivel de esfuerzo de razonamiento configurable en el motor), con etiquetas think en el formato de salida segun los tags del repo.
- Tool calling y function calling (marcados como capacidad del modelo en los tags).
- Razonamiento multietapa y flujos de agente, discretamente implicito por el soporte de tool calling.
- Entrada multimodal de texto e imagen mediante el projector de vision incluido (mmproj).
- Contexto muy largo, con recuperacion comprobada de informacion a 131K, 524K y 1M de tokens.
- Decodificacion especulativa mediante el drafter DFlash2 de Meta incluido en el repositorio.
- Multilingue: no disponible (no se especifican idiomas).

## Casos de uso

- Asistente local en portatiles ARM/x86 con Ryzen AI Max+ 395: el modelo cabe en 14,8 GB de los 128 GB de memoria unificada y genera a 118,8 tok/s de media con el motor Super Roc, lo que permite un asistente conversacional interactivo sin conexion a la nube.
- Analisis de documentos largos con contexto de 1M de tokens: historiales, contratos o codigo fuente de decenas de miles de tokens caben en una sola pasada; el autor demuestra recuperacion de datos enterrados a 524K y 1M.
- Generacion de codigo asistida con tool calling: el modelo emite llamadas a herramientas y puede integrarse en flujos de agente locales, con 119,0 tok/s de generacion en contextos de 32K sobre prompts de codigo.
- Atencion al cliente o chat multi-turno con memoria larga: la ventana deslizante de 2.048 tokens en 39 capas reduce la memoria KV, de modo que conversaciones muy largas siguen siendo economicas en VRAM unificada.
- Agentes autonomos con razonamiento multietapa: el modo de esfuerzo alto y el soporte de tool calling permiten planificacion iterativa; el drafter DFlash2 acelera la generacion cuando las respuestas son predecibles.
- Procesamiento de imagenes en local: el projector de vision incluido permite respuesta sobre capturas, diagramas o documentos escaneados a 2,9-4,3 s por imagen, util en flujos de automatizacion documental sin nube.
- Inferencia en chips AMD RDNA 3/3.5/4: el autor publica una preview del motor para gfx1100/gfx1101/gfx1102/gfx1103, gfx1150/gfx1152 y gfx1200/gfx1201, lo que abre el uso en tarjetas de escritorio AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval ni GSM8K). Si hay medidas de velocidad del autor sobre Ryzen AI Max+ 395 (gfx1151, ROCm 7.2.4 sobre 7.13.0, 128 GB):

| Metrica | Valor |
|---|---|
| Prompt processing, Super Roc 0.27.1 (media 4 textos) | 658 tok/s |
| Generacion, Super Roc 0.27.1 (media 4 textos) | 118,8 tok/s |
| Prompt processing, 2.786 / 10.312 / 30.612 tokens | 719,4 / 672,2 / 631,4 tok/s |
| Generacion a 1K / 8K / 16K / 32K (prose) | 38,1 / 29,6 / 26,8 / 22,3 tok/s |
| Generacion a 1K / 8K / 16K / 32K (code) | 42,9 / 24,6 / 25,9 / 22,7 tok/s |
| Vision (por imagen, incluye respuesta) | 2,9-4,3 s |
| Lemonade, prompt processing 13,9K-19,9K | 671 tok/s |
| Lemonade, generacion en 3 peticiones cortas de codigo | 51,5 tok/s (49,2-64,0) |

Las medidas con Super Roc 0.27.1 usan el drafter DFlash2 de Meta, effort `high`, temperatura 0, cache de prompt vacia y mediana de dos arranques de servidor; las de 0.26.5 usan 4 tokens de borrador y media de 3 ejecuciones. El autor advierte que la nueva version de los pesos (25/12/2026) mantiene tipo y tamano, con 91,9-97,9 ms por pasada frente a 92,1-97,6 ms de la version anterior.

## Requisitos de hardware

- VRAM/memoria necesaria: 14,8 GB de pesos ROCmFP4, mas 6 MB de normas/escalas, 1,87 GB del drafter DFlash2 y 1,66 GB del projector de vision. La memoria KV es de 39.936 bytes por token con la ventana deslizante activada (159.744 bytes antes de Super Roc 0.26.9).
- GPU objetivo: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada es la plataforma medida.
- Otras AMD en preview: RDNA 3 (gfx1100/gfx1101/gfx1102/gfx1103), RDNA 3.5 (gfx1150/gfx1152) y RDNA 4 (gfx1200/gfx1201), sin velocidades publicadas. Si la GPU tiene menos memoria que el modelo, parte de las capas caen a memoria del sistema con menor velocidad.
- GPU NVIDIA y Apple: no disponible; el formato ROCmFP4 es especifico de AMD y el repo no documenta otros backends.
- Despliegue: motor Super Roc (0.26.5, 0.26.9 y 0.27.1 documentados) y Lemonade; no hay instrucciones para vLLM, llama.cpp estandar, Ollama o TGI en la informacion disponible.
- Rendimiento: ver la tabla de benchmarks; en la misma maquina, el drafter DFlash2 sube la generacion de 22-43 tok/s (0.26.5) a 81-156 tok/s (0.27.1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-ROCmFP4-GGUF (este) | 27,85B | 1M | ROCmFP4, 4,25 bits/peso | Apache-2.0 | Repo publico en Hugging Face, 6.525 descargas |
| meta-models/Muse-Glimmer-1.5-30B (modelo base) | 30B | 1M | Precision completa | No disponible en la informacion | Hugging Face |
| Muse-Glimmer 1.0 30B (version anterior citada por el autor) | 30B | No disponible | No disponible | No disponible | Solo se citan numeros de velocidad ajenos, sin enlace |

No se ha proporcionado informacion sobre modelos comparables de terceros (por ejemplo otros 30B cuantizados para AMD o NVIDIA); no disponible.

## Limitaciones y advertencias

- El formato ROCmFP4 es propietario de este ecosistema y no lo reconoce Hugging Face; solo se ha medido en GPU AMD, y las velocidades para RDNA 3, 3.5 y 4 son preview sin cifras publicadas.
- La ventana deslizante limita el contexto efectivo de 39 de las 52 capas a 2.048 tokens; solo 13 capas ven toda la secuencia. Para tareas que dependan de atender a tokens muy antiguos en esas capas, el comportamiento puede degradarse aunque el motor "quepa" 1M de tokens.
- La cuantizacion a 4,25 bits implica perdida frente al modelo completo (0,0289 de loss y 93,8 % de coincidencia en el siguiente token); no es equivalente a precision completa.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento, idiomas soportados ni evaluaciones de seguridad o alucinacion.
- Licencia Apache-2.0 permisiva para uso comercial; aun asi, el modelo base y sus derivados deben revisarse en los respectivos repositorios.
- Las cifras de velocidad provienen de un unico equipo (Ryzen AI Max+ 395, 128 GB) con un motor concreto; no son extrapolables a otras configuraciones.
- El repo tiene 0 likes y fue creado el 19/12/2026, con una revision el 25/12/2026 que cambio los pesos manteniendo nombre de archivo y tipos; hay que verificar el hash si se usa en produccion.
- Se recomienda validar en produccion la fiabilidad del tool calling y del razonamiento multietapa, dado que no hay benchmarks publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Muse-Glimmer-1.5-30B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Motor Super Roc y releases: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issues del motor (reportes de otras GPU AMD): https://github.com/kingjones30/superroc/issues/4
- Video de demostracion: https://huggingface.co/kingjones777/Muse-Glimmer-1.5-30B-ROCmFP4-GGUF/resolve/main/media/muse-glimmer-1.5-30b.mp4
