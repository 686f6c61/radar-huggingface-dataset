# DSADKH/PISETH-SREYMOM-TTS

## Resumen

PISETH-SREYMOM-TTS es un modelo de sintesis de voz (text-to-speech) en jemer (khmer) desarrollado por el usuario DSADKH y publicado en Hugging Face. Se trata de un unico modelo Coqui VITS con dos identificadores de hablante integrados: `piseth` (voz masculina) y `sreymom` (voz femenina), que tambien responden a los alias `km-KH-PisethNeural` y `km-KH-SreymomNeural`. El modelo genera audio mono a 22.050 Hz y esta pensado para inferencia completamente offline, sin dependencia de servicios en la nube.

El repositorio (0,2 GB) incluye no solo los pesos (`model.pth`), la configuracion (`config.json`) y metadatos (`info.json`), sino tambien un motor de integracion en Python (`tts_local.py`) y un normalizador de texto jemer (`khnorm.py`), junto con un `manifest.json` con sumas SHA-256. La relevancia practica radica en que cubre un nicho poco atendido: TTS de calidad razonable para jemer sin conexion, con una API asincrona que soporta batching en GPU y encolado de peticiones concurrentes.

Es importante senalar que el modelo fue entrenado con voz sintetica procedente de las voces de Microsoft Edge TTS Piseth y Sreymom, y que el propio autor declara que no se concede licencia de redistribucion ni derechos sobre esas voces, lo que condiciona seriamente su uso comercial y su publicacion publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Coqui TTS), modelo generativo end-to-end con dos hablantes |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | jemer (km) |
| Licencia | apache-2.0 (con aviso de derechos sobre las voces de origen) |
| Formato de pesos | PyTorch (`model.pth`), acompanado de `config.json` e `info.json` |
| Frecuencia de muestreo | 22.050 Hz, mono |
| Voces | `piseth` / `km-KH-PisethNeural` y `sreymom` / `km-KH-SreymomNeural` |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS implementada en Coqui TTS, un esquema generativo end-to-end que combina un codificador de texto, un modulo de alineamiento por duracion y un decodificador neuronal de audio, con un discriminador adversarial durante el entrenamiento. Al tratarse de un modelo multi-hablante, incorpora un identificador de hablante que condiciona la generacion para producir una de las dos voces disponibles.

No se han publicado en la informacion disponible datos sobre el numero de tokens o horas de audio empleados en el entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO (poco habituales en TTS). Lo que si se indica es que el entrenamiento utilizo voz sintetica generada con las voces Piseth y Sreymom de Microsoft Edge TTS, y que el archivo exportado contiene unicamente el modelo de inferencia, sin clips de entrenamiento ni estado del optimizador. El motor incluido (`tts_local.py`) implementa batching automatico en GPU (hasta 8 lineas por defecto, con reduccion dinamica ante errores de memoria CUDA) y encolado de peticiones concurrentes mediante `synth_async`.

## Capacidades

- Sintesis de voz offline en jemer para dos voces distintas (masculina y femenina).
- Generacion de audio mono a 22.050 Hz en formato WAV nativo y MP3 (este ultimo requiere `ffmpeg`).
- Control de prosodia basico: parametros de velocidad (`rate`), tono (`pitch`) y volumen (`volume`), tanto en formato porcentual como numerico.
- Normalizacion de digitos y simbolos numericos jemeres a palabras habladas mediante `khnorm.py`.
- Deteccion de texto no pronunciable: lanza la excepcion `NoSpeakableText` cuando una linea no contiene letras jemeres, permitiendo al sistema anfitrion derivarla a otro motor.
- API asincrona (`synth_async`) con encolado y batching en GPU; API sincrona (`synth`) para codigo bloqueante.
- Devolucion de la duracion del audio generado, util para sincronizacion en tareas de doblaje.
- Compatibilidad de identificadores de voz con los de Edge TTS, lo que facilita adaptadores en selectores de motor existentes.

## Casos de uso

