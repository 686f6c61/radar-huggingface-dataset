# antocreadev/mbert-argmining-abstrct-multilingual-onnx

## Resumen

`antocreadev/mbert-argmining-abstrct-multilingual-onnx` es una conversión a ONNX con cuantización dinámica de 8 bits del modelo `HiTZ/mbert-argmining-abstrct-multilingual`, un modelo basado en mBERT (Multilingual BERT) afinado para la tarea de *argument mining* sobre resúmenes científicos (AbstRCT). El modelo realiza etiquetado de tokens (*token classification*) para identificar afirmaciones (`Claim`) y premisas (`Premise`) dentro de texto en francés, inglés, español e italiano.

La relevancia de esta ficha reside en su formato de despliegue: al estar exportado con `optimum` y cuantizado a 8 bits para `transformers.js` y `onnxruntime-web`, permite ejecutar la inferencia directamente en el navegador sin servidor backend, lo que lo hace adecuado para aplicaciones web ligeras de análisis argumentativo. El repositorio ocupa 0,4 GB y mantiene las mismas etiquetas y pesos que el modelo original, sin reentrenamiento.

No se dispone de información sobre el número exacto de parámetros ni sobre resultados de benchmarks publicados en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT multilingüe (mBERT) para token classification |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ONNX QInt8 dinámica, per_channel, reduce_range |
| Idiomas soportados | francés, inglés, español, italiano |
| Licencia | Apache 2.0 (pesos convertidos); datos de entrenamiento originales bajo CC-BY-NC-SA-4.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo base `HiTZ/mbert-argmining-abstrct-multilingual` se construye sobre mBERT, un transformer encoder multilingüe, y se afina para la tarea de etiquetado de tokens con cinco clases: `B-Claim`, `I-Claim`, `B-Premise`, `I-Premise` y `O`. El conjunto de entrenamiento original es la versión multilingüe de AbstRCT, un corpus de resúmenes de ensayos clínicos anotados con estructura argumentativa.

La versión aquí descrita es una conversión ONNX realizada con `optimum` para la tarea `token-classification`, seguida de una cuantización dinámica de 8 bits con `onnxruntime` (QInt8, per_channel, reduce_range), el mismo esquema que emplea `transformers.js`. No hay reentrenamiento: se conservan los pesos y las etiquetas del modelo original. La verificación reportada indica que la decisión coincide con el modelo PyTorch original en el 93 % de los tokens en onnxruntime, y que en el navegador se detectan los mismos pasajes (afirmación o nada) en 3 de 3 frases francesas de prueba.

## Capacidades

- Etiquetado de tokens para *argument mining*: identificación de afirmaciones (`Claim`) y premisas (`Premise`) en texto.
- Soporte multilingüe en francés, inglés, español e italiano.
- Ejecución en navegador mediante `transformers.js` y `onnxruntime-web`.
- Inferencia ligera con pesos cuantizados a 8 bits (modelo de 0,4 GB en el repositorio).
- No dispone de generación de texto, razonamiento generativo, tool calling, agentes, visión ni audio.
- No se documenta soporte de *thinking mode* ni etiquetas think.

## Casos de uso

- Análisis de resúmenes científicos en el navegador: el modelo puede procesar resúmenes de ensayos clínicos y resaltar afirmaciones y premisas directamente en una aplicación web, sin enviar datos a un servidor, gracias a su formato ONNX cuantizado para `transformers.js`.
- Herramientas de lectura crítica para investigadores: integrado en un lector web, permite señalar de forma automática la estructura argumentativa de un artículo y facilitar la revisión de la evidencia presentada.
- Sistemas de anotación asistida: como preetiquetador en plataformas de anotación colaborativa, reduce el trabajo manual al proponer etiquetas `Claim`/`Premise` que el anotador humano revisa.
- Filtrado y clasificación de corpus multilingües: en pipelines de procesamiento de documentación científica en francés, inglés, español o italiano, permite separar pasajes con estructura argumentativa de los que no la tienen.
- Aplicaciones educativas de escritura académica: un asistente web puede analizar los párrafos escritos por el estudiante e indicar qué fragmentos funcionan como afirmación y cuáles como premisa.
- Extensiones de navegador para análisis de literatura: al ejecutarse en el cliente con `onnxruntime-web`, puede incorporarse a una extensión que analice páginas de revistas o repositorios sin infraestructura de servidor.
- Prototipado rápido sin backend: equipos que quieran validar una idea de *argument mining* pueden desplegar el modelo en una página estática y evaluar su comportamiento antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la verificación de fidelidad de la conversión: coincidencia del 93 % de tokens con el modelo PyTorch original en onnxruntime y detección correcta en 3 de 3 frases francesas en el navegador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,4 GB, por lo que el modelo cuantizado a 8 bits cabe holgadamente en memoria de cualquier equipo moderno.
- GPU recomendadas: no se especifican; al ser un modelo pequeño y cuantizado, no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer e incluso en CPU, dado el tamaño del repositorio (0,4 GB).
- Opciones de despliegue: `transformers.js` y `onnxruntime-web` (navegador), y `onnxruntime` en servidor; también es compatible con el ecosistema ONNX en general.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, el modelo original `HiTZ/mbert-argmining-abstrct-multilingual` (PyTorch) sería la alternativa directa, con la diferencia de que esta versión ONNX está cuantizada a 8 bits y orientada a ejecución en navegador.

## Limitaciones y advertencias

- La licencia de los pesos convertidos es Apache 2.0, pero los datos de entrenamiento originales (AbstRCT multilingüe) están bajo CC-BY-NC-SA-4.0, lo que puede restringir el uso comercial del modelo derivado; conviene revisar la compatibilidad de licencias antes de un despliegue comercial.
- La cuantización a 8 bits introduce una pérdida de fidelidad medida: el 93 % de coincidencia de tokens con el modelo original implica que aproximadamente un 7 % de las decisiones pueden diferir.
- El modelo está especializado en *argument mining* sobre resúmenes científicos; su uso fuera de ese dominio (texto general, conversación, otros géneros) no está validado.
- Solo cubre cuatro idiomas (francés, inglés, español, italiano); no hay soporte documentado para otros.
- No es un modelo generativo: no produce texto, no razona de forma abierta y no soporta tool calling ni agentes.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de etiquetado incorrecto de tokens en pasajes ambiguos o con estructura argumentativa poco marcada.
- La model card está redactada en francés y la información técnica disponible es escasa (sin número de parámetros ni longitud de contexto documentados).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/antocreadev/mbert-argmining-abstrct-multilingual-onnx
- Modelo base: https://huggingface.co/HiTZ/mbert-argmining-abstrct-multilingual
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
