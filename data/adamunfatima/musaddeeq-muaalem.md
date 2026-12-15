# AdamunFatima/musaddeeq-muaalem

## Resumen

Musaddeeq-muaalem es una distribucion en formato LiteRT/TFLite del modelo de reconocimiento de voz arabe obadx/muaalem-fastconformer-base-v1, publicada por el usuario AdamunFatima para la aplicacion movil Musaddeeq de ensenanza y correccion de recitacion del Coran. Se trata de un modelo FastConformer en modo streaming, cuantizado a int8 y disenado para ejecutarse en el dispositivo (on-device), lo que permite evaluar la recitacion en tiempo real sin enviar audio a servidores externos.

El cambio principal respecto al original es una correccion de un parametro de cuantizacion en 147 operadores FULLY_CONNECTED (asymmetric_quantize_inputs pasa de false a true), que provoca puntuaciones erroneas en el kernel ARM de LiteRT en telefonos Android. Los pesos, formas, vocabulario y resto de operadores no se han modificado. El modelo se distribuye bajo la licencia QML-1.0, una variante de Apache 2.0 con condiciones adicionales sobre uso, avisos de IA y Sharia.

Su relevancia radica en que ejemplifica el despliegue de ASR especializado en arabe coranico en movil con LiteRT, y en que documenta un fallo real de cuantizacion en Android que puede afectar a otros modelos int8 convertidos con el mismo flujo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder transformer con convoluciones, modo streaming) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (modelo principal), float32 (procesador de features) |
| Idiomas soportados | arabe (recitacion coranica); no se detallan otros |
| Licencia | QML-1.0 (Quran Muaalem License, Apache 2.0 con condiciones adicionales) |
| Formato de pesos | TFLite (LiteRT): fastconformer_streaming_int8.tflite y fastconformer_streaming_processor_f32.tflite |
| Tamano del repositorio | 0,1 GB |
| Libreria | litert |

## Arquitectura y entrenamiento

El modelo base es FastConformer, una variante de Conformer (transformer con modulos convolucionales) optimizada para reconocimiento de voz con inferencia en streaming. La copia local mantiene la arquitectura original de obadx/muaalem-fastconformer-base-v1 (revision 72a26d0765c70f8359b83972d034fbd11022acc8) y solo modifica la configuracion de cuantizacion de los operadores FULLY_CONNECTED para corregir el comportamiento en Android.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado adicional. El modelo se presenta como un reconocedor especializado en audio de recitacion coranica en arabe, con soporte de streaming, y se distribuye como artefactos TFLite listos para LiteRT, no como pesos safetensors o GGUF.

## Capacidades

- Reconocimiento automatico de voz (ASR) en arabe, orientado a recitacion coranica.
- Inferencia en streaming, adecuada para evaluacion en tiempo real de la recitacion.
- Ejecucion on-device en Android mediante LiteRT (TFLite), sin dependencia de servidor.
- Cuantizacion int8 para reducir huella de memoria y latencia en movil.
- Procesador de features en float32 incluido como archivo separado.
- No se documentan capacidades de generacion de texto, traduccion, vision, tool calling ni agentes.

## Casos de uso

- Correccion de recitacion coranica en tiempo real: la app Musaddeeq usa el modelo en streaming para comparar la recitacion del usuario con el texto esperado y senalar errores mientras se recita, gracias a la inferencia on-device y a la baja latencia de int8.
- Aplicaciones moviles sin conexion: al ejecutarse en LiteRT sobre Android, permite funciones de reconocimiento en dispositivos sin acceso a red, util en entornos con conectividad limitada.
- Evaluacion de pronunciacion y tajwid: el reconocimiento de audio arabe coranico permite detectar desviaciones de pronunciacion y dar retroalimentacion basica al estudiante.
- Integracion en apps de aprendizaje: el archivo ai-config.json permite a la app descargar y seleccionar los modelos correctos, facilitando la distribucion de actualizaciones.
- Investigacion en ASR arabe de dominio especifico: sirve como referencia de despliegue int8 en movil y como caso de estudio de un fallo de cuantizacion en Android.
- Prototipado de asistentes de recitacion: desarrolladores pueden reutilizar los archivos TFLite para construir demos de reconocimiento coranico en Android.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible; el repositorio ocupa 0,1 GB y el modelo principal esta cuantizado a int8, lo que sugiere una huella reducida apta para movil.
- GPU recomendadas: no disponible; el objetivo declarado son telefonos Android con LiteRT (kernel ARM).
- Cabe en GPU consumer: no disponible; el diseno es para ejecucion en CPU/NPU movil via LiteRT, no para GPU de escritorio.
- Opciones de despliegue: LiteRT (TFLite) en Android; en PC se menciona la ruta XNNPACK, donde el archivo modificado produce el mismo texto que el original.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AdamunFatima/musaddeeq-muaalem | no disponible | no disponible | no disponible | QML-1.0 | Hugging Face (0 descargas) |
| obadx/muaalem-fastconformer-base-v1 | no disponible | no disponible | no disponible | QML-1.0 (segun el modelo derivado) | Hugging Face |
| Otros ASR arabes (p. ej. Whisper) | no disponible en esta ficha | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo de IA que puede cometer errores y que no sustituye a un profesor autorizado; el Coran se transmite oralmente (mushafahah).
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no documentado, pero inherente a los modelos ASR en audio ambiguo o ruidoso.
- Limitaciones de contexto o idioma: solo arabe coranico; no se documentan otros idiomas ni dominios.
- Restricciones de licencia: QML-1.0 exige mostrar un aviso de IA a cada usuario, adherencia a la Sharia, prohibicion de anuncios y una via gratuita para quienes no puedan pagar; cualquier uso o redistribucion debe cumplir la Seccion 2 de la licencia.
- Caveat de produccion: la correccion de asymmetric_quantize_inputs es especifica de Android/LiteRT; en PC el comportamiento es equivalente al original. Verificar la version de LiteRT y el kernel ARM en produccion.
- El repositorio tiene 0 descargas y 0 likes, lo que indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/AdamunFatima/musaddeeq-muaalem
- Modelo base: https://huggingface.co/obadx/muaalem-fastconformer-base-v1
- Revision del modelo base: 72a26d0765c70f8359b83972d034fbd11022acc8
- Licencia QML-1.0: archivo LICENSE en el repositorio
- Aviso legal multilingue: archivo NOTICE en el repositorio
