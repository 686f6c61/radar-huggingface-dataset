# kjarni-ai/Qwen3-ForcedAligner-0.6B

## Resumen

Qwen3-ForcedAligner-0.6B en la distribucion de kjarni-ai es una copia sin modificar del alineador forzado de Qwen para Qwen3-ASR, reempaquetada para ejecutarse localmente con la libreria Kjarni. Dado un audio y su transcripcion, el modelo devuelve las marcas temporales de inicio y fin de cada palabra con una resolucion de 80 ms. Es, por tanto, un componente de post-procesado de ASR, no un modelo de reconocimiento de voz completo.

El modelo resuelve un problema concreto: convertir transcripciones en texto plano en subtitulos sincronizados, diarizacion aproximada por palabra o indices navegables sobre audio. Con 917.728.896 parametros de peso y un repositorio de 1,8 GB, su tamano permite ejecutarlo en CPU dentro del flujo de Kjarni, lo que lo hace util para pipelines offline donde no se quiere depender de un servicio en la nube.

Su relevancia actual radica en que cubre 11 idiomas (chino, ingles, cantonés, frances, aleman, italiano, japones, coreano, portugues, ruso y espanol) con un unico checkpoint pequeno, bajo licencia Apache 2.0, y se integra con el transcriber Qwen3-ASR de Kjarni para activar marcas de tiempo por palabra y hablantes desde la version 0.9.3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline declarado: token-classification, familia qwen3_asr) |
| Parametros totales | 917.728.896 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en, yue, fr, de, it, ja, ko, pt, ru, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento del alineador: no se indica numero de capas, dimensiones, mecanismo de atencion, volumen de datos de entrenamiento ni si hubo etapas de ajuste fino supervisado o preferencias. Lo unico documentado es que se trata de Qwen/Qwen3-ForcedAligner-0.6B-hf sin cambios, con etiqueta de pipeline token-classification y familia qwen3_asr, lo que sugiere un modelo de clasificacion de tokens sobre representaciones de audio y texto para predecir fronteras de palabra.

El detalle tecnico mas relevante que si aparece es la resolucion temporal de 80 ms por paso, y que en japones, al no haber espacios entre palabras, Kjarni aplica un port del segmentador de nagisa (modelo auxiliar kjarni-ai/nagisa-ja, 13 MB) para partir el texto antes de alinear, replicando el comportamiento del procesador de transformers. El modelo base incluye un processor propio que realiza esa misma segmentacion.

## Capacidades

