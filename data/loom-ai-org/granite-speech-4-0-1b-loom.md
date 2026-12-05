# loom-ai-org/granite-speech-4.0-1b-loom

## Resumen

Granite-speech-4.0-1b-loom es una exportación del modelo de voz de IBM `ibm-granite/granite-4.0-1b-speech` al formato GGUF propio del runtime loom.cpp, publicada por el colectivo loom-ai-org. El modelo original es un sistema de reconocimiento automático del habla (ASR) y traducción automática del habla (AST) de tipo speech-language, con aproximadamente 2.390 millones de parámetros reales en safetensors, que combina un codificador de audio con un decodificador de lenguaje de la familia Granite 4.0.

La relevancia de esta ficha no está en el modelo base, que ya existía, sino en el empaquetado: un único fichero GGUF autocontenido que incluye las topologías de grafo, el tokenizador (si lo hay) y el script de driver necesarios para ejecutarlo con loom.cpp. Esto permite desplegar un modelo de voz sin depender del stack de Hugging Face Transformers, algo interesante para entornos embebidos, pipelines ligeros o integraciones donde el peso del ecosistema Python es un problema.

El modelo cubre seis idiomas (inglés, francés, alemán, español, portugués y japonés) y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. El repo pesa 62,1 GB, un dato llamativo para un modelo de 2,39B de parámetros, atribuible a que incluye los pesos originales en safetensors además del GGUF exportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Speech-language model (codificador de audio + decodificador tipo Granite 4.0); detalles internos no disponibles |
| Parametros totales | 2.392.956.922 (dato real en safetensors) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene un GGUF; no se documentan variantes) |
| Idiomas soportados | en, fr, de, es, pt, ja (el modelo base se etiqueta como "multilingual") |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`granite-speech-4.0-1b.gguf`) y safetensors en el repo |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de lo que indica la model card: se trata de un modelo speech-language de IBM Granite 4.0 orientado a ASR y AST, con un decodificador de lenguaje de la familia Granite y un front-end de audio. No se especifican el número de capas, la dimensión oculta, el mecanismo de atención ni el tipo de codificador de audio (conformer, whisper-style u otro). Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Sí se sabe, por la documentación del export, que los pesos son los originales sin modificar y que el GGUF incluye las topologías de grafo y el driver de decodificación propios de loom.cpp. Un detalle técnico relevante que aparece en el ejemplo de uso: el modelo no emite tokens de timestamp, por lo que la salida con marcas temporales devuelve un único segmento que cubre todo el audio y `result.timestamped` es `False`. Además, el modelo decodifica en el idioma para el que fue entrenado y no acepta un argumento `language=`; si se pasa, se ignora con un aviso.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre audio mono a 16 kHz en formato de lista de floats.
- Traducción automática del habla (AST) según la descripción del modelo base.
- Soporte multilingüe en inglés, francés, alemán, español, portugués y japonés.
- Inferencia por lotes mediante `model.speech2text.infer(audio, timestamps=True)`.
- Streaming en vivo con segmentación por líneas de habla mediante Silero VAD, reejecutando la pasada completa sobre cada línea afectada por un push (ADR-127 de loom.cpp).
- Acceso al driver embebido mediante `model.infer(...)` para ajustar parámetros que la API de alto nivel no expone.
- No soporta selección de idioma en decodificación ni timestamps a nivel de token.
- No se documentan capacidades de tool calling, agentes, visión ni audio generation.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo acepta audio a 16 kHz y devuelve texto plano; para actas o subtítulos sin requisito de marcas temporales es directamente utilizable, aunque conviene verificar `result.timestamped` antes de asumir límites de segmento.
- Subtitulado en seis idiomas: al cubrir en, fr, de, es, pt y ja, permite transcribir contenido multilingüe con un único modelo, simplificando el mantenimiento frente a pipelines con un modelo por idioma.
- Transcripción en streaming con VAD: el ejemplo de la model card muestra cómo empujar audio segundo a segundo y obtener líneas parciales y finales, adecuado para paneles de accesibilidad o kioscos con transcripción en vivo.
- Integración en aplicaciones de escritorio o embebidas: al ejecutarse sobre loom.cpp con un GGUF autocontenido, se puede desplegar sin el stack de Transformers, lo que reduce dependencias en clientes ligeros.
- Preprocesado de corpus de audio para investigación: transcripción masiva de grabaciones en varios idiomas para construir datasets de texto alineado, con la ventaja de una licencia Apache 2.0 sin restricciones de uso comercial.
- Traducción de contenido audiovisual: la faceta AST del modelo base permite generar texto en otro idioma a partir del audio, útil para localización de vídeos o pódcast.
- Automatización de atención al cliente por voz: transcripción de llamadas para su análisis posterior, aunque la ausencia de timestamps por token limita la alineación fina con eventos de la llamada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del export no incluye métricas de WER, BLEU ni comparativas con otros sistemas, y la búsqueda web realizada no devolvió documentación técnica del modelo base de IBM.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 2,39B parámetros, una estimación orientativa en FP16 ronda los 4,8 GB solo de pesos, y en cuantizaciones de 8 o 4 bits bajaría aproximadamente a 2,4 GB y 1,2 GB respectivamente, sin contar el codificador de audio ni el overhead del runtime.
- GPU recomendadas: no documentadas. Por tamaño, cabría en GPUs de consumo con 8 GB o más (RTX 3060 Ti, 4060 Ti, 4070) en cuantización, y en A100/H100 sin problema en precisión completa.
- Cabe en GPU de consumo: probablemente sí en cuantización, aunque no hay confirmación oficial ni se documentan las variantes GGUF disponibles.
- Opciones de despliegue: loom-py (`loom-py-rt[hub]>=1.0.0`) sobre el runtime loom.cpp; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el formato es específico de loom.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| granite-speech-4.0-1b-loom | 2,39B | no disponible | 6 | Apache 2.0 | GGUF para loom.cpp |
| ibm-granite/granite-4.0-1b-speech (base) | ~2,39B | no disponible | 6 | Apache 2.0 | safetensors, Transformers |
| Whisper large-v3 (referencia de categoría) | ~1,55B | 30 s de audio | multilingüe | MIT | safetensors, GGUF, múltiples runtimes |

