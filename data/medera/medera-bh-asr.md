# Medera/medera-bh-asr

## Resumen

Medera BH-ASR es un motor de reconocimiento automatico del habla (ASR) desarrollado por Medera, disenado especificamente para conversaciones clinicas y de salud conductual en ingles y arabe. A diferencia de un ASR generico, el sistema convierte una grabacion de una conversacion clinica en una transcripcion atribuida por hablante, verificada contra un reconocedor independiente y acompanada de alertas bilingues de lenguaje de seguridad para revision por parte de un clinico. La deteccion de idioma por tramo, los hablantes y los roles (clinico frente a paciente) se realizan de forma automatica, sin declaracion previa.

El motor se distribuye en dos perfiles, `medera-bh-asr-pro` y `medera-bh-asr-lite`, ejecutados a traves de sherpa-onnx sobre CPU, con 23 archivos de modelo fijados por SHA-256 y salida en JSON versionado. El repositorio de Hugging Face (6,4 GB) contiene la model card, el manifiesto de los archivos abiertos que ejecuta el motor (`config/bhasr.yaml`), los 23 archivos fijados, el esquema de salida, los resultados de evaluacion y las licencias de terceros; el codigo del motor, los lexicos y las reglas no se distribuyen.

La relevancia actual reside en su enfoque vertical: no es un modelo generalista, sino una tuberia completa orientada a documentacion clinica y deteccion de alertas de seguridad en salud mental, con cuantificacion explicita del error en dominios dificiles (arabe dialectal, locucion susurrada o con llanto, frases indirectas). La version actual es Beta 1.2.0 (octubre de 2026) y no cuenta con aprobacion como dispositivo medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (motor sherpa-onnx sobre CPU; en ingles, Pro fusiona tres reconocedores de voz abiertos palabra a palabra y verifica el texto con un verificador independiente y un guard) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato ONNX; artefactos optimizados para CPU) |
| Idiomas soportados | Ingles (en) y arabe (ar); deteccion automatica del idioma por tramo de voz |
| Licencia | Propietaria (`medera-proprietary`, etiqueta `license:other`) |
| Formato de pesos | ONNX (ejecucion via sherpa-onnx) |

## Arquitectura y entrenamiento

La documentacion describe la tuberia en ocho etapas: audio, regiones de habla, hablantes, reconocimiento, roles, reglas de seguridad, la conversacion (en desarrollo) y avisos de revision para el clinico. Los perfiles `pro` y `lite` se diferencian en la fusion y la verificacion: en ingles, Pro combina tres reconocedores abiertos palabra a palabra y contrasta el resultado con un verificador independiente; todos los perfiles verifican su texto con ese verificador y con un guard antes de devolver JSON versionado.

El motor propietario no se distribuye: el repositorio solo contiene la model card, el manifiesto `config/bhasr.yaml`, los 23 archivos de modelo abiertos con hash SHA-256, el esquema de salida, los resultados computados (`eval_results/`) y las licencias de terceros. Los itemes de test no se distribuyen. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Los tags indican soporte de diarizacion de hablantes, alertas de alucinacion y ejecucion en CPU.

## Capacidades

- Reconocimiento automatico del habla en ingles y arabe con deteccion automatica del idioma en cada tramo de voz.
- Diarizacion de hablantes y deteccion de roles: identifica quien es el clinico y quien es el paciente sin declaracion previa.
- Transcripcion atribuida por hablante a partir de una unica grabacion de conversacion clinica.
- Alertas bilingues de lenguaje de seguridad para revision por parte de un clinico.
- Verificacion del texto contra un reconocedor independiente y un guard (control de alucinacion) en todos los perfiles.
- Salida en JSON versionado.
- Ejecucion integra en CPU via sherpa-onnx, con archivos de modelo fijados por SHA-256.
- En el perfil Pro y en ingles, fusion de tres reconocedores abiertos palabra a palabra.

## Casos de uso

- Documentacion clinica automatizada: la tuberia convierte la grabacion de la sesion en una transcripcion atribuida por hablante, con roles de clinico y paciente detectados, lo que reduce el trabajo manual de transcripcion y documentacion posterior.
- Deteccion de alertas de seguridad en salud conductual: el sistema marca declaraciones de seguridad, asignando a cada alerta una severidad segun su categoria; una grabacion con una alerta de alta severidad afirmada o hipotetica se marca para revision urgente por un clinico.
- Revision de historiales bilingues (ingles y arabe): al detectar el idioma por tramo, una misma sesion o un mismo servicio que atiende poblacion angloparlante y arabofona no necesita configurar el idioma de antemano.
- Control de calidad de transcripciones: la verificacion contra un reconocedor independiente y el guard permiten descartar o marcar segmentos con posible alucinacion antes de incorporarlos a un registro clinico.
- Despliegue en entornos con hardware limitado: el motor funciona integramente en CPU, lo que facilita su ejecucion en equipos de consulta o servidores sin GPU.
- Investigacion en ASR clinico: el programa "Hard-case" recopila grabaciones dificiles (frases indirectas, alertas enterradas en respuestas largas, llanto, susurros y dialectos arabes) con hablantes que consienten, para mejorar la deteccion de alertas.
- Evaluacion reproducible: el manifiesto con los 23 archivos fijados por SHA-256 y los resultados de evaluacion permiten reproducir el comportamiento del motor y auditar los componentes abiertos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados). Se evaluan los dos perfiles del motor.

