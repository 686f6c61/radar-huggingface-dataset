# fidpa/stimmwerk-qwen3-tts-1.7b-base-gguf

## Resumen

stimmwerk-qwen3-tts-1.7b-base-gguf es una conversión de pesos del modelo Qwen/Qwen3-TTS-12Hz-1.7B-Base, un sistema de síntesis de voz (text-to-speech) desarrollado originalmente por el equipo Qwen de Alibaba. Esta versión, publicada por el usuario fidpa, no introduce ningún reentrenamiento: se limita a reformatear los pesos originales para que funcionen con stimmwerk, una herramienta de escritorio para Windows 11, combinando llama.cpp con Vulkan para la GPU y ONNX Runtime para la CPU.

El paquete resuelve un problema de despliegue concreto: el modelo original está pensado para ejecutarse en entornos de servidor con PyTorch, mientras que esta conversión permite ejecutarlo en hardware de consumo bajo Windows, incluyendo tarjetas gráficas modestas. La arquitectura subyacente es la de Qwen3-TTS, un modelo de generación de audio con un componente "talker", un predictor de códigos y un decodificador neuronal, con soporte de clonación de voz mediante un codificador de hablante independiente.

La relevancia actual es acotada pero clara para el nicho hispanohablante interesado en TTS local: ofrece una vía práctica de ejecutar un modelo de 1.7B en una GPU de 4 GB con un rendimiento medido de 0,78 segundos de audio por segundo de cómputo. El modelo solo declara alemán como idioma soportado y su licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (talker + code predictor + decoder neuronal); conversión a GGUF/ONNX para stimmwerk |
| Parametros totales | 141.570.304 (según safetensors del repo); el nombre comercial indica 1.7B para el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_0 (talker y predictor), fp16 (decoder, encoder y speaker encoder), embeddings en .npy |
| Idiomas soportados | de (alemán) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (talker, predictor), ONNX (decoder, encoder, speaker encoder), NumPy .npy (embeddings), tokenizer.json |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-1.7B-Base es un sistema TTS de Qwen que opera a una tasa de 12 Hz, es decir, genera tokens de audio a 12 fotogramas por segundo. La arquitectura se descompone en varios módulos: un "talker" (el modelo autorregresivo principal que genera los tokens de audio), un "code predictor" que refina o predice los códigos acústicos, un decodificador neuronal que convierte los códigos en forma de onda y un codificador de hablante que permite la clonación de voz a partir de una muestra de referencia.

Esta conversión concreta no entrena nada nuevo: transforma los pesos originales con la herramienta Qwen3-TTS-GGUF (MIT), aplicando cuantización q8_0 al talker y al predictor y manteniendo el decoder y los encoders en fp16. El resultado se empaqueta para stimmwerk, que carga el talker y el predictor mediante llama.cpp con backend Vulkan y ejecuta el decoder con ONNX Runtime en CPU. El autor documenta el proceso completo, incluyendo las revisiones exactas del modelo base y del compilador de llama.cpp (b10621), lo que facilita la reproducibilidad.

## Capacidades

- Síntesis de voz a partir de texto en alemán, con salida de audio generada por el decodificador neuronal.
- Clonación de voz: incluye un speaker encoder (qwen3_tts_speaker_encoder.fp16.onnx) que permite condicionar la voz generada a partir de una muestra de referencia.
- Generación de audio por streaming: el decoder puede ejecutarse en un proceso separado y emitir audio de forma incremental.
- Ejecución local en Windows 11 con aceleración Vulkan en GPU y CPU para el decoder.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión; es un modelo exclusivamente TTS.
- Capacidad multilingüe limitada: solo se declara alemán.

## Casos de uso

