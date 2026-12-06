# MoraxCheng/ohmyshot-paddleocr-vl-1.8-mlx

## Resumen

PaddleOCR-VL-1.8 es un modelo vision-language de aproximadamente 0,9 mil millones de parametros (905.601.648 segun los pesos en safetensors) desarrollado por PaddlePaddle, disenado especificamente para tareas de reconocimiento optico de caracteres (OCR) sobre imagenes: texto, tablas, formulas y graficos. Esta ficha concreta, publicada por el usuario MoraxCheng bajo el identificador `ohmyshot-paddleocr-vl-1.8-mlx`, es una conversion del modelo original a formato MLX con cuantizacion de 8 bits, empaquetada junto con el modelo de layout PP-DocLayoutV3 (convertido a Core ML) para su uso en OhMyShot, una aplicacion de capturas de pantalla para macOS.

El paquete resuelve un problema muy concreto: extraer estructura legible de capturas de pantalla. PP-DocLayoutV3 localiza tablas y graficos dentro de la imagen, y PaddleOCR-VL-1.8 los transcribe en formatos estructurados (OTSL para tablas, filas separadas por ` | ` para graficos), de modo que la aplicacion puede mostrar el texto reconocido como tablas reales en lugar de texto plano desordenado.

Su relevancia radica en el enfoque de despliegue: un modelo de 0,9B cuantizado a 8 bits que cabe en memoria modesta (pico cercano a 2,6 GB durante la lectura) y se ejecuta de forma local en macOS mediante MLX y Core ML, sin depender de servicios en la nube. La licencia es Apache 2.0. No se dispone de informacion sobre idiomas soportados ni sobre resultados de benchmarks publicos del modelo original en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (config `paddleocr_vl`; vision tower `visual.*` + `language_model.*`), segun config.json generado por mlx-vlm |
| Parametros totales | 905.601.648 (0,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, grupos de 64 (pesos cuantizados con `.scales` y `.biases` junto a `.weight`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas `layout.mlpackage` (Core ML) y `vocabulary.json`, `prompts.json`, `layout.json`, `config.json` |
| Tamano del repo | 1,1 GB |
| Pipeline | image-to-text |
| Modelo base | PaddlePaddle/PaddleOCR-VL-1.8 y PaddlePaddle/PP-DocLayoutV3_safetensors |

## Arquitectura y entrenamiento

La arquitectura es un modelo vision-language con un codificador visual (`visual.*`) y un modelo de lenguaje (`language_model.*`), empaquetado en formato MLX por mlx-vlm. El preprocesado de imagen escala las fotos con el filtro bicubico de PIL a bloques enteros de 28 pixeles, entre 112.896 y 1.003.520 pixeles; cada token de imagen (id 100295) corresponde a un parche de 2 × 2 pixeles de 14 pixeles. La decodificacion es greedy y termina en el token 2. El paquete incluye ademas PP-DocLayoutV3 como modelo Core ML con entrada `pixel_values` de 1 × 3 × 800 × 800 (valor / 255) y salidas `logits` (1 × 300 × 25) y `boxes` (1 × 300 × 4); la clase 21 corresponde a tabla y la 3 a grafico, con umbral de 0,5.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La model card indica que los pesos son de PaddlePaddle, cuantizados, y que `LICENSE.txt` detalla la licencia y los cambios realizados. El empaquetado se genero con `Tools/model-packs/vlm_pack.py` a partir de revisiones concretas de los repositorios upstream (PaddleOCR-VL-1.8 en revision `ca6cbfe0...` y PP-DocLayoutV3 en revision `e4f489dc...`).

## Capacidades

- Reconocimiento de texto en imagenes (OCR) con el prompt "OCR:".
- Reconocimiento de tablas con el prompt "Table Recognition:", en formato OTSL (`<fcel>` celda, `<ecel>` celda vacia, `<lcel>`/`<ucel>`/`<xcel>` celdas combinadas, `<nl>` fin de fila).
- Reconocimiento de graficos con el prompt "Chart Recognition:", en filas con celdas separadas por ` | `.
- Reconocimiento de formulas (mencionado en la model card como parte de lo que lee el modelo).
- Localizacion de layout de documento (tablas y graficos) mediante PP-DocLayoutV3 como paso previo.
- Generacion image-to-text estructurada, apta para reconstruir tablas reales en una interfaz.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Capacidad especial: empaquetado como model pack descargable para la app macOS OhMyShot, con pesos MLX y modelo de layout Core ML.

## Casos de uso

- Extraccion de tablas de capturas de pantalla: OhMyShot usa PP-DocLayoutV3 para localizar la tabla y PaddleOCR-VL-1.8 para transcribirla en OTSL, de modo que la app puede mostrar la tabla con filas y celdas correctas en su ventana de texto reconocido. Es adecuado porque el modelo esta entrenado especificamente para esta tarea y el paquete incluye ambos modelos.
- Digitalizacion de graficos de barras o lineas capturados: el prompt "Chart Recognition:" devuelve los valores escritos en el grafico como filas separadas por ` | `, util para volcar datos a una hoja de calculo sin transcripcion manual.
- OCR de documentos y apuntes en local: el modelo lee texto de imagenes con el prompt "OCR:" y puede ejecutarse en un Mac sin enviar capturas a la nube, lo que resulta relevante para material confidencial.
- Automatizacion de capturas en flujos de trabajo de macOS: al estar empaquetado como model pack de OhMyShot, se integra en la app y permite procesar capturas de forma repetida con un pico de memoria cercano a 2,6 GB.
- Extraccion de formulas de articulos o apuntes cientificos: la model card indica que el modelo lee formulas, lo que permite recuperar expresiones matematicas de imagenes para reutilizarlas en documentos.
- Prototipado de pipelines de document AI en MLX: al estar en formato MLX con cuantizacion de 8 bits y vocabulario/prompts en JSON, sirve para experimentar con OCR estructurado en hardware Apple sin convertir pesos manualmente.
- Verificacion de calidad de OCR en produccion: el paquete incluye prompts por tarea y un benchmark interno de OhMyShot (44 imagenes de texto, 26 tablas y 12 graficos), lo que facilita montar una evaluacion reproducible con las mismas entradas.

## Benchmarks y rendimiento

La model card reporta resultados de la evaluacion interna de OhMyShot realizados con el lector Swift de la app (Packages/OhMyShotVLM), cuyos tokens coinciden con los de mlx-vlm en las imagenes comparadas:

| Tarea | Conjunto de prueba | Resultado |
|---|---|---|
| OCR | 44 imagenes del benchmark de OhMyShot | Tasa de error de caracteres (CER) del 6,25 % |
| Table Recognition | 26 tablas de estilo pantalla | 658 de 659 celdas correctas; 26 de 26 con la forma correcta |
| Chart Recognition | 12 graficos de estilo pantalla | 56 de 56 valores escritos correctos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El consumo de memoria durante la lectura alcanza un pico cercano a 2,6 GB.

## Requisitos de hardware

- VRAM/memoria estimada: pico cercano a 2,6 GB durante la lectura, segun la model card; el repo pesa 1,1 GB con pesos de 8 bits.
- Hardware objetivo: equipos Apple con MLX (chip de Apple Silicon) y Core ML para PP-DocLayoutV3; la app OhMyShot es para macOS.
- GPU NVIDIA: no disponible; el paquete esta orientado a MLX/Core ML, no a CUDA.
- Cabida en GPU de consumo: no disponible para el ecosistema NVIDIA; en Apple Silicon el consumo de memoria es moderado (unos 2,6 GB de pico).
- Opciones de despliegue: MLX (formato nativo del paquete, compatible con mlx-vlm), Core ML para el modelo de layout, y la app OhMyShot como integracion de referencia. vLLM, llama.cpp, Ollama o TGI no estan indicados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ohmyshot-paddleocr-vl-1.8-mlx (esta ficha) | 0,9B | no disponible | OCR/tablas/graficos, MLX 8 bits + Core ML | Apache 2.0 | Hugging Face (repo de 1,1 GB) |
| PaddlePaddle/PaddleOCR-VL-1.8 | 0,9B | no disponible | Modelo original en formato PaddlePaddle | no disponible en la informacion | Hugging Face |
| PaddlePaddle/PP-DocLayoutV3 | no disponible | no disponible | Deteccion de layout (tablas y graficos) | no disponible en la informacion | Hugging Face (safetensors) |

No se dispone de datos de rendimiento de los modelos originales ni de alternativas de la misma categoria en la informacion proporcionada, por lo que la comparacion se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Es una conversion de terceros (MoraxCheng), no una publicacion oficial de PaddlePaddle; los pesos originales son de PaddlePaddle y han sido cuantizados a 8 bits, lo que puede introducir perdida de precision frente al modelo original.
- El alcance esta limitado a OCR, tablas, formulas y graficos; no se documentan capacidades de razonamiento general, tool calling ni agentes.
- No se especifican los idiomas soportados, por lo que no puede garantizarse un buen rendimiento multilingue.
- El benchmark reportado es interno de OhMyShot y de tamano reducido (44 imagenes, 26 tablas, 12 graficos); no sustituye a una evaluacion estandar.
- La decodificacion es greedy y termina en el token 2; no se documentan opciones de muestreo ni de decodificacion especulativa.
- El paquete esta orientado a macOS con MLX y Core ML; no es directamente portable a CUDA sin conversion adicional.
- La licencia Apache 2.0 permite uso comercial, pero debe revisarse `LICENSE.txt` para conocer los cambios declarados sobre los pesos originales.
- Riesgo de alucinacion en la transcripcion de tablas y graficos: una celda o valor mal leido puede pasar desapercibido; conviene validar la salida en flujos criticos.
- El modelo de layout usa un umbral fijo de 0,5 y clases predefinidas (21 tabla, 3 grafico); documentos con layouts atipicos pueden no detectarse correctamente.

## Enlaces

- Repositorio del paquete: https://huggingface.co/MoraxCheng/ohmyshot-paddleocr-vl-1.8-mlx
- Modelo base PaddleOCR-VL-1.8: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Revision upstream de PaddleOCR-VL-1.8: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8/tree/ca6cbfe01cd8f7a226fdc4d0fcfed35f81695e0f
- Modelo de layout PP-DocLayoutV3: https://huggingface.co/PaddlePaddle/PP-DocLayoutV3_safetensors
- Revision upstream de PP-DocLayoutV3: https://huggingface.co/PaddlePaddle/PP-DocLayoutV3_safetensors/tree/e4f489dc536556fc1be02b973ba06756e0d4a2ac
- Repositorio de la app OhMyShot: https://github.com/MMFoundation/OhMyShot
