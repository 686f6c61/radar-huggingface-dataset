# digitalartdynamics/facadelab-spleeter-4stems

## Resumen

FacadeLab: Spleeter 4-stem es una copia en formato safetensors del modelo preentrenado Spleeter 4-stem desarrollado originalmente por Deezer. Se trata de un modelo de separación de fuentes musicales que divide una mezcla de audio en cuatro pistas: voz, batería, bajo y "otros". La conversión la ha realizado el usuario digitalartdynamics para su uso dentro de FacadeLab Studio, concretamente en la función Show Creator, que lo emplea para determinar qué voz canta cada parte de una canción.

El modelo original se publicó con la versión v1.4.0 en el repositorio GitHub de Deezer bajo licencia MIT. Esta copia mantiene los pesos sin modificar: los 157.255.280 bytes del archivo safetensors corresponden a la conversión directa de cada variable float32 del checkpoint TensorFlow original, conservando los nombres de tensor propios del checkpoint. No se trata, por tanto, de un modelo nuevo ni de un reentrenamiento, sino de una redistribución en un formato más portable.

La relevancia de esta ficha es limitada pero concreta: permite usar Spleeter sin depender de TensorFlow, lo que simplifica el despliegue en entornos Python modernos y en pipelines de audio basados en PyTorch o NumPy. El repositorio ocupa 0,2 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de separación de fuentes musicales (Spleeter, arquitectura basada en U-Net sobre espectrogramas; detalles exactos no disponibles en la información proporcionada) |
| Parametros totales | no disponible (el archivo de pesos ocupa 157.255.280 bytes en float32) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT (Copyright (c) 2019-present, Deezer SA) |
| Formato de pesos | safetensors (archivo `spleeter_4stems.safetensors`) |

## Arquitectura y entrenamiento

El modelo original Spleeter, descrito en el artículo de Hennequin, Khlif, Voituret y Moussallam publicado en el Journal of Open Source Software en 2020, es una herramienta de separación de fuentes musicales basada en redes neuronales que operan sobre espectrogramas. La variante 4-stem separa una mezcla en cuatro componentes: voz, batería, bajo y otros instrumentos. La información proporcionada no detalla la arquitectura exacta de la red (número de capas, canales, función de pérdida ni esquema de entrenamiento).

Esta copia concreta no introduce cambios en los pesos: la conversión consistió en leer cada variable float32 del checkpoint de TensorFlow con un lector independiente de TensorFlow y guardarla con `safetensors.numpy.save_file`, manteniendo los nombres de tensor originales. El archivo resultante tiene un sha256 de `a48993870a24e3b1559a3543a5dc72a53bd189104b21feee57b9ae3575c6082d`, y el asset original de Deezer (`4stems.tar.gz`, release v1.4.0) tiene sha256 `3adb4a50ad4eb18c7c4d65fcf4cf2367a07d48408a5eb7d03cd20067429dfaa8` según el `checksum.json` del autor original. No se dispone de información sobre el volumen de datos de entrenamiento ni sobre si se aplicaron técnicas de ajuste fino posteriores.

## Capacidades

- Separación de audio en cuatro pistas: voz, batería, bajo y otros.
- Procesamiento de mezclas musicales completas para obtener stems independientes.
- Uso previsto en la función Show Creator de FacadeLab Studio para identificar qué voz canta cada parte de una canción.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües en el sentido de texto; el procesamiento es sobre señal de audio.
- No dispone de modo thinking, audio de entrada/salida generativa ni otras capacidades especiales más allá de la separación de fuentes.

## Casos de uso

- Separación de stems para producción musical: el modelo permite aislar voz, batería, bajo y otros instrumentos de una mezcla para su uso en remezclas, edición o sampleado, aprovechando que los pesos son los del Spleeter 4-stem original.
- Karaoke y eliminación de voz: al aislar la pista de voz, se puede generar una versión instrumental para karaoke o para prácticas de canto, usando la salida "otros" más batería y bajo.
- Análisis musical y transcripción asistida: la separación de la pista de voz facilita tareas posteriores de reconocimiento de letras o de melodía, al reducir la interferencia de instrumentos.
- Identificación de voces en producciones colaborativas: como en el caso de FacadeLab Studio, el modelo sirve para determinar qué voz canta cada parte de una canción en grabaciones con múltiples intérpretes.
- Preprocesado en pipelines de machine learning musical: los stems separados pueden alimentar modelos de clasificación de género, detección de tempo o análisis de estructura, al trabajar sobre señales más limpias.
- Archivado y restauración de grabaciones: la separación permite conservar pistas individuales de una mezcla ya masterizada, útil para remasterizaciones o versiones alternativas.
- Docencia y experimentación en procesamiento de audio: al estar en safetensors y sin dependencia de TensorFlow, es adecuado para entornos educativos donde se quiera demostrar separación de fuentes con un modelo preentrenado ligero (0,2 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el archivo de pesos ocupa aproximadamente 157 MB en float32, por lo que la huella en memoria es moderada.
- GPU recomendadas: no disponibles; al ser un modelo de audio de tamaño contenido, es probable que funcione en GPU de gama media, pero no se especifica.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada.
- Opciones de despliegue: el modelo se distribuye en safetensors, por lo que requiere un cargador compatible con este formato (por ejemplo, `safetensors.numpy.load_file`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que son herramientas orientadas a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FacadeLab Spleeter 4-stem (esta ficha) | no disponible (157 MB en float32) | no aplica | no disponible | MIT | Hugging Face (safetensors) |
| Spleeter 4-stem original (Deezer) | no disponible | no aplica | no disponible | MIT | GitHub deezer/spleeter, release v1.4.0 |
| Demucs (Facebook Research) | no disponible en la información | no aplica | no disponible | no disponible en la información | no disponible en la información |
| Open-Unmix | no disponible en la información | no aplica | no disponible | no disponible en la información | no disponible en la información |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo de separación de audio, no de texto: no debe evaluarse con métricas de lenguaje como MMLU o HumanEval.
- La información sobre sesgos es no disponible; al operar sobre audio musical, puede heredar sesgos del dataset de entrenamiento original de Deezer, no documentados aquí.
- Riesgo de artefactos en la separación: como todo modelo de separación de fuentes, puede producir sangrado entre pistas o artefactos en mezclas complejas; no se documentan métricas de calidad en esta ficha.
- Limitaciones de idioma: no aplica en el sentido textual, pero el rendimiento puede variar según el género musical y la instrumentación, sin datos disponibles.
- Licencia MIT: permite uso comercial y modificación siempre que se conserve el aviso de copyright de Deezer SA; el archivo `LICENSE` del repositorio contiene el texto completo.
- Es una copia de terceros, no el repositorio oficial: para producción se recomienda verificar el sha256 contra el asset original de Deezer y considerar usar el repositorio oficial de GitHub si se necesita soporte.
- Sin mantenimiento aparente: el repositorio registra 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-11), lo que sugiere que no hay una comunidad activa detrás.
- Dependencia de un cargador de safetensors: al no incluir código de inferencia, el usuario debe implementar la lógica de preprocesado y postprocesado de Spleeter (espectrogramas, ventanas, etc.) por su cuenta.

## Enlaces

- Hugging Face: https://huggingface.co/digitalartdynamics/facadelab-spleeter-4stems
- Repositorio original de Spleeter (Deezer): https://github.com/deezer/spleeter
- Artículo: Hennequin, Khlif, Voituret, Moussallam, "Spleeter: a fast and efficient music source separation tool with pre-trained models", Journal of Open Source Software, 2020 (enlace directo no disponible en la información proporcionada).
