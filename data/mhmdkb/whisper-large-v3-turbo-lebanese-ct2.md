# mhmdkb/whisper-large-v3-turbo-lebanese-ct2

## Resumen

Lebanese Whisper v1 (CTranslate2 int8) es una conversion del modelo de reconocimiento automatico del habla `mhmdkb/whisper-large-v3-turbo-lebanese`, un ajuste fino de Whisper large-v3-turbo orientado al arabe libanes. El autor, mhmdkb, publica esta variante ya convertida al formato CTranslate2 con cuantizacion int8, pensada para su uso con la libreria faster-whisper en CPU y con huella de memoria reducida (el repositorio ocupa 0,8 GB).

El modelo resuelve la transcripcion de audio en arabe libanes, con soporte declarado tambien para frances e ingles, y hereda la arquitectura encoder-decoder transformer de Whisper large-v3-turbo (aproximadamente 809 millones de parametros, de los cuales unos 4 millones corresponden al decoder). La ventana de contexto de audio de Whisper es de 30 segundos por segmento, procesada en ventanas deslizantes.

Su relevancia practica esta en la combinacion de tres factores: ajuste a un dialecto arabe poco cubierto por Whisper estandar, distribucion en formato CTranslate2 int8 lista para faster-whisper y licencia MIT, lo que facilita su integracion en productos comerciales sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | Aproximadamente 809 millones (heredados de large-v3-turbo; no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos por segmento (estandar de Whisper) |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | Arabe (ar), frances (fr), ingles (en); el autor recomienda forzar `language="ar"` |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (model.bin y configuracion asociada); tamano del repo 0,8 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3-turbo: un encoder transformer que procesa espectrogramas mel de 30 segundos y un decoder autorregresivo reducido a 4 capas (frente a las 32 de large-v3), lo que rebaja el coste de inferencia manteniendo la calidad del encoder. Sobre esa base, el autor realizo un ajuste fino especifico para arabe libanes, cuyos detalles de datos, numero de horas de audio, composicion del corpus y posible uso de tecnicas de aumento de datos no estan disponibles en la informacion proporcionada; la model card remite a la ficha del modelo principal.

Esta variante concreta no reentrena el modelo: aplica una conversion a CTranslate2 con cuantizacion int8 para faster-whisper. La innovacion practica es la reduccion de peso y el uso de kernels optimizados para CPU, con soporte de filtro VAD (deteccion de actividad de voz) en la API de faster-whisper para trocear audios largos en segmentos.

## Capacidades

- Transcripcion de voz a texto en arabe libanes, con soporte declarado de frances e ingles.
- Deteccion automatica de actividad de voz (VAD) mediante `vad_filter=True` en faster-whisper.
- Tareas de transcripcion y traduccion al ingles (parametro `task` de Whisper).
- Procesamiento de audio en ventanas de 30 segundos con contexto deslizante, apto para ficheros largos.
- Inferencia en CPU con cuantizacion int8, sin necesidad de GPU.
- No dispone de tool calling, function calling, modo thinking, vision ni audio generativo; es exclusivamente ASR.
- No se documentan capacidades de diarizacion de hablantes ni de marcas de tiempo a nivel de palabra mas alla de lo que ofrece faster-whisper por defecto.

## Casos de uso

- Transcripcion de entrevistas y podcasts en arabe libanes: el modelo procesa audios largos mediante VAD y ventanas de 30 segundos, y la cuantizacion int8 permite ejecutarlo en un servidor sin GPU.
- Subtitulado de contenido audiovisual: faster-whisper devuelve segmentos con marcas de tiempo que se pueden volcar directamente a formatos SRT o VTT para plataformas de video.
- Atencion al cliente en centros de llamadas: transcripcion de grabaciones de llamadas en dialecto libanes para analitica, control de calidad y busqueda en el historial de conversaciones.
- Generacion de actas y notas de reunion: integracion en pipelines internos que reciben audio de reuniones y producen texto en arabe para revision posterior.
- Investigacion en linguistica de dialectos arabes: corpus de transcripciones etiquetadas para estudios de variacion dialectal entre libanes, arabe estandar y frances.
- Prototipado rapido en local: al ocupar 0,8 GB y funcionar en CPU con int8, es adecuado para pruebas en portatiles y entornos de desarrollo sin acelerador.
- Preprocesado para sistemas RAG sobre audio: transcripcion de archivos de audio a texto que despues se indexan en un motor de busqueda vectorial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de error de palabra (WER) ni comparaciones cuantitativas con Whisper large-v3-turbo original u otros modelos ASR.

## Requisitos de hardware

- VRAM estimada: no aplica en la configuracion recomendada, que es CPU con int8; el repositorio pesa 0,8 GB, por lo que en GPU la huella es del orden de 1 GB en int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria para int8; para float16 se recomienda al menos 2-4 GB. Una RTX 4090 o A100 no son necesarias para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante) y en CPU de portatil.
- Opciones de despliegue: faster-whisper con CTranslate2 (via recomendada), y el resto del ecosistema Whisper mediante el modelo base en formato original. No se documenta soporte nativo en vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo indica que es "mas pequeno y rapido en CPU" respecto al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| mhmdkb/whisper-large-v3-turbo-lebanese-ct2 | ~809 M | 30 s por segmento | ar, fr, en | MIT | CTranslate2 int8 |
| openai/whisper-large-v3-turbo | ~809 M | 30 s por segmento | Multilingue (99 idiomas) | MIT | safetensors, CTranslate2 |
| openai/whisper-large-v3 | ~1550 M | 30 s por segmento | Multilingue (99 idiomas) | MIT | safetensors, CTranslate2 |

La comparativa se limita a la familia Whisper porque la informacion disponible no identifica alternativas especificas para arabe libanes. Frente a Whisper large-v3-turbo original, este modelo anade el ajuste dialectal pero pierde cobertura de idiomas fuera de ar, fr y en. No hay datos de WER que permitan cuantificar la mejora del ajuste.

## Limitaciones y advertencias

- El autor indica explicitamente que se debe pasar `language="ar"`; la deteccion automatica de idioma puede degradar la transcripcion del dialecto.
- El ajuste esta centrado en arabe libanes; el rendimiento en otros dialectos arabes (egipcio, marroqui, golfico) o en arabe estandar no esta documentado.
- Riesgo de alucinacion tipico de Whisper: en segmentos con silencio, ruido o audio musical puede generar texto inventado; el uso de `vad_filter=True` mitiga pero no elimina el problema.
- La cuantizacion int8 puede introducir una perdida de precision frente al modelo base en float16; no se han publicado mediciones de esa diferencia.
- El contexto de audio es de 30 segundos por ventana; audios muy largos requieren troceado y pueden perder coherencia entre segmentos.
- No se documentan sesgos especificos, pero al ser un ajuste sobre Whisper hereda los sesgos del corpus original, con posible peor rendimiento en voces femeninas, acentos no nativos o audio con ruido de fondo.
- Licencia MIT: permite uso comercial y modificacion, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales, no detalladas en la informacion disponible.
- No hay informacion sobre la calidad del ajuste ni sobre el volumen de datos usados, lo que impide estimar su robustez en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mhmdkb/whisper-large-v3-turbo-lebanese-ct2
- Modelo base (ajuste libanes): https://huggingface.co/mhmdkb/whisper-large-v3-turbo-lebanese
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
