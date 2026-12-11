# Kyudan/eDIAR

## Resumen

eDIAR es un sistema de diarizacion de hablantes (speaker diarization) publicado por Kyudan bajo licencia Apache 2.0. El repositorio de Hugging Face se presenta como etiquetado con la libreria `transformers` y la tarea `audio-classification`, e indica que el modelo parte de dos modelos base: `nvidia/Nemotron-3-Diarization` y `Wespeaker/wespeaker-voxceleb-resnet34-LM`. La model card es extremadamente escueta: practicamente todo el contenido se limita a metadatos y a un aviso de que el repositorio principal esta en GitHub y que la copia de Hugging Face esta obsoleta.

La propuesta del modelo, segun sus etiquetas, gira en torno a la diarizacion en streaming, el uso de clustering (con una variante denominada "e-means") y un modo "open-speaker" que sugiere un conjunto de hablantes abierto, es decir, sin numero fijo conocido de antemano. El modelo se orienta a un unico idioma, el ingles, y no se documentan en la informacion disponible ni el tamano, ni la longitud de contexto, ni los datos de entrenamiento.

Es relevante ahora porque la diarizacion en streaming con conjuntos abiertos de hablantes es un problema practico en transcripcion de reuniones, subtitulado en directo y analisis de llamadas, y porque el modelo se apoya en un extractor de embeddings de hablante ampliamente utilizado (ResNet34 de WeSpeaker entrenado en VoxCeleb). No obstante, la falta de documentacion tecnica y el estado de deprecacion del repositorio limitan seriamente su evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se apoya en un extractor de embeddings de hablante ResNet34 de WeSpeaker; el resto de componentes no se detalla) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del sistema. Los metadatos indican que se trata de un modelo de diarizacion de hablantes construido sobre `Wespeaker/wespeaker-voxceleb-resnet34-LM`, un modelo de embeddings de hablante basado en ResNet34 y entrenado sobre VoxCeleb, y sobre `nvidia/Nemotron-3-Diarization`. Las etiquetas mencionan clustering y un metodo llamado "e-means", lo que sugiere un pipeline de segmentacion, extraccion de embeddings y agrupamiento, pero no se detalla la composicion exacta ni el papel de cada componente.

No se especifican el numero de tokens ni las horas de audio empleadas en el entrenamiento, la composicion del dataset, ni si hubo etapas de ajuste fino supervisado, RLHF o DPO. Tampoco se documentan innovaciones tecnicas concretas mas alla de las etiquetas "streaming" y "open-speaker", que apuntan a procesamiento incremental y a un numero de hablantes no fijado a priori. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Diarizacion de hablantes: identificacion de quien habla en cada segmento de audio, segun la etiqueta `speaker-diarization`.
- Procesamiento en streaming: la etiqueta `streaming` indica capacidad de operar sobre audio continuo, aunque no se detalla la latencia ni el tamano de bloque.
- Conjunto abierto de hablantes: la etiqueta `open-speaker` sugiere que el sistema no requiere conocer de antemano el numero de participantes.
- Agrupamiento por clustering: uso de tecnicas de clustering (mencionadas como "e-means") para asignar segmentos a hablantes.
- Extraccion de embeddings de hablante: heredada del modelo base WeSpeaker ResNet34.
- Clasificacion de audio: el pipeline declarado es `audio-classification`.
- Capacidades de generacion de texto, codigo, matematicas, vision, tool calling o agentes: no disponibles; el modelo no se presenta como un modelo de lenguaje.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Transcripcion de reuniones con atribucion de hablante: el sistema puede segmentar el audio y asignar cada intervencion a un participante, lo que permite generar actas con nombres o identificadores de quien habla. Es adecuado por su orientacion a diarizacion y su soporte de conjuntos abiertos de hablantes.
- Subtitulado en directo: gracias a la etiqueta de streaming, podria integrarse en pipelines de subtitulado que necesitan etiquetar al hablante a medida que llega el audio, aunque la latencia real no esta documentada.
- Analisis de llamadas de atencion al cliente: separar las voces de agente y cliente para calcular tiempos de habla, turnos y solapamientos, util en analitica de contact center.
- Generacion de notas de reunion: combinado con un sistema de reconocimiento automatico del habla, permitiria producir transcripciones etiquetadas por hablante y resumenes posteriores.
- Investigacion en diarizacion: al estar construido sobre WeSpeaker y ofrecer una variante de clustering, puede servir como linea base reproducible en experimentos academicos, siempre que se consulte el repositorio de GitHub.
- Indexacion y busqueda de archivos de audio: etiquetar hablantes en archivos historicos para permitir busquedas del tipo "que dijo esta persona" en un archivo de podcasts o grabaciones.
- Moderacion y analisis de contenido multimedia: detectar cuantos participantes hay en un audio y como se distribuyen las intervenciones, por ejemplo en un sistema de verificacion editorial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no se indica el tamano del modelo ni el de sus componentes.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio declara la libreria `transformers` y compatibilidad con endpoints, pero no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El codigo principal se encuentra en GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kyudan/eDIAR | no disponible | no disponible | en | Apache 2.0 | Hugging Face (obsoleto) y GitHub |
| Wespeaker/wespeaker-voxceleb-resnet34-LM | no disponible | no disponible | en | no disponible en la informacion | Hugging Face |
| nvidia/Nemotron-3-Diarization | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones suficientes para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Repositorio obsoleto: la propia model card advierte de que el repositorio de Hugging Face esta deprecado y que el principal es el de GitHub, por lo que los pesos o el codigo aqui publicados pueden no estar actualizados.
- Documentacion tecnica practicamente inexistente: no se detallan arquitectura, parametros, datos de entrenamiento ni metodologia de evaluacion, lo que impide validar su rendimiento.
- Idioma unico: solo se declara soporte de ingles, por lo que su uso en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion de identidades: en diarizacion, los errores se traducen en asignaciones incorrectas de hablante, especialmente en audio con solapamientos, ruido o hablantes similares; no se documentan tasas de error.
- Sesgos desconocidos: al no publicarse la composicion del dataset, no es posible evaluar sesgos por acento, genero, edad o calidad de grabacion.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos base y de las dependencias del pipeline en el repositorio de GitHub.
- Sin garantias para produccion: la ausencia de benchmarks y de documentacion sobre latencia y consumo de recursos hace desaconsejable su despliegue en produccion sin una evaluacion propia previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kyudan/eDIAR
- Repositorio principal en GitHub: https://github.com/KyuDan1/eDIAR
- Modelo base WeSpeaker: https://huggingface.co/Wespeaker/wespeaker-voxceleb-resnet34-LM
- Modelo base Nemotron-3-Diarization: https://huggingface.co/nvidia/Nemotron-3-Diarization
