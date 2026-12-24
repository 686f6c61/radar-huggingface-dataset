# AILogDev/Irodori-TTS-v5-Small-PDD-CoreML

## Resumen
Irodori-TTS-v5-Small-PDD-CoreML es un port comunitario a Core ML del modelo de sintesis de voz Irodori TTS v5 Small, publicado por AILogDev. Combina un modelo de dos pasos destilado de DeNA (Irodori-TTS-v5-Small-PDD-2step) con un decodificador ligero Semantic DACVAE w384 y el modelo base Aratako/Irodori-TTS-v5-Small-MF, todo convertido al formato de Apple para ejecucion local.

El modelo resuelve la sintesis de voz en japones a 48 kHz de forma completamente offline en iPhone (iOS 18 o superior) y en Mac con Apple Silicon (macOS 15 o superior). Su relevancia actual reside en que demuestra que una arquitectura TTS de dos pasos destilada puede ejecutarse en hardware movil con una velocidad muy superior a la real: RTF de aproximadamente 0.018 en iPhone 17 Pro, con un consumo de memoria pico alrededor de 757 MiB.

El paquete PDD2 ocupa aproximadamente 1,46 GB de forma autonoma, o unos 940 MB adicionales si la aplicacion reutiliza ficheros compartidos con la variante Small MF INT8. La distribucion se realiza como modelo Core ML listo para Xcode y Swift Package, con una aplicacion de ejemplo en la que se selecciona referencias de voz, instrucciones de estilo, etiquetas y semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS de dos pasos destilado ("PDD2") con decodificador Semantic DACVAE, convertido a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de sintesis texto a voz, no de lenguaje de contexto largo) |
| Tipos de cuantizacion | INT8 en pesos seleccionados; decodificador en FP16 |
| Idiomas soportados | japones (ja) |
| Licencia | mit-and-apache-2.0 (license: other) |
| Formato de pesos | Core ML (repo de 1,4 GB; carpeta pdd2 de aproximadamente 1,46 GB) |
| Frecuencia de muestreo | 48 kHz |
| Plataformas soportadas | iOS 18 o superior, macOS 15 o superior en Apple Silicon |

## Arquitectura y entrenamiento
El modelo sigue la familia Irodori TTS v5 Small de DeNA: un esquema de sintesis texto a voz de dos pasos (PDD2), es decir, un modelo en dos etapas destilado, acoplado a un decodificador semantico DACVAE en version w384 reducida (dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder). El modelo base del linaje comunitario es Aratako/Irodori-TTS-v5-Small-MF, y el autor del port enumera tambien dena-ai/Irodori-TTS-v5-Small-PDD-2step como modelo base del paquete final.

La conversion a Core ML aplica compresion INT8 en una parte seleccionada de los pesos y mantiene el decodificador de forma de onda en FP16. El autor no publica en la informacion disponible numero de parametros, tokens de entrenamiento ni composicion del dataset; se trata de un port de inferencia, no de un entrenamiento nuevo. La innovacion practica es la propia destilacion a dos pasos, que permite ejecutar en dispositivo (on-device) sin GPU dedicada, con un factor de tiempo real (RTF) muy por debajo de 1.

## Capacidades
- Sintesis de voz en japones a 48 kHz totalmente offline en dispositivos Apple.
- Control de estilo y prosodia mediante instrucciones de voz y etiquetas, segun la interfaz de la app de ejemplo.
- Clonacion de voz condicionada por audio de referencia (referencia de hablante), con la semilla configurable para reproducibilidad.
- Funcionamiento en dos modos de habla documentados en las mediciones del autor: lectura normal y susurro.
- Integracion nativa en Swift Package (producto `IrodoriTTSV5`) mediante `store.install(.pdd2)`.
- No es un modelo de lenguaje: no tiene context window, tool calling ni razonamiento multi-paso.

## Casos de uso
- Lectura de texto japones en aplicaciones iOS: el modelo sintetiza parrafos completos en dispositivo con RTF inferior a 0.02, adecuado para lectura de articulos o subtitulos sin conexion.
- Asistentes y notas de voz sin conexion: al ejecutarse integramente en el dispositivo, permite sonorizar informacion sensible sin enviar texto ni audio a servidores.
- Accesibilidad: reproduccion de contenido escrito en japones para usuarios con discapacidad visual o lectora, con la ventaja de no depender de servicios en la nube.
- Contenido locutado para video y podcast: la clonacion de voz con referencia y semilla fija permite mantener consistencia de voz entre segmentos.
- Prototipado de interfaces de voz en macOS Apple Silicon: la aplicacion de ejemplo en Xcode permite evaluar estilos, etiquetas y susurro antes de integrarlos en produccion.
- Aplicaciones educativas de idioma: generacion de audios de ejemplo en japones con distintas inflexiones y estilos para ejercicios de escucha.
- Pruebas de evaluacion de calidad (QA) de pipelines TTS propios: la destilacion a dos pasos sirve como referencia para comparar latencias y fidelidad frente a modelos mayores.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| RTF de sintesis (lectura normal) | 0,0181 | iPhone 17 Pro, modo avion, bajo consumo de memoria activado, preload previo, audio de 12,84 s, sintesis de 232 ms, semilla 11 |
| RTF de sintesis (susurro) | 0,0164 | iPhone 17 Pro, mismas condiciones, audio de 6,40 s, sintesis de 105 ms |
| RAM pico | 757-760 MiB | Aplicacion completa medida en iPhone 17 Pro |
| Tamano del modelo (PDD2) | aproximadamente 1,46 GB | Descarga independiente; unos 940 MB si se reutilizan ficheros de Small MF INT8 |

