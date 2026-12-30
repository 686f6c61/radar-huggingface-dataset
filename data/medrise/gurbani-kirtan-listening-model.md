# MedRise/gurbani-kirtan-listening-model

## Resumen

`gurbani-kirtan-listening-model` es una copia sin modificar del modelo de reconocimiento automático del habla `Gurbani-AI-sevadaar/sttm-asr-conformer-v3`, publicada por el usuario MedRise bajo licencia Apache 2.0. Está orientado a la transcripción de lengua punyabí (`pa`) en el contexto de la escucha de kirtan gurbani, es decir, la recitación y el canto devocional sikh.

El modelo se distribuye en formato ONNX (tamaño de repositorio aproximado de 0,1 GB) y se etiqueta con el pipeline `automatic-speech-recognition`. La model card no aporta información técnica adicional más allá de la declaración de licencia y de la referencia al modelo original; todos los detalles de arquitectura, entrenamiento y rendimiento deben consultarse en el repositorio de origen.

Su relevancia es limitada pero específica: cubre un nicho lingüístico y cultural poco representado en los sistemas ASR comerciales, y lo hace con pesos en formato ONNX, lo que facilita su despliegue en entornos de inferencia ligeros sin depender del ecosistema de PyTorch.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre del modelo original sugiere Conformer, dato no confirmado en la información proporcionada) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | punyabí (`pa`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo. El identificador del modelo original (`sttm-asr-conformer-v3`) apunta a un modelo de tipo Conformer, habitual en tareas de reconocimiento automático del habla, pero no se dispone de confirmación explícita ni de datos sobre número de capas, dimensión de los estados ocultos o mecanismo de atención.

Tampoco se han publicado en la información disponible datos sobre el corpus de entrenamiento (horas de audio, composición del dataset, proceso de anotación), ni sobre si se aplicó algún tipo de ajuste fino supervisado o técnicas de aumento de datos. El único dato operativo relevante es que el repositorio contiene una copia sin modificar de los pesos originales del proyecto Gurbani-AI-sevadaar.

## Capacidades

- Reconocimiento automático del habla en punyabí (`pa`), orientado a recitación y canto gurbani.
- Transcripción de audio a texto mediante el pipeline `automatic-speech-recognition`.
- Ejecución en formato ONNX, compatible con runtimes de inferencia que no requieren PyTorch.
- No se documentan capacidades de generación de texto, razonamiento, código o matemáticas: el modelo es exclusivamente ASR.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente.
- No se documenta modo de razonamiento ni etiquetas think.
- Capacidades multilingües: no disponibles; solo se declara punyabí.

## Casos de uso

- Transcripción de grabaciones de kirtan en gurdwaras: el modelo puede procesar audio de recitación devocional y convertirlo en texto punyabí, lo que facilita archivar y buscar sesiones largas de kirtan.
- Subtitulado de vídeos y directos de kirtan: permite generar subtítulos automáticos en punyabí para retransmisiones de ceremonias sikh, reduciendo el trabajo manual de transcripción.
- Indexación de archivos de audio históricos: digitalizar colecciones de grabaciones gurbani y hacerlas consultables por texto para investigadores y comunidades.
- Asistencia a la comprensión en entornos educativos: apoyar a estudiantes de punyabí o de tradición sikh con transcripciones de referencia de recitaciones y textos.
- Despliegue en dispositivos de bajo consumo: al distribuirse en ONNX, puede integrarse en aplicaciones de escritorio o servidores ligeros mediante ONNX Runtime, sin necesidad de GPUs de gran tamaño.
- Creación de herramientas comunitarias de búsqueda: indexar transcripciones para localizar versos o pasajes concretos dentro de un corpus de kirtan.
- Evaluación comparativa de ASR multilingüe: servir como baseline específico para medir el rendimiento de sistemas generalistas en punyabí y en dominio religioso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con un repositorio de 0,1 GB, el modelo es muy ligero, pero no se detalla la memoria necesaria ni la cuantización empleada.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no disponible, aunque el tamaño del repositorio indica que sería viable en hardware modesto; no hay confirmación de requisitos mínimos.
- Opciones de despliegue: ONNX Runtime es la opción directa dada la naturaleza del formato. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedRise/gurbani-kirtan-listening-model | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (ONNX) |
| Gurbani-AI-sevadaar/sttm-asr-conformer-v3 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas ASR en punyabí de código abierto | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de benchmarks ni de otros modelos comparables en punyabí, por lo que no es posible ofrecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos known: no se documentan sesgos específicos, pero al ser un modelo entrenado en un dominio concreto (gurbani), su rendimiento fuera de ese dominio lingüístico y acústico es incierto.
- Riesgo de alucinación: los modelos ASR pueden producir transcripciones incorrectas o inventar palabras cuando el audio es ruidoso; no se han publicado tasas de error (WER/CER).
- Limitaciones de idioma: solo se declara punyabí (`pa`); no hay soporte documentado para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, con obligación de conservar avisos de licencia y atribución. El repositorio es una copia sin modificar del modelo original, por lo que las obligaciones de atribución se aplican a los autores originales.
- Caveat para producción: la model card no incluye información sobre preprocesado de audio, tasa de muestreo esperada ni formato de entrada exacto; además, el repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria.
- La fecha de creación es el 26 de diciembre de 2026, por lo que el modelo es muy reciente y no hay evidencia pública de calidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MedRise/gurbani-kirtan-listening-model
- Modelo original (referenciado en la model card): https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-conformer-v3
