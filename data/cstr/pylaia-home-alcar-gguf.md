# cstr/pylaia-home-alcar-GGUF

## Resumen

`cstr/pylaia-home-alcar-GGUF` es la conversión a formato GGUF de un reconocedor de líneas manuscritas (HTR) de la librería PyLaia: concretamente del modelo `Teklia/pylaia-home-alcar`, entrenado sobre escritura medieval en latín (corpus HOME-Alcar) y manuscritos franceses (corpus Himanis). El modelo tiene 5.355.794 parámetros y su tarea es image-to-text: recibe un recorte de una línea de texto manuscrito y devuelve la transcripción. El autor de la conversión es el usuario `cstr` y redistribuye los pesos originales bajo licencia MIT.

La relevancia de esta ficha es doble. Por un lado, demuestra que es posible cuantizar a GGUF redes convolucionales-recurrentes con CTC (no solo transformers), manteniendo paridad numérica con PyTorch en los tensores intermedios. Por otro, advierte de un detalle crítico: el archivo usa una arquitectura GGUF propietaria (`general.architecture = pylaia`) y **no es compatible con llama.cpp**; solo funciona con el motor OCR `pylaia` de CrispEmbed. Se publican dos recetas, F16 (10,7 MB) y Q8_0 (5,8 MB), sin versiones de 4 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (4 bloques Conv2d 3x3 + BatchNorm + LeakyReLU(0.01), secuenciador column-wise de PyLaia, 3 LSTM bidireccionales y cabeza lineal CTC) |
| Parámetros totales | 5.355.794 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa un recorte de línea de altura fija 128 px; `pylaia.line_height=128`, `pylaia.height_after_conv=16`, `pylaia.width_stride=8`) |
| Tipos de cuantización | F16 (referencia) y Q8_0 únicamente; no hay recetas de 4 bits publicadas |
| Idiomas soportados | Latín (`la`) y francés (`fr`) |
| Licencia | MIT |
| Formato de pesos | GGUF (`general.architecture = pylaia`), archivo F16 de 10.740.768 bytes y Q8_0 de 5.763.232 bytes; también `manifest.json` con hashes |

## Arquitectura y entrenamiento

El modelo es un extractor de características convolucional seguido de una pila recurrente y una cabeza de clasificación CTC. La rama convolucional tiene cuatro bloques Conv2d 3x3 con BatchNorm y LeakyReLU(0.01) de canales 1→12→24→48→48, con max-pool 2×2 en tres de los cuatro bloques (reduce la altura de 128 a 16). Tras el secuenciador column-wise de PyLaia (índice de característica `c*16 + h`, frames de `W/8 × 768`), tres LSTM bidireccionales apiladas con 256 unidades por dirección alimentan una cabeza lineal 512→130 (129 símbolos del alfabeto más clase 0 `<ctc>`; la clase 129 es `<space>`).

El entrenamiento original procede de PyLaia y se hizo sobre el corpus Himanis (francés) y HOME-Alcar (latín medieval), orientado a reconocimiento de manuscritos históricos. La conversión a GGUF valida la topología del archivo `model`, pliega cada BatchNorm en modo evaluación dentro de su convolución 3x3, mantiene los pesos en orden C de PyTorch (con `ne0 = in`) y conserva los sesgos 1-D en F32. El preprocesado replica el del original: `PIL convert("L")`, `ImageOps.invert`, redimensionado LANCZOS a altura 128 si hace falta y normalización `/255`. La decodificación es CTC voraz (`<space>` → espacio, unión y `strip`) y la confianza se calcula como la probabilidad media de los caracteres conservados. No se aplica RLHF ni DPO: es un modelo puramente supervisado con loss CTC. El autor reporta paridad etapa por etapa con PyTorch: en F32, 21/21 entradas PASS con `cos_min = 1.0000000`, `max_abs` de logits 9,9e-5 y 0/112 discrepancias de argmax; en F16, 21/21 PASS con `cos_min` mínimo 0,9997785 y 0/112 discrepancias de argmax.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) línea a línea sobre recortes de una sola línea.
- Reconocimiento OCR sobre texto impreso o manuscrito en latín medieval y francés.
- Transcripción con decodificación CTC voraz y puntuación de confianza por carácter conservado.
- Sin soporte de tool calling ni function calling.
- Sin capacidades de agente, razonamiento multi-paso o thinking mode.
- Salida estrictamente textual a partir de imagen: no genera visión ni audio.
- Entrada: imagen convertida a escala de grises e invertida, a altura 128 px.

