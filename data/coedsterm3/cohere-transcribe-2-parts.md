# coedsterm3/cohere-transcribe-2-parts

## Resumen

`coedsterm3/cohere-transcribe-2-parts` es una redistribución en partes del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 de Cohere Labs, derivada a su vez de la conversión ONNX publicada por el usuario ryusei-46. No es un modelo entrenado desde cero: es un empaquetado orientado al consumo en navegador, pensado para el plugin de Obsidian "Offline Dictation", que descarga estos ficheros cuando el usuario elige el modelo de voz más grande de los dos disponibles.

El cambio principal respecto al ONNX original es la reformateo del decodificador: `full_decoder_int8.onnx` almacena los pesos de `decoder_q4.onnx` en 8 bits (y 32 bits para las 8 capas `down_proj`), lo que según el autor ejecuta unas 5 veces más rápido en navegador. El encoder (`full_encoder_q4.onnx`) se mantiene sin cambios. Cada fichero se trocea en partes de 8 MiB comprimidas con gzip, reduciendo la descarga de 1,5 GB a 1,2 GB y permitiendo reanudar descargas interrumpidas.

Su relevancia es práctica: ofrece una vía de despliegue de transcripción local en cliente (navegador/Electron) sin servidor, con licencia Apache 2.0 y sin dependencias de infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para reconocimiento automático del habla (derivada de Cohere Transcribe 2.0; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 para el encoder (`full_encoder_q4.onnx`); INT8 para el decodificador con 8 capas `down_proj` en 32 bits (`full_decoder_int8.onnx`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, troceado en ficheros de 8 MiB comprimidos con gzip (151 partes de encoder, 34 de decoder) |

## Arquitectura y entrenamiento

El modelo subyacente es Cohere Transcribe 2.0 de Cohere Labs, un sistema de reconocimiento automático del habla con arquitectura encoder-decoder. Esta ficha no redistribuye el entrenamiento original ni documenta el número de tokens, la composición del dataset ni si hubo ajuste con RLHF o DPO; esos datos corresponden a la model card de CohereLabs/cohere-transcribe-2.0, no a esta derivada.

La innovación técnica de esta versión es de despliegue, no de modelado: el decodificador se reempaqueta en INT8 con `down_proj` en FP32 para acelerar la inferencia en navegador (aproximadamente 5x según el autor), y los pesos se separan del grafo, que vive en el plugin como `assets/full_decoder_int8.index.gz`. El troceado en partes gzip de 8 MiB permite descargas reanudables en conexiones pobres. El proceso de reconstrucción es reproducible con los comandos `gzip -dc` incluidos en la model card.

## Capacidades

- Transcripción de voz a texto (pipeline `automatic-speech-recognition`).
- Ejecución local en navegador mediante ONNX Runtime, sin envío de audio a servidores.
- Inferencia offline en el plugin Offline Dictation de Obsidian.
- Descarga reanudable por partes para conexiones inestables.
- Cuantización mixta (Q4 en encoder, INT8/FP32 en decoder) para reducir huella y latencia.
- No se documentan capacidades de traducción, diarización, timestamps, tool calling ni agentes.

## Casos de uso

- Dictado offline en Obsidian: el plugin Offline Dictation descarga estas partes y transcribe notas de voz localmente, sin conexión ni servicios en la nube, lo que encaja con flujos de trabajo con datos sensibles.
- Aplicaciones web de transcripción en cliente: al ser ONNX, puede integrarse en una PWA o extensión de navegador que ejecute el modelo con ONNX Runtime Web y evite costes de backend.
- Herramientas de accesibilidad: subtitulado o dictado en tiempo casi real para usuarios con dificultades motoras, ejecutándose en el propio dispositivo.
- Procesamiento de audio confidencial (sanitario, legal, periodístico): al no salir el audio del equipo, cumple requisitos de privacidad que descartan APIs en la nube.
- Entornos con conectividad limitada: el troceado en partes de 8 MiB con gzip y reanudación permite desplegar el modelo en redes lentas o intermitentes.
- Integración en pipelines de escritorio Electron: el decodificador INT8 acelera la inferencia en el proceso renderer sin requerir GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento aportado por el autor es cualitativo y relativo: el decodificador INT8 "runs about 5 times faster in a browser" frente a la versión Q4 original. No hay cifras de WER, latencia en milisegundos ni throughput.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; el paquete comprimido ocupa 1,2 GB y el modelo descomprimido aproximadamente 1,5 GB, por lo que se necesita al menos esa cantidad de memoria más el overhead de ONNX Runtime.
- GPU recomendadas: no disponible. El objetivo declarado es ejecución en navegador, típicamente sobre CPU o aceleración WebGPU/WASM.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 2 GB o más de VRAM, aunque no hay requisitos publicados.
- Opciones de despliegue: ONNX Runtime (Web, WASM, WebGPU), plugin Offline Dictation de Obsidian; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo la mejora relativa de ~5x del decodificador INT8 frente al Q4.

## Comparativa con modelos similares

| Modelo | Formato | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|
| coedsterm3/cohere-transcribe-2-parts | ONNX troceado + gzip | Q4 encoder, INT8 decoder | Apache 2.0 | Navegador / plugin Obsidian |
| ryusei-46/cohere-transcribe-2-ONNX | ONNX | Q4 | Apache 2.0 (heredada) | ONNX genérico |
| CohereLabs/cohere-transcribe-2.0 | Pesos originales (no disponible el detalle) | no disponible | Apache 2.0 | Modelo base de Cohere Labs |

Los tres comparten arquitectura y licencia; la diferencia es el empaquetado y la optimización del decodificador para inferencia en navegador. No se dispone de comparativas de rendimiento (WER, latencia) entre ellos.

## Limitaciones y advertencias

- Es una derivada de terceros, no un modelo oficial de Cohere Labs; la calidad y el soporte dependen del autor del reempaquetado.
- El grafo del decodificador no está en este repositorio: vive en el plugin como `assets/full_decoder_int8.index.gz`, por lo que los ficheros no son autosuficientes fuera de ese contexto.
- Los idiomas soportados no están documentados en esta ficha; hay que consultar la model card del modelo base.
- No hay benchmarks publicados que permitan estimar la degradación de precisión introducida por la cuantización INT8/Q4.
- El troceado en 151 + 34 partes exige un paso de reconstrucción con `gzip -dc` antes de usar los ONNX.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; aplican los del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del plugin que consume los ficheros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/coedsterm3/cohere-transcribe-2-parts
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Conversión ONNX de referencia: https://huggingface.co/ryusei-46/cohere-transcribe-2-ONNX
- Plugin consumidor: https://github.com/scriptgenerator64/offline-dictation
