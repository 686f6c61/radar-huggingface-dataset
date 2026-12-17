# HundredKicks/faster-whisper-IndicWhisper-Medium-Marathi

## Resumen

faster-whisper-IndicWhisper-Medium-Marathi es una conversión a CTranslate2 del modelo HundredKicks/IndicWhisper-Medium-Marathi, un ajuste fino de openai/whisper-medium especializado en reconocimiento automático del habla (ASR) en marathi. Lo publica el usuario HundredKicks y está pensado para su uso con la librería faster-whisper, que ofrece inferencia más rápida y con menor consumo de memoria que la implementación original de Whisper.

El modelo resuelve la transcripción de audio en marathi, un idioma con recursos limitados en sistemas ASR genéricos. Al derivar de whisper-medium (arquitectura transformer encoder-decoder de OpenAI), hereda la estructura y el pipeline de Whisper, pero el ajuste fino lo especializa en un único idioma. La conversión a float16 en formato CTranslate2 permite desplegarlo en entornos de producción con latencias reducidas y opciones de cuantización adicional en tiempo de carga.

Es relevante para desarrolladores que necesiten transcripción en marathi en aplicaciones reales (subtitulado, atención al cliente, análisis de llamadas) y que quieran aprovechar el ecosistema faster-whisper sin reentrenar. El repositorio ocupa 1,5 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium) |
| Parametros totales | No disponible (whisper-medium tiene aproximadamente 769 M; dato no confirmado en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | float16 en pesos; int8 e int8_float16 en tiempo de carga |
| Idiomas soportados | Marathi (mr) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (para faster-whisper) |

## Arquitectura y entrenamiento

El modelo es una conversión de HundredKicks/IndicWhisper-Medium-Marathi, que a su vez es un ajuste fino de openai/whisper-medium para reconocimiento del habla en marathi. Whisper emplea una arquitectura transformer encoder-decoder entrenada originalmente por OpenAI sobre datos de audio etiquetados a gran escala; el ajuste fino adapta los pesos al idioma marathi.

La conversión se realizó con el `TransformersConverter` de CTranslate2 usando `quantization="float16"`, lo que produce pesos en precisión float16 listos para faster-whisper. No se dispone de información sobre el conjunto de datos de ajuste fino, el número de tokens de audio, ni si se aplicaron técnicas de RLHF o DPO. La innovación práctica del repositorio es la propia conversión a CTranslate2, que habilita inferencia acelerada y cuantización en carga (int8/int8_float16) sin modificar el modelo base.

## Capacidades

- Reconocimiento automático del habla en marathi (transcripción de audio a texto).
- Compatible con el pipeline `automatic-speech-recognition` de Hugging Face y con faster-whisper.
- Soporte de cuantización en tiempo de carga a int8 e int8_float16 para reducir memoria y acelerar la inferencia.
- Uso en GPU y CPU mediante CTranslate2.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al marathi según la model card.

## Casos de uso

- Subtitulado automático de vídeo en marathi: el modelo transcribe pistas de audio a texto que después se sincronizan como subtítulos, aprovechando la velocidad de faster-whisper para procesar lotes de vídeo.
- Atención al cliente por voz en marathi: transcripción de llamadas o mensajes de voz para alimentar sistemas de análisis, búsqueda o clasificación de incidencias.
- Análisis de llamadas y reuniones: generación de transcripciones para actas, búsqueda de palabras clave y extracción de información en entornos donde el marathi es el idioma principal.
- Accesibilidad: conversión de contenido hablado en marathi a texto para personas con discapacidad auditiva o para indexación de contenidos.
- Pipeline de datos para entrenamiento de modelos de lenguaje en marathi: transcripción masiva de corpus de audio para construir datasets de texto.
- Despliegue en entornos con recursos limitados: al soportar int8 en carga, puede ejecutarse en CPU o GPU modestas para transcripción por lotes en servidores sin aceleradores dedicados.
- Integración en aplicaciones móviles o de escritorio mediante faster-whisper: transcripción local sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia, whisper-medium en float16 ronda los 1,5 GB de pesos; con int8 la huella se reduce aproximadamente a la mitad.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del modelo, cabría en GPU consumer como RTX 3060, RTX 4070 o RTX 4090, así como en A100, H100, T4 o L4, aunque el autor no lo documenta.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM según la cuantización, aunque no hay datos confirmados.
- Opciones de despliegue: faster-whisper (CTranslate2), con soporte de `compute_type="int8"` o `"int8_float16"` en GPU. No se indica compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| faster-whisper-IndicWhisper-Medium-Marathi | No disponible (base whisper-medium) | No disponible (ventanas de 30 s) | Marathi | MIT | Hugging Face |
| openai/whisper-medium | ~769 M (no confirmado) | Ventanas de 30 s | Multilingüe | MIT | Hugging Face |
| HundredKicks/IndicWhisper-Medium-Marathi | No disponible | No disponible | Marathi | MIT | Hugging Face |
| faster-whisper (conversión de whisper-medium) | No disponible | Ventanas de 30 s | Multilingüe | MIT | Hugging Face / GitHub |

El modelo se diferencia de whisper-medium original por estar especializado en marathi y por el formato CTranslate2; frente a IndicWhisper-Medium-Marathi, la ventaja es la inferencia acelerada con faster-whisper. No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Modelo especializado en un único idioma (marathi); no debe esperarse buen rendimiento en otros idiomas.
- No se han publicado benchmarks que permitan verificar la calidad de transcripción frente al modelo base o a alternativas.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o vocabulario técnico, como es habitual en modelos Whisper.
- La model card no documenta sesgos específicos ni composición del dataset de ajuste fino.
- Licencia MIT: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones de los modelos base (openai/whisper-medium, también MIT).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- La fecha de creación y actualización indicada (diciembre de 2026) debe verificarse antes de confiar en el artefacto.
- No se documenta soporte para otras tareas de Whisper (traducción, detección de idioma) ni para formatos distintos de CTranslate2.

## Enlaces

- Hugging Face: https://huggingface.co/HundredKicks/faster-whisper-IndicWhisper-Medium-Marathi
- Modelo fuente: https://huggingface.co/HundredKicks/IndicWhisper-Medium-Marathi
- Modelo base: https://huggingface.co/openai/whisper-medium
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
