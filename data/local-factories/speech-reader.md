# local-factories/speech-reader

## Resumen

`local-factories/speech-reader` no es un modelo entrenado por su autor, sino un espejo de descarga (download mirror) que aloja copias byte a byte de archivos publicados por terceros. En concreto, el repositorio contiene una copia sin modificaciones de `openai/whisper-small` (revision 973afd24), el modelo de reconocimiento automatico del habla (ASR) desarrollado por OpenAI. El autor declara explicitamente que no ha reentrenado, convertido ni editado ningun archivo, y que cada fichero conserva el mismo SHA-256 que el original.

El interes practico del repositorio es limitado pero claro: ofrece un punto de descarga alternativo de Whisper Small con la misma licencia permisiva (Apache-2.0 en la model card, MIT en codigo y pesos) y sin dependencia del repositorio original de OpenAI. No aporta mejoras de rendimiento, ni cuantizaciones nuevas, ni ajustes finos; su valor es la disponibilidad y la verificabilidad de la integridad del contenido.

Whisper Small es un modelo transformer encoder-decoder de aproximadamente 244 millones de parametros, disenado para transcripcion multilingue y traduccion de voz a texto. Al tratarse de un espejo, todas las especificaciones tecnicas corresponden al modelo original de OpenAI y no a un desarrollo propio del autor del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper, OpenAI) |
| Parametros totales | 244 millones (whisper-small) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1500 posiciones de audio (ventana de 30 segundos de audio) |
| Tipos de cuantizacion | no disponible en el repositorio (los pesos originales son fp16/fp32; conversiones a GGUF u otras no estan incluidas) |
| Idiomas soportados | multilingue (Whisper Small cubre transcripcion y traduccion a ingles; el repositorio no detalla la lista) |
| Licencia | Apache-2.0 (model card) y MIT (codigo y pesos, segun OpenAI) |
| Formato de pesos | safetensors/bin propios de Whisper (no se especifica en el repositorio) |

## Arquitectura y entrenamiento

El repositorio aloja una copia de `openai/whisper-small`, un modelo de la familia Whisper. La arquitectura es un transformer encoder-decoder que procesa espectrogramas de audio (log-Mel) como entrada y genera tokens de texto de forma autoregresiva. El encoder consume una ventana fija de 30 segundos de audio, lo que condiciona el contexto efectivo del modelo.

No hay informacion en el repositorio sobre el proceso de entrenamiento, el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO, ya que el autor no ha entrenado ni modificado el modelo. Cualquier detalle de entrenamiento debe consultarse en la documentacion original de OpenAI (paper de Whisper y model card de `openai/whisper-small`), no en este espejo.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto).
- Traduccion de voz a texto en ingles para audio en otros idiomas.
- Deteccion de idioma en el audio de entrada.
- Segmentacion y marcas temporales a nivel de segmento (timestamps).
- Procesamiento de audio en ventanas de 30 segundos.
- No incluye tool calling ni function calling.
- No incluye modo de razonamiento extendido (thinking mode).
- No incluye vision ni audio generativo; solo entrada de audio y salida de texto.
- Capacidades multilingues heredadas de Whisper Small (no detalladas en el repositorio).

## Casos de uso

- Transcripcion de reuniones y entrevistas: el modelo convierte audio en texto con marcas temporales, util para generar actas y buscar fragmentos por minuto.
- Subtitulado automatico de video: se puede usar para generar subtitulos en lote sobre clips de hasta 30 segundos por ventana, encadenando segmentos.
- Indexacion y busqueda de archivos de audio: transcribir una biblioteca de podcasts o grabaciones para habilitar busqueda por texto.
- Traduccion de contenido hablado a ingles: util para equipos que necesitan entender material en otros idiomas sin transcripcion manual.
- Prototipado rapido de asistentes de voz: al ser un modelo pequeno, sirve para validar pipelines de ASR antes de escalar a modelos mayores.
- Investigacion en ASR: como linea base reproducible y verificable por SHA-256 para experimentos comparativos.
- Despliegue en entornos con restricciones de acceso a repositorios originales: el espejo permite obtener los pesos desde una ubicacion alternativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas propias ni comparaciones; cualquier dato de rendimiento debe consultarse en la documentacion original de Whisper Small de OpenAI.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1-2 GB en fp16 para los 244 millones de parametros, mas memoria para activaciones y buffers de audio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100 o RTX 4090 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: el repositorio no incluye instrucciones; al ser una copia de Whisper Small, puede servirse con las herramientas habituales de la familia Whisper (por ejemplo, la libreria `openai-whisper`, `faster-whisper` o `transformers`), aunque estas no se mencionan en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| `local-factories/speech-reader` (espejo de whisper-small) | 244 M | 30 s por ventana | Apache-2.0 / MIT | Espejo en Hugging Face |
| `openai/whisper-small` (original) | 244 M | 30 s por ventana | Apache-2.0 / MIT | Repositorio original de OpenAI |
| `openai/whisper-base` | 74 M | 30 s por ventana | Apache-2.0 / MIT | Hugging Face |
| `openai/whisper-medium` | 769 M | 30 s por ventana | Apache-2.0 / MIT | Hugging Face |

La comparativa se limita a la familia Whisper porque el repositorio no menciona alternativas de otros autores. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo propio: es un espejo sin garantias de mantenimiento ni soporte por parte del autor.
- No hay informacion sobre sesgos; los sesgos heredados de Whisper Small dependen del dataset original de OpenAI.
- Riesgo de alucinacion en transcripcion, especialmente con audio ruidoso o silencios largos, inherente al modelo original.
- Limitacion de contexto: ventana fija de 30 segundos de audio por inferencia.
- No se detalla la lista de idiomas soportados en el repositorio.
- Licencia permisiva (Apache-2.0 y MIT) que permite uso comercial, pero el autor no ofrece garantia alguna ("AS IS").
- El repositorio no esta afiliado, patrocinado ni respaldado por OpenAI.
- Verificar la integridad de los archivos (SHA-256) antes de usarlos en produccion, tal como sugiere el propio autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/local-factories/speech-reader
- Modelo original: https://huggingface.co/openai/whisper-small
- Codigo y pesos originales: https://github.com/openai/whisper
