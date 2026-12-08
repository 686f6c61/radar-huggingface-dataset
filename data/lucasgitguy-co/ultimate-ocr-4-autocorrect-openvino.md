# Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-OpenVINO

## Resumen

Ultimate-OCR-4-Autocorrect-OpenVINO es la version comprimida y exportada a OpenVINO IR del modelo Ultimate-OCR-4-Autocorrect, desarrollado por Lucasgitguy-co. El modelo original es un sistema de OCR especializado en lectura de escritura manuscrita que no solo transcribe el texto, sino que devuelve la transcripcion con la ortografia y la gramatica corregidas. Esta variante OpenVINO esta pensada para ejecutarse en hardware Intel (CPU, GPU y NPU) y en CPUs de Apple silicon, sin necesidad de GPU dedicada.

El modelo se distribuye en dos carpetas de cuantizacion: `int4/` (868 MiB, pesos int4 asimetricos con group size 128, data-free) e `int8/` (1.096 MiB, pesos int8). El checkpoint base esta etiquetado como derivado de Qwen3.5, lo que sugiere una arquitectura transformer multimodal de tipo image-text-to-text con un codificador visual y un decodificador de lenguaje. La exportacion se realizo con optimum-intel y la compresion con NNCF.

La relevancia de esta ficha radica en que ofrece una via de despliegue en hardware de consumo y entornos sin GPU NVIDIA, manteniendo una calidad de transcripcion cercana al modelo original. Segun la model card, el formato int4 pierde 2,2 puntos de chrF en notas manuscritas respecto al BF16 original, mientras que el formato int8 no fue puntuado por falta de memoria durante la evaluacion. El repositorio tiene 1,7 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base etiquetada como Qwen3.5) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (asimetrica, group size 128, data-free) e int8; BF16 como referencia original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (exportado con optimum-intel); tambien existen GGUF y MLX en repos separados |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de la etiqueta `qwen3.5` y del pipeline `image-text-to-text`. Se trata, por tanto, de un modelo multimodal que combina un codificador de imagenes con un decodificador de lenguaje, capaz de recibir una imagen de un documento o nota manuscrita y generar texto. El checkpoint original incluye en su configuracion una capa de prediccion multi-token (MTP), pero los pesos entrenados no la contienen; para la exportacion con optimum-intel se uso una copia de la configuracion con `mtp_num_hidden_layers: 0` para evitar exportar esa cabeza con pesos aleatorios. El resto de pesos y ajustes se mantienen sin cambios.

En cuanto a los datos de entrenamiento, la model card cita los datasets `radhakrishnadeshpande/gnhk-pagelevel`, `vklinhhh/iam_paragraph` y `nielsr/funsd`, orientados a escritura manuscrita, parrafos escaneados y formularios. No se especifica el numero de tokens, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. La model card remite al repositorio de GitHub del autor para los scripts de entrenamiento y evaluacion, y menciona una carpeta `training/` con instrucciones de fine-tuning y una carpeta `calibration/` con el conjunto de calibracion para las cuantizaciones GGUF dinamicas.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos, notas y formularios.
- Lectura de escritura manuscrita, evaluada sobre el conjunto GNHK.
- Correccion ortografica y gramatical integrada: el texto devuelto no es una transcripcion literal, sino una version corregida.
- Procesamiento de campos de formularios, evaluado sobre FUNSD.
- Generacion de texto condicionada a imagen mediante el pipeline `image-text-to-text`.
- Ejecucion en CPU, GPU y NPU de Intel, y en CPU de Apple silicon, gracias a la exportacion OpenVINO.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de notas manuscritas en entornos de oficina sin GPU: el modelo puede ejecutarse en un portatil con CPU Intel gracias al formato int8 o int4, transcribiendo y corrigiendo el texto de cada nota.
- Procesamiento de formularios escaneados: con un CER del 3,53 % en el formato int4 sobre 200 campos FUNSD, es adecuado para extraer y normalizar campos de formularios administrativos en lotes.
- Correccion de actas y apuntes: al devolver el texto ya corregido ortografica y gramaticalmente, reduce el trabajo de revision posterior en la digitalizacion de documentos historicos o academicos.
- Despliegue en dispositivos edge con NPU Intel: la exportacion OpenVINO permite integrar el OCR en equipos de digitalizacion o terminales de captura sin conexion a la nube.
- Preprocesado en pipelines de datos: puede actuar como primer paso de un pipeline que convierte documentos escaneados en texto limpio antes de alimentar un modelo de lenguaje o un sistema de busqueda.
- Digitalizacion en macOS: la variante OpenVINO funciona en CPUs de Apple silicon, lo que permite ejecutar el OCR localmente en equipos Mac sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye `ov-eval.json` y las metricas por formato, util para equipos que necesiten decidir entre int4 e int8 segun su presupuesto de memoria y calidad.

