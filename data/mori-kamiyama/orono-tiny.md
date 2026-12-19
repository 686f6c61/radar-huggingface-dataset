# Mori-kamiyama/orono-tiny

## Resumen

Orono Tiny es un conjunto de modelos OCR para japones desarrollado por Mori-kamiyama (Yuta Morikawa) y publicado bajo licencia MIT. No es un modelo unico, sino una pipeline de tres componentes especializados: un detector de lineas (`orono-det`, 2,3 M de parametros), un reconocedor de texto (`orono-rec`, 2,06 M de parametros, con variantes para texto vertical y horizontal) y un modelo de orden de lectura (`orono-order`, 7,2 M de parametros). Adicionalmente ofrece la opcion de usar un algoritmo de orden de lectura basado en reglas (NDL XY-cut del NDLOCR-Lite, sin pesos) en lugar del modelo neuronal.

Su problema concreto es el OCR de documentos impresos japoneses con mezcla de texto vertical y horizontal, donde la deteccion de lineas, el reconocimiento y la reconstruccion del orden de lectura son pasos criticos. La pipeline extrae el texto de cada linea, sus coordenadas de cuatro puntos y el orden de lectura, y puede generar salida en Markdown, texto plano o PDF buscable.

La relevancia actual radica en su huella extremadamente reducida (repositorio de 0,1 GB, modelos de 2-7 millones de parametros), su ejecucion en navegador mediante ONNX/WASM sin enviar datos a servidor, y la publicacion exhaustiva de la procedencia de los datos de entrenamiento, algo poco comun en modelos OCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres modelos: detector de lineas (inicializado desde RepViT-M0.6 distill), reconocedor CTC (variantes vertical y horizontal) y modelo de orden de lectura; alternativa basada en reglas XY-cut |
| Parametros totales | Aproximadamente 11,6 M en total (detector 2,3 M + reconocedor 2,06 M + orden de lectura 7,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | ONNX INT8 (distribucion principal); safetensors FP32 (precuantizacion, para modo turbo) |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | ONNX INT8, safetensors FP32, JSON (vocabulario y manifiestos) |

## Arquitectura y entrenamiento

La pipeline se compone de tres etapas. El detector `orono-det` (Koume) parte de pesos RepViT-M0.6 distill 300e (Apache-2.0, preentrenado en ImageNet-1k) y localiza lineas de texto devolviendo coordenadas de cuatro puntos. El reconocedor `orono-rec` (Kibinago) usa decodificacion CTC con un vocabulario de 8.707 caracteres mas el token blank, y dispone de dos variantes (vertical `kibinago_v` y horizontal `kibinago_h`). El modelo de orden de lectura `orono-order` (Koruri) determina la secuencia de lectura; como alternativa sin pesos existe el bloque XY-cut de NDLOCR-Lite (CC BY 4.0).

El entrenamiento combina datos reales y sinteticos: publicaciones municipales (Shihou no Ogata, CC BY 4.0), el dataset de revistas modernas de CODH/NINJAL, PDM OCR Dataset Part 1 del NDL, OCR-Synthetic-Multilingual-v1 de NVIDIA, FinePDFs/Common Crawl, LLM-jp PDF Collection v1, ETL9B (AIST), y materiales sinteticos de JSSODa, Synth-JDoc, Aozora Bunko, Common Voice y Google Fonts. La model card declara que no se incluyen en la distribucion los PDF, imagenes, etiquetas ni fuentes originales. El modelo de orden de lectura emplea etiquetas auxiliares generadas con DeepSeek para una parte de los datos de Shihou no Ogata.

## Capacidades

- Deteccion de lineas de texto en paginas japonesas con coordenadas de cuatro puntos por linea.
- Reconocimiento de texto japones en orientacion vertical y horizontal (variantes especializadas).
- Extraccion del orden de lectura mediante modelo neuronal o mediante reglas XY-cut.
- Salida en Markdown, texto plano y PDF buscable.
- Procesamiento de imagenes y PDF como entrada.
- Ejecucion en navegador mediante ONNX/WASM sin envio de datos a servidor.
- Ejecucion en Node.js (CLI `@orono-ocr/cli`) y en Python (CLI y libreria `orono-ocr`).
- Modo turbo en PyTorch/CUDA para procesamiento por lotes de alta velocidad.
- Verificacion de integridad SHA-256 de los pesos mediante `manifest.json` y `weights-manifest.json`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales mas alla de image-to-text.

## Casos de uso

- Digitalizacion de publicaciones municipales y boletines oficiales japoneses: la pipeline extrae texto con orden de lectura correcto de documentos con mezcla de columnas verticales y horizontales, generando Markdown o PDF buscable listo para archivo.
- Procesamiento de revistas y prensa historica japonesa: el reconocedor vertical (`kibinago_v`) y el modelo de orden de lectura estan entrenados con datasets de revistas modernas (CODH) y escaneos del NDL, lo que permite indexar fondos periodisticos.
- OCR en navegador para privacidad de documentos: al ejecutarse en WASM sin enviar imagenes a servidor, es adecuado para digitalizar documentos sensibles en el cliente.
- Generacion de PDF buscable a partir de libros escaneados: el CLI de Python acepta PDF como entrada y produce PDF con capa de texto, util para bibliotecas digitales.
- Procesamiento por lotes de alta velocidad en servidor: el modo turbo con PyTorch/CUDA alcanza 17,9-30,6 paginas por segundo en una L40S, adecuado para digitalizacion masiva de fondos.
- Integracion en pipelines de edicion o publicacion: la salida en Markdown con orden de lectura permite alimentar directamente flujos de correccion, traduccion o maquetacion.
- Extraccion de texto para motores de busqueda internos: las coordenadas de cuatro puntos y el orden de lectura permiten construir indices con referencia espacial a la pagina original.

## Benchmarks y rendimiento

Evaluacion sobre VJRODa (61 paginas de desarrollo, 62.775 caracteres; datos de desarrollo, no evaluacion independiente):

| Configuracion | CER de texto completo | Velocidad |
|---|---:|---|
| ONNX CPU, NDL XY-cut | 3,896 % | 1,83 pag/s (Mac M2 CPU) |
| ONNX CPU, orono-order | 2,914 % | 1,83 pag/s (Mac M2 CPU) |
| turbo (L40S), NDL XY-cut, b16 fp16 | 3,955 % | 30,6 pag/s (32,1 pag/s en caliente) |
| turbo (L40S), orono-order, b16 mixed | 2,625 % | 17,9 pag/s (18,5 pag/s en caliente) |

La model card menciona una comparativa con Stockmark-OCR en tres benchmarks (figura `fig-05-benchmarks-vs-stockmark.svg`), pero los valores numericos de esa comparativa no se incluyen en el texto disponible. Los datos de velocidad de turbo excluyen la carga del modelo y el arranque.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; los modelos suman aproximadamente 11,6 M de parametros. En INT8 ONNX la huella es de decenas de MB; en FP32 safetensors, inferior a 100 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modo turbo se ha medido en una NVIDIA L40S, pero el modelo cabe holgadamente en RTX 3060, RTX 4090 o inferiores.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con soporte CUDA, y tambien en CPU (Mac M2 a 1,83 pag/s).
- Opciones de despliegue: ONNX Runtime (Python, Node.js, navegador via WASM), CLI `@orono-ocr/cli`, CLI y libreria Python `orono-ocr`, y modo turbo en PyTorch/CUDA.
- Latencia y throughput estimados: 1,83 pag/s en CPU (Mac M2); 17,9-30,6 pag/s en L40S con modo turbo y lotes de 16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Orono Tiny | ~11,6 M (pipeline) | No aplica | CER 2,6-3,9 % en VJRODa | MIT | Hugging Face, GitHub, Space |
| Stockmark-OCR | No disponible | No disponible | Comparado en la model card; valores no disponibles | No disponible | No disponible |
| NDLOCR-Lite | Sin pesos (reglas XY-cut) | No aplica | Usado como componente de orden de lectura | CC BY 4.0 | NDL |
| OCR-Synthetic-Multilingual-v1 (NVIDIA) | No disponible | No disponible | Dataset, no modelo comparable directo | CC BY 4.0 | Hugging Face |

La comparativa con Stockmark-OCR se menciona en la model card pero los valores concretos no estan en la informacion disponible.

## Limitaciones y advertencias

- Disenado exclusivamente para documentos impresos en japones; no cubre escritura manual, kuzushiji, caracteres decorativos con contorno, reconstruccion de estructura de tablas ni conversion de formulas a LaTeX.
- Las regiones de figuras, tablas y formulas quedan fuera del ambito de deteccion y orden de lectura, y pueden ser recogidas erroneamente como lineas de texto.
- Los modelos no han sido supervisados, avalados ni aprobados por los proveedores de datos (LLM-jp, NDL, CODH, etc.); el entrenamiento y la gestion son responsabilidad exclusiva del autor.
- El uso de datos bajo el articulo 30-4 de la ley de derechos de autor japonesa tiene implicaciones distintas fuera de Japon; los pesos no permiten eliminar retroactivamente la influencia de materiales concretos.
- El modelo de orden de lectura no incluye pesos entrenados con OmniDocBench, ReadingBank, CompHRDoc ni ROOR.
- Los resultados de VJRODa son datos de desarrollo del propio autor, no una evaluacion independiente.
- La licencia MIT cubre el codigo y los pesos, pero las atribuciones de datos de terceros deben respetarse segun `NOTICE` y `licenses/`.
- Riesgo de alucinacion en reconocimiento: el decodificador CTC puede producir caracteres erroneos en lineas de baja calidad o con ruido; no se han publicado tasas de error por tipo de documento fuera de VJRODa.

## Enlaces

- Hugging Face: https://huggingface.co/Mori-kamiyama/orono-tiny
- Demo en navegador (Space): https://huggingface.co/spaces/Mori-kamiyama/orono-tiny-demo
- Codigo de inferencia (GitHub): https://github.com/Mori-kamiyama/orono-ocr
- Contacto del autor: morikawa.yuta7@gmail.com
