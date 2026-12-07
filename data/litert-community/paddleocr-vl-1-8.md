# litert-community/PaddleOCR-VL-1.8

## Resumen

PaddleOCR-VL-1.8 para LiteRT-LM es la conversion del modelo de reconocimiento del parser documental PaddleOCR-VL-1.8 de PaddlePaddle a un unico fichero LiteRT-LM de 1,39 GB, pensado para ejecucion en dispositivo (on-device) y entornos edge. El modelo original es un VLM especializado en extraccion de contenido a partir de imagenes de paginas de documentos: texto, tablas y coordenadas de texto (spotting). Esta version elimina la dependencia de un stack Python pesado y permite ejecutar la inferencia con el runtime LiteRT-LM en Android, macOS y Linux x86-64.

La relevancia de esta ficha radica en que demuestra un caso realista de despliegue de un VLM de OCR en hardware de consumo: se ha validado en un Pixel 11 Pro, en un Mac con Apple M4 Max y en Linux x86-64, con resultados de texto identicos a los del modelo original en float32 sobre cinco paginas de prueba en ingles. No obstante, el fichero no incluye el modelo de layout PP-DocLayoutV4 que forma parte del pipeline completo de PaddleOCR-VL-1.8, por lo que se limita a la fase de reconocimiento sobre una unica imagen recortada o pagina ya preparada.

