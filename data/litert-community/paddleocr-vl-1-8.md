# litert-community/PaddleOCR-VL-1.8

## Resumen

PaddleOCR-VL-1.8 para LiteRT-LM es una conversion del modelo de reconocimiento del pipeline de parseo de documentos PaddleOCR-VL-1.8 de PaddlePaddle, empaquetada en un unico fichero LiteRT-LM para inferencia en dispositivo (on-device). El artefacto, denominado `PaddleOCR-VL-1.8-560.litertlm` y de 1,39 GB, integra un modelo de vision con un encoder de imagen de grafo fijo a 560×560 píxeles y un modelo de lenguaje, y acepta una imagen de pagina junto con un prompt de tarea para devolver texto reconocido, tablas o coordenadas de cajas.

La relevancia de esta publicacion radica en que traslada un parser de documentos multimodal a entornos de borde (Pixel 11 Pro, Mac con Apple M4 Max y Linux x86-64) sin depender de servidores, manteniendo fidelidad respecto al modelo original en Transformers en la mayoria de las paginas de prueba. El autor de la conversion es la comunidad litert-community, no PaddlePaddle, y la licencia del paquete es Apache 2.0.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni los idiomas soportados del modelo base en la informacion proporcionada. El modelo de layout del pipeline completo (PP-DocLayoutV4) no esta incluido en este fichero, por lo que la deteccion de regiones debe resolverse externamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM multimodal (encoder de vision + modelo de lenguaje) empaquetado en LiteRT-LM |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | vision encoder con grafo int8; cuantizacion del modelo de lenguaje no disponible |
| Idiomas soportados | no disponible (las pruebas documentadas son en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base en formato original de PaddlePaddle |
| Tamano del artefacto | 1,39 GB (`PaddleOCR-VL-1.8-560.litertlm`); repo de 2,8 GB |
| Resolucion de entrada de vision | 560×560 fija |
| Pipeline | image-text-to-text |
| Modelo base | PaddlePaddle/PaddleOCR-VL-1.8 (relacion: quantized) |

## Arquitectura y entrenamiento

El fichero empaqueta dos componentes en un unico artefacto LiteRT-LM: un encoder de vision con grafo fijo de 560×560 y cuantizacion int8, y un modelo de lenguaje que se ejecuta en GPU o CPU segun el backend seleccionado. La conversion se realizo con los scripts de PaddleOCR-VL de la herramienta `hf-to-litertlm`, partiendo del modelo PaddlePaddle/PaddleOCR-VL-1.8 en Transformers. No se detalla en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO en el modelo original.

La innovacion principal es la portabilidad: el runtime LiteRT-LM permite ejecutar el modelo en movil (Pixel 11 Pro), en Apple Silicon (M4 Max) y en Linux x86-64, con el modelo de lenguaje en GPU y el encoder de vision en CPU. El encoder de vision en GPU no funciona en el runtime actual (fallo `CONV_2D: Unsupported quantization scale size`), por lo que se recomienda mantener `--vision-backend cpu`. La decodificacion voraz (`--top-k 1`) reproduce fielmente las salidas del modelo original en la mayoria de los casos comprobados.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre una imagen de pagina completa mediante el prompt `OCR:`.
- Reconocimiento de tablas mediante el prompt `Table Recognition:`, devolviendo todas las celdas de la tabla de prueba.
- Deteccion de texto con coordenadas de cajas mediante el prompt `Spotting:` (las coordenadas pueden diferir en 1 o 2 unidades respecto al modelo original).
- El modelo base lista ademas `Formula Recognition:`, `Chart Recognition:` y `Seal Recognition:`, aunque no se probaron con este fichero.
- Procesamiento de una unica imagen por conversacion, colocada en el primer mensaje de usuario y sin system prompt.
- No soporta tool calling, agentes multi-paso ni conversaciones multi-turno fiables segun las pruebas documentadas.
- Capacidades multilingues no documentadas; las pruebas se realizaron exclusivamente con paginas en ingles.

## Casos de uso

- Digitalizacion de facturas y albaranes en movil: el modelo cabe en un Pixel 11 Pro y procesa una imagen de pagina con `OCR:` para extraer importes, fechas y datos de contacto, util para aplicaciones de captura en campo sin conexion.
- Extraccion de tablas de informes financieros: con `Table Recognition:` recupera todas las celdas de una tabla, adecuado para pipelines de contabilidad que necesitan estructura tabular fiable.
- Lectura de etiquetas de envio y paqueteria: las pruebas incluyen una etiqueta de paquete, por lo que encaja en logistica de ultima milla con dispositivos de borde.
- Procesamiento de actas de reunion: el modelo reconocio correctamente las 10 cadenas comprobadas de una pagina de notas de reunion (encabezado, cifras, fecha, correo y telefono).
- Digitalizacion de avisos de biblioteca y documentos administrativos: util para escaneo masivo en escritorio con Mac M4 Max, donde el prefill alcanza 3.156–6.905 tokens/s.
- Anonimizacion y enmascarado de documentos: combinando `Spotting:` para obtener coordenadas de texto sensible y aplicar recortes o difuminado en un pipeline local.
- Procesamiento por lotes en servidor Linux x86-64: con CPU de 4 hilos y decodificacion de 24 tokens/s, viable para colas de digitalizacion de baja urgencia sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye pruebas de fidelidad y velocidad:

| Prueba | Resultado |
|---|---|
| Fidelidad `OCR:` en 5 paginas (Linux x86-64, CPU) | Mismo texto y token IDs que el modelo original, incluido token de fin |
| Fidelidad `OCR:` en 5 paginas (Mac M4 Max, GPU+CPU vision) | Mismo texto |
| Fidelidad `OCR:` en 5 paginas (Pixel 11 Pro, CPU y GPU+CPU) | Mismo texto |
| Fidelidad `Table Recognition:` en pagina de tabla | Mismo texto y token IDs |
| Fidelidad `Spotting:` en pagina de informe | Mismo texto; algunas coordenadas difieren en 1 o 2 unidades |
| Fidelidad frente a modelo original a su resolucion | Mismo texto en 4 de 5 paginas; en la quinta, un salto de linea pasa a espacio |
| Cadenas comprobadas en pagina de informe | 10 de 10 correctas |

| Dispositivo | Backend | Prefill (tokens/s) | Decode (tokens/s) |
|---|---|---|---|
| Pixel 11 Pro | LM en GPU, vision en CPU | 1.159–1.209 | 22–28 |
| Pixel 11 Pro | CPU | 31–57 | 8–12 |
| Mac Apple M4 Max | LM en GPU, vision en CPU | 3.156–6.905 | 166–313 |
| Linux x86-64 (4 hilos) | CPU | 257–261 | 24 |

## Requisitos de hardware

- VRAM/RAM estimada: el fichero pesa 1,39 GB; se necesita al menos esa cantidad de memoria mas overhead del runtime. No se detalla el consumo exacto.
- GPU recomendadas: Apple M4 Max (probado, decode 166–313 tokens/s); GPU integrada en Pixel 11 Pro (probado). No se documentan pruebas con A100, H100 ni RTX 4090.
- Cabe en consumer GPU y en movil de gama alta (Pixel 11 Pro) segun las pruebas del autor.
- Opciones de despliegue: runtime LiteRT-LM (version 0.19.2 recomendada, C API o CLI), con backend GPU o CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: en Pixel 11 Pro con GPU, prefill de 1.159–1.209 tokens/s y decode de 22–28 tokens/s; en CPU de movil, decode de 8–12 tokens/s.
- Requisito de Python 3.10 o superior para la CLI de litert-lm 0.19.2.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La comparacion mas directa es con el propio modelo base:

| Modelo | Formato | Tamano | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| litert-community/PaddleOCR-VL-1.8 | `.litertlm` | 1,39 GB | Apache 2.0 | LiteRT-LM (movil, Mac, Linux) | Conversion cuantizada; sin modelo de layout |
| PaddlePaddle/PaddleOCR-VL-1.8 | original (Transformers) | no disponible | Apache 2.0 | Servidor con Transformers | Referencia de fidelidad; incluye pipeline completo con PP-DocLayoutV4 |

## Limitaciones y advertencias

- El encoder de vision en GPU falla en el runtime actual (`CONV_2D: Unsupported quantization scale size`); debe usarse `--vision-backend cpu`.
- Solo admite una imagen al inicio de una conversacion nueva, sin system prompt; un prompt solo de texto o una pregunta de seguimiento producen respuestas incorrectas sin error.
- No incluye el modelo de layout PP-DocLayoutV4, por lo que no realiza deteccion de regiones del pipeline completo.
- En tablas, `OCR:` omite algunas celdas (cuatro recuentos de unidades en la pagina de prueba); debe usarse `Table Recognition:`.
- Las coordenadas de `Spotting:` pueden diferir en 1 o 2 unidades respecto al modelo original.
- Descargas incompletas pueden quedar en cache y reutilizarse sin verificacion de tamano; debe borrarse el fichero y reintentar.
- Riesgo de alucinacion no cuantificado; las pruebas se limitan a cinco paginas en ingles.
- Idiomas soportados no documentados; no se garantiza calidad fuera del ingles.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la conversion es la comunidad, no PaddlePaddle; conviene verificar la licencia del modelo base.
- Fiabilidad en produccion limitada por el estado "speed still being tuned" y por la ausencia de benchmarks estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/PaddleOCR-VL-1.8
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Herramienta de conversion hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
