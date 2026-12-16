# flintglass/PrismXPath-9B-GGUF

## Resumen

PrismXPath-9B-GGUF es la version cuantizada en formato GGUF del modelo PrismXPath-9B, desarrollado por el usuario flintglass. Se trata de un modelo de generacion de texto de 9B parametros especializado en la generacion de expresiones XPath para tareas de scraping web sobre documentos HTML y XML. Su proposito es resolver un problema muy concreto: producir selectores XPath validos y precisos sobre estructuras DOM complejas, una tarea donde los modelos generalistas suelen fallar.

El modelo base fue ajustado sobre el corpus flintglass/PrismXPath-Hard-Corpus y, segun la model card, alcanza un 65,60 % de All-3-DOM Pass@1 (una mejora de 40,60 puntos frente al modelo base) con un 99,60 % de XPath validos. La version GGUF facilita su despliegue local mediante llama.cpp y Ollama, con cuantizaciones Q4_K_M, Q5_K_M y Q8_0. La licencia Apache-2.0 y el soporte de endpoints compatibles lo hacen apto para integracion en pipelines de extraccion de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de tipo transformer, inferido del formato GGUF) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5,29 GB), Q5_K_M (6,05 GB), Q8_0 (8,87 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors no confirmado |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base PrismXPath-9B; los metadatos indican un modelo de generacion de texto de ~8,95B parametros y el formato GGUF es propio de llama.cpp, lo que implica una arquitectura de tipo transformer compatible con dicha herramienta. No se especifican datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El ajuste se realizo sobre el dataset flintglass/PrismXPath-Hard-Corpus, orientado a generacion de XPath sobre documentos DOM. La model card reporta una mejora de 40,60 puntos porcentuales en All-3-DOM Pass@1 respecto al modelo base, lo que sugiere un proceso de fine-tuning supervisado especifico para la tarea. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de expresiones XPath sobre documentos HTML y XML.
- Generacion de texto general (pipeline text-generation, modelo conversacional).
- Especializacion en scraping web y extraccion estructurada de datos.
- Soporte de cuantizacion para ejecucion local via llama.cpp y Ollama.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Scraping web automatizado: el modelo genera selectores XPath validos (99,60 % de XPath validos segun la model card) para extraer campos concretos de paginas HTML, reduciendo el trabajo manual de inspeccion del DOM.
- Extraccion de datos en pipelines ETL: integrado como paso de generacion de selectores dentro de un flujo que parsea HTML con lxml o BeautifulSoup y aplica el XPath producido por el modelo.
- Monitorizacion de precios y catalogos: el modelo puede generar XPath robustos para localizar precios, titulos y disponibilidad en paginas de e-commerce, con un Pass@1 del 65,60 % en el corpus de evaluacion.
- Rellenado de formularios y pruebas de UI: generacion de XPath para localizar elementos en tests de automatizacion (Selenium, Playwright) sobre estructuras DOM conocidas.
- Procesamiento de documentos XML empresariales: extraccion de nodos y atributos en ficheros XML estructurados (facturas, feeds, configuraciones) mediante consultas XPath generadas por el modelo.
- Asistente para desarrolladores: ayuda interactiva para redactar consultas XPath complejas sobre un DOM dado, aprovechando el caracter conversacional del modelo.
- Despliegue local en entornos con recursos limitados: las cuantizaciones Q4_K_M (5,29 GB) permiten ejecutar el modelo en equipos de consumo mediante Ollama, sin depender de APIs externas.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| All-3-DOM Pass@1 | 65,60 % | +40,60 pts vs modelo base |
| XPath validos | 99,60 % | flintglass/PrismXPath-Hard-Corpus |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,3 GB con Q4_K_M, ~6,1 GB con Q5_K_M, ~8,9 GB con Q8_0 (tamano de fichero; la VRAM real depende del contexto y del backend).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q4_K_M; 12 GB o mas para Q8_0. No se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM para las cuantizaciones Q4_K_M y Q5_K_M.
- Opciones de despliegue: llama.cpp y Ollama (soportados explicitamente); vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo es una especializacion de nicho (generacion de XPath) sin alternativas identificadas en los metadatos; no se pueden establecer comparaciones fiables de parametros, contexto, rendimiento o licencia frente a otros modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo solo soporta ingles, lo que limita su uso con contenido en otros idiomas.
- Riesgo de alucinacion: como modelo generativo, puede producir XPath sintacticamente validos pero semanticamente incorrectos; el 65,60 % de Pass@1 implica que aproximadamente un tercio de las consultas no aciertan las tres condiciones DOM evaluadas.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte linguistico se limita al ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia en productos derivados.
- Caveats para produccion: las metricas provienen de un corpus propio del autor (flintglass/PrismXPath-Hard-Corpus), por lo que el rendimiento en dominios reales no esta validado de forma independiente. El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion comunitaria.
- La informacion sobre arquitectura, contexto y entrenamiento es escasa; se recomienda validar el modelo en el caso de uso concreto antes de desplegarlo en produccion.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismXPath-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismXPath-9B
- Dataset de evaluacion: https://huggingface.co/datasets/flintglass/PrismXPath-Hard-Corpus
