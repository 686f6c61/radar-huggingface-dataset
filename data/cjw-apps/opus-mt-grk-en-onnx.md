# cjw-apps/opus-mt-grk-en-onnx

## Resumen

`cjw-apps/opus-mt-grk-en-onnx` es una exportación a formato ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-grk-en`, desarrollado originalmente por el Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo traduce texto del griego (código ISO 639-3 `grk`, que cubre el griego moderno) al inglés. La exportación la firma el desarrollador cjw-apps para su uso en la aplicación TTS Voice Studio (Windows), que necesita traducción offline sin dependencia de Python ni de PyTorch en tiempo de ejecución.

Se trata de un modelo Marian de tipo encoder-decoder, la arquitectura estándar de la familia OPUS-MT, pensada para traducción neuronal ligera y desplegable en entornos con recursos limitados. La exportación conserva los pesos originales sin cuantizar y mantiene el tokenizador y la configuración intactos, de modo que el comportamiento es equivalente al modelo PyTorch de origen. Su relevancia práctica radica en que permite ejecutar traducción griego-inglés en el navegador o en aplicaciones de escritorio mediante `transformers.js` y ONNX Runtime, sin infraestructura de servidor.

El repositorio ocupa 0,3 GB y se publica bajo licencia CC BY 4.0, la misma del modelo base. No dispone de descargas ni interacciones registradas en el momento de redactar esta ficha, y el autor no declara una lista explícita de idiomas soportados más allá del par griego-inglés que define el propio modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (la exportación es a precisión completa, sin cuantizar) |
| Idiomas soportados | griego (grk) a inglés (en); lista completa no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`encoder_model.onnx`, `decoder_model_merged.onnx` con past key values); tokenizador y configuración en formato original |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder con atención multi-cabeza estándar, optimizado para tareas de traducción automática. La exportación a ONNX se realizó con Hugging Face Optimum bajo la tarea `text2text-generation-with-past`, lo que incluye los past key values del decodificador para permitir decodificación autorregresiva eficiente sin recalcular el contexto en cada paso. El grafo ONNX corresponde a ONNX IR 9.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del corpus ni si se aplicaron técnicas de RLHF o ajuste fino adicional en la información proporcionada. El modelo base procede del proyecto OPUS-MT, que entrena modelos de traducción sobre corpus paralelos de OPUS, pero los detalles concretos de este par lingüístico no se detallan en la model card. La exportación no introduce cambios en los pesos: el autor verifica que los mismos identificadores de token y las mismas traducciones greedy se obtienen respecto al modelo PyTorch original en frases de prueba.

## Capacidades

- Traducción automática de texto del griego al inglés.
- Generación de texto seq2seq mediante decodificación autorregresiva con past key values.
- Ejecución en navegador y en aplicaciones de escritorio mediante `transformers.js` y ONNX Runtime.
- Funcionamiento completamente offline, sin llamadas a servicios externos.
- Compatible con pipelines de traducción por lotes al ser un modelo de tamaño reducido.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Traducción offline en aplicaciones de escritorio: integrado en TTS Voice Studio, permite traducir texto griego a inglés sin conexión, lo que encaja con el objetivo declarado de la exportación.
- Traducción en el navegador: al estar en formato ONNX y usar `transformers.js`, puede ejecutarse del lado del cliente en una web sin enviar el texto a un servidor, útil para privacidad de datos.
- Preprocesamiento de corpus: traducción por lotes de documentos griegos a inglés en pipelines de NLP, aprovechando el tamaño reducido del modelo para procesar grandes volúmenes en CPU.
- Localización de contenidos: traducción de interfaces, documentación o textos de producto del griego al inglés en herramientas de edición.
- Subtitulado y transcripción: combinado con un sistema ASR, puede traducir transcripciones griegas a inglés para generar subtítulos.
- Investigación en traducción automática: modelo de referencia ligero para experimentos de evaluación o como baseline en comparaciones de calidad.
- Prototipado rápido: al no requerir GPU ni infraestructura Python, sirve para validar flujos de traducción en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,3 GB) y la arquitectura Marian, es esperable que quepa en menos de 1 GB en precisión completa, aunque no se confirma en la documentación.
- GPU recomendadas: no disponible; el modelo está pensado para ejecución en CPU y en navegador, por lo que no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna e incluso en CPU, aunque no se aportan cifras oficiales.
- Opciones de despliegue: `transformers.js` con ONNX Runtime (objetivo principal), y en general cualquier runtime compatible con ONNX como ONNX Runtime nativo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| cjw-apps/opus-mt-grk-en-onnx | Marian | no disponible | CC BY 4.0 | ONNX | Hugging Face |
| Helsinki-NLP/opus-mt-grk-en | Marian | no disponible | CC BY 4.0 | PyTorch (safetensors/bin) | Hugging Face |
| Otros modelos OPUS-MT griego-inglés | Marian | no disponible | CC BY 4.0 | variable | Hugging Face |

La comparación más directa es con el modelo base `Helsinki-NLP/opus-mt-grk-en`, del que esta exportación solo cambia el formato de pesos. No se dispone de datos de rendimiento comparativo con otros sistemas de traducción griego-inglés en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en un único par lingüístico (griego a inglés); no soporta otros idiomas ni direcciones de traducción.
- Al ser una exportación sin cuantizar, el tamaño en disco y en memoria es mayor que el de una versión cuantizada equivalente.
- No se documentan sesgos específicos, pero al tratarse de un modelo entrenado sobre corpus OPUS puede heredar sesgos de los datos de origen.
- Riesgo de alucinación y de traducciones inexactas en dominios especializados o con terminología técnica.
- La licencia CC BY 4.0 exige atribución al autor original (Universidad de Helsinki, OPUS-MT) en cualquier uso, incluido el comercial.
- La model card no especifica la longitud máxima de secuencia soportada ni la lista completa de idiomas; conviene verificar el comportamiento en textos largos.
- El repositorio no registra descargas ni validación por parte de la comunidad, por lo que su madurez en producción es limitada.
- Verificar la compatibilidad de la versión de ONNX Runtime con ONNX IR 9 en el entorno de despliegue elegido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cjw-apps/opus-mt-grk-en-onnx
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-grk-en
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Paper OPUS-MT (Tiedemann y Thottingal, EAMT 2020): https://aclanthology.org/2020.eamt-1.61/
- Hugging Face Optimum: https://huggingface.co/docs/optimum
- transformers.js: https://github.com/huggingface/transformers.js
