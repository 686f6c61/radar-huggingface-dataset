# mradermacher/fara-9b-heretic-uncensored-i1-GGUF

## Resumen

Fara-9B-Heretic-Uncensored-i1-GGUF es una cuantizacion en formato GGUF del modelo FerroLoop/Fara-1.5-9B-Heretic-Uncensored, realizada por el usuario mradermacher con el metodo i1 (imatrix) para llama.cpp. El modelo base es un vision-language de aproximadamente 8.950 millones de parametros, orientado a tareas de computer-use (CUA), automatizacion de navegador y uso como agente web multimodal.

La variante "Heretic-Uncensored" deriva de una version "abliterated" o "decensored" del modelo Fara, es decir, con las capas de rechazo eliminadas o atenuadas. El modelo esta etiquetado como compatible con Transformers, con licencia MIT y solo soporte de ingles. La relevancia actual radica en su uso como agente de automatizacion web local, ejecutable en GPU de consumo gracias a las cuantizaciones GGUF de 3 a 7,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (vision-language, multimodal) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base FerroLoop/Fara-1.5-9B-Heretic-Uncensored. Los metadatos indican que es un modelo multimodal de vision-lenguaje orientado a computer-use, con etiquetas que mencionan "magentic" y "fara", lo que sugiere entrenamiento con datos de interaccion de agentes y automatizacion de navegador.

La variante "Heretic-Uncensored" ha sido modificada mediante tecnicas de abliteracion o decensoring para reducir los rechazos del modelo. La cuantizacion i1 de mradermacher utiliza una matriz de importancia (imatrix) generada con el archivo `fara-9b-heretic-uncensored.imatrix.gguf` para optimizar la calidad de las cuantizaciones de baja precision.

## Capacidades

- Generacion de texto conversacional en ingles.
- Capacidades de vision-lenguaje (procesamiento de imagenes junto con texto).
- Computer-use (CUA): interpretacion de pantallas y generacion de acciones para controlar interfaces.
- Automatizacion de navegador y web-agent: interaccion con paginas web como agente.
- Soporte de agentes y razonamiento multipaso (etiquetas "agent" y "magentic").
- Compatible con endpoints y despliegue en servidores de inferencia.
- Capacidad de cuantizacion a multiples niveles de precision (desde IQ1_S hasta Q6_K).

## Casos de uso

- Automatizacion de tareas de navegador: el modelo puede analizar capturas de pantalla y generar acciones para completar flujos web repetitivos (formularios, extraccion de datos, navegacion) en un entorno local sin depender de APIs externas.
- Agente de computer-use en escritorio: integrado con frameworks de agentes, puede interpretar el estado de la pantalla y decidir clics, escritura o navegacion para automatizar procesos de escritorio.
- Asistente de pruebas de interfaz: en pipelines de QA, el modelo puede recorrer una aplicacion web o de escritorio, verificar elementos visuales y reportar discrepancias.
- Scraping asistido por vision: cuando la estructura HTML es compleja o dinamica, el modelo puede localizar visualmente los elementos relevantes en la pagina y extraer la informacion.
- Prototipado de agentes de investigacion: con su soporte de razonamiento multipaso y vision, sirve para construir agentes que consultan multiples fuentes web y sintetizan resultados.
- Despliegue en entornos con recursos limitados: las cuantizaciones de 3 a 5,8 GB permiten ejecutar el modelo en GPU de consumo (por ejemplo, RTX 3060 12 GB o RTX 4070) para tareas de agente web en local.
- Generacion de texto sin censura para investigacion: la variante abliterated permite estudiar el comportamiento del modelo en dominios sensibles sin filtros de rechazo, bajo responsabilidad del investigador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,0 GB (i1-IQ1_S) hasta 7,5 GB (i1-Q6_K) solo para los pesos; anadir margen para el contexto y la proyeccion multimodal (mmproj).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 12 GB, RTX 4090 24 GB para cuantizaciones superiores; A100/H100 para despliegue en servidor con mayor contexto y concurrencia.
- Cabe en GPU de consumo: si, desde cuantizaciones IQ1/IQ2 en GPUs de 4-6 GB, y Q4_K_M/Q5_K_M en GPUs de 8-12 GB (considerando el mmproj de vision).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base es compatible con Transformers y vLLM/TGI (no verificado para esta cuantizacion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fara-9B-Heretic-Uncensored-i1-GGUF (este) | ~8,95B | no disponible | si | MIT | GGUF en HF |
| FerroLoop/Fara-1.5-9B-Heretic-Uncensored (base) | ~8,95B | no disponible | si | MIT | safetensors en HF |
| mradermacher/fara-9b-heretic-uncensored-GGUF (static) | ~8,95B | no disponible | si | MIT | GGUF estatico en HF |
| Otros modelos CUA de ~9B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Al ser una variante "uncensored/abliterated", el modelo puede generar contenido sensible o inapropiado sin filtros; requiere supervision y politicas de uso responsables en produccion.
- Riesgo de alucinacion en tareas de agente web y computer-use: las acciones generadas deben validarse antes de ejecutarse en sistemas reales.
- Las cuantizaciones de baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- El modelo es multimodal y requiere el archivo mmproj correspondiente, disponible en el repositorio estatico, para el procesamiento de imagenes.
- No se dispone de informacion sobre la longitud de contexto maxima ni sobre el rendimiento en benchmarks, lo que dificulta evaluar su idoneidad para tareas de contexto largo.
- La licencia MIT permite uso comercial, pero el modelo base y la modificacion abliterated pueden conllevar implicaciones eticas y legales que el usuario debe evaluar.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/fara-9b-heretic-uncensored-i1-GGUF
- Repositorio GGUF estatico (incluye mmproj): https://huggingface.co/mradermacher/fara-9b-heretic-uncensored-GGUF
- Modelo base: https://huggingface.co/FerroLoop/Fara-1.5-9B-Heretic-Uncensored
- Pagina de descargas del autor: https://hf.tst.eu/model#fara-9b-heretic-uncensored-i1-GGUF