- Doblaje y locucion de video en jemer: el motor devuelve la duracion del audio generado junto con la ruta del archivo, lo que permite ajustar lineas a una linea de tiempo en aplicaciones de dubbing; los controles de `rate` y `pitch` ayudan a encajar la locucion en la duracion objetivo.
- Lectura de contenido en aplicaciones moviles o de escritorio sin conexion: al ser un modelo offline de 0,2 GB, puede empaquetarse dentro de la aplicacion y sintetizar texto jemer sin depender de APIs externas ni de conectividad.
- Accesibilidad para personas con discapacidad visual: integracion en lectores de pantalla o asistentes que conviertan notificaciones, mensajes y documentos en jemer a audio, con dos voces para alternar segun el contexto.
- Atencion al cliente automatizada en jemer: el encolado de peticiones concurrentes y el batching en GPU permiten atender varias conversaciones simultaneas generando respuestas habladas a partir de texto.
- Generacion de audiolibros y narracion de articulos: la alternancia entre voz masculina y femenina permite asignar voces a narrador y dialogos, y el procesamiento por lotes acelera la sintesis de capitulos completos.
- Sistemas de anuncios y megafonia local: sintetizar avisos dinamicos (numeros de turno, horarios, importes) aprovechando la normalizacion automatica de digitos jemeres a palabras.
- Prototipado de interfaces conversacionales en jemer: usar el motor como capa TTS de un asistente de voz que combine ASR y un LLM, con la ventaja de no requerir conexion a servicios de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,2 GB y el motor reduce automaticamente el tamano de lote ante errores de memoria CUDA, lo que sugiere un consumo moderado compatible con GPU de gama media.
- GPU recomendadas: no se especifican modelos concretos; la documentacion menciona un escenario con una RTX 2070 compartida con Whisper y Demucs, recomendando empezar con `max_batch=4` y subir a 8 si queda memoria libre.
- Compatibilidad con GPU de consumo: si, el autor cita explicitamente la RTX 2070 como ejemplo de uso real; tambien funciona en CPU (con lote 1 e inferencia serial).
- Opciones de despliegue: motor propio incluido (`tts_local.py` con `LocalTTS`), sobre PyTorch y torchaudio; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS de este tipo). Requiere Python 3.11 (version probada), `ffmpeg` para MP3 y cambios de tono/volumen, y `torchcodec` si se usa PyTorch 2.9 o superior.
- Latencia y throughput estimados: no disponible; el batching en GPU admite hasta 8 lineas por defecto, pero no se publican cifras de latencia ni de audio generado por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Voces | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PISETH-SREYMOM-TTS | VITS (Coqui), offline | Jemer | 2 | apache-2.0 con aviso de derechos sobre voces de origen | Hugging Face (47 descargas) |
| Microsoft Edge TTS (voces Piseth y Sreymom) | Servicio en la nube | Jemer | 2 | Terminos de Microsoft | Servicio online, no offline |
| Modelos VITS multilingues de Coqui TTS | VITS, offline | Multiples | Variable | MPL-2.0 / segun modelo | Repositorios publicos de Coqui |

La comparativa detallada con alternativas de la misma categoria (TTS en jemer) no esta disponible en la informacion proporcionada. El punto diferencial mas claro frente a Edge TTS es la capacidad de funcionar sin conexion y de integrarse en pipelines propios; el punto debil es que las voces derivan precisamente de Edge TTS, lo que traslada las restricciones de derechos de Microsoft al uso del modelo.

## Limitaciones y advertencias

- Restriccion de derechos sobre las voces: el modelo se entreno con voz sintetica de Microsoft Edge TTS (Piseth y Sreymom); el autor declara que el repositorio no concede derechos sobre esas voces ni autoriza a distribuir una imitacion, y recomienda revisar los terminos de Microsoft antes de publicar el repositorio o usarlo comercialmente. Aunque la etiqueta de licencia indica apache-2.0, el propio aviso del autor matiza que no se afirma licencia de redistribucion.
- Solo jemer: el texto en alfabeto latino no se pronuncia; `khnorm.py` elimina caracteres no soportados y las lineas sin letras jemeres lanzan `NoSpeakableText`.
- Modelo basado en grafemas: ortografias inusuales, nombres propios y palabras raras pueden requerir transcripcion fonetica manual en jemer para pronunciarse correctamente.
- Calidad dependiente de los datos y pasos de entrenamiento: el autor advierte que la calidad del audio depende del dataset y del numero de pasos, sin aportar metricas objetivas.
- Riesgo de alucinacion en el sentido de pronunciacion incorrecta o entonacion atipica en texto ambiguo; no hay evaluacion publicada de inteligibilidad ni de naturalidad.
- Sin datos de sesgo: no se ha publicado informacion sobre sesgos de las voces ni sobre la representatividad del dataset de entrenamiento.
- Integracion manual: el paquete no se instala ni parchea automaticamente en aplicaciones existentes; requiere un adaptador que llame a `synth_async` y no debe extraerse sobre el directorio fuente de la aplicacion.
- Dependencias sensibles: no fija versiones de PyTorch/torchaudio a proposito, y el autor advierte de no reemplazar el build de PyTorch de una aplicacion en funcionamiento sin comprobar otros modelos; recomienda un entorno virtual separado.
- Compatibilidad verificada solo en el entorno de exportacion: el empaquetador `EXPORT.bat` prueba el modelo en CPU, pero no garantiza compatibilidad con el build de PyTorch de cualquier aplicacion anfitriona.
- Repositorio con muy poca traccion (47 descargas, 0 likes) y sin benchmarks publicados: no hay evidencia externa de calidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/DSADKH/PISETH-SREYMOM-TTS
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
