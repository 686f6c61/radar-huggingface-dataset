# amkyawdev/azero-vc-lite-v0.1

## Resumen

azero-vc-lite v0.1 es un modelo de síntesis de voz (text-to-speech) para birmano desarrollado por amkyawdev. Se trata de un checkpoint de desarrollo, no de un modelo utilizable en producción: según la propia model card, fue entrenado únicamente durante 100 pasos de optimización en un entorno de CPU para validar la cadena completa de datos, entrenamiento y exportación a ONNX. El habla generada no es inteligible y las seis voces no están diferenciadas entre sí.

El modelo emplea la arquitectura VITS en la variante `x-low` de Piper, con un generador de 10,4 millones de parámetros y 57,2 millones en total incluyendo el discriminador. Trabaja a 24 kHz en mono, con entrada de texto a nivel de carácter para birmano (92 símbolos, sin G2P) y seis hablantes fijos (tres masculinos y tres femeninos). Se distribuye en formato ONNX (FP32 e INT8) y está pensado para inferencia offline en dispositivos móviles mediante ONNX Runtime.

Su relevancia actual es limitada como modelo final, pero resulta interesante como referencia de pipeline reproducible para TTS de birmano: el conjunto de datos asociado (2.773 clips, 3,25 horas) y los scripts de entrenamiento están publicados, y la propia model card indica que una versión usable requeriría entre 100.000 y 200.000 pasos en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Piper `x-low`), generador de 10,4 M de parametros |
| Parametros totales | 57,2 M (incluyendo discriminador); generador 10,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, entrada a nivel de caracter) |
| Tipos de cuantizacion | FP32 y INT8 estatico (QDQ en Conv y MatMul) |
| Idiomas soportados | birmano (`my`) |
| Licencia | CC BY-SA 4.0 (pesos); `infer.py` y `requirements.txt` bajo MIT |
| Formato de pesos | ONNX (`model.onnx` 28 MB, `model.int8.onnx` 11 MB) |

## Arquitectura y entrenamiento

La arquitectura es VITS en la configuración `x-low` de Piper, un modelo generativo de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador y un discriminador adversarial entrenado de forma conjunta. El texto de entrada se tokeniza a nivel de carácter para birmano, con 92 símbolos y sin conversión grafema-fonema. La salida es audio mono a 24 kHz. El modelo incorpora seis identificadores de hablante (`sid`) y admite escalas de control de duración, energía y ruido en la inferencia.

El entrenamiento se realizó con solo 100 pasos de optimización, batch de 4 y AdamW en una sandbox de CPU. Los datos proceden del conjunto `amkyawdev/zero-vc-lite` (2.773 clips, 3,25 horas), compuesto por SLR80, FLEURS y un tercer corpus pequeño. El calibrado de tono (F0) de cada voz se hizo sobre el audio de entrenamiento con Rubber Band en modo `formant=preserved`, de modo que no se necesita procesamiento de pitch en el dispositivo. La model card indica que una versión usable requeriría unos 150.000 pasos con batch 32 en GPU.

## Capacidades

- Síntesis de voz a partir de texto birmano a nivel de carácter, sin G2P.
- Seis voces fijas (tres masculinas y tres femeninas) con perfiles de tono objetivo definidos.
- Exportación ONNX FP32 e INT8 para inferencia offline en CPU y Android.
- Inferencia independiente mediante `infer.py`, sin dependencia de Piper.
- Control de velocidad, energía y ruido mediante el vector `scales`.
- Tokenizador documentado para replicar en Kotlin en Android (NFC, limpieza de caracteres invisibles, mapeo U+1026).
- No soporta clonación de voz, tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Validación de pipelines TTS: sirve como checkpoint de referencia para comprobar la cadena completa de extracción de datos, calibrado de tono, preprocesado, entrenamiento, exportación y cuantización antes de lanzar un entrenamiento largo en GPU.
- Desarrollo de aplicaciones Android offline: el archivo INT8 de 11 MB y la integración con ONNX Runtime Android permiten probar la integración de TTS birmano sin conexión en un dispositivo móvil.
- Investigación sobre TTS de bajos recursos: el conjunto de datos y los scripts publicados permiten reproducir y extender el entrenamiento para birmano, un idioma con pocos recursos TTS abiertos.
- Base para fine-tuning: al estar los pesos en ONNX y el pipeline documentado, un equipo puede partir de esta arquitectura para entrenar un modelo usable con más pasos y datos.
- Pruebas de cuantización: comparar la calidad FP32 frente a INT8 en un modelo VITS pequeño para medir el impacto de la cuantización estática en TTS.
- Evaluación de tokenizadores: validar la implementación del tokenizador a nivel de carácter en Python y Kotlin antes de integrarlo en una aplicación mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo ONNX FP32 ocupa 28 MB y el INT8 11 MB.
- GPU recomendadas: no requiere GPU; la inferencia está pensada para CPU y dispositivos móviles.
- Cabe en cualquier GPU de consumo e incluso en CPU de gama baja y teléfonos Android.
- Opciones de despliegue: ONNX Runtime (CPU y Android), `infer.py` incluido; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput: no disponibles; la model card solo indica 2 hilos en Android como configuración de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| azero-vc-lite v0.1 | 10,4 M (generador) | no disponible | birmano | CC BY-SA 4.0 | checkpoint no usable |
| Piper (voces oficiales) | variable, ~10-60 M | no disponible | múltiples | MIT / según voz | modelos usables |
| VITS original | ~80 M | no disponible | multiidioma | MIT | referencia académica |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de azero-vc-lite con estas alternativas. La comparación se limita a parámetros, licencia y estado de madurez.

## Limitaciones y advertencias

- El modelo es un checkpoint de pipeline: el audio no es inteligible y las seis voces no están diferenciadas (mismo contorno de tono).
- No debe usarse en producción ni en productos comerciales en su estado actual.
- No admite clonación de voz; solo seis hablantes fijos.
- Entrenado con habla leída (SLR80, FLEURS) y un corpus pequeño; prosodia limitada y sin estilo conversacional.
- Los números deben escribirse con letras antes de la síntesis; las frases con dígitos se excluyeron del entrenamiento.
- El texto se procesa a nivel de carácter, por lo que las palabras en latín se pronuncian letra a letra.
- La licencia CC BY-SA 4.0 es share-alike y exige atribución; la porción MIG de los datos de entrenamiento no tiene licencia declarada, por lo que debe verificarse antes de cualquier uso comercial.
- Riesgo de sesgos y alucinaciones acústicas no evaluado en esta versión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amkyawdev/azero-vc-lite-v0.1
- Conjunto de datos: https://huggingface.co/datasets/amkyawdev/zero-vc-lite
