# flintglass/Gemma-4-E4B-PrismCSS-GGUF

## Resumen

Gemma-4-E4B-PrismCSS-GGUF es la version cuantizada en formato GGUF del modelo flintglass/Gemma-4-E4B-PrismCSS, un ajuste fino de Gemma-4-E4B especializado en generacion de selectores CSS para tareas de scraping web, automatizacion con Playwright y manipulacion de HTML. Lo publica el usuario flintglass bajo licencia Apache-2.0, con un unico archivo cuantizado Q4_K_M de 4,94 GB orientado a su ejecucion con llama.cpp y Ollama.

El modelo resuelve un problema muy concreto: dado un fragmento de DOM o HTML, producir selectores CSS validos y robustos que localicen elementos de forma fiable en entornos reales de scraping. Segun la model card, alcanza un 77,80 % de Pass@1 en la evaluacion All-3-DOM del corpus PrismCSS-Hard-Corpus, lo que supone una mejora de 21,00 puntos respecto al modelo base, con un 99,20 % de CSS valido.

Su relevancia practica radica en que empaqueta un modelo especializado de ~7,46 mil millones de parametros en un unico GGUF de menos de 5 GB, ejecutable en GPU de consumo y en entornos con Ollama, lo que facilita integrar generacion de selectores en pipelines de automatizacion web sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma-4-E4B; no se detalla en la informacion proporcionada) |
| Parametros totales | 7.463.013.674 (~7,46 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado, 4,94 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

No se dispone de detalles tecnicos sobre la arquitectura interna del modelo en la informacion proporcionada. El modelo deriva de Gemma-4-E4B (modelo base de la familia Gemma 4) y ha sido ajustado por flintglass sobre el dataset flintglass/PrismCSS-Hard-Corpus, un corpus orientado a la generacion de selectores CSS sobre estructuras DOM complejas.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otros metodos de alineacion. Tampoco se describen innovaciones tecnicas especificas del ajuste. El unico dato de rendimiento reportado por el autor es el 77,80 % de Pass@1 en All-3-DOM y el 99,20 % de CSS valido sobre PrismCSS-Hard-Corpus, con una mejora de +21,00 puntos frente al modelo base.

## Capacidades

- Generacion de selectores CSS a partir de fragmentos de HTML o DOM.
- Especializacion en tareas de web scraping y localizacion de elementos.
- Integracion con flujos de automatizacion basados en Playwright.
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Soporte de ejecucion local via llama.cpp y Ollama (formato GGUF).
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion automatica de selectores en pipelines de scraping: el modelo recibe un fragmento HTML y devuelve un selector CSS valido para extraer un elemento concreto, reduciendo el trabajo manual de inspeccion del DOM.
- Automatizacion de pruebas end-to-end con Playwright: integrado en un script, el modelo puede generar localizadores CSS estables para botones, formularios o tablas a partir del HTML renderizado.
- Mantenimiento de scrapers ante cambios de maquetacion: cuando una web modifica su estructura, el modelo puede proponer selectores alternativos sobre el nuevo DOM sin reescribir el codigo a mano.
- Extraccion de datos estructurados de paginas de comercio electronico: generacion de selectores para precios, titulos, disponibilidad o valoraciones a partir del HTML de la ficha de producto.
- Asistente interno para equipos de QA: herramienta local que, dada una captura del DOM, sugiere selectores para automatizar comprobaciones sobre elementos concretos.
- Despliegue en entornos sin conexion: al ser un GGUF de 4,94 GB ejecutable con Ollama, permite generar selectores en maquinas locales o aisladas sin enviar HTML sensible a servicios externos.
- Prototipado rapido de agentes de navegacion: como componente de un agente que decide que elemento pulsar o rellenar en una pagina, generando el selector en cada paso.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los reportados por el autor en la model card:

| Metrica | Valor | Referencia |
|---|---|---|
| All-3-DOM Pass@1 | 77,80 % | +21,00 pts vs modelo base |
| CSS valido | 99,20 % | sobre PrismCSS-Hard-Corpus |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 4,94 GB en disco; se necesita aproximadamente esa cantidad de VRAM o memoria unificada, mas el overhead de contexto y el runtime de llama.cpp (del orden de 5,5 a 6,5 GB en total, estimacion orientativa).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el archivo Q4_K_M; GPU de datacenter como A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090). En GPUs con menos VRAM puede ejecutarse con descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama (comando documentado: `ollama run hf.co/flintglass/Gemma-4-E4B-PrismCSS-GGUF:Q4_K_M`). No se documentan otras opciones como vLLM o TGI para este repositorio GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo es un ajuste especializado en generacion de selectores CSS sobre Gemma-4-E4B, y no se han publicado comparativas con alternativas de la misma categoria en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismCSS-GGUF | ~7,46 B | no disponible | 77,80 % All-3-DOM Pass@1 | Apache-2.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado en generacion de selectores CSS; su rendimiento en tareas generales de texto o codigo fuera de ese dominio no esta documentado.
- Idioma: los metadatos indican soporte unicamente de ingles, lo que puede afectar a HTML o instrucciones en otros idiomas.
- Riesgo de alucinacion: como todo modelo generativo, puede producir selectores CSS sintacticamente validos pero semanticamente incorrectos para el DOM objetivo; se recomienda validar los selectores generados contra el HTML real.
- No se documenta la longitud de contexto soportada, lo que limita saber que tamano de DOM puede procesarse por peticion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion, pero conviene revisar las obligaciones de la licencia del modelo base Gemma-4-E4B, no detalladas en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad ni reportes de uso en produccion.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/Gemma-4-E4B-PrismCSS-GGUF
- Modelo base del ajuste: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCSS
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCSS-Hard-Corpus