El autor indica que las cifras son de una ejecucion cada una, que excluyen preload y reproduccion, y que las frases cortas pueden superar un RTF de 0,02. Se citan mediciones adicionales en M2 MacBook Air en el README del repositorio Corvelis/irodori-tts-coreml, aunque sus valores no aparecen en la informacion proporcionada.

## Requisitos de hardware
- Dispositivos: iPhone con iOS 18 o superior y Mac con Apple Silicon (macOS 15 o superior).
- Almacenamiento: aproximadamente 1,46 GB para el paquete PDD2 o alrededor de 940 MB si la app reutiliza ficheros compartidos con Small MF INT8; se requiere espacio adicional durante la primera preparacion y la carpeta debe ser escribible.
- Memoria: aproximadamente 757-760 MiB de RAM pico en la aplicacion de ejemplo (valor de toda la app).
- GPU dedicadas (NVIDIA, AMD) no aplican: es un modelo Core ML exclusivo de Apple.
- Despliegue: via Xcode, Swift Package (`IrodoriTTSV5`) o la aplicacion de ejemplo `IrodoriV5Trial`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los valores del autor para iPhone 17 Pro muestran una sintesis entre 20 y 60 veces mas rapida que el tiempo real; no hay mediciones de throughput documentadas para Mac.

## Comparativa con modelos similares
No se han publicado comparativas en la informacion disponible con otros modelos TTS en japon con formato Core ML. Se puede situar dentro de la familia Irodori TTS v5:

| Modelo | Tamano | Idiomas | Licencia | Formato |
|---|---|---|---|---|
| Irodori-TTS-v5-Small-PDD-CoreML (este) | aprox. 1,46 GB | japones | mit-and-apache-2.0 | Core ML |
| dena-ai/Irodori-TTS-v5-Small-PDD-2step | no disponible | japones | no disponible | no disponible en esta informacion |
| dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder | no disponible | japones | no disponible | no disponible |
| Aratako/Irodori-TTS-v5-Small-MF | no disponible | japones | no disponible | no disponible |

## Limitaciones y advertencias
- El modelo solo sintetiza japones; no hay soporte documentado para castellano u otros idiomas.
- Es un port de inferencia con pesos INT8 parciales; la fidelidad de la voz puede ser inferior a la del modelo base PDD2 sin cuantizar y a las versiones de mayor tamano.
- La clonacion de voz exige permiso de uso de las grabaciones y consentimiento explicito del hablante; el autor prohibe expresamente la suplantacion sin consentimiento, el engano a oyentes y la difusion de desinformacion.
- La licencia es "other" con nombre mit-and-apache-2.0; conviene revisar el NOTICE y la carpeta LICENSES para las obligaciones de atribucion de cada componente (Modelo DeNA, decodificador DACVAE y modelo base de Aratako).
- La carpeta del modelo debe ubicarse en una ruta escribible porque se restauran pesos compartidos; en iOS debe copiarse a "Este iPhone > Irodori V5".
- Las mediciones de RTF corresponden a una sola ejecucion en iPhone 17 Pro; en dispositivos mas antiguos o con frases cortas la latencia relativa aumenta.
- No se publican datos de numero de parametros, conjunto de entrenamiento ni benchmarks perceptuales (MOS), por lo que no se puede comparar su calidad de voz con rigor frente a otros TTS.
- Toda la infraestructura es Apple-exclusiva: no se ofrece soporte para servidores Linux o GPUs NVIDIA en esta entrega.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/AILogDev/Irodori-TTS-v5-Small-PDD-CoreML
- Carpeta pdd2: https://huggingface.co/AILogDev/Irodori-TTS-v5-Small-PDD-CoreML/tree/v0.1.0/pdd2
- Procedencia y conversion: https://huggingface.co/AILogDev/Irodori-TTS-v5-Small-PDD-CoreML/blob/v0.1.0/provenance.json
- Aviso de copyright: https://huggingface.co/AILogDev/Irodori-TTS-v5-Small-PDD-CoreML/blob/v0.1.0/NOTICE
- Licencias de componentes: https://huggingface.co/AILogDev/Irodori-TTS-v5-Small-PDD-CoreML/tree/v0.1.0/LICENSES
- Repositorio del port Core ML: https://github.com/Corvelis/irodori-tts-coreml
- Release v0.4.1 (codigo y app de ejemplo): https://github.com/Corvelis/irodori-tts-coreml/releases/tag/v0.4.1
- Documentacion V5 (japones): https://github.com/Corvelis/irodori-tts-coreml/blob/v0.4.1/docs/V5.md
- Documentacion V5 (ingles): https://github.com/Corvelis/irodori-tts-coreml/blob/v0.4.1/docs/V5.en.md
- Modelo base DeNA PDD2: https://huggingface.co/dena-ai/Irodori-TTS-v5-Small-PDD-2step
- Decodificador DACVAE destilado: https://huggingface.co/dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder
- Modelo base Aratako Small MF: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF
