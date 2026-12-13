# cjw-apps/opus-mt-en-zlw-onnx

## Resumen

El modelo `cjw-apps/opus-mt-en-zlw-onnx` es una exportación a formato ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-zlw`, desarrollado originalmente por el Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo traduce texto del inglés al zlw, un código ISO 639-3 que agrupa lenguas eslavas occidentales (checo, eslovaco y polaco, entre otras). La exportación la firma el desarrollador cjw-apps y está pensada para la traducción sin conexión dentro de su aplicación TTS Voice Studio para Windows.

Se trata de un modelo Marian de tipo sequence-to-sequence (text2text-generation), una arquitectura transformer encoder-decoder optimizada para traducción neuronal. La exportación conserva los pesos originales sin cuantizar y se distribuye en dos ficheros ONNX: el codificador y el decodificador con valores de clave-valor en caché, generados con Hugging Face Optimum. El repositorio ocupa 0,4 GB y está etiquetado para su uso con transformers.js.

La relevancia de esta ficha es limitada en el ecosistema general: no hay descargas ni interacciones registradas, y el modelo no publica resultados de benchmarks ni detalles de entrenamiento más allá de los heredados del modelo base. Es útil, eso sí, como ejemplo de exportación ONNX de un modelo Marian para inferencia en el navegador o en aplicaciones de escritorio sin dependencia de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la exportacion es de precision completa, sin cuantizar) |
| Idiomas soportados | ingles a zlw (lenguas eslavas occidentales); lista completa no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (encoder_model.onnx y decoder_model_merged.onnx, ONNX IR 9) |

## Arquitectura y entrenamiento

El modelo subyacente es un Marian NMT, la arquitectura de traducción neuronal de código abierto mantenida por el equipo de Helsinki-NLP y descrita en la publicación de Tiedemann y Thottingal (EAMT 2020). Se trata de un transformer encoder-decoder estándar entrenado para traducción automática, con tokenizador y ficheros de configuración copiados sin cambios del modelo original.

La exportación a ONNX se realizó con Hugging Face Optimum, con la tarea `text2text-generation-with-past`, lo que incluye los valores de clave-valor en caché para acelerar la decodificación autoregresiva. Según la model card, el autor verificó que la exportación produce los mismos identificadores de token y las mismas traducciones voraces que el modelo PyTorch original en frases de prueba. No se dispone de información sobre el número de tokens de entrenamiento, la composición del corpus ni si hubo ajuste por RLHF o DPO; esos datos corresponden al modelo base y no se detallan en esta ficha.

## Capacidades

- Traducción automática de inglés a zlw (lenguas eslavas occidentales).
- Generación de texto condicionada a la tarea de traducción (text2text-generation).
- Inferencia en formato ONNX, apta para entornos JavaScript mediante transformers.js.
- Decodificación con caché de clave-valor (decoder_model_merged.onnx), que reduce el coste computacional en secuencias largas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Cobertura multilingüe limitada al par inglés-zlw; no se especifican los idiomas concretos incluidos en el código zlw.

## Casos de uso

- Traducción integrada en aplicaciones de escritorio: el modelo está pensado para la traducción sin conexión dentro de TTS Voice Studio, de modo que puede incorporarse en aplicaciones Windows que necesiten traducir texto del inglés a lenguas eslavas occidentales sin depender de servicios en la nube.
- Traducción en el navegador con transformers.js: al estar exportado a ONNX, puede ejecutarse del lado del cliente en aplicaciones web que requieran traducción local y privada, sin enviar texto a un servidor.
- Procesamiento por lotes de documentos: útil para pipelines que traduzcan grandes volúmenes de texto del inglés a checo, eslovaco o polaco en entornos sin GPU, aprovechando la inferencia ONNX.
- Preprocesamiento en sistemas de TTS multilingüe: la traducción previa del texto de entrada permite alimentar un motor de síntesis de voz en la lengua destino, que es precisamente el escenario para el que se creó esta exportación.
- Prototipado rápido en entornos JavaScript/Node.js: la disponibilidad de ficheros ONNX y la integración con transformers.js facilitan pruebas de traducción sin instalar PyTorch.
- Traducción de subtítulos o contenido breve: para frases y párrafos cortos, el modelo puede integrarse en herramientas de accesibilidad o localización ligera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,4 GB y la exportación es de precisión completa, por lo que el consumo de memoria en FP32 será del orden de varios cientos de MB, aunque no se documenta una cifra exacta.
- GPU recomendadas: no disponible; al ser un modelo Marian de tamaño moderado, es probable que funcione en GPU consumer, pero el autor no proporciona recomendaciones.
- ¿Cabe en GPU consumer? No se especifica, aunque por el tamaño del repositorio (0,4 GB) es plausible en tarjetas con suficiente memoria; no hay confirmación oficial.
- Opciones de despliegue: transformers.js (principal), ONNX Runtime y Hugging Face Optimum para exportación e inferencia ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| cjw-apps/opus-mt-en-zlw-onnx | no disponible | no disponible | CC BY 4.0 | ONNX | Hugging Face, transformers.js |
| Helsinki-NLP/opus-mt-en-zlw | no disponible | no disponible | CC BY 4.0 | PyTorch (safetensors/bin) | Hugging Face |
| Otros modelos OPUS-MT en-zlw | no disponible | no disponible | CC BY 4.0 | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una exportación de formato; no introduce mejoras de calidad respecto al modelo base Helsinki-NLP/opus-mt-en-zlw.
- No se documentan sesgos conocidos, pero al ser un modelo de traducción entrenado con corpus OPUS, puede heredar sesgos de los datos de origen.
- Riesgo de alucinación y de traducciones inexactas en dominios especializados o textos con jerga; no hay evaluación publicada.
- La cobertura idiomática se limita al par inglés-zlw; no se detallan los idiomas concretos ni la calidad por lengua.
- La licencia CC BY 4.0 permite uso comercial siempre que se atribuya la autoría al grupo OPUS-MT de la Universidad de Helsinki; la exportación mantiene la misma licencia.
- No hay métricas de latencia, throughput ni consumo de memoria documentadas, lo que dificulta la planificación de producción.
- El repositorio no registra descargas ni interacciones, por lo que no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cjw-apps/opus-mt-en-zlw-onnx
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-zlw
- Publicación OPUS-MT (EAMT 2020): https://aclanthology.org/2020.eamt-1.61/
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/OPUS-MT
- Hugging Face Optimum: https://huggingface.co/docs/optimum
- transformers.js: https://github.com/huggingface/transformers.js