| Perfil | Dataset | Config | WER (%) |
|---|---|---|---|
| medera-bh-asr-pro | PriMock57 test, muestra de 240 enunciados del leaderboard (voz real) | en | 11,02 |
| medera-bh-asr-pro | BH-Heldout-3 English, declaraciones de seguridad (voz sintetica) | en | 0,35 |
| medera-bh-asr-pro | BH-Heldout-3 Arabic, declaraciones de seguridad (voz sintetica) | ar | 35,35 |
| medera-bh-asr-pro | FLEURS ar_eg test (lectura real, arabe estandar moderno; segmentacion de referencia, idioma indicado) | ar_eg | 12,38 |
| medera-bh-asr-lite | PriMock57 test, muestra de 240 enunciados del leaderboard (voz real) | en | 11,50 |
| medera-bh-asr-lite | BH-Heldout-3 English, declaraciones de seguridad (voz sintetica) | en | 0,64 |
| medera-bh-asr-lite | BH-Heldout-3 Arabic, declaraciones de seguridad (voz sintetica) | ar | 45,91 |
| medera-bh-asr-lite | FLEURS ar_eg test (lectura real, arabe estandar moderno; segmentacion de referencia, idioma indicado) | ar_eg | 11,14 |

## Requisitos de hardware

- Inferencia en CPU: el motor se ejecuta integramente en CPU via sherpa-onnx; no requiere GPU.
- VRAM estimada: 0 GB (ejecucion en CPU).
- GPU recomendadas: no aplica; no se documenta ruta de ejecucion en GPU.
- Memoria y almacenamiento: el repositorio ocupa 6,4 GB, con 23 archivos de modelo fijados por SHA-256; no se detalla el desglose por perfil (`pro` frente a `lite`).
- Opciones de despliegue: sherpa-onnx es la libreria declarada; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de referencia de terceros; la model card menciona un benchmark en vivo en el que otros reconocedores abiertos transcriben la misma voz, pero no se facilitan sus resultados.

## Limitaciones y advertencias

- Estado beta: la version 1.2.0 es beta y no ha sido autorizada ni aprobada como dispositivo medico; no emite diagnosticos ni puntuaciones.
- Marcas de seguridad: cada alerta lleva una severidad fijada por su categoria; una marca de revision urgente solicita revision clinica y no constituye una evaluacion de riesgo validada.
- Validacion obligatoria: el motor debe validarse dentro del proceso de gobernanza clinica antes de cualquier uso clinico.
- Rendimiento en arabe sensiblemente inferior: WER del 35,35 % en BH-Heldout-3 arabe (pro) y del 45,91 % (lite), frente a 12,38 % y 11,14 % en FLEURS ar_eg con segmentacion de referencia e idioma indicado.
- Los benchmarks de BH-Heldout-3 se obtienen sobre voz sintetica, no sobre voz real.
- Casos dificiles aun no cubiertos de forma fiable: frases indirectas, alertas enterradas en respuestas largas, llanto, locucion susurrada y dialectos arabes; el programa "Hard-case" esta recopilando grabaciones para ello.
- Riesgo de alucinacion: existe verificacion contra un reconocedor independiente y un guard, pero el riesgo no se elimina.
- Licencia propietaria: el codigo del motor, los lexicos, las reglas y los parametros ajustados no se distribuyen; el uso comercial queda sujeto a la licencia `medera-proprietary` (archivo LICENSE del repositorio).
- Los resultados de benchmarks estan declarados por el autor y no han sido verificados de forma independiente.
- La etapa de conversacion figura como "en desarrollo".

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Medera/medera-bh-asr
- Benchmark en vivo: https://medera-medera-bh-asr-demo.hf.space
- Leaderboard: https://medera-medera-bh-asr-demo.hf.space/#board
- Contacto de Medera: https://medera.info
- Esquema de la tuberia (light): https://huggingface.co/Medera/medera-bh-asr/resolve/main/assets/light/pipeline.png
- Esquema de la tuberia (dark): https://huggingface.co/Medera/medera-bh-asr/resolve/main/assets/dark/pipeline.png