## Casos de uso

- Digitalización masiva de manuscritos medievales en latín: el modelo está entrenado sobre HOME-Alcar, por lo que transcribe líneas de registros notariales y documentos eclesiásticos con un CER micro de ~8,5 % en decodificación voraz, suficiente para indexación y búsqueda posteriores.
- Procesamiento de archivos históricos franceses (Himanis): permite la transcripción de líneas manuscritas francesas dentro de pipelines de digitalización patrimonial con un modelo de 5,3 M de parámetros que cabe en cualquier CPU.
- Catalogación de fondos documentales: la salida CTC con puntuación de confianza por carácter permite marcar transcripciones de baja confianza para revisión humana manual, reduciendo el coste de post-edición.
- Extracción de entidades históricas en investigaciones: combinado con un detector de líneas (DBNet u otro) y un pipeline NLP posterior, el autor puede ensamblar transcripciones para proyectos de historia económica o genealógica.
- Ejecución en entornos sin GPU: con los archivos de 5,8 MB y 10,7 MB y un motor pylaia en CrispEmbed, es viable el procesado por lotes de colecciones en máquinas modestas o servidores sin aceleración.
- Evaluación comparativa de motores HTR: el autor ofrece datos contra Kraken + PP-OCRv6-tiny/small/medium medidos sobre las mismas 40 líneas de `Teklia/HOME-Alcar-line`, lo que sirve como referencia para decidir entre instalaciones.
- Prototipado de interfaces de lectura de documentos: el modelo puede integrarse en una librería o aplicación local de OCR sin dependencias de Python pesadas, ya que los GGUF están pensados para CrispEmbed.

## Benchmarks y rendimiento

Resultados del autor sobre 40 líneas de test de `Teklia/HOME-Alcar-line` (CTC voraz, sin modelo de lenguaje):

| Métrica | F16 | Q8_0 | Kraken PP-OCRv6-tiny | Kraken PP-OCRv6-small | Kraken PP-OCRv6-medium |
|---|---:|---:|---:|---:|---:|
| CER medio | 0,0977 | 0,0986 | 0,2565 | 0,2397 | 0,2290 |
| CER micro | 0,0845 | 0,0849 | — | — | — |
| CER sin puntuación | 0,0868 / 0,0733 | — | — | — | — |
| WER medio | 0,2862 | 0,2945 | — | — | — |
| WER micro | 0,2563 | — | — | — | — |
| Tiempo (40 líneas, CPU) | 5,1 s | 2,9 s | — | — | — |
| Líneas idénticas a F16 | referencia | 35/40 | — | — | — |

