# Christeck/ZF-AIM

## Resumen

ZF-AIM (Acoustic Interaction Model) es un modelo generativo de audio desarrollado por el Earth Species Project en colaboración con la Universidad McGill (Logan James, Sarah Woolley y colegas). Su propósito es mantener interacciones vocales bidireccionales en tiempo real con pinzones cebra vivos: escucha los llamados del ave y responde con vocalizaciones propias, imitando el ritmo y la flexibilidad de un pinzón real. El modelo predice tres elementos en cada turno: quién será el siguiente en llamar, qué token de llamado sigue y cuánto tiempo de espera hay antes de la siguiente vocalización.

El modelo se ha entrenado con más de 1,5 millones de vocalizaciones de hembras de pinzón cebra, lo que equivale a más de 1.000 horas de interacción registradas en la Universidad McGill. Se distribuye como un archivo comprimido de 26,6 GB que contiene checkpoints, código de modelado, recetas de entrenamiento de Encodec basadas en audiocraft v1.3.0, herramientas de reproducción en tiempo real y metadatos para la evaluación de predicción de siguientes llamados.

Este repositorio de Hugging Face es un espejo no oficial byte a byte del release canónico publicado en Zenodo. La relevancia del modelo radica en su enfoque: no es un modelo de lenguaje de propósito general, sino un sistema especializado en comunicación interespecie, un campo emergente que combina bioacústica, modelado generativo de audio y aprendizaje de interacción. La licencia MIT facilita su reutilización y verificación por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje de audio generativo con codificador Encodec (basado en audiocraft v1.3.0); componentes de predicción de siguiente llamador, siguiente token de llamado y tiempo de espera |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés, según metadatos); el dominio principal es audio de pinzón cebra |
| Licencia | MIT (Copyright © 2026 Earth Species Project) |
| Formato de pesos | Checkpoints dentro de `zf_aim_release.zip` (26,6 GB); formato interno no especificado |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un modelo de lenguaje de audio generativo que emplea un codificador Encodec, con recetas de entrenamiento derivadas de audiocraft v1.3.0. El sistema incluye varios componentes: codificación de llamados, modelos de interacción, identificación de ave y entrenamiento de diarización. El modelo predice de forma conjunta el siguiente llamador, el siguiente token de llamado y el tiempo de espera, lo que sugiere una formulación autoregresiva multiobjetivo sobre secuencias de tokens de audio.

El entrenamiento se realizó sobre más de 1,5 millones de vocalizaciones de hembras de pinzón cebra, acumulando más de 1.000 horas de interacción recogidas en la Universidad McGill. No se especifica en la información proporcionada el número exacto de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. El repositorio incluye un directorio `StreamPlayback/` para reproducción en tiempo real durante experimentos en vivo, lo que indica que el sistema está diseñado para baja latencia en interacción con animales reales.

## Capacidades

- Generación de audio vocal: produce llamados de pinzón cebra sintéticos a partir del contexto de interacción.
- Interacción bidireccional en tiempo real: escucha llamados y responde con la timing adecuada.
- Predicción de siguiente llamador: identifica qué ave (o el modelo) intervendrá a continuación.
- Predicción de siguiente token de llamado: modela la secuencia acústica del llamado.
- Predicción de tiempo de espera: estima la latencia hasta la siguiente vocalización.
- Identificación de ave y diarización: distingue entre individuos en grabaciones de audio.
- Reproducción en vivo: incluye herramientas de StreamPlayback para experimentos con aves reales.
- Capacidades multilingües: no disponibles; el dominio es exclusivamente bioacústico.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible en el sentido de agentes de propósito general; el modelo implementa un bucle de interacción multi-turno específico del dominio.

## Casos de uso

- Investigación en comunicación animal: el modelo permite estudiar cómo las hembras de pinzón cebra modulan sus llamados en función del interlocutor, generando respuestas controladas y reproducibles en experimentos de laboratorio.
- Experimentos de interacción en vivo: gracias al módulo StreamPlayback, se puede integrar en montajes de laboratorio para que el modelo converse con aves reales y registrar la dinámica de turnos con latencias medidas.
- Análisis de diarización y identificación individual: el componente de bird ID y diarización permite segmentar grabaciones de colonias y atribuir llamados a individuos concretos, útil en estudios de estructura social.
- Benchmarking de predicción de siguientes llamados: el directorio `zf_aim_data/` incluye metadatos para evaluar la capacidad de predecir el siguiente llamador y el siguiente token, lo que sirve como referencia para nuevos modelos bioacústicos.
- Generación de estímulos acústicos para experimentos de playback: los llamados sintéticos se pueden usar como estímulos controlados en estudios de percepción y respuesta conductual.
- Desarrollo de modelos de comunicación interespecie: sirve como base metodológica para extender el enfoque a otras especies con datasets de vocalizaciones etiquetadas.
- Reproducibilidad y verificación: al ser un espejo byte a byte con MD5 publicado, facilita la replicación de resultados del paper asociado en entornos con acceso limitado a Zenodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El release completo ocupa 26,6 GB en disco, pero no se especifica el tamaño de los checkpoints individuales ni su huella en memoria.
- GPU recomendadas: no disponible. Dado que el sistema incluye un codificador Encodec y modelos de interacción, se requiere al menos una GPU con memoria suficiente para cargar los checkpoints; no se documentan modelos concretos.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: el repositorio incluye código propio en `ZebraFinchModeling-Internal/` y `StreamPlayback/`, además de recetas de audiocraft. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible, aunque el diseño orientado a interacción en tiempo real con aves sugiere requisitos de baja latencia no cuantificados en la información.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (modelos de lenguaje de audio para comunicación interespecie con pinzón cebra).

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se limita a hembras de pinzón cebra; el comportamiento con machos u otras especies no está documentado.
- Riesgo de alucinación: como modelo generativo de audio, puede producir llamados que no correspondan a patrones biológicamente válidos; no se documentan métricas de fidelidad acústica.
- Limitaciones de contexto o idioma: el dominio es exclusivamente audio de pinzón cebra; no es un modelo de texto ni multilingüe a pesar de la etiqueta `en`.
- Restricciones de licencia: MIT permite uso comercial y redistribución con atribución; sin embargo, el uso con animales vivos requiere cumplir la normativa de bienestar animal y los protocolos éticos de la institución correspondiente.
- Caveat para producción: este repositorio es un espejo no oficial; para citas y verificación debe usarse la fuente canónica en Zenodo. No hay pipeline declarado en Hugging Face ni garantías de mantenimiento del espejo.
- Falta de documentación técnica: no se especifican parámetros totales, contexto, cuantizaciones ni formatos de pesos, lo que dificulta la planificación de despliegue.

## Enlaces

- Repositorio Hugging Face (espejo no oficial): https://huggingface.co/Christeck/ZF-AIM
- Fuente canónica en Zenodo: https://doi.org/10.5281/zenodo.23024019
- Preprint bioRxiv: bioRxiv 2026.02.12.705387
- Earth Species Project: no disponible en la información proporcionada
- Repositorio de código oficial: no disponible (el código se distribuye dentro del ZIP)