La comparación con Whisper se ofrece solo como referencia de categoría, ya que no se dispone de datos de rendimiento del modelo de IBM que permitan una comparación cuantitativa. La diferencia principal frente al modelo base es el formato y el runtime, no los pesos.

## Limitaciones y advertencias

- No emite timestamps por token: los segmentos devueltos cubren el clip completo y `result.timestamped` es `False`; no deben interpretarse como límites elegidos por el modelo.
- No acepta selección de idioma en decodificación: el argumento `language=` se ignora con un aviso, lo que puede producir resultados inesperados si el audio no está en el idioma esperado.
- El streaming depende de Silero VAD y reejecuta la pasada completa sobre cada línea modificada, lo que puede aumentar el coste computacional en audio largo.
- No hay datos publicados de sesgos, tasa de alucinación ni robustez ante acentos, ruido o audio de baja calidad.
- El repo ocupa 62,1 GB, en parte por incluir safetensors y GGUF; conviene descargar solo los ficheros necesarios.
- El runtime es específico de loom.cpp; no hay garantía de compatibilidad con otras herramientas del ecosistema GGUF.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las condiciones del modelo base de IBM por si hubiera términos adicionales no reflejados en el export.

## Enlaces

- [Hugging Face: loom-ai-org/granite-speech-4.0-1b-loom](https://huggingface.co/loom-ai-org/granite-speech-4.0-1b-loom)
- [Modelo base: ibm-granite/granite-4.0-1b-speech](https://huggingface.co/ibm-granite/granite-4.0-1b-speech)
- [Repositorio loom.cpp](https://github.com/loom-ai-org/loom.cpp)
- [Repositorio loom-exporter](https://github.com/loom-ai-org/loom-exporter)
- [Repositorio loom-py](https://github.com/loom-ai-org/loom-py)
- [Silero VAD para loom](https://huggingface.co/loom-ai-org/silero-vad-loom)
