# funasr/fa-zh

## Resumen

FA-ZH es un modelo de alineamiento forzado (forced alignment) de audio en mandarín con su transcripción, desarrollado por el equipo de FunASR (Alibaba DAMO Academy) y publicado en Hugging Face bajo el identificador `funasr/fa-zh`. Su función no es transcribir, sino estimar las marcas temporales de inicio y fin (en milisegundos) de cada unidad del texto conocido sobre el audio correspondiente. Es decir, dado un WAV y un fichero de texto con exactamente lo que se dijo, devuelve los intervalos temporales alineados con cada unidad.

El modelo se distribuye dentro del ecosistema FunASR (integrado en ModelScope) y se ejecuta mediante la clase `AutoModel` del paquete `funasr`, con soporte explícito para CPU. El repositorio ocupa aproximadamente 0,2 GB y la model card incluye un ejemplo funcional con audio y transcripción de muestra ("欢迎大家来到魔搭社区进行体验") que devuelve 14 pares de marcas temporales. Es relevante para pipelines de subtitulado, segmentación de audio, generación de datasets de voz y evaluación de sistemas ASR, donde se necesita sincronización precisa entre texto y señal.

La información pública disponible sobre arquitectura interna, número de parámetros y datos de entrenamiento es muy limitada; la model card se centra en el uso práctico y no detalla la arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch; ejecución en CPU documentada) |
| Idiomas soportados | mandarín (zh) |
| Licencia | other / model-license (enlace a FunASR en GitHub) |
| Formato de pesos | checkpoint PyTorch cargado por FunASR (`AutoModel`) |
| Tamano del repositorio | ~0,2 GB |
| Entrada | WAV mono a 16 kHz + transcripción UTF-8 |
| Salida | texto y lista de pares `[inicio_ms, fin_ms]` por unidad |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo (tipo de red, capas, mecanismo de atención ni si emplea un esquema CTC, atención cruzada o híbrido) en la documentación disponible. Tampoco se detallan el volumen de datos de entrenamiento, la composición del corpus ni si hubo etapas de ajuste fino supervisado o preferencias.

Lo que sí documenta la model card es el comportamiento funcional: el modelo recibe un par (audio, texto) y devuelve las marcas temporales de cada unidad del texto. El ejemplo incluido con el repositorio produce 14 pares de intervalos en milisegundos para la frase "欢迎大家来到魔搭社区进行体验", con los tres primeros pares en `[[1190, 1410], [1410, 1610], [1610, 1830]]`. La documentación advierte de que una frase ausente o repetida en la transcripción puede desplazar la alineación, y que la mezcla de escrituras, la puntuación y la normalización pueden alterar el número de unidades devueltas.

## Capacidades