La informacion disponible no detalla la arquitectura interna del modelo base (parametros totales, longitud de contexto exacta, composicion del dataset de entrenamiento), por lo que varios campos de esta ficha se marcan como no disponibles. Lo que si se conoce es el proceso de conversion: encoder de vision con grafo fijo de 560x560 e pesos int8, y modelo de lenguaje con pesos fp16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM (encoder de vision + modelo de lenguaje) segun el modelo base PaddleOCR-VL-1.8; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 posiciones (mencionado en la conversion de M-RoPE); contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | Pesos del encoder de vision en int8; pesos del modelo de lenguaje en fp16 |
| Idiomas soportados | no disponible (las pruebas de validacion se hicieron en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (fichero unico LiteRT-LM, 1.391.312.896 bytes) |
| Resolucion de entrada de vision | 560x560 fija |
| Runtime | litert-lm 0.19.2 (Python) o LiteRT-LM 0.19.1 (C API) |
| Backend | GPU para el modelo de lenguaje, CPU para el encoder de vision (configuracion recomendada) |
| SHA-256 | `988242d894f967a5029586dd33eab89538c329bf995bb3d1da0a3d3517e5eeca` |

## Arquitectura y entrenamiento

El fichero es una conversion del modelo base PaddleOCR-VL-1.8 mediante los scripts de PaddleOCR-VL del proyecto hf-to-litertlm. La arquitectura combina un encoder de vision con un grafo fijo de 560x560 y pesos int8, y un modelo de lenguaje con pesos fp16. La informacion proporcionada no detalla el numero de parametros, la composicion del dataset de entrenamiento ni si el modelo base utilizo RLHF o DPO; esos datos corresponden a la model card del modelo original, que no se incluye en la informacion disponible.

La innovacion tecnica destacable de esta conversion es el tratamiento de las posiciones rotatorias. El modelo de lenguaje utiliza los angulos 3-D de rotary embedding (M-RoPE) del modelo original para este layout de una sola imagen, tomados de una tabla precalculada en lugar de posiciones secuenciales simples. Esa tabla reproduce los angulos que el modelo original calcula para dicho layout en las 4.096 posiciones de contexto. Ademas, la plantilla de chat conserva el espacio tras `User:` y el salto de linea tras `Assistant:` del modelo original. Segun el autor, estos dos cambios son los que hacen que el texto de `OCR:` coincida con el del modelo original en las cinco paginas de prueba.

## Capacidades

- Reconocimiento de texto en imagenes de documentos mediante el prompt `OCR:`.
- Reconocimiento de tablas mediante el prompt `Table Recognition:`, devolviendo todas las celdas de la tabla de prueba.
- Deteccion de texto con coordenadas de caja (spotting) mediante el prompt `Spotting:`.
- El autor indica que la model card del modelo original tambien lista `Formula Recognition:`, `Chart Recognition:` y `Seal Recognition:`, pero estas tareas no se probaron con este fichero.
- Entrada multimodal imagen-texto con una unica imagen por conversacion.
- Decodificacion greedy con `--top-k 1`, que es la configuracion usada en las comprobaciones.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio.
- Capacidades multilingues: no disponibles; la validacion se hizo solo con paginas en ingles.

## Casos de uso

- Digitalizacion de facturas y albaranes en movil: el modelo acepta una imagen de pagina y devuelve el texto mediante `OCR:`, lo que permite capturar datos en un dispositivo Android sin enviar la imagen a la nube, gracias a que el fichero pesa 1,39 GB y se ejecuta con LiteRT-LM.
- Extraccion de tablas de informes: con `Table Recognition:` se obtienen todas las celdas de una tabla, adecuado para pipelines de ingestion de datos estructurados a partir de PDFs renderizados a imagen.
- Lectura de etiquetas de envio y albaranes de transporte: la validacion incluye una etiqueta de paquete, por lo que el modelo es adecuado para capturar direcciones y numeros de seguimiento en escenarios logisticos.
- Procesamiento de actas de reunion y notas manuscritas o impresas: una de las paginas de prueba son notas de reunion, lo que encaja con la transcripcion de documentos internos en aplicaciones de productividad.
- Anotacion de regiones de texto con coordenadas: mediante `Spotting:` se obtienen cajas delimitadoras, util para resaltar campos en una interfaz de usuario o para tareas de post-procesado que necesitan la posicion del texto.
- Escaneo de avisos y comunicaciones de biblioteca: la validacion incluye un aviso de biblioteca, representativo de la digitalizacion de documentos administrativos cortos en entornos con recursos limitados.
- Procesamiento por lotes en Linux x86-64: el fichero se ejecuta en CPU con resultados identicos al modelo original, lo que permite montar un servicio de reconocimiento por pagina sin GPU dedicada, a costa de mayor latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor proporciona una comparacion cualitativa y de identidad de salida frente al modelo original en Transformers (float32) con las mismas imagenes de 560x560, con decodificacion greedy y limite de 512 tokens:

| Configuracion | Runtime | `OCR:` (5 paginas) | `Table Recognition:` (pagina de tabla) |
|---|---|---|---|
| Linux x86-64, CPU | litert-lm 0.19.2, Python | mismo texto e IDs de token que el modelo original, incluido el token de fin | mismo texto e IDs de token |
| Mac Apple M4 Max, LM en GPU y vision en CPU | litert-lm 0.19.2, Python | mismo texto | mismo texto |
| Pixel 11 Pro, CPU | LiteRT-LM 0.19.1, C API | mismo texto | mismo texto |
| Pixel 11 Pro, LM en GPU y vision en CPU | LiteRT-LM 0.19.1, C API | mismo texto | mismo texto |

Con `Spotting:` en la pagina de informe, el texto es identico en las cuatro configuraciones, pero algunas coordenadas de caja difieren en 1 o 2 unidades respecto al modelo original. Frente al modelo original a su propia resolucion, el texto de `OCR:` de este fichero coincide en cuatro de las cinco paginas; en la quinta escribe un espacio donde el original escribe un salto de linea.

Rendimiento medido en Pixel 11 Pro, con 7 peticiones por backend (las cinco paginas con `OCR:`, mas `Table Recognition:` y `Spotting:`), cada una con un motor nuevo y cronometradas desde el ordenador conectado al telefono:

| Backend en Pixel 11 Pro | Latencia por peticion |
|---|---|
| Modelo de lenguaje en GPU, encoder de vision en CPU | 26-36 s |
| CPU | 32-58 s |

El autor indica que la velocidad sigue en ajuste y que habra actualizaciones.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explicita; el fichero pesa 1,39 GB y el encoder de vision trabaja en int8 y el modelo de lenguaje en fp16, por lo que se necesita al menos espacio para esos pesos mas las activaciones del runtime.
- GPU recomendadas: no se especifican modelos de GPU de escritorio; la validacion se hizo con la GPU de un Pixel 11 Pro y con la GPU de un Apple M4 Max.
- Cabe en hardware de consumo: si, se ha ejecutado en un telefono Pixel 11 Pro y en un Mac con Apple M4 Max.
- Opciones de despliegue: runtime LiteRT-LM, con `litert-lm` 0.19.2 (Python 3.10 o superior) o la C API de LiteRT-LM 0.19.1. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Configuracion recomendada: `--backend gpu --vision-backend cpu --top-k 1`; sin GPU, `--backend cpu`.
- Limitacion de backend: el encoder de vision en GPU falla al crear la conversacion con el error `CONV_2D: Unsupported quantization scale size`, tanto en la GPU del Mac como en la del Pixel 11 Pro; debe mantenerse en CPU.
- Latencia: 26-36 s por peticion en Pixel 11 Pro con LM en GPU y vision en CPU; 32-58 s por peticion en CPU. No se proporcionan datos de throughput en Linux x86-64 ni en Mac.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones del modelo base en la informacion proporcionada, por lo que la comparacion cuantitativa con alternativas no esta disponible. A continuacion se comparan los aspectos documentados:

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue edge |
|---|---|---|---|---|---|
| litert-community/PaddleOCR-VL-1.8 (este fichero) | no disponible | 4.096 posiciones (M-RoPE) | `.litertlm` | Apache-2.0 | Si, validado en Pixel 11 Pro y M4 Max |
| PaddlePaddle/PaddleOCR-VL-1.8 (modelo base) | no disponible | no disponible | no disponible | Apache-2.0 | Requiere stack Transformers/Paddle; no validado en este fichero |
| Alternativas de OCR/VLM | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El fichero no incluye el modelo de layout PP-DocLayoutV4 del pipeline completo de PaddleOCR-VL-1.8, por lo que no realiza deteccion ni segmentacion de layout; hay que proporcionar una unica imagen de pagina ya preparada.
- Solo admite una imagen al inicio de una conversacion nueva, sin system prompt. Con un prompt solo de texto y una pregunta de seguimiento, el fichero se ejecuto sin error pero dio una respuesta incorrecta. No se probaron system prompts ni una segunda imagen.
- El encoder de vision no funciona en GPU con este runtime (error `CONV_2D: Unsupported quantization scale size`); debe usarse `--vision-backend cpu`.
- En tablas debe usarse `Table Recognition:` en lugar de `OCR:`: en la pagina de tabla, `OCR:` omite cuatro de los recuentos de unidades, igual que el modelo original.
- Con `Spotting:`, algunas coordenadas de caja difieren en 1 o 2 unidades respecto al modelo original.
- En una de las cinco paginas de prueba, el texto de `OCR:` difiere del modelo original a su propia resolucion (un espacio en lugar de un salto de linea).
- Riesgo de descarga incompleta: si `run` termina justo tras la descarga sin mensaje de error (bus error, codigo de salida 138 en Mac) o con un log que contenga `too large for file size`, el fichero descargado puede estar incompleto. litert-lm 0.19.2 puede reutilizar una descarga incompleta en `~/.litert-lm/cache/huggingface/litert-community/PaddleOCR-VL-1.8/` sin comprobar su tamano; hay que borrar el fichero y repetir el comando.
- Las tareas `Formula Recognition:`, `Chart Recognition:` y `Seal Recognition:` no se probaron con este fichero.
- La validacion se hizo unicamente con paginas en ingles; el comportamiento multilingue no esta documentado.
- No se documentan sesgos conocidos, tasas de alucinacion ni restricciones adicionales de licencia; la licencia es Apache-2.0, la misma del modelo original, y permite uso comercial.
- La velocidad de inferencia sigue en ajuste segun el autor; las latencias medidas son de 26-58 s por peticion en telefono, no aptas para interaccion en tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/PaddleOCR-VL-1.8
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Scripts de conversion hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
