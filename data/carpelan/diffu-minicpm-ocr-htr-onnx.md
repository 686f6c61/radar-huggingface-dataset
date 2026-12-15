# carpelan/diffu-minicpm-ocr-htr-onnx

## Resumen

`carpelan/diffu-minicpm-ocr-htr-onnx` es un paquete de inferencia en formato ONNX del modelo `Gabriel/diffu-minicpm-ocr-htr`, un MiniCPM-OCR afinado para reconocimiento de escritura manuscrita histórica en sueco. Lo publica el usuario `carpelan` y su propósito no es entrenar nada nuevo, sino empaquetar los pesos del modelo base como grafos ONNX ejecutables con `onnxruntime-web` sobre WebGPU, de modo que puedan cargarse directamente en el navegador.

El paquete separa el modelo en dos grafos: un codificador de visión (`vision_encoder.onnx`) que convierte los parches de una línea de texto en las filas que representan esa línea dentro del prompt, y un decodificador de lenguaje (`decoder_model_merged.onnx`) con estado explícito de entradas y salidas. Los pesos de visión se almacenan en float16 y las matrices MatMul del decodificador en 8 bits, lo que reduce el repositorio a 2,3 GB.

Su relevancia es práctica: permite ejecutar HTR (handwritten text recognition) sobre documentos históricos sin servidor ni GPU dedicada, íntegramente en el cliente, algo útil para instituciones de archivo que necesitan procesar material sensible sin enviarlo a infraestructura externa. El modelo procede de `openbmb/MiniCPM-OCR-1.0` y la arquitectura del decodificador toma la forma de `Qwen/Qwen3.5-0.8B`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de visión + decodificador de lenguaje transformer (MiniCPM-OCR, forma de decodificador Qwen3.5-0.8B) exportados a ONNX |
| Parametros totales | no disponible (el decodificador deriva de un modelo de 0,8B; el total del conjunto no se detalla) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Vision en float16 (ensanchado a float32 en sesión); MatMul del decodificador en 8 bits; tabla de tokens en float16 |
| Idiomas soportados | no disponible (el modelo base está afinado para escritura manuscrita histórica en sueco) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`vision_encoder.onnx`, `decoder_model_merged.onnx`) con datos externos `.onnx_data`, más `embed_tokens.bin` y `tokenizer.json` |

## Arquitectura y entrenamiento

El paquete no entrena ningún modelo: los pesos son los de `Gabriel/diffu-minicpm-ocr-htr` (revisión `f42a03d36b53d338980a4e015d88af5a6f652324`), un MiniCPM-OCR afinado para reconocimiento de escritura manuscrita histórica en sueco. Ese ajuste parte a su vez de `openbmb/MiniCPM-OCR-1.0`, y el grafo del decodificador reutiliza la estructura de `onnx-community/Qwen3.5-0.8B-ONNX` (revisión `8fe9dbe3fb39fe902e18df9be84b6a0ac77ae0f6`), rellenado con los pesos afinados. Los pesos originales de `Qwen/Qwen3.5-0.8B` se usaron únicamente para verificar cómo el grafo almacena cada peso.

La exportación la realiza la herramienta `tools/export-minicpm` del proyecto `ra-atr` (AI-Riksarkivet), que es también quien carga el paquete. Los cambios respecto a los modelos de origen son: conversión a ONNX, almacenamiento de los pesos de visión en float16, cuantización a 8 bits de las matrices MatMul del modelo de lenguaje y cálculo de puntuaciones solo para la última posición. El `config.json` incluye el prompt que rodea a los tokens de imagen, los identificadores que terminan una lectura y los nodos del decodificador que deben permanecer en CPU. No se dispone de datos sobre volumen de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento de escritura manuscrita histórica (HTR) sobre imágenes de líneas de texto, orientado a documentos de archivo en sueco.
- Reconocimiento óptico de caracteres (OCR) como caso general del modelo base MiniCPM-OCR.
- Ejecución en navegador mediante `onnxruntime-web` con aceleración WebGPU.
- Decodificador con estado explícito (entradas y salidas de estado), apto para generación autorregresiva incremental.
- Cálculo de puntuaciones limitado a la última posición, optimizado para generación.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad más allá de imagen a texto.