- Alineacion forzada de audio y transcripcion: devuelve inicio y fin de cada palabra en segundos.
- Resolucion temporal de 80 ms por paso.
- Soporte multilingue en 11 idiomas: chino, ingles, cantonés, frances, aleman, italiano, japones, coreano, portugues, ruso y espanol.
- Integracion con Qwen3-ASR en Kjarni para generar marcas de tiempo por palabra y soporte de hablantes en las transcripciones.
- Ejecucion en CPU y descarga bajo demanda (aproximadamente 1,8 GB) en el primer uso.
- API disponible desde Kjarni en linea de comandos, Python, Rust, C#/C++, Go y FFI.
- Segmentacion de japones mediante el modelo auxiliar kjarni-ai/nagisa-ja.
- En idiomas no cubiertos, los segmentos se devuelven sin palabras alineadas.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Generacion de subtitulos sincronizados (SRT/VTT): transcribir con Qwen3-ASR y pasar el resultado por el alineador para obtener marcas de inicio y fin por palabra con precision de 80 ms, suficiente para subtitulos legibles y para resaltado tipo karaoke.
- Edicion de video y post-produccion: obtener un indice temporal por palabra que permita cortar, buscar o reemplazar fragmentos concretos de una locucion sin revisar el audio manualmente.
- Indexacion y busqueda sobre archivos de audio: almacenar cada palabra con su intervalo temporal para que un buscador devuelva el segundo exacto en el que se pronuncia un termino en podcasts, clases o reuniones.
- Analisis de reuniones y entrevistas: combinar las marcas por palabra con la deteccion de hablantes de Kjarni para construir actas con atribucion de intervenciones y tiempos, util en entornos donde no se puede enviar audio a la nube.
- Investigacion en fonetica y analisis del habla: extraer duraciones por palabra y pausas entre palabras para estudios de ritmo, velocidad de habla o comparativas entre hablantes e idiomas.
- Transcripcion offline en dispositivos o entornos aislados: al ejecutarse en CPU y descargarse una sola vez, encaja en equipos sin GPU o con conectividad restringida, por ejemplo auditoria interna o cumplimiento normativo con datos que no deben salir de la organizacion.
- Evaluacion de calidad de ASR: comparar las fronteras temporales devueltas por distintos transcriptores sobre el mismo audio para detectar desalineaciones o palabras omitidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia cualitativa de la model card es que los tiempos de Kjarni coinciden con los del aligner de transformers en sus clips de prueba, sin cifras asociadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 917.728.896 parametros y pesos safetensors en un repositorio de 1,8 GB, la inferencia en precision completa ronda los 2 GB de memoria y en cuantizacion de 8 bits o 4 bits se reduciria aproximadamente a la mitad o a un cuarto, aunque esos formatos no estan documentados para este checkpoint.
- GPU recomendadas: no disponibles en la documentacion; el modelo esta pensado para ejecutarse en CPU dentro de Kjarni.
- Cabe en GPU de consumo: si, por volumen de parametros cabe en tarjetas con 4 GB o mas de VRAM, aunque la unica ruta de despliegue documentada es CPU via Kjarni.
- Opciones de despliegue: Kjarni (CLI, Python, Rust, C#, C++, Go) y, al ser una copia sin cambios de Qwen/Qwen3-ForcedAligner-0.6B-hf, la ruta de transformers propia del modelo base. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; solo se indica ejecucion en CPU y que las marcas se producen en pasos de 80 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/Qwen3-ForcedAligner-0.6B | 917.728.896 | no disponible | 11 | Apache 2.0 | Hugging Face y libreria Kjarni |
| Qwen/Qwen3-ForcedAligner-0.6B-hf | 0.6B (metadatos no disponibles) | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face y transformers |
| Otros alineadores forzados (por ejemplo, familias tipo wav2vec2 CTC o Montreal Forced Aligner) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y a categorias genericas: la informacion proporcionada no incluye datos verificables de otros alineadores que permitan contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo de reconocimiento de voz: necesita el audio y su transcripcion ya generada; no transcribe por si mismo.
- Cobertura limitada a 11 idiomas; en el resto, Kjarni devuelve segmentos sin palabras alineadas.
- El japones requiere el modelo auxiliar kjarni-ai/nagisa-ja (13 MB) para segmentar palabras, con la dependencia adicional que ello implica.
- La resolucion temporal es de 80 ms, insuficiente para tareas que exijan precision de milisegundos (por ejemplo, sincronizacion musical o analisis de consonantes aisladas).
- No se documentan sesgos conocidos, pero el checkpoint procede de Qwen3-ASR y hereda los sesgos y limitaciones de su corpus de entrenamiento, no descritos en la model card.
- Riesgo de alucinacion: no aplica como generacion de texto, pero si pueden producirse alineaciones erroneas cuando la transcripcion no coincide con el audio (palabras omitidas, insertadas o mal escritas).
- Uso comercial permitido por la licencia Apache 2.0, siempre que las restricciones del modelo base sean compatibles, lo cual la model card afirma al ser "Apache 2.0, as the original".
- La model card no ofrece datos de benchmarks ni de latencia, por lo que cualquier decision en produccion exige una evaluacion propia sobre audio del dominio objetivo.
- La integracion de coreano y japones exige versiones minimas de Kjarni (0.9.6 y 0.9.7 respectivamente); versiones anteriores pueden no soportarlo correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kjarni-ai/Qwen3-ForcedAligner-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B-hf
- Segmentador japones auxiliar: https://huggingface.co/kjarni-ai/nagisa-ja
- Sitio de Kjarni: https://kjarni.ai
- Repositorio y releases de Kjarni: https://github.com/kjarni-ai/kjarni
- Cliente Go: https://github.com/kjarni-ai/kjarni-go
- Audio de ejemplo: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/asr_en.wav
