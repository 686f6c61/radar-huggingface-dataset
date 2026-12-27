# Lucasgitguy-co/Ultimate-OCR-v3-OpenVINO

## Resumen

Ultimate-OCR-v3-OpenVINO es la version en formato OpenVINO IR de Ultimate-OCR-v3, un modelo especializado en OCR (reconocimiento optico de caracteres) y comprension de documentos desarrollado por Lucasgitguy-co. Se trata de un modelo multimodal de tipo image-text-to-text basado en Qwen3.5, exportado con optimum-intel y comprimido con NNCF para ejecutarse en CPUs, GPUs y NPUs de Intel, asi como en CPUs de Apple silicon.

El modelo resuelve el problema de extraer texto estructurado de imagenes de documentos (escaneos, formularios) sin necesidad de GPUs dedicadas, ofreciendo dos variantes cuantizadas (int4 e int8) que reducen el peso del repositorio a 867 MiB y 1096 MiB respectivamente. Su relevancia radica en que permite desplegar OCR de alta precision en entornos con hardware Intel convencional, con una tasa de error de caracteres (CER) de 3.93% en la variante int4 sobre el conjunto de evaluacion FUNSD.

La arquitectura es un transformer multimodal de Qwen3.5, el modelo esta entrenado principalmente para ingles y se distribuye bajo licencia Apache 2.0. Existe una version posterior (Ultimate-OCR-4) con mejoras en texto manuscrito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text basado en Qwen3.5 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (weights int4, data-free), int8 (weights int8); BF16 como original |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (repositorio de 1.7 GB; subcarpetas int4 de 867 MiB e int8 de 1096 MiB) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de tipo vision-language (image-text-to-text) derivado de Qwen3.5. El checkpoint original fue exportado con optimum-intel y comprimido con NNCF. Segun la model card, la configuracion del checkpoint lista una capa de prediccion multi-token (MTP), pero los pesos entrenados no la incluyen; por ello, la exportacion utilizo una copia de la configuracion con `mtp_num_hidden_layers: 0` para evitar exportar esa cabeza con pesos aleatorios. El resto de pesos y ajustes se mantienen sin cambios.

En cuanto al entrenamiento, la model card indica que el modelo se entreno con el dataset nielsr/funsd como referencia y que existe documentacion de los scripts de entrenamiento y evaluacion en el repositorio de GitHub del autor. La calibracion de las cuantizaciones dinamicas GGUF, el conjunto de calibracion y el conjunto de evaluacion estan en la carpeta `calibration/` del repositorio. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que la model card no los proporciona.

La cuantizacion int4 se realizo de forma data-free porque, segun el autor, la calibracion AWQ y la estimacion de escalas de NNCF fallaron en este modelo.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos y escaneos.
- Extraccion de campos de formularios (evaluado sobre FUNSD).
- Generacion de texto a partir de imagen en modo image-text-to-text.
- Procesamiento de documentos en ingles.
- Ejecucion en CPU, GPU y NPU de Intel, y CPU de Apple silicon mediante OpenVINO.
- Decodificacion greedy para resultados deterministas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision general (solo OCR), y no estan disponibles en la informacion proporcionada.

## Casos de uso

- Digitalizacion de formularios escaneados: el modelo extrae pares campo-valor de formularios administrativos; su evaluacion sobre FUNSD (72.0% de coincidencia exacta en la variante int4) lo hace adecuado para pipelines de captura de datos en entornos de oficina.
- OCR en servidores sin GPU: al ejecutarse con OpenVINO en CPUs Intel, permite desplegar reconocimiento de texto en infraestructura existente sin adquirir aceleradores dedicados.
- Procesamiento en dispositivos con NPU Intel: el formato OpenVINO IR permite aprovechar NPUs integradas en portatiles y equipos de sobremesa para OCR local con baja latencia.
- Backend de ingesta documental: integrado en un pipeline que convierte PDFs escaneados en texto indexable para busqueda o archivos, con cuantizacion int8 (4.01% CER) para un equilibrio entre tamano y precision.
- Automatizacion de extraccion de datos en facturas y albaranes: usando los prompts predefinidos del modulo `mirage_ocr` incluido en el repositorio.
- Evaluacion comparativa de cuantizaciones en produccion: el repositorio incluye conjuntos de calibracion y evaluacion (200 campos FUNSD retenidos) para medir el impacto de int4 frente a int8 y BF16 antes de desplegar.

