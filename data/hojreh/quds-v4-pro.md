# hojreh/Quds-v4-pro

## Resumen

Quds v4-pro es un modelo de reconocimiento automatico del habla (ASR) especializado en persa (farsi), desarrollado por el autor independiente hojreh. Se presenta como la version "pro" del modelo Quds v4 y esta orientado a la transcripcion de audio en dominios de estudios islamicos: Coran, tafsir (exegesis) y fiqh (jurisprudencia). El modelo se distribuye bajo la etiqueta de pipeline `automatic-speech-recognition` y declara soporte unicamente para el idioma persa.

Segun la model card, la version pro incorpora tres mejoras respecto a Quds v4: mayor precision, mayor robustez frente al ruido para transcripcion en entornos ruidosos y la unificacion de los modos offline y streaming en un unico modelo. La arquitectura declarada en las etiquetas es FastConformer con decodificacion hibrida RNNT, si bien la model card no detalla el numero de parametros ni la configuracion exacta de la red.

El modelo declara resultados de evaluacion sobre el conjunto `hojreh/hawza-asr-eval-v2` con un WER del 12,08 %, un SW-WER del 9,57 % y un CER del 6,34 %. No obstante, la distribucion no es abierta: el autor indica que para probar o comprar el modelo hay que dejar un correo electronico en la seccion de discusiones de Hugging Face, lo que limita su evaluacion independiente y su uso directo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificacion hibrida RNNT (segun etiquetas de la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Persa (fa) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el modelo base Quds v4 se distribuye en ONNX; el formato de esta version pro no se especifica) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como FastConformer, una variante de Conformer con atencion por bloques que reduce el coste computacional en tareas de audio de secuencias largas, combinada con decodificacion hibrida RNNT (transducer). Esta combinacion es habitual en ASR de produccion porque permite transcripcion en streaming y en modo offline con un mismo conjunto de pesos, algo que el autor destaca explicitamente como novedad de la version pro.

No se proporciona informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de tecnicas de aumento de datos, ni si se aplicaron etapas de ajuste fino supervisado o alineamiento. Tampoco se detalla la innovacion concreta que permite unificar offline y streaming, ni el mecanismo de robustez frente al ruido mas alla de la afirmacion cualitativa de la model card. El unico dato verificable sobre evaluacion es el conjunto `hojreh/hawza-asr-eval-v2`, de autoria del propio desarrollador.

## Capacidades

- Transcripcion de voz a texto en persa (farsi) con salida de texto plano.
- Generacion de marcas de tiempo (timestamp) en la transcripcion, segun la etiqueta `timestamp` de la model card.
- Modo offline y modo streaming unificados en un unico modelo.
- Robustez declarada frente a ruido ambiental para entornos no controlados.
- Especializacion lexica en dominios de estudios islamicos: Coran, tafsir y fiqh, lo que sugiere un vocabulario adaptado a terminologia religiosa y juridica.
- No se declara soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se declara capacidad multimodal (vision o audio mas alla del propio ASR).
- No se declara modo "thinking" ni etiquetas think.

## Casos de uso

- Transcripcion de sermones y clases religiosas: el modelo puede convertir grabaciones de conferencias sobre tafsir o fiqh en texto con marcas de tiempo, aprovechando su especializacion lexica en terminologia islamica en persa.
- Digitalizacion de archivos de audio de hawza (seminarios religiosos): permite indexar y buscar contenido en grabaciones largas gracias a la salida con timestamps.
- Subtitulado de videos divulgativos en persa: el modo streaming unificado facilita la generacion de subtitulos cuasi en tiempo real en retransmisiones o clases en linea.
- Asistentes de voz para consulta de textos religiosos: la transcripcion precisa de terminos tecnicos (nombres de suras, conceptos juridicos) reduce errores en la busqueda posterior sobre corpus de texto.
- Transcripcion en entornos ruidosos: la mejora declarada de robustez frente al ruido lo hace adecuado para grabaciones de mezquitas, aulas o movil en la calle.
- Pipeline de analitica de audio: integracion en un sistema que transcriba y etiquete contenido hablado en persa para su posterior procesamiento de lenguaje natural o busqueda semantica.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en contenido en persa de tematica religiosa o academica.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente), evaluados sobre `hojreh/hawza-asr-eval-v2`:

| Metrica | Resultado |
|---|---|
| Test WER | 0,1208 (12,08 %) |
| Test SW-WER | 0,0957 (9,57 %) |
| Test CER | 0,0634 (6,34 %) |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en conjuntos de referencia publicos (por ejemplo, Common Voice persa o FLEURS), ni curvas de rendimiento por condicion de ruido o por velocidad de habla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el numero de parametros no se declara, por lo que no puede calcularse.
- GPU recomendadas: no disponible. Al tratarse de una arquitectura FastConformer de ASR, es plausible que quepa en GPU de consumo, pero no hay datos que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: no se especifican en la model card (no se mencionan vLLM, llama.cpp, Ollama, TGI ni NeMo). El modelo base Quds v4 se publica en ONNX, pero el formato de esta version pro no se indica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni rendimiento de este modelo ni de alternativas concretas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, el propio autor lo compara con su modelo predecesor Quds v4 (distribuido en ONNX en `hojreh/Quds-v4-onnx`), del que esta version pro se presenta como una mejora en precision, robustez al ruido y unificacion offline/streaming. No se han encontrado en la informacion disponible comparaciones con otros sistemas ASR para persa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede determinar si el uso comercial esta permitido; en la practica, la distribucion parece condicionada a contacto previo con el autor.
- El acceso al modelo no es abierto: la model card indica que para probar o comprar hay que dejar un correo en la seccion de discusiones, lo que impide descargarlo y evaluarlo de forma directa.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (campo `verified: false` en el model-index).
- El conjunto de evaluacion (`hojreh/hawza-asr-eval-v2`) es de autoria del propio desarrollador y esta orientado al mismo dominio que el modelo, por lo que puede no reflejar el rendimiento en persa general o en otros registros.
- Soporte limitado a un unico idioma (persa); no se declara capacidad multilingue.
- No se detallan sesgos conocidos, tasas de alucinacion ni comportamiento en audio con acentos regionales, code-switching o habla espontanea.
- Especializacion muy marcada en estudios islamicos: el vocabulario puede estar optimizado para ese dominio y degradarse en conversacion general.
- No hay informacion sobre requisitos de hardware, latencia ni formato de pesos, lo que dificulta planificar su integracion en produccion.
- La fecha de creacion indicada (2026-09-26) es posterior a la fecha actual de referencia habitual; conviene verificar la vigencia y autenticidad de la publicacion antes de cualquier uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hojreh/Quds-v4-pro
- Discusiones (contacto para prueba/compra): https://huggingface.co/hojreh/Quds-v4-pro/discussions
- Modelo predecesor Quds v4 (ONNX): https://huggingface.co/hojreh/Quds-v4-onnx
- Conjunto de evaluacion: https://huggingface.co/datasets/hojreh/hawza-asr-eval-v2
