# 13fragments/kurrent-transcriber-1b-GGUF

## Resumen

Kurrent Transcriber 1B GGUF es la version cuantizada para llama.cpp del modelo Kurrent Transcriber 1B v1.2, desarrollado por 13fragments. Se trata de un modelo multimodal de tipo image-text-to-text especializado en reconocimiento de escritura manuscrita historica alemana (Kurrent, Sütterlin y manos relacionadas), orientado a la transcripcion de paginas completas de documentos de archivo linea por linea, sin modernizacion silenciosa del texto original.

El modelo deriva de LightOnOCR-3-1B (Apache-2.0) y cuenta con 596.049.920 parametros en pesos completos, con una ventana de contexto de 4096 tokens segun los datos de la model card. Su relevancia radica en que permite ejecutar HTR (handwritten text recognition) de nivel de pagina de forma completamente offline sobre CPU, Apple Silicon, Vulkan o CUDA sin necesidad de PyTorch, con un par de ficheros por defecto de 1,09 GB (text-q8_0.gguf + mmproj-q8_0.gguf) a resolucion de 1540 px.

La version 1.2 anade soporte para registros de archivo multiescala y tablas de *Kirchenbuch*, con salida opcional en HTML `<table>` y modo diplomatico (`--raw` / `raw_text`) que preserva la s larga (ſ) y las marcas originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text (encoder de vision + modelo de lenguaje), base LightOnOCR-3-1B |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (segun la model card) |
| Tipos de cuantizacion | Q8_0 (texto y proyector de vision), BF16 (proyector de vision opcional) |
| Idiomas soportados | Aleman (de) |
| Licencia | CC BY-SA 4.0 (pesos); Apache-2.0 (base LightOnOCR-3-1B y transcribe.py) |
| Formato de pesos | GGUF (text-q8_0.gguf, mmproj-q8_0.gguf, mmproj-bf16.gguf) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal compuesta por un encoder de vision y un modelo de lenguaje, construida sobre LightOnOCR-3-1B. La version GGUF se convirtio desde `model.safetensors` de Kurrent Transcriber 1B v1.2 mediante `convert_hf_to_gguf.py` de llama.cpp (build b12651, commit f5e6915c2), con `--outtype q8_0` para el modelo de texto y `--mmproj --outtype bf16` para el proyector de vision. El proyector `mmproj-q8_0.gguf` se cuantizo de forma determinista desde `mmproj-bf16.gguf` a Q8_0 (170 de 222 tensores cuantizados, RMS relativo mediano 0,00546, maximo 0,00887).

Respecto a la version 1.1.1, la 1.2 actualiza 465 de 532 tensores BF16 almacenados (200 de 222 de vision y 265 de 310 del modelo de lenguaje; 67 permanecen identicos; 477 de 532 difieren de v1.0). Ambos proyectores de vision incluidos especifican `clip.vision.image_size=1540`. El proyector sin cuantizar se distribuye en BF16 porque la model card de LightOnOCR-HGH reporta desbordamiento del encoder de vision en f16 sobre CUDA. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Transcripcion de paginas completas de escritura manuscrita historica alemana (Kurrent, Sütterlin y manos relacionadas), linea por linea tal como esta escrita.
- Generacion de marcado HTML `<table>` para registros de archivo tabulares (soporte de tablas *Kirchenbuch*).
- Modo diplomatico (`--raw` / `raw_text`) que preserva la s larga (ſ) y las marcas originales, sin modernizacion silenciosa.
- Soporte de registros de archivo multiescala (anadido en v1.2).
- Ejecucion offline en llama.cpp sobre CPU, Apple Silicon, Vulkan o CUDA, sin PyTorch.
- Arranque automatico de `llama-server` local (con `--ngl 0` para CPU pura).
- Procesamiento de carpetas de imagenes y PDF mediante el CLI `transcribe.py`.
- No soporta: texto no aleman, recortes de una sola linea, dobles paginas sin dividir, ni decisiones legales o de archivo sin revision humana.

## Casos de uso

- Digitalizacion de archivos historicos alemanes: el modelo transcribe paginas completas de registros parroquiales y documentos de archivo en Kurrent o Sütterlin, manteniendo la grafia original gracias al modo diplomatico (`--raw`), lo que permite generar borradores revisables por paleografos.
- Procesamiento por lotes en equipos sin GPU: con el par por defecto de 1,09 GB y llama.cpp en CPU, se pueden transcribir carpetas enteras de escaneos (el CLI `transcribe.py` 1.3.1 corrige el bloqueo de buffer de tuberia en carpetas de mas de ~130 paginas) en estaciones de trabajo modestas.
- Extraccion de tablas de *Kirchenbuch*: la salida HTML `<table>` permite volcar registros tabulares (bautismos, matrimonios, defunciones) a pipelines posteriores de extraccion estructurada, aunque la precision a nivel de celda no esta verificada.
- Investigacion genealogica y demografica: transcripcion offline de libros parroquiales para construir indices de nombres y fechas que alimenten bases de datos de historia familiar.
- Integracion en flujos de archivo con revision humana: el modelo actua como generador de borradores y el CLI `kurrent-transcribe 1.4.0` (`lg-v2`) gestiona la salida segura para tablas, encajando en un flujo de doble verificacion.
- Despliegue en Apple Silicon para trabajo de campo: en un M1 Pro el rendimiento medido en la version v1.1 de misma arquitectura y tamano es de 8,2 s/pagina, adecuado para digitalizacion in situ sin conexion.
- Servidor local compatible con endpoints: al ser compatible con `llama-server`, puede exponerse como API local para aplicaciones de vision que necesiten OCR historico sin enviar documentos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks sellados para la version 1.2 (ni en BF16 ni en GGUF) en la informacion disponible. La model card indica que los registros historicos de benchmarks de versiones anteriores permanecen archivados bajo las etiquetas v1.1 y v1.0 en el repositorio principal.

