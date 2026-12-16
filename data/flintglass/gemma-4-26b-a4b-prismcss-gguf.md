# flintglass/Gemma-4-26B-A4B-PrismCSS-GGUF

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismCSS-GGUF` es la version cuantizada en formato GGUF del modelo `flintglass/Gemma-4-26B-A4B-PrismCSS`, un ajuste fino especializado en generacion de selectores CSS y tareas de scraping web sobre una base Gemma-4 de 26B parametros con arquitectura MoE (A4B indica aproximadamente 4B parametros activos). Lo publica el usuario flintglass bajo licencia Apache-2.0 y esta pensado para su uso con `llama.cpp` y Ollama.

El modelo resuelve un problema muy concreto: producir selectores CSS validos y precisos sobre estructuras DOM complejas, una tarea tipica en pipelines de scraping, testing con Playwright y automatizacion web. Segun la model card, alcanza un 78,40% de All-3-DOM Pass@1 en el corpus `flintglass/PrismCSS-Hard-Corpus`, lo que supone +21 puntos sobre el modelo base, con un 99,00% de CSS valido.

Su relevancia practica radica en que empaqueta un modelo de 25.233.142.046 parametros en un unico GGUF Q4_K_M de 15,64 GB, lo que permite ejecutarlo en hardware de consumo o en servidores modestos sin necesidad de infraestructura de GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Gemma-4-26B-A4B) |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B (indicado por la nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de una base Gemma-4-26B-A4B con arquitectura de mezcla de expertos (MoE), en la que el modelo completo tiene unos 25,2B parametros pero solo se activan aproximadamente 4B por token, lo que reduce el coste computacional de inferencia frente a un denso equivalente. Sobre esa base se ha realizado un ajuste fino especializado (PrismCSS) orientado a la generacion de selectores CSS y tareas relacionadas con DOM y scraping.

El ajuste se ha entrenado con el dataset `flintglass/PrismCSS-Hard-Corpus`, un corpus propio del autor orientado a casos dificiles de seleccion DOM. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La unica innovacion tecnica documentada es el propio proceso de ajuste especializado y su empaquetado en GGUF Q4_K_M para ejecucion local.

## Capacidades

- Generacion de selectores CSS validos y precisos sobre estructuras DOM complejas.
- Tareas de scraping web y automatizacion con Playwright y HTML.
- Generacion de texto conversacional en ingles (pipeline `text-generation`, tag `conversational`).
- Razonamiento sobre documentos HTML y extraccion de elementos.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad multilingue limitada al ingles segun los metadatos del Hub.
- No se documentan capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido.

## Casos de uso

- Scraping web automatizado: el modelo genera selectores CSS robustos para extraer datos de paginas con DOM complejo, aprovechando su entrenamiento especifico en el corpus PrismCSS-Hard-Corpus.
- Testing end-to-end con Playwright: generar y mantener selectores estables para localizadores de elementos en suites de pruebas, reduciendo el mantenimiento manual cuando cambia el HTML.
- Pipelines de extraccion de datos a escala: integrar el GGUF en un flujo con `llama.cpp` u Ollama para producir selectores por lotes sobre paginas heterogeneas.
- Automatizacion de tareas de navegador: alimentar agentes que necesitan localizar botones, formularios o enlaces en paginas dinamicas.
- Generacion de codigo de scraping asistida: producir fragmentos de codigo (Playwright, BeautifulSoup, etc.) acompanados de los selectores correspondientes.
- Despliegue local en entornos con recursos limitados: al caber en un unico GGUF Q4_K_M de 15,64 GB, permite ejecutar el modelo en estaciones de trabajo o servidores sin GPU de datacenter.
- Prototipado rapido con Ollama: usar `ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismCSS-GGUF:Q4_K_M` para validar selectores sobre HTML de ejemplo antes de integrarlos en produccion.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| All-3-DOM Pass@1 (PrismCSS-Hard-Corpus) | 78,40% | +21,00 pts vs base |
| CSS valido | 99,00% | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~16 GB en Q4_K_M (tamano del archivo GGUF: 15,64 GB), mas overhead de contexto.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A6000, A100 o H100 para mayor margen de contexto y throughput.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 4090, RTX 3090). En tarjetas de 16 GB puede requerir descarga parcial a RAM.
- Opciones de despliegue: `llama.cpp`, Ollama (comando documentado en la model card), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/Gemma-4-26B-A4B-PrismCSS-GGUF | ~25,2B (MoE, ~4B activos) | no disponible | 78,40% All-3-DOM Pass@1 | Apache-2.0 | GGUF en HF |
| flintglass/Gemma-4-26B-A4B-PrismCSS (base del ajuste) | ~25,2B (MoE) | no disponible | +21 pts por debajo del GGUF segun la card | Apache-2.0 | pesos completos en HF |
| Gemma-4-26B-A4B (base original) | ~25,2B (MoE) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas genericas de generacion de selectores CSS, ya que no se han encontrado referencias en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en selectores CSS y DOM; su rendimiento en tareas generales de generacion de texto no esta documentado.
- Idioma soportado limitado al ingles segun los metadatos; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion en selectores cuando el HTML de entrada es ambiguo o incompleto; conviene validar los selectores generados contra el DOM real.
- La model card no detalla sesgos conocidos ni la composicion del dataset de entrenamiento.
- Solo se publica una cuantizacion (Q4_K_M), lo que limita el ajuste de precision/rendimiento; no hay versiones Q5, Q8 ni FP16 en este repo.
- La licencia Apache-2.0 permite uso comercial, pero el autor no documenta garantias ni soporte.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del rendimiento declarado.
- El contexto maximo no esta documentado, lo que dificulta planificar tareas con documentos HTML muy extensos.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCSS-GGUF
- Modelo base del ajuste: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCSS
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCSS-Hard-Corpus
