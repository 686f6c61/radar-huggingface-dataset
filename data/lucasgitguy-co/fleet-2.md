# Lucasgitguy-co/Fleet-2

## Resumen

Fleet-2 es un modelo de reconocimiento automático del habla (ASR, speech-to-text) orientado a dispositivos, desarrollado por Lucasgitguy-co. Se construye sobre la arquitectura Cactus Whistle y se distribuye como un adaptador LoRA sobre Fleet-1, con un tamaño de repositorio de 0,0 GB y un peso aproximadamente de 30 MB según la model card, lo que lo sitúa en la categoría de modelos ligeros para inferencia en local.

El modelo cubre ocho idiomas (inglés, alemán, francés, español, italiano, neerlandés, polaco y coreano) y se entrena mediante destilación a nivel de secuencia a partir de transcripciones generadas por openai/whisper-large-v3-turbo, que actúa como profesor. La incorporación de nuevos corpus (VoxPopuli para los siete idiomas europeos y Zeroth-Korean para el coreano) supone el principal cambio respecto a Fleet-1, que solo empleaba FLEURS.

Su relevancia reciente se debe a que permite transcripción multilingüe con huella de memoria muy reducida, lo que facilita su despliegue en dispositivos modestos o entornos sin GPU. No obstante, los propios resultados publicados muestran una mejora inconsistente frente a Fleet-1, por lo que su adopción debe evaluarse idioma por idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cactus Whistle (adaptador LoRA sobre Fleet-1); detalles internos no disponibles |
| Parametros totales | no disponible (tamano del modelo indicado como 30 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenado con clips de 12 s o menos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, de, fr, es, it, nl, pl, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

Fleet-2 se apoya en la arquitectura Cactus Whistle y se entrena mediante adaptación LoRA, partiendo del modelo base Lucasgitguy-co/Fleet-1. La destilación es a nivel de secuencia, al estilo de Distil-Whisper: el profesor openai/whisper-large-v3-turbo transcribe audio nuevo y Fleet-2 aprende de esas transcripciones. Como Whisper y Whistle emplean tokenizadores distintos, no se igualaron logits. La decodificación del profesor se realizó con idioma forzado, temperatura 0 y sin condicionamiento (no disponible el resto de parámetros).

Los datos de entrenamiento ascendieron a 4326 clips seleccionados de 6400 etiquetados por el profesor: 3014 clips nuevos de VoxPopuli (discurso del Parlamento Europeo) y Zeroth-Korean, y 1312 clips de FLEURS procedentes del entrenamiento de Fleet-1. Todos los clips tienen 12 segundos o menos. El punto de partida se eligió por puntuación de validación entre el modelo coreano de Sky-Kim y Fleet-1, resultando ganador Fleet-1. No se informa de RLHF ni DPO, ni de decodificación especulativa u otras innovaciones adicionales.

## Capacidades

- Reconocimiento automático del habla multilingüe en ocho idiomas: inglés, alemán, francés, español, italiano, neerlandés, polaco y coreano.
- Detecta el idioma automáticamente dentro del motor nativo Cactus durante la evaluación.
- Diseñado para inferencia en el dispositivo ("on-device") con un tamaño muy reducido (unos 30 MB), apto para cómputo con memoria limitada.
- Puede encadenarse con Fleet-Clean-0.36B, un etiquetador de palabras que elimina muletillas, repeticiones y falsos inicios, y corrige la puntuación.
- No se reporta soporte de tool calling, agentes ni razonamiento multistep: es un modelo exclusivamente ASR.
- No disponible el procesamiento de audio de larga duración ni de audio con ruido o conversacional.

## Casos de uso

- Subtitulado y transcripción en local sin GPU: con un peso de unos 30 MB y licencia Apache 2.0, puede ejecutarse en dispositivos con poca memoria para generar transcripciones en entornos de escritorio o embebidos.
- Transcripción de actas parlamentarias: el entrenamiento en VoxPopuli (discurso del Parlamento Europeo) lo hace especialmente adecuado para audio formal y discurso público en los siete idiomas europeos cubiertos.
- Dictado multilingüe en aplicaciones móviles: la detección automática de idioma permite cambiar de español a inglés o francés dentro de una misma aplicación de notas sin configuración manual.
- Pipelines de limpieza de texto post-transcripción: combinado con Fleet-Clean-0.36B, elimina muletillas y corrige puntuación, útil para transcripciones destinadas a documentación o subtítulos.
- Indexación y búsqueda de archivos de audio: permite transcribir lotes de clips cortos (12 s o menos) para construir un índice de búsqueda sobre grabaciones de reuniones o entrevistas.
- Asistencia a la accesibilidad: transcripción en tiempo casi real de clips cortos para personas con dificultades auditivas en dispositivos de bajo coste.
- Pruebas y evaluación de sistemas de voz: como modelo de referencia ligero en comparativas de ASR en entornos académicos o de investigación con recursos limitados.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados). Evaluación sobre 100 clips cortos del conjunto de test de FLEURS por idioma, en el motor nativo Cactus con detección automática de idioma. Menor es mejor.

