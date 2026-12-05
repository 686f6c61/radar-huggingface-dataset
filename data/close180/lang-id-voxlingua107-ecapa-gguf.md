# Close180/lang-id-voxlingua107-ecapa-gguf

## Resumen

`Close180/lang-id-voxlingua107-ecapa-gguf` es una conversión al formato GGUF (precisión F16) del modelo `speechbrain/lang-id-voxlingua107-ecapa` desarrollado por el equipo de SpeechBrain. Se trata de un sistema de identificación de idioma hablado (spoken language identification) capaz de discriminar entre 107 lenguas distintas a partir de audio, no de texto. El modelo original emplea una arquitectura ECAPA-TDNN, un diseño de red neuronal convolucional con atención y estadísticas agrupadas, orientado a tareas de reconocimiento de hablante e idioma.

El modelo resuelve un problema concreto: dado un fragmento de audio de voz, predecir cuál de las 107 lenguas cubiertas se está hablando. Con aproximadamente 21,2 millones de parámetros, es un modelo ligero pensado para integrarse en pipelines de preprocesado de audio, enrutado multilingüe o aplicaciones de escritorio, como la app Close180 Desktop para la que fue convertido.

La relevancia de esta ficha reside en que se trata de una conversión de formato sin reentrenamiento, publicada bajo licencia Apache 2.0, que permite desplegar el modelo en entornos basados en GGUF (por ejemplo, `llama.cpp` o `whisper.cpp` en su variante de audio) sin depender del stack original de SpeechBrain. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado métricas de rendimiento en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (red convolucional con atención y pooling de estadísticas) |
| Parámetros totales | 21.244.679 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantización | F16 (único formato publicado en este repo) |
| Idiomas soportados | 107 lenguas (identificación de idioma hablado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`lang-id-voxlingua107-ecapa-F16.gguf`) |

## Arquitectura y entrenamiento

El modelo base, `speechbrain/lang-id-voxlingua107-ecapa`, utiliza una arquitectura ECAPA-TDNN (Emphasized Channel Attention, Propagation and Aggregation Time Delay Neural Network). Se trata de una red neuronal convolucional 1D sobre características acústicas (típicamente filtros Mel o MFCC), con bloques de atención de canal y agregación de estadísticas (media y desviación típica) para producir un embedding de utterance. Sobre ese embedding se aplica una capa de clasificación que devuelve una distribución de probabilidad sobre las 107 lenguas.

El modelo original fue entrenado por el equipo de SpeechBrain sobre el corpus VoxLingua107, un conjunto de datos de audio de voz recopilado a partir de vídeos de YouTube, con muestras etiquetadas por idioma. La información disponible no detalla el número exacto de horas de entrenamiento, la composición del dataset ni si se aplicaron técnicas de aumento de datos o ajuste fino adicional. La conversión publicada por Close180 no incluye reentrenamiento: únicamente transforma los pesos originales al formato GGUF en precisión F16, manteniendo intactos los parámetros aprendidos. No se documentan innovaciones técnicas adicionales en la model card más allá de la propia conversión de formato.

## Capacidades

- Identificación de idioma hablado entre 107 lenguas a partir de audio de voz.
- Salida de una distribución de probabilidad sobre las 107 clases de idioma.
- Funciona sobre fragmentos de audio cortos, adecuado para clasificación por utterance.
- Modelo ligero (21,2 M de parámetros) apto para ejecución en CPU o GPU de gama baja.
- No realiza transcripción ni traducción: solo clasificación de idioma.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso ni agentes.
- No dispone de modo thinking, visión ni audio generativo.
- Multilingüe en el sentido de que clasifica 107 lenguas, pero no genera texto en ellas.

## Casos de uso

