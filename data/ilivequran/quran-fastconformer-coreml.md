# ilivequran/quran-fastconformer-coreml

## Resumen

Quran FastConformer for Core ML es la version convertida a Core ML del modelo de reconocimiento de voz `mrmuminov/quran-fastconformer-ctc-ar`, desarrollado por el proyecto I Live Quran para su aplicacion de iPhone. El modelo realiza reconocimiento de voz en arabe especializado en recitacion del Coran, siguiendo la recitacion del usuario en tiempo real directamente en el dispositivo, de modo que el audio nunca sale del telefono. La tarea es de tipo CTC (Connectionist Temporal Classification) sobre caracteres, con salida de log-probabilidades por letra cada 40 ms a partir de caracteristicas log-mel de 80 bandas cada 10 ms.

La arquitectura subyacente es FastConformer, una variante de Conformer optimizada para eficiencia de computo en reconocimiento de voz, derivada a su vez del modelo FastConformer en arabe de NVIDIA. La conversion se ha realizado con coremltools a partir de los pesos publicados en safetensors, trazando una ventana fija de 6 segundos (80 x 601 caracteristicas mas su longitud), con matematicas de 32 bits y pesos cuantizados a 8 bits. El modelo se distribuye bajo licencia CC-BY-4.0 y ocupa aproximadamente 0,1 GB en el repositorio.