| Idioma | Metrica | Whistle | Sky-Kim | Fleet-1 | Fleet-2 |
|---|---|---|---|---|---|
| en | WER | 13,86 % | 14,87 % | 14,39 % | 14,50 % |
| de | WER | 22,45 % | 22,71 % | 22,18 % | 22,02 % |
| fr | WER | 22,15 % | 25,73 % | 25,18 % | 24,93 % |
| es | WER | 11,83 % | 11,83 % | 11,93 % | 11,93 % |
| it | WER | 17,44 % | 16,60 % | 16,32 % | 16,66 % |
| nl | WER | 32,95 % | 29,39 % | 29,53 % | 30,06 % |
| pl | WER | 45,38 % | 43,68 % | 43,13 % | 41,62 % |
| ko | CER | no disponible | 33,68 % | 52,35 % | 42,80 % |

Resultados fuera de dominio (in-corpus generalisation; el autor advierte que no es un test completamente independiente):

| Idioma | Fuente | Clips | Whistle | Sky-Kim | Fleet-1 | Fleet-2 |
|---|---|---|---|---|---|---|
| en | VoxPopuli | 50 | 10,56 % | 12,69 % | 10,91 % | 11,98 % |
| de | VoxPopuli | 50 | 17,32 % | 19,66 % | 19,53 % | 18,36 % |
| fr | VoxPopuli | 50 | 13,06 % | 12,24 % | 12,04 % | 13,57 % |
| es | VoxPopuli | 50 | 9,99 % | 11,89 % | 11,70 % | 11,04 % |
| it | VoxPopuli | 50 | 34,45 % | 40,21 % | 38,22 % | 33,19 % |
| nl | VoxPopuli | 50 | 23,06 % | 23,29 % | 23,17 % | 22,95 % |
| pl | VoxPopuli | 50 | 22,02 % | 23,53 % | 22,98 % | 23,53 % |
| ko | Zeroth-Korean | 50 | no disponible | 25,19 % | 15,65 % | 13,24 % |

Fleet-2 mejora a Fleet-1 en 4 de los 8 idiomas (de, fr, pl, ko), pero el autor indica explícitamente que la mejora frente a Fleet-1 no está demostrada y que algunos idiomas pueden empeorar (en, it, nl). En coreano, el modelo no iguala a Sky-Kim.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del modelo es de 30 MB según la model card, lo que sugiere requisitos de memoria muy bajos, aunque no se especifica.
- GPU recomendadas: no disponible; el diseño es para inferencia en dispositivo ("on-device") y puede ejecutarse sin GPU.
- Cabe en GPU de consumo: prerrequisito de memoria mínimo compatible con tarjetas de consumo, aunque no hay datos de consumo exacto.
- Opciones de despliegue: motor nativo Cactus (utilizado para las evaluaciones). No se informan otras opciones (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Fleet-2 | ~30 MB | en, de, fr, es, it, nl, pl, ko | no disponible | Apache 2.0 | Distilado de Whisper-large-v3-turbo; adaptador sobre Fleet-1 |
| Fleet-1 | no disponible | en, de, fr, es, it, nl, pl, ko | no disponible | no disponible | Modelo base; FLEURS solamente |
| Whistle | no disponible | en, de, fr, es, it, nl, pl (sin coreano) | no disponible | no disponible | Arquitectura base Cactus Whistle |
| Sky-Kim | no disponible | incluye coreano | no disponible | no disponible | Modelo coreano de referencia; mejor CER en coreano que Fleet-2 |

## Limitaciones y advertencias

- Los resultados de benchmarks provienen de 100 clips cortos (12 s o menos) por idioma; no son puntuaciones de referencia completas ni pruebas de significancia.
- La precisión en audio largo, ruidoso o conversacional no ha sido medida.
- El autor advierte que la mejora sobre Fleet-1 no está demostrada: Fleet-2 empeora en inglés, italiano y neerlandés en los datos publicados.
- La tabla de VoxPopuli y Zeroth-Korean no es un test independiente, puesto que el modelo se entrenó con otros clips de esos mismos corpus.
- Posible contaminación de los modelos upstream (Whisper) con datos de entrenamiento de FLEURS.
- El coreano está por detrás de Sky-Kim (CER 42,8 % frente a 33,68 %).
- Riesgo de alucinación y errores en transcripciones no documentado; no se informan sesgos conocidos.
- Licencia Apache 2.0: permite uso comercial, pero las restricciones aplicables son las de la licencia del modelo base Fleet-1, no completamente detalladas.
- El repositorio tiene 62 descargas y 0 likes: baja adopción y escasa validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/Fleet-2
- Modelo base Fleet-1: https://huggingface.co/Lucasgitguy-co/Fleet-1
- Fleet-Clean-0.36B: https://huggingface.co/Lucasgitguy-co/Fleet-Clean-0.36B
- Fleet-Clean-0.36B (GGUF): https://huggingface.co/Lucasgitguy-co/Fleet-Clean-0.36B-GGUF
- Colección de reconocimiento del habla: https://huggingface.co/collections/Lucasgitguy-co/speech-recognition-6aef2dcbe0ea208136b0ddc9
- Profesor Whisper-large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Dataset Zeroth-Korean: https://huggingface.co/datasets/Bingsu/zeroth-korean