## Casos de uso

- Digitalización de archivos históricos en el cliente: una institución puede cargar el paquete en una aplicación web y transcribir líneas manuscritas en el navegador del usuario, sin enviar imágenes a un servidor, lo que encaja con material de archivo sujeto a restricciones de privacidad.
- Visor web de documentos con transcripción bajo demanda: al seleccionar una línea de un manuscrito, el codificador de visión genera las filas del prompt y el decodificador produce la lectura, aprovechando WebGPU para mantener la interacción fluida.
- Procesamiento por lotes en estaciones de trabajo sin GPU dedicada: al ser ONNX con cuantización de 8 bits en el decodificador, puede ejecutarse en CPU mediante `onnxruntime` en equipos de digitalización.
- Integración en pipelines de investigación en humanidades digitales: el proyecto `ra-atr` de AI-Riksarkivet carga el paquete directamente, de modo que sirve como componente de un flujo mayor de anotación y búsqueda sobre corpus manuscritos.
- Corrección asistida de transcripciones: el modelo genera la lectura de una línea y el usuario la revisa en la misma interfaz, reduciendo el coste de transcripción manual en colecciones extensas.
- Prototipado de aplicaciones de HTR sin infraestructura: al no requerir servidor, permite validar ideas de producto o investigación con un único archivo de 2,3 GB servido estáticamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 2,3 GB y los pesos de visión se ensanchan a float32 al crear la sesión, por lo que el pico de memoria supera el tamaño en disco.
- GPU recomendadas: no disponible; el paquete está pensado para WebGPU, por lo que cualquier GPU con soporte WebGPU en el navegador es candidata.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con WebGPU y varios GB de memoria, aunque no se publican cifras concretas por modelo.
- Opciones de despliegue: `onnxruntime-web` con WebGPU (objetivo principal), `onnxruntime` en CPU o GPU nativa, y carga directa desde el proyecto `ra-atr`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `carpelan/diffu-minicpm-ocr-htr-onnx` | no disponible (decodificador de 0,8B) | no disponible | HTR/OCR en navegador (ONNX) | Apache-2.0 | Hugging Face, ONNX |
| `Gabriel/diffu-minicpm-ocr-htr` | no disponible | no disponible | HTR histórico en sueco | Apache-2.0 | Hugging Face (pesos originales) |
| `openbmb/MiniCPM-OCR-1.0` | no disponible | no disponible | OCR general | Apache-2.0 | Hugging Face |
| `Qwen/Qwen3.5-0.8B` | 0,8B | no disponible | LLM de propósito general | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El paquete no añade entrenamiento: cualquier limitación del modelo base `Gabriel/diffu-minicpm-ocr-htr` se hereda íntegramente.
- El ajuste está orientado a escritura manuscrita histórica en sueco; el rendimiento en otros idiomas o en texto impreso no está documentado.
- La cuantización a 8 bits de las matrices MatMul del decodificador y el almacenamiento en float16 de la visión pueden introducir degradación respecto a los pesos originales; no se publican métricas comparativas.
- El cálculo de puntuaciones solo para la última posición limita el uso a generación autorregresiva y no a tareas que requieran logits de todas las posiciones.
- El `config.json` fija nodos del decodificador en CPU, lo que puede afectar a la latencia según la plataforma.
- Riesgo de alucinación en la transcripción de manuscritos dañados o ilegibles: no se documentan mecanismos de abstención.
- Licencia Apache-2.0 en el paquete y en todos los modelos de origen, por lo que el uso comercial está permitido con las obligaciones habituales de atribución.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia pública de validación en producción.

## Enlaces

- https://huggingface.co/carpelan/diffu-minicpm-ocr-htr-onnx
- https://huggingface.co/Gabriel/diffu-minicpm-ocr-htr
- https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- https://huggingface.co/onnx-community/Qwen3.5-0.8B-ONNX
- https://huggingface.co/Qwen/Qwen3.5-0.8B
- https://github.com/AI-Riksarkivet/ra-atr
- https://www.apache.org/licenses/LICENSE-2.0
