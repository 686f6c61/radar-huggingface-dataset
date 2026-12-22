# lazylorislabs/snaptex-handwriting

## Resumen

SnapTeX handwriting es un modelo de reconocimiento de escritura manual a LaTeX desarrollado por lazylorislabs, pensado para ser el motor de inferencia de la extension de navegador SnapTeX. Convierte una imagen de una formula escrita a mano en su representacion LaTeX, resolviendo el problema de digitalizar apuntes y formulas manuscritas sin tener que transcribirlas manualmente.

Tecnicamente es un fine-tuning de OleehyO/TexTeller_en (licencia Apache-2.0), que emplea un encoder ViT y un decoder tipo TrOCR sobre entradas en escala de grises de 448 x 448 pixeles. El modelo se ha ajustado con formulas manuscritas procedentes de MathWriting, CROHME, HME100K y apuntes de clase fotografiados, y se distribuye exportado a ONNX con cache de clave-valor y cuantizado a int8, lo que reduce el peso del repositorio a unos 0,3 GB.

Su relevancia actual radica en que es un modelo pequeno, cuantizado y listo para ejecutarse en el navegador o en local mediante ONNX Runtime, con un pipeline image-to-text especifico para LaTeX, lo que lo hace adecuado para extensiones y aplicaciones de escritorio con requisitos de privacidad y latencia estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ViT + decoder TrOCR (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen fija de 448 x 448 pixeles; decodificacion autoregresiva con cache KV) |
| Tipos de cuantizacion | int8 (exportacion ONNX cuantizada) |
| Idiomas soportados | no disponible (entrenado sobre formulas matematicas y LaTeX; el modelo base es la variante _en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (hand_encoder.onnx, hand_decoder.onnx) + hand_vocab.json; ficheros .part comprimidos con gzip y verificados por SHA-256 |

## Arquitectura y entrenamiento

El modelo sigue el esquema de TexTeller_en: un encoder ViT que procesa la imagen en escala de grises de 448 x 448 pixeles y produce las claves y valores para la atencion cruzada de cada capa del decoder, y un decoder autorregresivo tipo TrOCR que genera los tokens LaTeX. La exportacion a ONNX separa el encoder (pixels `[1, 1, 448, 448]` a claves y valores) del decoder (un paso de decodificacion greedy con cache de auto-atencion), lo que permite ejecutar la inferencia paso a paso en entornos con memoria limitada.

El ajuste fino se realizo sobre formulas manuscritas de MathWriting, CROHME, HME100K y apuntes de clase fotografiados. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El tokenizer es el de OleehyO/TexTeller, y el vocabulario se distribuye en `hand_vocab.json` junto con los tokens de inicio y fin y el numero de capas y cabezas.

## Capacidades

- Reconocimiento de escritura manual de formulas matematicas y conversion a LaTeX.
- Pipeline image-to-text con entrada de imagen en escala de grises de 448 x 448.
- Decodificacion autoregresiva greedy con cache de clave-valor para inferencia incremental.
- Ejecucion en ONNX Runtime, apta para navegador y entornos locales.
- Soporte de cuantizacion int8 para reducir huella de memoria.
- Integracion con la extension SnapTeX mediante verificacion de integridad por SHA-256 de los ficheros .part.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalizacion de apuntes de clase: el modelo convierte fotografias de formulas manuscritas en LaTeX editable, aprovechando el ajuste fino sobre apuntes fotografiados para tolerar iluminacion y perspectivas variables.
- Extension de navegador para lectura de formulas: SnapTeX descarga el modelo en ONNX y lo ejecuta en local, de modo que el usuario puede seleccionar una formula en una imagen web y obtener su LaTeX sin enviar datos a un servidor.
- Creacion de bancos de ejercicios: a partir de cuadernos escaneados se pueden extraer formulas en LaTeX para alimentar plataformas de evaluacion o generadores de problemas.
- Conversion de notas manuscritas a documentos LaTeX: integrado en un pipeline de OCR mas amplio, el modelo se encarga de las formulas mientras otro componente procesa el texto corrido.
- Herramientas de accesibilidad: transcripcion de formulas manuscritas a texto estructurado para lectores de pantalla o sistemas de asistencia.
- Aplicaciones de escritorio con privacidad estricta: al ser un modelo int8 en ONNX de unos 0,3 GB, puede ejecutarse sin conexion en equipos personales, evitando el envio de imagenes a servicios en la nube.
- Prototipado rapido de correctores de formulas: la salida LaTeX permite validar sintaxis y comparar con la formula esperada en herramientas de correccion automatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,3 GB en int8, por lo que la huella en memoria es del orden de cientos de megabytes, aunque no se detalla el pico de memoria en ejecucion.
- GPU recomendadas: no disponible; al ser un modelo ONNX cuantizado a int8, es compatible con ejecucion en CPU y en GPU con soporte de ONNX Runtime.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer con unos pocos GB de VRAM, dado el tamano del modelo; no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime (navegador o local); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo image-to-text en ONNX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SnapTeX handwriting (este modelo) | no disponible (repo de 0,3 GB en int8) | Imagen 448 x 448 en escala de grises | Imagen de formula manuscrita a LaTeX | Apache-2.0 | Hugging Face, ONNX |
| OleehyO/TexTeller_en (modelo base) | no disponible | Imagen 448 x 448 | Imagen de formula a LaTeX | Apache-2.0 | Hugging Face |
| OleehyO/TexTeller | no disponible | Imagen 448 x 448 | Imagen de formula a LaTeX (multilingue) | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse sobre datasets concretos de formulas manuscritas, el rendimiento puede degradarse con estilos de escritura, idiomas o notaciones poco representados.
- Riesgo de alucinacion: como modelo generativo autoregresivo, puede producir LaTeX sintacticamente valido pero incorrecto respecto a la formula de la imagen; conviene validar la salida.
- Limitaciones de contexto o idioma: la entrada es una imagen fija de 448 x 448 en escala de grises, lo que limita el detalle de formulas muy densas o imagenes de baja resolucion; el modelo base es la variante _en y no se documentan idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se deben conservar los avisos de licencia y atribucion correspondientes; el tokenizer proviene de OleehyO/TexTeller.
- Caveats para produccion: los ficheros se distribuyen como partes .part comprimidas con gzip y verificadas por SHA-256; es necesario unirlas y descomprimirlas antes de usar los ONNX. La decodificacion es greedy, sin busqueda ni muestreo, lo que puede limitar la calidad en casos ambiguos. No se documentan benchmarks ni latencias, por lo que la evaluacion en produccion debe hacerse con datos propios.

## Enlaces

- Hugging Face: https://huggingface.co/lazylorislabs/snaptex-handwriting
- Modelo base: https://huggingface.co/OleehyO/TexTeller_en
- Tokenizer de referencia: https://huggingface.co/OleehyO/TexTeller