Sobre el conjunto de test completo de 6.932 líneas, el autor cita 8,35 % CER en decodificación voraz y 7,85 % con modelo de lenguaje de 6-gramas. Barrido de cuantización sobre 9 líneas reales de HOME-Alcar: Q8_0 conserva 9/9 transcripciones (4/1472 discrepancias de argmax); Q6_K 8/9 (14/1472); Q4_K 5/9 (30/1472); Q4_0 3/9; IQ4_NL 6/9; Q5_0 6/9. Las matrices RNN y lineales están alineadas a 256.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB, dado el tamaño del archivo (5,8 MB en Q8_0, 10,7 MB en F16) y el número de parámetros; no se han publicado medidas formales de VRAM.
- GPU recomendadas: cualquier GPU desde mucho antes de una RTX 4090; los datos del autor se midieron en CPU, y no se reportan benchmarks en GPU.
- Cabe en GPU de consumo y en CPU sin problema.
- Despliegue: CrispEmbed con su motor `pylaia` (id 30, `CRISPEMBED_PYLAIA_OCR=1`) o el registro integrado (`-m pylaia-home-alcar`, `pylaia-home-alcar-f16`, `pylaia-home-alcar-q8_0`). **No es compatible con llama.cpp**, vLLM, Ollama ni TGI.
- Latencia y throughput: 5,1 s para 40 líneas en F16 y 2,9 s para 40 líneas en Q8_0 (medidos en CPU por el autor).
- Detección de líneas: debe aportarla el llamante (DBNet u otro detector); el modelo solo procesa recortes de una línea.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | CER micro (40 líneas) | Licencia | Formato |
|---|---|---:|---:|---|---|
| PyLaia HOME-Alcar (GGUF F16, este modelo) | 5,36 M | Recorte de línea a 128 px de alto | 0,0845 | MIT | GGUF pylaia |
| PyLaia HOME-Alcar (GGUF Q8_0, este modelo) | 5,36 M | Recorte de línea a 128 px de alto | 0,0849 | MIT | GGUF pylaia |
| Kraken PP-OCRv6-tiny | No disponible | No disponible | 0,2565 | No disponible | No disponible |
| Kraken PP-OCRv6-small | No disponible | No disponible | 0,2397 | No disponible | No disponible |
| Kraken PP-OCRv6-medium | No disponible | No disponible | 0,2290 | No disponible | No disponible |

Comparativa limitada: solo se dispone de CER medio en las mismas líneas de los tres modelos de Kraken; no hay datos de parámetros, contexto ni licencia de esos modelos en la información proporcionada.

## Limitaciones y advertencias

- La decodificación es CTC voraz únicamente; el modelo de lenguaje externo de 6-gramas (`language_model.arpa.gz`) no forma parte de este decodificador, lo que explica la diferencia entre 8,35 % y 7,85 % CER en el conjunto completo.
- F16 es la referencia; Q8_0 es la única receta cuantizada que mantuvo 9/9 transcripciones idénticas en el barrido del autor, pero aún invierte 4/1472 decisiones de argmax.
- No se publican archivos de 4 bits: las recetas Q4_K, Q4_0, Q5_0 e IQ4_NL degradan sensiblemente la transcripción en las pruebas del autor.
- Formato GGUF propietario (`general.architecture = pylaia`): incompatible con llama.cpp y con el ecosistema estándar de GGUF; requiere CrispEmbed.
- El modelo no segmenta páginas ni líneas: necesita un detector de líneas externo (DBNet u otro).
- Dominio restringido a latín medieval y francés manuscrito; no se ha evaluado sobre otros idiomas, otras grafías o texto impreso moderno.
- Riesgo de alucinación del orden de las tasas de error reportadas (~8 % CER micro, ~25 % WER micro); la confianza por carácter permite detectar líneas degradadas.
- No hay datos sobre sesgos demográficos o culturales específicos; el corpus de entrenamiento es histórico y puede infrarepresentar variantes ortográficas minoritarias.
- Licencia MIT, con atribución requerida; se incluyen la licencia original y `UPSTREAM.md` sin modificar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cstr/pylaia-home-alcar-GGUF
- Modelo base: https://huggingface.co/Teklia/pylaia-home-alcar
- Dataset de líneas: https://huggingface.co/datasets/Teklia/HOME-Alcar-line
- Motor CrispEmbed: https://github.com/CrispStrobe/CrispEmbed
- Librería PyLaia: https://github.com/jpuigcerver/PyLaia
- Resultados de evaluación del autor en el repositorio CrispEmbed: `tests/results/pylaia/20261231/`