Datos de rendimiento medidos (sobre la arquitectura identica de v1.1, par de 1,09 GB, llama.cpp b12651, RSS 2,99 GB, sin benchmark sellado):

| Entorno | Velocidad |
|---|---|
| Apple M1 Pro | 8,2 s/pagina |
| CPU x86 de 8 nucleos | 21,9 s/pagina |
| CPU x86 de 4 nucleos | 37,9 s/pagina |
| Vulkan | 3,4 s/pagina |

Datos de calidad declarados en la model card (configuracion 1540/4096): 6/6 en POPP, 6/10 en *Kirchenbücher* y 0/20 tablas de prosa espurias. La model card advierte que las cuatro configuraciones GGUF probadas no superaron dos puertas de paridad pre-registradas (CER de HisClima_8 y bsb00003360_00016).

## Requisitos de hardware

- VRAM/RAM estimada: el par por defecto (text-q8_0.gguf de 639 MB + mmproj-q8_0.gguf de 449 MB) ocupa 1,09 GB en disco; el par opcional con mmproj-bf16.gguf ocupa 1,47 GB. El RSS medido en CPU es de 2,99 GB.
- GPU recomendadas: funciona en CUDA, Vulkan y Apple Silicon; no se especifican modelos de GPU concretos en la informacion disponible.
- Cabe en GPU consumer: si, dado el tamano reducido (1,09-1,47 GB), aunque no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp (CLI `transcribe.py` via `uv run`, `llama-server` local con `--ngl 0` para CPU pura), Apple Silicon, Vulkan, CUDA. No requiere PyTorch.
- Latencia y throughput: 8,2 s/pagina en M1 Pro, 21,9 s/pagina en CPU x86 de 8 nucleos, 37,9 s/pagina en CPU de 4 nucleos y 3,4 s/pagina en Vulkan (mediciones sobre v1.1 de misma arquitectura).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kurrent Transcriber 1B GGUF (este) | 596.049.920 | 4096 tokens | HTR aleman historico (Kurrent/Sütterlin), offline | CC BY-SA 4.0 (pesos) | GGUF en Hugging Face |
| Kurrent Transcriber 1B (BF16) | 596.049.920 | 4096 tokens | Mismo modelo en safetensors | CC BY-SA 4.0 | Hugging Face |
| LightOnOCR-3-1B | No disponible | No disponible | OCR multimodal base | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La salida es un borrador: la model card exige comprobar cada linea contra el escaneo; no debe usarse para decisiones de archivo o legales sin revision.
- No hay puntuacion sellada en Kurrent Pages Benchmark para v1.2 BF16 ni para los ficheros GGUF.
- Las cuatro configuraciones GGUF probadas no superaron dos puertas de paridad pre-registradas frente a BF16 (CER de HisClima_8 y bsb00003360_00016); no se deben hacer afirmaciones de paridad estricta en tablas.
- La precision a nivel de celda en tablas no esta verificada.
- Fuera de alcance: recortes de una sola linea, dobles paginas sin dividir, texto no aleman y decisiones de archivo o legales sin revision.
- El proyector de 2044 px (`mmproj-q8_0-2044.gguf`) esta diferido en v1.2 por falta de checksum de release y de recibo de reproducibilidad independiente, y por mantener las dos fallas de paridad.
- El encoder de vision presenta desbordamiento en f16 sobre CUDA segun la model card de LightOnOCR-HGH, por lo que el proyector sin cuantizar se distribuye en BF16.
- Licencia CC BY-SA 4.0 en los pesos: impone atribucion y compartir igual, con implicaciones para uso comercial derivado; el CLI `transcribe.py` y la base LightOnOCR-3-1B son Apache-2.0.
- Riesgo de alucinacion y sesgos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo especializado en un unico idioma y dominio, su uso fuera de ese ambito no esta soportado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/13fragments/kurrent-transcriber-1b-GGUF
- Modelo base v1.2: https://huggingface.co/13fragments/kurrent-transcriber-1b
- Fichero de checksums: https://huggingface.co/13fragments/kurrent-transcriber-1b-GGUF/blob/main/SHA256SUMS
- CLI transcribe.py: https://huggingface.co/13fragments/kurrent-transcriber-1b-GGUF/resolve/main/transcribe.py
- llama.cpp: https://github.com/ggml-org/llama.cpp
