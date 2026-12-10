# kjarni-ai/opus-mt-es-en

## Resumen

`kjarni-ai/opus-mt-es-en` es un reempaquetado del modelo de traducción automática `Helsinki-NLP/opus-mt-es-en` del grupo de investigación en tecnología del lenguaje de la Universidad de Helsinki, adaptado para ejecutarse con la librería nativa Kjarni. No se trata de un modelo nuevo: los pesos de traducción son idénticos al original; lo único que cambia es el formato de distribución y el runtime de inferencia. El modelo traduce exclusivamente de español a inglés y tiene 78.008.297 parámetros, lo que lo sitúa en la categoría de modelos Marian de tamaño pequeño, con un repositorio de 0,3 GB.

La relevancia de este empaquetado reside en la eliminación de dependencias de Python: Kjarni es una librería nativa (con bindings para Python, Rust, C#, C++ y Go) que permite ejecutar la traducción localmente sin servidor ni servicio en la nube. El modelo se descarga en el primer uso y ocupa aproximadamente 300 MB. Está pensado para integraciones ligeras en aplicaciones de escritorio, móviles o pipelines donde no se quiere desplegar un stack de transformers completo.

La licencia es Apache 2.0, la misma que el modelo original, y el autor declara que la salida de Kjarni coincide palabra por palabra con la de transformers sobre 10 frases de prueba, tanto con beam search propio del modelo como con decodificación greedy. El modelo base es un Marian NMT entrenado por Helsinki-NLP, cuyo detalle de datos de entrenamiento y evaluación remite a la model card original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian NMT (transformer encoder-decoder) |
| Parametros totales | 78.008.297 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32/fp16; el autor no detalla) |
| Idiomas soportados | es (origen), en (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `tokenizer.json` unificado) |

## Arquitectura y entrenamiento

El modelo es un Marian NMT, la arquitectura de traducción automática neuronal desarrollada por el equipo de Helsinki-NLP y descrita en el paper de OPUS-MT (Tiedemann y Thottingal, EAMT 2020). Se trata de un transformer encoder-decoder estándar orientado a traducción, con vocabulario SentencePiece y decodificación por beam search. El reempaquetado de Kjarni conserva los pesos sin cambios, pero almacena el embedding compartido una sola vez en lugar de duplicarlo y convierte los dos tokenizers SentencePiece originales en un único `tokenizer.json`.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos pertenecen a la model card original de Helsinki-NLP, a la que el autor remite explícitamente. La innovación técnica del paquete es de ingeniería de distribución: inferencia nativa sin runtime de Python, con bindings multi-lenguaje y paridad de salida verificada frente a transformers en CPU y GPU sobre una muestra de 10 frases.

## Capacidades

- Traducción de texto de español a inglés, en una sola dirección.
- Ejecución local sin Python, servidor ni servicio en la nube, mediante la librería nativa Kjarni.
- API disponible en línea de comandos, Python, Rust, C#, C++ (C++23) y Go.
- Decodificación con beam search propio del modelo y con decodificación greedy.
- Descarga automática del modelo en el primer uso (~300 MB).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo de traducción puro.
- El modelo complementario `opus-mt-en-es` cubre la dirección inversa.

## Casos de uso

- Traducción de documentación técnica en aplicaciones de escritorio: se integra vía binding nativo (Rust, C#, C++) sin empaquetar un intérprete de Python, lo que reduce el tamaño del instalador y las dependencias.
- Localización de interfaces de usuario en tiempo de ejecución: traducción de cadenas de UI de español a inglés en aplicaciones cliente, con inferencia local y sin latencia de red.
- Preprocesado de corpus en pipelines de NLP: conversión de textos en español a inglés antes de alimentar modelos de análisis posteriores, ejecutándose en el mismo proceso que el resto del pipeline.
- Traducción de correspondencia y correos en herramientas ofimáticas: integración en plugins o utilidades de escritorio que necesitan traducir párrafos puntuales de forma privada.
- Servicios de traducción en entornos con restricciones de conectividad o privacidad: al ejecutarse localmente, el texto no sale del dispositivo, lo que encaja en contextos con requisitos de confidencialidad.
- Prototipado rápido en investigación: evaluación de traducción es-en con una CLI (`kjarni translate`) para comparar salidas frente a otros sistemas sin montar un entorno transformers.
- Traducción de logs y mensajes de error en herramientas de desarrollo: conversión de mensajes en español a inglés para su inclusión en informes o tickets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo declara paridad de salida con transformers sobre 10 frases de prueba, en CPU y GPU, con beam search y con decodificación greedy; no se aportan métricas BLEU, METEOR ni comparaciones cuantitativas con otros sistemas. Los benchmarks del modelo original deben consultarse en la model card de `Helsinki-NLP/opus-mt-es-en`.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~78 M de parámetros en safetensors (~300 MB en disco), la inferencia cabe holgadamente en cualquier GPU consumer; en fp32 los pesos ocupan del orden de 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre es suficiente; no se requiere A100 ni H100. Funciona también en CPU.
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente, e incluso en iGPU y dispositivos de gama baja.
- Opciones de despliegue: la vía prevista es la librería Kjarni (CLI, Python, Rust, C#, C++, Go); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles; el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| kjarni-ai/opus-mt-es-en | 78.008.297 | no disponible | Apache 2.0 | safetensors + Kjarni nativo | Reempaquetado del original; paridad de salida declarada |
| Helsinki-NLP/opus-mt-es-en | no disponible en la información | no disponible | Apache 2.0 (según original) | PyTorch / transformers | Modelo original del que deriva |
| kjarni-ai/opus-mt-en-es | no disponible en la información | no disponible | Apache 2.0 | safetensors + Kjarni nativo | Dirección inversa (en→es) del mismo autor |

No se dispone de datos de rendimiento comparativo (BLEU u otras métricas) en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo unidireccional: solo traduce de español a inglés; para la dirección inversa hay que usar `opus-mt-en-es`.
- Es un reempaquetado, no un modelo nuevo: cualquier limitación del original de Helsinki-NLP se hereda íntegramente (sesgos, cobertura léxica, calidad en dominios especializados).
- Riesgo de alucinación y de traducciones incorrectas en textos largos, ambiguos o con terminología muy específica; no hay datos publicados de robustez.
- Longitud de contexto no documentada en esta información; conviene consultar la model card original antes de enviar textos largos.
- Solo cubre el par es-en; no es multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero el autor no está afiliado ni respaldado por la Universidad de Helsinki; la atribución al equipo original es obligatoria según la model card.
- La paridad con transformers se verificó sobre solo 10 frases; no es una garantía exhaustiva para todos los inputs.
- Requiere Kjarni 0.8.9 o superior; no se documenta integración con el ecosistema transformers, vLLM u Ollama en esta información.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/opus-mt-es-en
- Modelo original: https://huggingface.co/Helsinki-NLP/opus-mt-es-en
- Modelo complementario en→es: https://huggingface.co/kjarni-ai/opus-mt-en-es
- Documentación de Kjarni: https://kjarni.ai
- Repositorio y releases de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases (headers y librerías C++): https://github.com/kjarni-ai/kjarni/releases/latest
- Bindings de Go: https://github.com/kjarni-ai/kjarni-go
- Paper OPUS-MT (Tiedemann y Thottingal, EAMT 2020): https://aclanthology.org/2020.eamt-1.61/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