- Síntesis de voz local en aplicaciones de escritorio Windows: stimmwerk carga estos archivos automáticamente y permite generar audio sin depender de servicios en la nube, lo que resulta adecuado para herramientas de accesibilidad o lectores de pantalla.
- Clonación de voz para doblaje o audiolibros en alemán: el speaker encoder incluido permite generar una voz consistente a partir de una muestra, útil para producir narraciones largas con una identidad vocal estable.
- Integración en pipelines de generación de contenido en alemán: el formato GGUF/ONNX y la licencia Apache 2.0 permiten incorporar el modelo a flujos de producción de pódcast o vídeos sin coste de licencia.
- Prototipado de asistentes de voz en hardware de consumo: con 1,97 GB de VRAM medidos en una Intel Arc A310, es viable desplegarlo en equipos modestos para pruebas de concepto de interfaces conversacionales.
- Investigación en TTS de bajo coste: al estar los pesos cuantizados y documentado el proceso de conversión, sirve como base para experimentos de cuantización, latencia y calidad en entornos con recursos limitados.
- Generación de audio para entornos sin conexión: al ejecutarse íntegramente en local, es apto para escenarios con requisitos de privacidad o sin acceso a internet, como kioscos o sistemas embebidos con Windows.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor sí reporta una medición de rendimiento en hardware concreto:

| Metrica | Valor |
|---|---|
| Hardware de prueba | Intel Arc A310 (4 GB), Windows 11 |
| Audio generado por segundo de computo | 0,78 s de audio / s de computo |
| VRAM utilizada | 1,97 GB |
| RAM utilizada | ~5,8 GB |
| Configuracion | Decoder en proceso separado con streaming |

## Requisitos de hardware

- VRAM estimada: 1,97 GB medidos en una Intel Arc A310 con el decoder en proceso separado; el talker y el predictor en q8_0 ocupan aproximadamente 1,5 GB adicionales de pesos, por lo que se recomienda un mínimo de 4 GB de VRAM.
- RAM: alrededor de 5,8 GB medidos en la configuración de referencia.
- GPU recomendadas: cualquier GPU compatible con Vulkan con al menos 4 GB de VRAM; el autor solo ha verificado la Intel Arc A310, y las tarjetas más potentes están sin probar.
- Cabe en GPU de consumo: sí, en tarjetas de gama de entrada con 4 GB o más (Arc A310 verificado; otras sin verificar).
- Opciones de despliegue: stimmwerk (herramienta del autor) sobre llama.cpp b10621 con backend Vulkan y ONNX Runtime; no se documenta soporte para vLLM, Ollama o TGI.
- Latencia y throughput: 0,78 segundos de audio por segundo de cómputo en la Arc A310; no se dispone de datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| stimmwerk-qwen3-tts-1.7b-base-gguf | 141,6 M (safetensors); nombre comercial 1.7B | no disponible | de | Apache 2.0 | GGUF + ONNX | Conversión para stimmwerk en Windows; clonación de voz |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | 1.7B (modelo base) | no disponible | no disponible en esta ficha | Apache 2.0 | safetensors | Original en PyTorch; requiere entorno de servidor |
| Alternativas TTS open source (p. ej. Coqui XTTS, Piper) | no disponible | no disponible | multiidioma / variable | variable | variable | No se dispone de datos verificados en la información proporcionada |

No se dispone de datos de benchmarks comparativos en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y formato de despliegue.

## Limitaciones y advertencias

- Solo soporta alemán según la model card; no se declara castellano ni otros idiomas.
- Es una conversión de pesos, no un modelo reentrenado: hereda los sesgos y limitaciones del Qwen3-TTS original, que no se documentan en esta ficha.
- La cuantización q8_0 introduce errores de redondeo que pueden afectar ligeramente a la calidad del audio respecto al original en fp16.
- El paquete está atado a una versión concreta de llama.cpp (b10621) y a stimmwerk; no es un GGUF estándar cargable directamente en llama.cpp, Ollama o vLLM.
- Solo se ha verificado en una Intel Arc A310 bajo Windows 11; el rendimiento en otras GPU y sistemas operativos es desconocido.
- Riesgo de alucinación acústica y artefactos en la voz generada, especialmente con textos largos o fuera de dominio; no se documentan evaluaciones de calidad subjetiva (MOS).
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe conservar el aviso de cambios (NOTICE) y la atribución al modelo original.
- El repositorio tiene pocas descargas (403) y ningún "like", lo que sugiere una validación comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fidpa/stimmwerk-qwen3-tts-1.7b-base-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Herramienta de conversión Qwen3-TTS-GGUF: https://github.com/HaujetZhao/Qwen3-TTS-GGUF
- Herramienta stimmwerk: https://github.com/fidpa/stimmwerk