## Benchmarks y rendimiento

Resultados proporcionados en la model card sobre 200 campos FUNSD retenidos, ejecutados en CPU con decodificacion greedy:

| Variante | Tamano | Compresion | CER | Coincidencia exacta |
|---|---:|---|---:|---:|
| int4 | 867 MiB | weights int4, data-free | 3.93% | 72.0% |
| int8 | 1096 MiB | weights int8 | 4.01% | 72.0% |
| BF16 original (referencia) | no disponible | sin compresion | 3.71% | 74.0% |

Segun la model card, las variantes cuantizadas cometen algo mas de errores que el original: 107 errores de caracter en int4 y 109 en int8, frente a 101 en el original.

La model card tambien menciona datos de la version posterior Ultimate-OCR-4: IAM de 3.89% a 2.63% CER, GNHK de 7.69% a 6.07% y FUNSD de 3.71% a 3.49%.

## Requisitos de hardware

- VRAM/RAM estimada: la variante int4 ocupa 867 MiB en disco y la int8 1096 MiB; el repositorio completo ocupa 1.7 GB.
- GPU recomendadas: no se especifican GPU NVIDIA; el modelo esta pensado para CPUs, GPUs y NPUs de Intel, y CPUs de Apple silicon.
- Consumer GPU: no se documenta ejecucion en GPU de consumo NVIDIA; si es compatible con OpenVINO en CPUs y GPUs Intel integradas o dedicadas.
- Opciones de despliegue: OpenVINO Runtime mediante optimum-intel (`OVModelForVisualCausalLM`), con soporte experimental para dispositivos CPU, GPU y NPU. No se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI para este repositorio (existe una variante GGUF separada).
- Latencia y throughput: no disponibles; la evaluacion se realizo en CPU con decodificacion greedy pero sin publicar tiempos.

## Comparativa con modelos similares

| Modelo | Tamano | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ultimate-OCR-v3-OpenVINO (este) | 1.7 GB (int4 867 MiB, int8 1096 MiB) | Ingles | Apache 2.0 | OpenVINO IR | CER 3.93% int4 en FUNSD |
| Ultimate-OCR-v3 | no disponible | Ingles | Apache 2.0 | Safetensors (original) | CER BF16 3.71% en FUNSD; referencia del cuantizado |
| Ultimate-OCR-v3-GGUF | no disponible | Ingles | Apache 2.0 | GGUF | Para llama.cpp y entornos similares |
| Ultimate-OCR-v3-MLX | no disponible | Ingles | Apache 2.0 | MLX | Para Apple silicon |
| Ultimate-OCR-4 | no disponible | Ingles | Apache 2.0 | no disponible | Version posterior con mejoras en manuscrito (IAM 2.63% CER) |

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; no hay datos sobre otros idiomas.
- La cuantizacion int4 y int8 introduce un incremento de errores de caracter moderado (107 y 109 frente a 101 en BF16).
- La cuantizacion int4 se realizo sin calibracion (data-free) porque AWQ y la estimacion de escalas de NNCF fallaron, lo que puede afectar a la precision en dominios distintos de FUNSD.
- El modelo esta orientado a OCR de documentos; no se documentan capacidades de razonamiento, codigo o agentes.
- El checkpoint config contenia una capa MTP sin pesos entrenados, corregida durante la exportacion; si se reproduce la exportacion deben aplicarse los mismos ajustes.
- Existen versiones posteriores (Ultimate-OCR-4 y Ultimate-OCR-4-Autocorrect) con mejor rendimiento, por lo que v3 puede considerarse obsoleta para nuevos despliegues.
- No se han publicado datos sobre sesgos, alucinacion o comportamiento fuera del dominio FUNSD.
- Licencia Apache 2.0 permiten uso comercial, pero conviene verificar los terminos del modelo base subyacente de Qwen3.5.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-OpenVINO
- Modelo base: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3
- GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-GGUF
- MLX: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-MLX
- Version posterior Ultimate-OCR-4: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Repositorio de codigo y entrenamiento: https://github.com/Gitguy268/ultimate-ocr-v3
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Dataset FUNSD: https://huggingface.co/datasets/nielsr/funsd
