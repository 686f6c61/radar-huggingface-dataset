# AEmotionStudio/dettato-models

## Resumen

dettato es un sistema de transcripción musical automática (audio a MIDI) desarrollado por KobiMusic. Convierte una grabación de audio en pistas MIDI etiquetadas por instrumento más una pista de batería, mediante una cadena de cuatro modelos: afinado (tuning), transcripción (transcriber), reparación de evidencia (evidence repairer) y agrupación (grouper), más un modelo específico de batería para fuentes grabadas a 40 kHz o más.

El repositorio `AEmotionStudio/dettato-models` es un espejo (mirror) de los cuatro modelos originales de KobiMusic, preparado por Æmotion Studio para que el descargador de la aplicación MAESTRO disponga de una fuente estable. Los archivos son byte a byte idénticos a los de origen, ya en formato safetensors, y se incluye un `sha256.json` con el hash de cada archivo. El código de inferencia que ejecuta MAESTRO está vendorizado desde GitHub `kobimusic/dettato` en la versión v2.0.1.

La relevancia de este espejo es de disponibilidad y reproducibilidad: fija revisiones concretas de los cuatro componentes bajo una única fuente con licencia Apache-2.0, aunque conviene tener en cuenta que parte de los datos de entrenamiento originales (MUSDB18, IRMAS, MUSDB18-HQ) tienen términos de uso no comercial que la licencia de los pesos no sustituye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de transcripción musical; cadena de cuatro componentes: tuning, transcriber, evidence, grouper, más modelo de batería) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de audio, no de texto) |
| Licencia | Apache-2.0 (pesos y código); los datos de entrenamiento conservan sus propias licencias |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura interna en la información proporcionada. El sistema se organiza como un pipeline de cuatro modelos más un modelo de batería: afinado → transcriber → evidence repairer → grouper, con un modelo de batería dedicado para fuentes grabadas a 40 kHz o más. Cada componente se distribuye en su propia carpeta (`transcriber/`, `evidence/`, `grouper/`, `drums/`) con `config.json`, `model.safetensors` y la model card original.

En cuanto a datos de entrenamiento, la model card indica que el grouper se entrenó parcialmente con MUSDB18 e IRMAS, datasets publicados solo para investigación no comercial, y que la parte orquestal del modelo de batería también vio grabaciones sin batería de MUSDB18-HQ. No se dispone de información sobre número de tokens, composición completa del dataset ni sobre técnicas de ajuste como RLHF o DPO.

## Capacidades

- Transcripción musical automática de audio a MIDI.
- Separación en pistas MIDI etiquetadas por instrumento.
- Generación de una pista de batería dedicada.
- Soporte multi-instrumento.
- Procesamiento de fuentes grabadas a 40 kHz o más mediante el modelo de batería específico.
- Cadena de reparación de evidencia y agrupación para consolidar las notas transcritas.
- No se dispone de información sobre soporte de tool calling, agentes, capacidades multilingües ni modos especiales de razonamiento.

## Casos de uso

- Transcripción de grabaciones para producción musical: el pipeline convierte una mezcla en pistas MIDI separadas por instrumento, lo que permite editar, reorquestar o reutilizar partes en un DAW sin transcribir a mano.
- Generación de partituras y tablaturas: a partir del MIDI etiquetado por instrumento se pueden derivar partituras o tablaturas para músicos y docentes.
- Análisis musicológico y educativo: la separación por instrumento facilita estudiar arreglos, voicings y patrones rítmicos de grabaciones existentes.
- Extracción de pistas de batería: el modelo de batería dedicado permite obtener un MIDI de batería a partir de fuentes grabadas a 40 kHz o más, útil para sustituir o reforzar baterías en remezclas.
- Integración en aplicaciones de escritorio: el espejo está pensado para el descargador de MAESTRO, de modo que la aplicación puede obtener los cuatro modelos desde una fuente estable con hashes verificables.
- Reproducibilidad de pipelines de investigación: al fijar revisiones concretas (`a0d1e354`, `5633f28e`, `5a94cea2`, `97801f23`) y publicar `sha256.json`, se facilita replicar experimentos de transcripción musical.
- Archivado y preservación: el espejo asegura disponibilidad de los pesos aunque cambie el repositorio upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería `dettato` (library_name: dettato) y el código vendorizado desde GitHub `kobimusic/dettato` v2.0.1; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Tamano del repositorio: 0.1 GB, lo que sugiere que los pesos son ligeros y podrían caber en hardware modesto, aunque no se confirma en la información disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, existirían otros sistemas de transcripción musical automática (audio a MIDI), pero no se aportan datos de parámetros, contexto, rendimiento ni licencia que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Los datos de entrenamiento del grouper (MUSDB18, IRMAS) y del modelo de batería (MUSDB18-HQ) tienen términos de uso no comercial; la licencia Apache-2.0 de los pesos no sustituye esas condiciones, lo que puede afectar al uso comercial.
- Este repositorio es un espejo no afiliado a KobiMusic; para benchmarks, límites y citación hay que consultar las model cards upstream y el repositorio de GitHub.
- No se dispone de información sobre sesgos, tasas de alucinación ni precisión de transcripción.
- No se dispone de detalles sobre límites de duración de audio, frecuencia de muestreo admitida (salvo la mención a 40 kHz o más para el modelo de batería) ni requisitos de formato de entrada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se incluyen las imágenes `figures/` de las model cards originales en el espejo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AEmotionStudio/dettato-models
- Modelo upstream transcriber: https://huggingface.co/kobimusic/dettato
- Modelo upstream evidence: https://huggingface.co/kobimusic/dettato-evidence
- Modelo upstream grouper: https://huggingface.co/kobimusic/dettato-grouper
- Modelo upstream drums: https://huggingface.co/kobimusic/dettato-drums
- Repositorio de código: https://github.com/kobimusic/dettato