Su relevancia radica en que demuestra un flujo completo de despliegue en produccion de un modelo ASR especializado en un dominio muy concreto (recitacion coranica) sobre hardware movil de Apple, con privacidad por diseno al ejecutarse integramente en el dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con cabeza CTC (derivada de NVIDIA Arabic FastConformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Ventana fija de 6 segundos (80 x 601 caracteristicas log-mel) |
| Tipos de cuantizacion | Pesos cuantizados a 8 bits; matematicas de 32 bits |
| Idiomas soportados | Arabe (recitacion coranica) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Core ML (convertido desde safetensors con coremltools) |

## Arquitectura y entrenamiento

El modelo es una red FastConformer con salida CTC, heredada del modelo base `mrmuminov/quran-fastconformer-ctc-ar`, que a su vez procede del FastConformer en arabe de NVIDIA. La entrada son 80 caracteristicas log-mel por cada 10 ms de audio, y la salida son log-probabilidades por letra cada 40 ms, con un vocabulario de 151 simbolos tomado del `vocab.json` del modelo fuente (con el simbolo blank al final). La ventana de inferencia es fija de 6 segundos: la entrada `features` tiene forma [1, 80, 601] y `lengths` [1], y las salidas son `log_probs` [1, 151, 63] y `out_lengths` [1].

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO, ya que el modelo es un ASR y no un modelo generativo de lenguaje. La innovacion tecnica destacable es la conversion a Core ML con cuantizacion a 8 bits de los pesos, validada contra el modelo PyTorch original en 19 ventanas de una recitacion publica: la coincidencia de la letra top por frame es de 0,9647 y el numero de ediciones de letras es de 41, frente a 54 del archivo ONNX int8 del propio modelo fuente. Esta comparacion indica que la cuantizacion Core ML conserva e incluso mejora ligeramente la fidelidad respecto a la version ONNX ent8 del autor original.

## Capacidades

- Reconocimiento de voz en arabe especializado en recitacion del Coran, con salida a nivel de letra mediante CTC.
- Seguimiento de la recitacion en tiempo real sobre ventanas de 6 segundos.
- Ejecucion completamente en dispositivo (on-device) en iPhone mediante Core ML, sin envio de audio a servidores.
- Inferencia con pesos cuantizados a 8 bits y matematicas de 32 bits, optimizada para hardware Apple.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo ASR puro.
- No dispone de capacidades multilingues: solo arabe.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Seguimiento de recitacion coranica en aplicaciones moviles: el modelo recibe ventanas de 6 segundos de audio log-mel y devuelve log-probabilidades por letra, permitiendo a la app alinear la recitacion del usuario con el texto esperado y detectar errores o pausas en tiempo real.
- Correccion de tartamudeos y omisiones en la recitacion: al comparar la secuencia de letras emitida por el decodificador CTC con el texto canonico, la aplicacion puede senalar letras omitidas o mal pronunciadas y ofrecer retroalimentacion inmediata.
- Modo sin conexion y privacidad por diseno: al ejecutarse integramente en el dispositivo con Core ML, el audio no abandona el telefono, lo que resulta adecuado para contextos religiosos donde la privacidad del usuario es critica.
- Aplicaciones educativas de memorizacion (hifz): el modelo permite verificar la memorizacion de versiculos sin necesidad de conexion a internet ni de servicios en la nube.
- Transcripcion de recitaciones grabadas en dispositivos Apple: las ventanas de 6 segundos pueden encadenarse para transcribir grabaciones completas de sesiones de recitacion.
- Integracion en apps de audio para iOS mediante el framework Core ML: el modelo se carga como un archivo Core ML y se invoca con el runtime nativo de Apple, sin dependencias de Python ni de servidores externos.
- Evaluacion comparativa de calidad de recitacion: la salida de log-probabilidades por frame puede agregarse para puntuar la confianza del reconocimiento a lo largo de un versiculo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (WER, CER, MMLU, etc.) en la informacion disponible. El unico dato de rendimiento proporcionado es la comparacion cualitativa contra el modelo PyTorch fuente en 19 ventanas de una recitacion publica:

| Metrica | Valor |
|---|---|
| Coincidencia de letra top por frame (Core ML vs PyTorch) | 0,9647 |
| Ediciones de letras (Core ML) | 41 |
| Ediciones de letras (ONNX int8 del modelo fuente) | 54 |

## Requisitos de hardware

- El modelo esta disenado para ejecutarse en dispositivos Apple compatibles con Core ML (iPhone y iPad con Neural Engine o GPU Apple).
- El repositorio ocupa aproximadamente 0,1 GB, lo que sugiere un modelo compacto con pesos cuantizados a 8 bits.
- No se dispone de datos sobre VRAM, latencia o throughput medidos en hardware concreto.
- La conversion se ha realizado con coremltools, por lo que el despliegue se realiza mediante el runtime Core ML de Apple, no mediante vLLM, llama.cpp, Ollama ni TGI.
- No se dispone de informacion sobre requisitos de memoria en GPU de escritorio ni sobre compatibilidad con CUDA.

## Comparativa con modelos similares

| Modelo | Tarea | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ilivequran/quran-fastconformer-coreml | ASR CTC en arabe (recitacion coranica) | Arabe | CC-BY-4.0 | Core ML | Hugging Face |
| mrmuminov/quran-fastconformer-ctc-ar | ASR CTC en arabe (recitacion coranica) | Arabe | CC-BY-4.0 | safetensors, ONNX | Hugging Face |
| NVIDIA FastConformer Arabic | ASR en arabe | Arabe | CC-BY-4.0 | safetensors, ONNX | Hugging Face / NGC |

Los tres modelos comparten la misma familia arquitectonica (FastConformer CTC) y licencia CC-BY-4.0. La diferencia principal es el formato de despliegue: el modelo de esta ficha esta optimizado para Core ML en dispositivos Apple, mientras que los otros dos se distribuyen en formatos orientados a servidor y Python. No se dispone de datos de benchmarks comparativos entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo ASR puro: no genera texto libre, no razona y no soporta tool calling ni agentes.
- Solo soporta arabe y esta especializado en recitacion coranica; su rendimiento fuera de ese dominio no esta documentado.
- La ventana de inferencia es fija de 6 segundos, lo que implica que las recitaciones mas largas deben segmentarse y encadenarse externamente.
- La cuantizacion a 8 bits introduce una perdida de precision frente al modelo PyTorch original (0,9647 de coincidencia por frame), aceptable para el caso de uso pero no identica al modelo fuente.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni comportamiento con acentos o dialectos arabes no estandar.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es necesario conservar la atribucion al autor original y al modelo base.
- El modelo depende del runtime Core ML de Apple, por lo que no es portable a otras plataformas sin reconversion.
- No se dispone de informacion sobre el proceso de entrenamiento, el dataset ni las metricas de evaluacion del modelo fuente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ilivequran/quran-fastconformer-coreml
- Modelo base: https://huggingface.co/mrmuminov/quran-fastconformer-ctc-ar
- Modelo original de NVIDIA (FastConformer arabigo): no disponible en la informacion proporcionada
- Paper de FastConformer: no disponible en la informacion proporcionada
- Repositorio de coremltools: no disponible en la informacion proporcionada
