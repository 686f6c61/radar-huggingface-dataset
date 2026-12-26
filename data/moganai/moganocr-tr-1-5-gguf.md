# moganai/MoganOCR-TR-1.5-GGUF

## Resumen

MoganOCR-TR-1.5-GGUF es la distribucion en formato GGUF para llama.cpp de MoganOCR-TR-1.5, un modelo de vision-lenguaje (image-text-to-text) de 2B parametros desarrollado por moganai y especializado en OCR de documentos en turco. Recibe una imagen de pagina y devuelve el contenido completo en orden de lectura como Markdown, con las tablas en HTML y las formulas en LaTeX.

La relevancia de esta version GGUF es practica: permite ejecutar el modelo en local con llama.cpp, Ollama o servidores compatibles en hardware de consumo, gracias a cuantizaciones que van de BF16 (4,79 GB) a Q4_K_M (1,56 GB), mas un codificador visual mmproj F16 de 0,67 GB. El modelo base declara soporte de turco e ingles y se publica bajo licencia Apache 2.0, lo que facilita su integracion en produccion y su uso comercial.

La ficha se centra en la distribucion GGUF publicada el 18 de noviembre de 2026 y actualizada el 25 de diciembre de 2026, con 1.786 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de vision-lenguaje (image-text-to-text) en formato GGUF para llama.cpp; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 2.390.384.448 (~2,39B) segun metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; la linea de ejemplo de llama-server usa `-c 16384` y `--image-max-tokens 4096` |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (mas codificador visual mmproj F16) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); requiere `mmproj-MoganOCR-TR-1.5-F16.gguf` |

## Arquitectura y entrenamiento

No se ha detallado en la informacion disponible la arquitectura interna del modelo (tipo de transformer, atencion, codificador visual), ni el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Los metadatos indican un total de 2.390.384.448 parametros, lo que situa al modelo en la franja de 2B.

El modelo se distribuye como un paquete de dos componentes: los pesos del modelo de lenguaje en GGUF y un codificador visual en `mmproj-MoganOCR-TR-1.5-F16.gguf`. Su tarea de inferencia es una transcripcion estructurada de documentos: la salida se genera en orden de lectura como Markdown, con tablas convertidas a HTML y formulas a LaTeX. El prompt de ejemplo del autor es `Sayfayı markdown olarak yaz.` con temperatura 0.

## Capacidades

- OCR de documentos turcos: convierte una imagen de pagina completa en Markdown en orden de lectura.
- Reconstruccion de tablas como HTML y de formulas matematicas como LaTeX.
- Procesamiento pagina a pagina: una imagen por peticion.
- Entrada multimodal (imagen + texto) con salida en texto estructurado.
- Soporte multilingue declarado para turco e ingles (el foco es turco).
- Ejecucion local compatible con llama.cpp (`llama-server`), con linea de comandos documentada por el autor.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, modo de razonamiento, audio ni vision generalista.

## Casos de uso

- Digitalizacion de archivo historico turco: el modelo transcribe paginas completas a Markdown listo para indexar en un motor de busqueda o en un pipeline RAG, manteniendo el orden de lectura.
- Extraccion de tablas en informes y facturas: al emitir tablas en HTML, se pueden parsear directamente a estructuras tabulares sin heurisicas de deteccion de lineas.
- Procesamiento de documentacion tecnica con formulas: la conversion a LaTeX permite reutilizar el contenido en publicaciones academicas o wikis.
- Extraccion en local de datos de documentos confidenciales turcos: al ejecutarse con llama.cpp y cuantizacion Q4_K_M (1,56 GB), el contenido no sale de la maquina.
- OCR a escala en CPU o GPU de gama media: con cuantizaciones de 1,56 a 2,55 GB se puede desplegar en contenedores sin GPU dedicada o en GPUs de consumo.
- Punto de partida para entornos offline o integrados en el borde: el paquete GGUF se carga en llama.cpp y no necesita conexion a servicios externos.
- Benchmarking de OCR turco: el autor publica TurkishOCR-Bench como espacio en Hugging Face para comparar el modelo frente a alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible de esta ficha (la model card GGUF no incluye tabla de metricas). El autor enlaza un benchmark externo (TurkishOCR-Bench) como espacio de Hugging Face, pero no se han encontrado valores concretos en la informacion proporcionada. No se inventan cifras.

## Requisitos de hardware

- VRAM aproximada: segun el archivo elegido, BF16 4,79 GB, Q8_0 2,55 GB, Q6_K 1,97 GB, Q5_K_M 1,76 GB y Q4_K_M 1,56 GB, mas 0,67 GB del codificador visual `mmproj-MoganOCR-TR-1.5-F16.gguf`. Conviene anadir margen para el contexto KV (la linea de ejemplo usa `-c 16384`).
- GPUs recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: si, con cuantizaciones Q4_K_M a Q8_0 cabe en GPUs de consumo actuales (por ejemplo, tarjetas con 6-8 GB o mas de VRAM), segun los tamanos de archivo indicados.
- Despliegue: llama.cpp (`llama-server` documentado por el autor); otros backends compatibles con GGUF como Ollama no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.
- Nota: el ejemplo del autor es `llama-server -hf moganai/MoganOCR-TR-1.5-GGUF:Q8_0 --image-max-tokens 4096 -c 16384`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos comparables ni datos de rendimiento de referencia para establecer una comparativa fiable.

## Limitaciones y advertencias

- Solo hay documentacion de dos idiomas (turco e ingles), con foco en turco; no se garantiza calidad en otros idiomas.
- Procesa una unica imagen de pagina por peticion; no esta documentado el encadenamiento de paginas por contexto.
- El autor fija temperatura 0 para la inferencia, lo que sugiere que no se ha evaluado la estabilidad con temperatura > 0.
- Riesgo de alucinacion en OCR: no se documentan metricas de tasa de error en la informacion disponible; conviene validar en produccion sobre documentos reales.
- No se indican sesgos conocidos, datos de entrenamiento ni limites de longitud de contexto en la model card GGUF.
- El ejemplo `-c 16384` es una configuracion de prueba, no un limite de contexto confirmado; habria que verificar el maximo real del modelo.
- La licencia es Apache 2.0, lo que permite uso comercial, pero conviene revisar la model card del modelo base para condiciones adicionales si las hubiera.
- El modelo depende de cargar tambien el `mmproj` F16; omitirlo impide el procesamiento de imagenes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/moganai/MoganOCR-TR-1.5-GGUF
- Modelo base: https://huggingface.co/moganai/MoganOCR-TR-1.5
- Pagina del autor: https://moganai.com/en/models/moganocr-tr-1-5
- Benchmark: https://huggingface.co/spaces/moganai/TurkishOCR-Bench
- llama.cpp: https://github.com/ggml-org/llama.cpp