- Alineamiento forzado de audio en mandarín con una transcripción conocida.
- Devolución de marcas temporales por unidad en milisegundos (pares inicio/fin).
- Ejecución en CPU documentada, sin requerir GPU.
- Integración con el ecosistema FunASR mediante `AutoModel(model="funasr/fa-zh", hub="hf", device="cpu")`.
- Entrada de audio en WAV mono a 16 kHz y transcripción en UTF-8.
- Segmentación de audio a partir de los intervalos devueltos (la model card muestra cómo recortar un fragmento con `soundfile`).
- No es un modelo de transcripción: para audio sin texto previo, la model card remite a `funasr/paraformer-zh` para transcribir y corregir el texto antes de alinear.
- No consta soporte de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Subtitulado y sincronización de vídeo: dado un vídeo con guion conocido en mandarín, se extrae el audio a WAV mono de 16 kHz y se alinean las unidades del guion para obtener tiempos de entrada y salida por carácter o palabra, lo que permite generar subtítulos sincronizados sin depender de un ASR completo.
- Generación de datasets de voz etiquetados a nivel de unidad: en la preparación de corpus para TTS o ASR, el modelo permite segmentar grabaciones largas en fragmentos con transcripción exacta y límites temporales precisos, facilitando el entrenamiento supervisado a nivel de fonema o carácter.
- Evaluación de sistemas ASR: comparando los tiempos de alineación obtenidos con la transcripción de referencia frente a los tiempos producidos por un ASR, se pueden detectar inserciones, omisiones y desplazamientos temporales en la salida del sistema evaluado.
- Recorte y extracción de fragmentos concretos: la model card muestra cómo aislar una frase ("欢迎大家") a partir de los intervalos devueltos y guardarla como WAV con `soundfile`, útil para construir clips de entrenamiento o demos a partir de grabaciones largas.
- Verificación de calidad de locuciones: en doblaje o locución profesional, alinear el guion con la grabación permite medir pausas, duración por unidad y detectar frases omitidas o repetidas que desplazan la alineación.
- Indexación y búsqueda temporal en archivos de audio: con las marcas por unidad se puede construir un índice que permita saltar a la posición exacta de una palabra o frase dentro de una grabación larga, útil en archivos de reuniones o clases con transcripción revisada.
- Pipelines de datos en CPU: al ejecutarse en CPU, el modelo puede integrarse en procesos batch de preprocesado de audio en servidores sin GPU, siempre que se disponga de PyTorch y TorchAudio compatibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; la model card documenta ejecución en CPU (`device="cpu"`), por lo que no requiere GPU.
- GPU recomendadas: no disponible; no se especifican GPU concretas.
- Compatibilidad con GPU de consumo: no documentada explícitamente, pero al estar soportada la ejecución en CPU, no es un requisito disponer de GPU.
- Opciones de despliegue: paquete `funasr` con `AutoModel`, junto con `torch`, `torchaudio`, `soundfile` y `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. El repositorio ocupa ~0,2 GB y la primera ejecución descarga el checkpoint.
- Dependencias: se recomienda mantener un par compatible de PyTorch y TorchAudio si ya están instalados.

## Comparativa con modelos similares

| Modelo | Tarea | Idioma | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| funasr/fa-zh | Alineamiento forzado audio-texto | Mandarín | no disponible | no disponible | other / model-license | Hugging Face, ecosistema FunASR |
| funasr/paraformer-zh | Transcripción ASR | Mandarín | no disponible | no disponible | no disponible en la información | Hugging Face, ecosistema FunASR |
| Otros alineadores forzados (p. ej. MFA, Montreal Forced Aligner) | Alineamiento forzado | Múltiples | no disponible | no disponible | no disponible | No disponible en la información proporcionada |

La comparativa con alternativas concretas no está disponible en la información proporcionada. La única referencia directa de la model card es `funasr/paraformer-zh`, que cubre la etapa previa de transcripción cuando no se dispone de texto.

## Limitaciones y advertencias

- No es un modelo de transcripción: requiere una transcripción exacta de lo hablado, en orden. Para audio sin texto hay que transcribir primero (por ejemplo con `funasr/paraformer-zh`) y corregir el resultado.
- Una frase ausente o repetida en la transcripción puede desplazar la alineación; hay que inspeccionar texto e intervalos juntos antes de recortar.
- La mezcla de escrituras, la puntuación y la normalización pueden cambiar el número de unidades devueltas.
- El audio de entrada debe ser WAV mono a 16 kHz según la documentación; otras frecuencias o canales no están soportadas explícitamente.
- La licencia es `other` con nombre `model-license` y enlace a FunASR en GitHub; no se detallan en la información disponible las restricciones concretas para uso comercial, por lo que conviene revisar el enlace de licencia antes de desplegar en producción.
- No se han publicado datos sobre sesgos, tasas de error de alineación ni comportamiento fuera del mandarín.
- No hay información sobre arquitectura, parámetros ni datos de entrenamiento, lo que limita la evaluación técnica en profundidad.
- El ejemplo incluido en la model card advierte de que el intervalo de muestra abarca 1.190–2.010 ms (13.120 muestras a 16 kHz) y recomienda escuchar el recorte y ajustar los límites si es necesario.

## Enlaces

- Hugging Face: https://huggingface.co/funasr/fa-zh
- FunASR en GitHub: https://github.com/modelscope/FunASR
- Enlace de licencia: https://github.com/alibaba-damo-academy/FunASR
- Guía de Python de FunASR: https://www.funasr.com/en/docs/python-api.html
- Modelo de transcripción recomendado para audio sin texto: https://huggingface.co/funasr/paraformer-zh
