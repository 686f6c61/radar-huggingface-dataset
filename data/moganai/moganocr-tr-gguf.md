# moganai/MoganOCR-TR-GGUF

## Resumen

MoganOCR-TR-GGUF es la distribucion en formato GGUF de MoganOCR-TR, un modelo de vision-lenguaje (VLM) de 1.881.825.088 parametros (aproximadamente 1.900 millones) especializado en OCR y parsing de documentos en turco. Lo desarrolla moganai y esta pensado para convertir una imagen de pagina completa en Markdown respetando el orden de lectura, con tablas exportadas como HTML y formulas como LaTeX. La version GGUF esta empaquetada para su uso con llama.cpp, lo que permite ejecutar la inferencia en hardware local sin depender de frameworks de servidor pesados.

El modelo resuelve un problema concreto: la digitalizacion de documentos turcos escaneados o fotografados en un formato estructurado y legible por maquinas. Frente a pipelines clasicos de OCR basados en deteccion de regiones y reconocimiento por lineas, un VLM de este tipo preserva la estructura de la pagina (orden de lectura, tablas, formulas) de forma end-to-end con una sola peticion por imagen. Es relevante ahora porque el turco cuenta con menos herramientas de parsing documental que el ingles, y porque la cuantizacion GGUF reduce el requisito de VRAM a alrededor de 2-3 GB, haciendolo desplegable en GPU de consumo.