- Enrutado multilingüe en pipelines de ASR: antes de enviar un audio a un modelo de reconocimiento de voz específico por idioma, se usa este clasificador para decidir a qué motor derivarlo, aprovechando sus 107 clases y su bajo coste computacional.
- Preprocesado de datasets de audio: etiquetar automáticamente grandes volúmenes de grabaciones con su idioma para construir corpus filtrados o balanceados, gracias a los 21,2 M de parámetros que permiten procesar en lote en CPU.
- Aplicaciones de escritorio: integración en la app Close180 Desktop (motivo declarado de la conversión) para detectar el idioma del usuario y adaptar la interfaz o el modelo de voz posterior, usando el formato GGUF para evitar dependencias de SpeechBrain.
- Moderación y cumplimiento: detectar el idioma de contenido de audio subido por usuarios para aplicar políticas por región o dirigir a revisores humanos que hablen esa lengua.
- Análisis de call centers: clasificar llamadas entrantes por idioma para enrutarlas al agente adecuado o para generar estadísticas de distribución lingüística, con inferencia ligera en servidores modestos.
- Investigación lingüística: estudiar la distribución de lenguas en corpus de audio de campo, usando el modelo como etiquetador débil y su salida probabilística para analizar casos ambiguos entre lenguas cercanas.
- Filtrado previo en sistemas de traducción de voz: descartar o marcar audios cuyo idioma no esté cubierto por el traductor de destino, evitando costes innecesarios en modelos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión, exactitud por idioma ni comparaciones con otros sistemas de identificación de idioma. Tampoco se documentan latencias ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en F16 (21,2 M de parámetros × 2 bytes ≈ 42,5 MB de pesos, más overhead de activaciones y buffers de audio).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no requiere A100 ni H100. Una GTX 1050, RTX 3050 o incluso una iGPU moderna pueden ejecutarlo.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo de los últimos años, y también en CPU.
- Opciones de despliegue: al estar en formato GGUF, es compatible con runtimes que soporten GGUF para audio (por ejemplo, `llama.cpp` con soporte de audio o `whisper.cpp` en su capa de clasificación, según la implementación concreta). El modelo original se despliega con SpeechBrain. No se documenta soporte específico en vLLM ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño, se espera latencia de milisegundos por fragmento en CPU, pero no se confirma con datos.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Close180/lang-id-voxlingua107-ecapa-gguf | 21,2 M | 107 | GGUF (F16) | Apache 2.0 | Hugging Face (0 descargas) |
| speechbrain/lang-id-voxlingua107-ecapa | 21,2 M | 107 | PyTorch (SpeechBrain) | Apache 2.0 | Hugging Face (modelo base) |
| Modelos de identificación de idioma alternativos | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base del que deriva, que comparte parámetros y licencia pero se distribuye en formato PyTorch para SpeechBrain. No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Es un modelo de clasificación de idioma, no un modelo de lenguaje: no genera texto, no responde preguntas y no soporta tool calling.
- Solo se publica en cuantización F16; no hay versiones Q4, Q5 u otras en este repositorio, lo que limita el ahorro de memoria frente al original.
- No se documentan sesgos del modelo base ni del corpus VoxLingua107 en la información disponible; el corpus original procede de YouTube, lo que puede introducir sesgos de dominio y de representación por lengua.
- Riesgo de confusión entre lenguas cercanas o con pocos datos en el corpus de entrenamiento; no se aportan métricas de error por idioma.
- No se especifica el rendimiento en audio con ruido, música de fondo o habla superpuesta.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base y del corpus VoxLingua107 para usos derivados.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación comunitaria ni de pruebas independientes de la conversión GGUF.
- El hash SHA256 del archivo se proporciona en la model card, lo que permite verificar la integridad de la descarga, pero no se documenta el proceso de conversión ni las herramientas empleadas.
- No se garantiza compatibilidad con todos los runtimes GGUF; la disponibilidad de soporte para este tipo de arquitectura de audio depende de la implementación concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Close180/lang-id-voxlingua107-ecapa-gguf
- Modelo base: https://huggingface.co/speechbrain/lang-id-voxlingua107-ecapa
- SpeechBrain (organización): https://huggingface.co/speechbrain
- Corpus VoxLingua107 (referencia del modelo base): no disponible en la información proporcionada
- Paper o blog del modelo original: no disponible en la información proporcionada
- Demo o repositorio de código adicional: no disponible en la información proporcionada
