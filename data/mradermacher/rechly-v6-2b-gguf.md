# mradermacher/rechly-v6-2b-GGUF

## Resumen

`mradermacher/rechly-v6-2b-GGUF` es la version cuantizada en formato GGUF del modelo `jonprompter/rechly-v6-2b`, un modelo de lenguaje de aproximadamente 1.942 millones de parametros (1.94B) orientado a tareas de facturacion y tool calling en aleman. Lo publica mradermacher, conocido por generar y mantener cuantizaciones GGUF de modelos abiertos para su uso en entornos locales como llama.cpp, Ollama y otros runtimes compatibles. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales significativas.

El modelo esta especializado en un dominio concreto: facturacion (`invoicing`) y llamadas a herramientas (`tool-calling`), con soporte exclusivo para aleman (`de`). Su relevancia radica en ofrecer una alternativa ligera (1.94B parametros) que puede ejecutarse en hardware modesto, incluso en CPU o GPUs de consumo, para automatizar flujos de facturacion y extraccion estructurada de datos en aplicaciones empresariales germanoparlantes. El repositorio GGUF incluye cuantizaciones desde Q2_K (1.1 GB) hasta f16 (4.0 GB), ademas de suplementos multimodales `mmproj` en Q8_0 y f16.

La informacion disponible sobre el modelo base es limitada: no se detallan la arquitectura interna, la longitud de contexto ni los datos de entrenamiento en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `jonprompter/rechly-v6-2b`, libreria `transformers`) |
| Parametros totales | 1.942.653.248 (aprox. 1.94B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; suplementos multimodales mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | aleman (`de`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura del modelo base `jonprompter/rechly-v6-2b` en la documentacion disponible. Los metadatos indican que es un modelo de tipo transformer compatible con la libreria `transformers` y que el autor ha generado cuantizaciones GGUF estaticas mediante conversion desde el formato Hugging Face (`convert_type: hf`, `quantize_version: 2`). El numero de parametros (1.94B) sugiere un modelo de tamano pequeno-medio, adecuado para despliegue en entornos con recursos limitados.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La presencia de suplementos multimodales `mmproj` en el repositorio sugiere que el modelo base podria tener capacidades de vision o procesamiento multimodal, aunque no se confirma en la informacion disponible. Las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicacion, segun indica el autor.

## Capacidades

- Generacion de texto en aleman.
- Tool calling / function calling, segun las etiquetas del modelo (`tool-calling`).
- Orientacion especifica a tareas de facturacion (`invoicing`).
- Capacidad conversacional (etiqueta `conversational`).
- Posible soporte multimodal (los archivos `mmproj` sugieren vision, aunque no se detalla).
- Compatibilidad con endpoints y despliegue via Ollama (etiqueta `ollama`, `endpoints_compatible`).

## Casos de uso

- Automatizacion de facturacion: el modelo puede generar, estructurar o validar datos de facturas en aleman, aprovechando su especializacion en `invoicing` y su soporte de tool calling para invocar funciones de calculo o registro.
- Extraccion estructurada de datos desde documentos: integrado en un pipeline que llame al modelo con tool calling para convertir texto de facturas en JSON u otras estructuras.
- Asistente conversacional en aleman para gestion administrativa: atencion a usuarios germanoparlantes en consultas sobre facturacion y procesos contables.
- Integracion en flujos de CI/CD o RPA: el modelo puede invocarse desde scripts para validar o categorizar documentos antes de su procesamiento.
- Despliegue local en entornos sin conexion: gracias a las cuantizaciones GGUF (desde 1.1 GB en Q2_K), puede ejecutarse en portatiles o servidores modestos con llama.cpp u Ollama.
- Prototipado de agentes especializados: su soporte de tool calling permite construir agentes multi-paso para tareas de facturacion sin depender de APIs externas.
- Procesamiento multimodal (si se confirma la vision): los archivos `mmproj` permiten adjuntar imagenes de facturas o documentos escaneados para su analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): desde ~1.1 GB (Q2_K) hasta ~4.0 GB (f16), mas el overhead del runtime y la KV cache.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor comodidad y calidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y otros runtimes compatibles con GGUF; el modelo base es compatible con transformers y endpoints compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente sobre modelos comparables de la misma categoria (modelos pequenos especializados en facturacion en aleman con tool calling) en la documentacion proporcionada. Como referencia generica de modelos de ~2B en GGUF con licencia permisiva podrian citarse familias como Qwen2.5-1.5B/3B o Llama 3.2 1B/3B, pero no se dispone de datos comparativos concretos para este modelo.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rechly-v6-2b (GGUF) | 1.94B | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta entrenado y orientado exclusivamente al aleman; su rendimiento en castellano u otros idiomas no esta garantizado.
- La especializacion en facturacion y tool calling puede implicar un rendimiento inferior en tareas generales de razonamiento o generacion creativa.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente a modelos de este tamano; en tareas de facturacion conviene validar las salidas estructuradas.
- La longitud de contexto no esta documentada, lo que dificulta planificar su uso en conversaciones largas o documentos extensos.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base y los datos de entrenamiento no estan documentados, por lo que conviene revisar el repositorio original antes de un despliegue en produccion.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) pueden degradar significativamente la precision en tool calling; se recomienda Q4_K_M o superior para tareas criticas.
- No habia cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion, segun el autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/rechly-v6-2b-GGUF
- Modelo base: https://huggingface.co/jonprompter/rechly-v6-2b
- Pagina de descargas del autor: https://hf.tst.eu/model#rechly-v6-2b-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
