# epoch-discovery/ep-hindi-tts

## Resumen

ep-hindi-tts es un modelo de síntesis de voz (text-to-speech) para hindi, publicado por epoch-discovery y obtenido mediante ajuste fino del modelo de texto google/gemma-3-270m. El objetivo es generar audio hablado en hindi (devanagari) directamente en dispositivos locales, sin conexión a la nube, lo que lo sitúa en el segmento de TTS ligero para CPU, edge y Mac.

El modelo combina un backbone Gemma 3 de 270 millones de parámetros con un códec neuronal de audio (etiquetado como neucodec en el repositorio), y el conjunto de pesos alcanza unos 352 millones de parámetros (352.028.416 según los metadatos del Hub), con un repositorio de 1,1 GB en formato safetensors. Su relevancia actual reside en que ofrece una alternativa de pequeña huella para accesibilidad y tecnología asistiva en hindi, un idioma con menos cobertura de calidad en el ecosistema TTS abierto.

El acceso está restringido: requiere aceptar las condiciones de la licencia Gemma en Hugging Face antes de la descarga. El modelo está orientado a entornos con recursos limitados, no a clústeres de GPU de altas prestaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer (Gemma 3) con códec neuronal de audio (neucodec) para síntesis de voz |
| Parametros totales | 352.028.416 (pesos completos según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Hindi (hi) |
| Licencia | Gemma (gated, requiere aceptación de condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-270m, un transformer pequeño de la familia Gemma 3, y se ajusta para la tarea de síntesis de voz en hindi. La salida de audio se modela mediante un códec de audio neuronal (neucodec), siguiendo el patrón habitual de TTS basado en tokens de audio: el texto en hindi se codifica, el modelo predice tokens de audio y el códec los reconstruye como forma de onda. El repositorio pesa 1,1 GB y los metadatos del Hub reportan 352.028.416 parámetros totales, por encima de los 270 millones del backbone, lo que es coherente con la inclusión de los componentes de audio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del corpus de hindi, ni la existencia de etapas de RLHF o DPO. Tampoco hay datos públicos sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). La ficha se limita a lo declarado en los metadatos del repositorio.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en hindi escrito en devanagari.
- Generación de audio ejecutable en local, sin conexión a servicios externos (offline).
- Diseñado para ejecución en CPU, dispositivos edge y Mac, según los tags del repositorio.
- Orientado a accesibilidad y tecnología asistiva (lectura de texto en hindi para personas con discapacidad visual o dificultades de lectura).
- Modelo de un solo idioma (hindi); no se declara soporte multilingüe.
- No se declaran capacidades de tool calling, agentes, visión, audio de entrada, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Lectores de pantalla para hindi: el modelo puede convertir texto de aplicaciones, webs o documentos en voz sintetizada localmente en CPU, lo que permite integrarlo en sistemas de accesibilidad sin depender de API en la nube.
- Tecnología asistiva en dispositivos de bajo coste: al ejecutarse offline en edge y Mac, es apto para dispositivos con recursos limitados donde no es viable un modelo TTS grande.
- Aplicaciones educativas en hindi: narración de contenidos de aprendizaje (textos, ejercicios, cuentos) en entornos sin conectividad, como escuelas rurales, usando el modelo en local.
- Automatización de avisos y notificaciones: generación de mensajes de voz en hindi para sistemas internos o kioscos, pregenerando audio o sintetizándolo en tiempo de ejecución en el propio dispositivo.
- Prototipado de asistentes de voz en hindi: como componente TTS inicial en pipelines de investigación, al ser un modelo pequeño y de acceso controlado pero descargable.
- Generación de audio para contenidos de audio-libro en hindi a pequeña escala: síntesis por lotes en estaciones de trabajo con CPU, sin coste de inferencia en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay métricas de calidad de voz (MOS, WER de reconocimiento sobre el audio generado), ni comparativas numéricas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 352 millones de parámetros en safetensors, la inferencia en precisión completa ronda los 1,4 GB de memoria (2 bytes por parámetro) más el overhead del códec de audio; las cuantizaciones no están documentadas en el repositorio.
- GPU recomendadas: no se especifican. Por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4090) puede alojar el modelo con holgura; también es viable en CPU, que es el objetivo declarado.
- Cabe en GPU consumer: sí, por el tamaño de los pesos, aunque no hay guía oficial de despliegue.
- Opciones de despliegue: no disponibles en la información; el pipeline del Hub es text-to-speech y los pesos están en safetensors. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ep-hindi-tts | 352.028.416 | no disponible | Hindi | Gemma (gated) | Hugging Face (acceso restringido) |
| Alternativas TTS para hindi | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la búsqueda proporcionada; no se ofrecen datos que no estén verificados.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar las condiciones de la licencia Gemma en Hugging Face; no es descargable sin autenticación.
- Licencia Gemma: existen restricciones y obligaciones específicas para uso comercial y redistribución que deben revisarse antes de integrar el modelo en producción.
- Un solo idioma: el modelo solo declara hindi (hi); no se garantiza comportamiento en castellano ni en otros idiomas.
- Sin benchmarks publicados: no hay evidencia numérica de calidad de síntesis (naturalidad, prosodia, inteligibilidad) ni de robustez ante texto fuera de dominio.
- Sin datos de entrenamiento: se desconoce el corpus utilizado, por lo que no se pueden evaluar sesgos de pronunciación, cobertura dialectal del hindi ni posibles artefactos en nombres propios o números.
- Riesgo de errores de pronunciación y alucinación de audio ante entradas anómalas, texto mal formado o caracteres fuera de devanagari, dado que no hay documentación al respecto.
- Longitud de contexto no disponible: se desconoce el máximo de texto procesable por llamada, lo que limita planificar la segmentación de textos largos.
- Repositorio con pocas descargas (7) y sin likes: no hay evidencia de uso comunitario ni de mantenimiento continuado.
- No se documentan cuantizaciones ni formatos alternativos a safetensors, lo que puede complicar el despliegue en entornos con herramientas que esperan GGUF u otros formatos.

## Enlaces

- Hugging Face: https://huggingface.co/epoch-discovery/ep-hindi-tts
- Modelo base: https://huggingface.co/google/gemma-3-270m
- Licencia Gemma: https://ai.google.dev/gemma/terms