## Benchmarks y rendimiento

Los datos publicados en la model card son los siguientes. Las metricas se obtuvieron en CPU con decodificacion greedy. chrF se mide contra las referencias corregidas (mayor es mejor); CER se mide sobre 200 campos FUNSD (menor es mejor).

| Formato | Tamano | Compresion | chrF (100 bloques GNHK) | CER (200 campos FUNSD) |
|---|---:|---|---:|---:|
| int4 | 868 MiB | pesos int4, data-free, asimetrica, group size 128 | 82,8 | 3,53 % |
| int8 | 1.096 MiB | pesos int8 | no puntuado | no puntuado |
| BF16 original (referencia) | no disponible | sin compresion | 85,0 | 3,34 % |
| Cascada (Ultimate-OCR-4 + Qwen3.5-9B), referencia | no disponible | no aplica | 83,3 | no disponible |

Segun la model card, el formato int4 pierde 2,2 puntos de chrF en notas manuscritas y comete 5 errores de caracter adicionales en campos impresos (96 frente a 91). El autor recomienda usar `int8/` cuando sea posible. La evaluacion de int8 se interrumpio por falta de memoria en la maquina de compilacion, por lo que no tiene puntuacion publicada. Para el modelo Ultimate-OCR-4, construido de la misma forma, int8 igualo al original en escritura manuscrita (2,99 % frente a 2,98 % de CER) e int4 fue 0,33 puntos peor.

## Requisitos de hardware

- VRAM/RAM estimada: el formato int4 ocupa 868 MiB y el int8 1.096 MiB en disco; la memoria en ejecucion depende del runtime OpenVINO y del tamano de la imagen de entrada, pero ambos formatos caben holgadamente en equipos con 4-8 GB de RAM.
- GPU recomendadas: no requiere GPU NVIDIA; esta disenado para CPU, GPU integrada y NPU de Intel, y para CPU de Apple silicon.
- Cabe en GPU de consumo: si, en el sentido de que no necesita GPU dedicada; puede ejecutarse en CPU y en GPUs integradas Intel.
- Opciones de despliegue: OpenVINO mediante `optimum-intel` (`OVModelForVisualCausalLM`), con carpetas `int4/` e `int8/`; el repositorio incluye el paquete `mirage_ocr` con `PROMPTS`, `prepare_image` y `raw_prompt`. Existen variantes GGUF y MLX en repositorios separados.
- Latencia y throughput: no disponibles; la model card solo indica que las puntuaciones se obtuvieron en CPU con decodificacion greedy, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF / CER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ultimate-OCR-4-Autocorrect-OpenVINO (int4) | no disponible | no disponible | 82,8 chrF / 3,53 % CER | Apache 2.0 | Hugging Face, OpenVINO IR |
| Ultimate-OCR-4-Autocorrect (BF16 original) | no disponible | no disponible | 85,0 chrF / 3,34 % CER | Apache 2.0 | Hugging Face, safetensors |
| Cascada Ultimate-OCR-4 + Qwen3.5-9B | no disponible (incluye un modelo de 9B) | no disponible | 83,3 chrF | Apache 2.0 (segun repos citados) | Hugging Face |
| Ultimate-OCR-4 (lector literal) | no disponible | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo autor y a la cascada de referencia citada en la model card, ya que no se proporcionan datos de otros modelos OCR comparables.

## Limitaciones y advertencias

- El formato int4 pierde calidad de forma medible: 2,2 puntos de chrF en manuscrito y 5 errores de caracter adicionales en campos impresos respecto al BF16 original.
- El formato int8 no tiene puntuacion publicada; su calidad se infiere de la del modelo Ultimate-OCR-4 construido de la misma forma, no de una evaluacion directa de esta variante.
- La model card no documenta sesgos conocidos, idiomas soportados ni comportamiento fuera del dominio de documentos y formularios.
- Riesgo de alucinacion: al ser un modelo generativo que devuelve texto corregido, puede introducir correcciones no presentes en la imagen original; no se documenta ningun mecanismo de verificacion.
- El modelo esta especializado en OCR y correccion; no se documentan capacidades de agente, tool calling ni razonamiento general.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos a los datasets de evaluacion.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion ni validacion independiente.
- La fecha de creacion del repositorio (2026-12-07) es posterior a la fecha habitual de consulta; conviene verificar la vigencia de los enlaces y del contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-OpenVINO
- Modelo original: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-GGUF
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-MLX
- Lector literal Ultimate-OCR-4: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/ultimate-ocr-v4
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