Los pesos se publican en cinco cuantizaciones de 8 bits a BF16, junto con un codificador visual en un archivo separado (`mmproj`) obligatorio para la inferencia. El modelo esta licenciado bajo Apache 2.0 y soporta turco e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (VLM, pipeline image-text-to-text) |
| Parametros totales | 1.881.825.088 (aprox. 1,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `-c 16384` |
| Tipos de cuantizacion | Q8_0 (recomendada), Q6_K, Q5_K_M, Q4_K_M, BF16 |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna en la model card de la version GGUF: no se especifica si el backbone de lenguaje es un transformer denso ni que codificador visual utiliza. Si se indica que el modelo es un VLM de 2B parametros y que la inferencia requiere dos archivos: el modelo de lenguaje cuantizado y el codificador visual `mmproj-MoganOCR-TR-F16.gguf`.

Tampoco hay informacion sobre los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO. El modelo base es `moganai/MoganOCR-TR`, del que esta version es una cuantizacion (`base_model_relation: quantized`), por lo que los detalles de entrenamiento residen en la model card del modelo original. La model card incluye un aviso de que cada peticion debe contener una sola imagen de pagina y que la generacion debe realizarse con temperatura 0, y la ejecucion de llama-server recomienda `--image-max-tokens 4096`, lo que indica un presupuesto fijo de tokens de imagen por pagina.

## Capacidades

- Conversion de una imagen de pagina completa a Markdown en orden de lectura.
- Exportacion de tablas con estructura HTML y de formulas matematicas como LaTeX.
- OCR de documentos turcos, tanto texto sin estructura como tablas susceptibles de MoganOCR-TR-Q8_0.gguf `MoganOCR-TR-Q6_K.gguf` y `mmproj-MoganOCR-TR-F16.gguf`.
- Procesamiento de una pagina completa por peticion en lugar de recortes por lineas o bloques.
- Capacidad multilingue limitada al turco y al ingles.
- Inferencia compatible con llama.cpp en local o servidor, incluyendo el modo conversacional del pipeline `image-text-to-text`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision de video ni audio: la model card se centra en la funcion de parsing documental.

## Casos de uso

- Digitalizacion de archivo administrativo turco: convertir facturas, boletas y expedientes escaneados en Markdown estructurado, manteniendo el orden de lectura y las tablas, con un unico modelo en lugar de una cadena OCR + clasificador de layout.
- Extraccion de tablas de informes financieros: al exportar las tablas como HTML, un pipeline posterior puede parsearlas con librerias estandar como BeautifulSoup o pandas sin heuristica basada en coordenadas.
- Conversion de documentos tecnicos con formulas: articulos y libros tecnicos con formulas matematicas se transforman en Markdown con LaTeX embebido, apto para alimentar sistemas de documentacion o bases de conocimiento.
- Alimentacion de RAG sobre corpus turco: el Markdown resultante con encabezados, listas y tablas preserva la jerarquia semantica, lo que mejora el chunking y las citas estructuradas en un indice vectorial.
- Digitalizacion de formularios y actas con tablas: actas de consejo o formularios con secciones tabuladas se convierten en texto estructurado que puede validarse automaticamente.
- Procesamiento local con privacidad: con `llama-server` y mutuamente en un portatil o equipo sin GPU dedicada, gracias a las cuantizaciones de 1,44-1,70 GB.
- Automatizacion de corridos OCR en CI o servidor: la ejecucion con `llama-server -hf moganai/MoganOCR-TR-GGUF:Q8_0 --image-max-tokens 4096 -c 16384` permite exponer el modelo como servicio de parsing para un sistema de captura documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a un Space externo llamado TurkishOCR-Bench, pero no incluye metricas numericas ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,44 GB (Q4_K_M), 1,56 GB (Q5_K_M), 1,70 GB (Q6_K), 2,01 GB (Q8_0) o 3,78 GB (BF16), a los que hay que sumar el codificador visual `mmproj` de 0,67 GB y el espacio del contexto KV; con `-c 16384` el total real esta por encima de esos valores.
- GPU recomendadas: modelos customer como RTX 3060/4060 (8 GB) o superiores ejecutan Q8_0 con holgura; GPUs de datacenter (A10G, L4, A100, H100) no son necesarias pero sirven para servir varias peticiones en paralelo.
- GPU de consumo: si, el modelo cabe en cualquier GPU con 8 GB para la cuantizacion Q8_0 y en GPUs de 4-6 GB con Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp y llama-server (documentado en la model card), ademas de cualquier otra. El archivo `mmproj` es obligatorio y debe pasarse junto al modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. Para controlar el coste de imagen, la model card recomienda `--image-max-tokens 4096` y una peticion de una pagina por llamada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| MoganOCR-TR-GGUF | 1,88 B | no disponible | tr, en | Apache 2.0 | GGUF |
| MoganOCR-TR (base) | no disponible | no disponible | tr, en | Apache 2.0 | no disponible |
| Alternativas OCR turco | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay comparativa publicada con otros modelos de OCR turco en la informacion disponible, y no se han indicado modelos comparables con metricas en el Space TurkishOCR-Bench.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo especializado en turco, cabe esperar un comportamiento peor con documentos de otros idiomas o alfabetos no latinos.
- Riesgo de alucinacion no cuantificado: en OCR generativo, el modelo puede producir texto plausible donde la imagen es ilegible. La recomendacion de temperatura 0 reduce la variabilidad pero no elimina el riesgo.
- Restriccion de uso: una sola imagen de pagina por peticion. Los documentos multipagina requieren orquestacion externa.
- La context length real no esta especificada en la model card, solo el `-c 16384` del ejemplo de ejecucion. Paginas muy densas pueden exceder el presupuesto de `--image-max-tokens 4096`.
- Licencia Apache 2.0: uso comercial permitido con atribucion y conservacion del aviso de licencia, sin restricciones de campo de uso documentadas.
- Dependencia de dos archivos: si se omite `mmproj-MoganOCR-TR-F16.gguf`, la inferencia multimodal no funciona. Convocar el archivo equivocado produce errores de carga.
- El modelo no se describe como generalista: las capacidades conversacionales del pipeline `image-text-to-text` son residuales y no sustituyen a un VLM de proposito general.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/moganai/MoganOCR-TR-GGUF
- Modelo base: https://huggingface.co/moganai/MoganOCR-TR
- Pagina del modelo en moganai.com: https://moganai.com/en/models/moganocr-tr
- Space de benchmarks: https://huggingface.co/spaces/moganai/TurkishOCR-Bench
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Donaciones del autor: https://buymeacoffee.com/moganai
