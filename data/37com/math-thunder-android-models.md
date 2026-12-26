# 37com/math-thunder-android-models

## Resumen

`37com/math-thunder-android-models` es un repositorio de paquetes ZIP con conversiones a ONNX de modelos de reconocimiento automatico de transcripcion musical (AMT, *Automatic Music Transcription*) para la aplicacion Android Math Thunder (version 3.3+). No es un modelo generativo de texto ni un LLM: agrupa tres familias de modelos de transcripcion de notas —Tsumugi, Harmonica y MuScriptor— empaquetadas para su importacion manual desde la propia aplicacion (`РАЗБОР` → `ИМПОРТ МОДЕЛЕЙ (ZIP)`).

El repositorio lo publica el usuario `37com` y no constituye una publicacion oficial de los autores originales de los modelos. Cada archivo ZIP contiene un conjunto distinto de pesos en formato ONNX, con licencias diferentes entre si: MIT para Tsumugi, condiciones no especificadas para Harmonica y CC BY-NC 4.0 para MuScriptor. La relevancia practica reside en que permite ejecutar transcripcion de audio polifonica (guitarra, bajo, voz, otros instrumentos y armonica) en dispositivos Android sin incluir los pesos dentro del APK.

La informacion disponible sobre arquitectura, numero de parametros, contexto y rendimiento es muy limitada: la model card se centra en el empaquetado y las fuentes, no en detalles tecnicos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos ONNX de reconocimiento de notas; Harmonica incluye CQT, MuScriptor emplea conditioner + decoder) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (ventanas de audio de 8 segundos en los modelos Tsumugi) |
| Tipos de cuantizacion | INT4 (MuScriptor medium ONNX); resto no disponible |
| Idiomas soportados | No disponible (tarea de audio, no de texto) |
| Licencia | Mixta: MIT (Tsumugi), no especificada (Harmonica), CC BY-NC 4.0 (MuScriptor) |
| Formato de pesos | ONNX dentro de archivos ZIP |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de los modelos subyacentes ni sus datos de entrenamiento. La model card indica que se trata de conversiones a ONNX realizadas por terceros (no por los autores originales) a partir de tres proyectos distintos:

- **Tsumugi**: pesos originales en `anime-song/instrument_agnostic_amt`, con codigo en `github.com/anime-song/tsumugi`. La exportacion a ONNX se realizo con un script propio basado en `StratusFearMe21/anime-viz`. Incluye cinco variantes (default, `guitar_v1_5`, `bass_v2`, `vocal`, `other_v1_5`) que procesan ventanas de 8 segundos.
- **Harmonica**: correspondiente al paquete `harmonica-amt` 0.3.0 (`github.com/z-huang/harmonica`), con variantes medium y x-large y entrada CQT.
- **MuScriptor medium**: conversion ONNX tomada de `happyme531/muscriptor-medium-onnx`, cuantizada a INT4 y compuesta por conditioner y decoder.

No se documentan datos de entrenamiento, uso de RLHF/DPO ni innovaciones tecnicas adicionales. La unica nota tecnica operativa es que las ventanas de 8 segundos de Tsumugi requieren desactivar ConstantFolding en ONNX Runtime 1.24.2 para evitar un pico de memoria de aproximadamente 7,3 GB; la aplicacion Math Thunder lo gestiona automaticamente.

## Capacidades

- Reconocimiento automatico de transcripcion musical (AMT) sobre audio polifonico.
- Transcripcion orientada a instrumentos concretos mediante los modelos Tsumugi: guitarra (`guitar_v1_5`), bajo (`bass_v2`), voz (`vocal`) y otros (`other_v1_5`), ademas de la variante `default` agnostica a instrumento.
- Transcripcion con Harmonica en dos tamanos (medium y x-large) usando caracteristicas CQT.
- Transcripcion con MuScriptor medium en version cuantizada a INT4 con conditioner y decoder separados.
- Ejecucion en Android mediante la aplicacion Math Thunder (3.3+), con importacion de los ZIP o descarga automatica.
- No se documentan capacidades de generacion de texto, tool calling, agentes, multilingueismo textual ni vision.

## Casos de uso

- Transcripcion de partituras en movil para musicos: cargar un audio de guitarra en Math Thunder e importar `android_models_tsumugi_3.2.zip` para obtener las notas detectadas usando la variante `guitar_v1_5`, adecuada para practica y estudio sin conexion.
- Analisis de lineas de bajo: emplear la variante `bass_v2` de Tsumugi sobre grabaciones para extraer la linea de bajo y transcribirla a notacion.
- Separacion de transcripcion vocal: usar la variante `vocal` de Tsumugi para transcribir melodias cantadas en ventanas de 8 segundos.
- Transcripcion polifonica general con Harmonica: emplear el modelo x-large o medium con entrada CQT cuando se requiera cobertura de instrumentos diversos, a costa de una licencia indeterminada.
- Transcripcion ligera en dispositivos con poca memoria: usar MuScriptor medium en INT4 para reducir el consumo de almacenamiento y memoria, siempre que el uso no sea comercial por su licencia CC BY-NC 4.0.
- Investigacion y evaluacion comparativa: importar los tres conjuntos y comparar la salida de Tsumugi, Harmonica y MuScriptor sobre un mismo audio para estudiar diferencias de precision entre conversiones ONNX.
- Integracion en aplicaciones Android de terceros: reutilizar los ZIP como fuente de pesos ONNX para prototipos de transcripcion musical en Android, respetando la licencia de cada subconjunto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Dispositivo objetivo: Android con la aplicacion Math Thunder 3.3 o superior.
- Memoria: la model card advierte de un pico de memoria de aproximadamente 7,3 GB en los modelos Tsumugi de 8 segundos si no se desactiva ConstantFolding en ONNX Runtime 1.24.2; con ConstantFolding desactivado, el consumo reduce pero no se especifica la cifra exacta.
- VRAM en GPU dedicada: no disponible.
- GPUs recomendadas: no disponible (orientado a ejecucion en Android mediante ONNX Runtime).
- Opciones de despliegue: aplicacion Math Thunder con importacion de ZIP; ejecucion via ONNX Runtime 1.24.2.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Aspecto | 37com/math-thunder-android-models (Tsumugi) | 37com/math-thunder-android-models (Harmonica) | 37com/math-thunder-android-models (MuScriptor) |
|---|---|---|---|
| Formato | ONNX en ZIP | ONNX en ZIP | ONNX INT4 en ZIP |
| Variantes | default, guitar_v1_5, bass_v2, vocal, other_v1_5 | medium, x-large | medium (conditioner + decoder) |
| Licencia | MIT | No especificada | CC BY-NC 4.0 |
| Uso comercial | Permitido segun MIT | Indeterminado | No permitido |

No se dispone de datos de parametros, contexto ni benchmarks para comparar con modelos AMT alternativos como Basic Pitch, MT3 o Onsets and Frames, ya que la informacion proporcionada no los menciona.

## Limitaciones y advertencias

- Las conversiones no son oficiales de los autores originales; la precision y el comportamiento pueden diferir de las implementaciones PyTorch de origen.
- El paquete de Harmonica no incluye archivo de licencia, por lo que el estatus legal de redistribucion de los pesos es indeterminado y su uso queda bajo riesgo del usuario.
- MuScriptor esta bajo CC BY-NC 4.0, lo que prohibe el uso comercial de esos pesos.
- Los modelos Tsumugi procesan ventanas de 8 segundos y requieren desactivar ConstantFolding en ONNX Runtime 1.24.2 para evitar picos de memoria de aproximadamente 7,3 GB.
- No hay informacion sobre sesgos, tasas de alucinacion, idiomas ni metricas de calidad en la informacion disponible.
- No se documenta pipeline, idioma ni licencia global del repositorio en Hugging Face.
- Los ZIP estan disenados para importarse en Math Thunder; no se proporcionan instrucciones para ejecutarlos fuera de la aplicacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/37com/math-thunder-android-models
- Tsumugi (codigo): https://github.com/anime-song/tsumugi
- Tsumugi (pesos originales): https://huggingface.co/anime-song/instrument_agnostic_amt
- Script de exportacion ONNX de referencia: https://github.com/StratusFearMe21/anime-viz
- Harmonica: https://github.com/z-huang/harmonica
- MuScriptor medium (pesos): https://huggingface.co/MuScriptor/muscriptor-medium
- MuScriptor medium ONNX: https://huggingface.co/happyme531/muscriptor-medium-onnx
