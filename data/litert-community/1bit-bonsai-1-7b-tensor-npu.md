# litert-community/1Bit-Bonsai-1.7B-Tensor-NPU

## Resumen

1Bit-Bonsai-1.7B-Tensor-NPU es una conversión experimental del modelo Bonsai 1.7B de Prism ML, cuantizado a 1 bit por peso y empaquetado en formato LiteRT-LM para ejecutarse exclusivamente en la NPU del Tensor G6 de los Pixel 11. Lo publica la comunidad litert-community y el trabajo técnico corre a cargo de xThr45hx, con un motor propio de compilación en el dispositivo a partir del GGUF original, ya que el compilador de Google no admite pesos de 1 bit.

El modelo resuelve un problema concreto: ejecutar un LLM de 1,7B parámetros íntegramente en la NPU de un teléfono, sin GPU ni CPU, manteniendo las matrices a 1 bit y la memoria de chat en 16 bits. Se distribuye en dos ficheros con ventanas de contexto de 2.048 y 4.096 tokens, con un tamaño de unos 360 MB cada uno.

Es relevante porque demuestra que la inferencia 1-bit puede llevarse a un acelerador móvil comercial con velocidad estable independientemente de la longitud de la conversación (entre 30 y 43 tokens por segundo medidos). Su carácter experimental y su dependencia de un único chip lo restringen a investigación e integración en prototipos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Bonsai 1.7B; tag qwen3 en la model card) |
| Parametros totales | 1,7 mil millones (según nombre del modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | 2.048 tokens (fichero ctx2048) o 4.096 tokens (fichero ctx4096) |
| Tipos de cuantizacion | 1 bit por peso en matrices; tabla de tokens a 2 bits por peso; memoria de chat en 16 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .litertlm (dos ficheros: 360.582.312 bytes y 360.615.080 bytes) |
| Plataforma de ejecucion | NPU del Tensor G6 exclusivamente (Pixel 11) |
| Libreria | LiteRT-LM |
| Modelo base | prism-ml/Bonsai-1.7B-gguf (cuantizzazione Q1_0) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo base Bonsai en la información disponible; la model card etiqueta el modelo con el tag qwen3 y lo describe como un modelo de lenguaje de 1,7B con pesos cuantizados a 1 bit. De la conversión se sabe que todo el modelo se compila en un único programa para la NPU: LiteRT-LM entrega un token y una posición, y el programa devuelve las puntuaciones del siguiente token. La búsqueda de tokens, la atención, la memoria de chat y todas las capas se ejecutan en la NPU.

El detalle técnico más relevante es que el compilador oficial de Google no acepta pesos de 1 bit, por lo que el programa del chip se genera en el propio teléfono a partir del GGUF mediante un motor propio. La atención sobre la memoria de chat se ejecuta en la unidad matricial del chip, con la memoria almacenada en el orden que esa unidad lee, lo que explica que la velocidad se mantenga constante al crecer la conversación. La temperatura, top-k y top-p recomendados son los propios del modelo (0,5 / 20 / 0,85).

## Capacidades

- Generación de texto conversacional multiturno con prompts largos (hasta 2.048 o 4.096 tokens según fichero).
- Seguimiento de instrucciones y conversación encadenada; según el autor, mantiene velocidad estable incluso tras un prompt de 579 tokens o respuestas de 1.414 tokens.
- Inferencia completamente en NPU, sin intervención de CPU ni GPU.
- Modo "thinking" activable mediante el parámetro `enable_thinking` de la plantilla de chat; en las pruebas del autor el modelo dejó el bloque de razonamiento vacío.
- Plantilla de chat propia de Prism ML con tres modificaciones: soporte de mensajes en listas de partes, renderizado consistente de respuestas pasadas y control de etiquetas think.
- No se ha probado el function calling / tool calling.
- Capacidades multilingües: no disponibles en la información.

## Casos de uso

- Asistente conversacional local en Pixel 11: el modelo puede mantener conversaciones multiturno dentro de 2.048 o 4.096 tokens con 40 tokens por segundo, útil como asistente offline sin salida a la nube.
- Prototipado de inferencia en NPU: sirve como referencia para desarrolladores que quieran compilar modelos 1-bit para aceleradores móviles usando el motor abierto pixel-tensor-npu.
- Investigación sobre cuantización 1-bit: permite comparar el comportamiento de Bonsai 1.7B en el móvil frente a la versión GGUF en CPU o frente al fichero PoC para GPU de la misma comunidad.
- Integración en Google AI Edge Gallery: uso directo como modelo descargable en la aplicación de Google con el APK `tensor_g6`, seleccionando NPU y contexto 2.048 o 4.096.
- Evaluación de latencia y consumo en aplicaciones Android: con 0,6 s de carga y 41-43 tokens por segundo en generación, se puede validar el rendimiento de un pipeline de chat en un dispositivo real sin servidor.
- Demos de chat local sin red: el tamaño de 360 MB y la memoria de chat de 0,48 GB permiten distribuir el modelo como asset en aplicaciones Android para entornos con conectividad limitada.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en un Pixel 11 Pro XL el 2027-01-01, con la aplicación Google AI Edge Gallery 1.0.25 (256 tokens de entrada, 256 de salida, media de 3 ejecuciones):

| Metrica | Fichero ctx2048 | Fichero ctx4096 |
|---|---|---|
| Lectura de prompt | 46,4 tokens/s | 33,4 tokens/s |
| Generacion | 41,4 tokens/s | 30,5 tokens/s |
| Carga del modelo | 0,6 s | 0,6 s |

En la línea de comandos de LiteRT-LM, como usuario shell sin root, el fichero de 2.048 escribe 43 tokens/s y el de 4.096 entre 31 y 32 tokens/s, tanto en chat corto como tras un prompt de 579 tokens. La velocidad no cae al crecer la conversación: en una respuesta de 1.414 tokens el fichero de 2.048 mantuvo 40 tokens/s hasta agotar su contexto.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Exclusivo para la NPU del Tensor G6 (serie Pixel 11). No funciona en Tensor G5 ni anteriores, ni en chips de otros fabricantes, ni en CPU o GPU.
- VRAM no aplica: es un dispositivo móvil; la memoria de chat ocupa 0,48 GB con el fichero de 2.048 tokens y 0,97 GB con el de 4.096 mientras el modelo está cargado.
- Tamaño en disco: aproximadamente 360 MB por fichero.
- Despliegue: Google AI Edge Gallery con el APK `tensor_g6`, o LiteRT-LM por línea de comandos con backend NPU.
- Latencia y throughput medidos: 0,6 s de carga; 30-43 tokens/s de generación y 33-46 tokens/s de lectura de prompt en Pixel 11 Pro XL.
- No es viable en GPU consumer (RTX 4090, etc.), ya que el binario está escrito para el chip Tensor G6.
- Existe una versión alternativa del mismo modelo para GPU en litert-community/1Bit-Bonsai-1.7B-PoC, aunque esa plataforma no tiene todavía kernel de 1 bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Rendimiento | Notas |
|---|---|---|---|---|---|---|
| 1Bit-Bonsai-1.7B-Tensor-NPU | 1,7B (1 bit) | 2.048 / 4.096 | Apache 2.0 | NPU Tensor G6 | 30-43 tok/s en Pixel 11 Pro XL | Experimental, un solo chip |
| litert-community/1Bit-Bonsai-1.7B-PoC | 1,7B (1 bit) | No disponible | Apache 2.0 | GPU | No disponible (sin kernel 1-bit) | Mismo modelo, otra ruta |
| prism-ml/Bonsai-1.7B-gguf | 1,7B | No disponible | No disponible en la informacion | CPU/GPU (GGUF) | No disponible | Modelo base del que deriva |

No se han encontrado en la información otros modelos comparables con ejecución 1-bit en NPU móvil.

## Limitaciones y advertencias

- Compatibilidad: solo Tensor G6 (Pixel 11). Cualquier otro chip requiere su propio programa compilado.
- Experimental: el autor no promete soporte alguno.
- Es un modelo pequeño de 1 bit; falla en preguntas capciosas o trampa según admite la model card.
- El modo thinking puede activarse pero deja el bloque de razonamiento vacío en las pruebas del autor.
- Function calling no está probado.
- La memoria de chat se almacena en 16 bits y consume 0,48 o 0,97 GB; se probó con 8 bits y dio las mismas respuestas, pero no está implementado.
- La aplicación Google AI Edge Gallery permite configurar un contexto mayor que el del fichero; en ese caso el modelo corta la respuesta en el límite del fichero.
- El código de arranque del programa viene de un binario compilado con herramientas de Google.
- Licencia Apache 2.0 compatible con uso comercial, pero el carácter experimental y la dependencia de hardware específico hacen inviable su uso en producción general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/1Bit-Bonsai-1.7B-Tensor-NPU
- Modelo base (GGUF): https://huggingface.co/prism-ml/Bonsai-1.7B-gguf
- Versión PoC para GPU: https://huggingface.co/litert-community/1Bit-Bonsai-1.7B-PoC
- Motor y herramientas de compilación para NPU Tensor: https://github.com/xThr45hx-npu/pixel-tensor-npu (carpeta `backends/litert_plugin`)
