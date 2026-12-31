# hex-community/muse-glimmer-1.5-30b

## Resumen

Muse Glimmer 1.5 30B es un modelo multimodal de Meta Superintelligence Labs (entrada de texto e imagen, salida de texto) con 52 capas y arquitectura densa, publicado con cuantización INT4 entrenada con quantization-aware training. Esta ficha corresponde a la conversión no oficial de `hex-community` al formato HNF v10 para el motor de inferencia local en C++/CUDA Héctor (Hector-engine-v1.1), empaquetando en un único contenedor los pesos INT4 oficiales, el borrador DFlash-2 para decodificación especulativa y el tower de visión.

La relevancia de esta variante es de despliegue: permite ejecutar el modelo en local con un motor propio, repartiendo capas entre dos GPU, con una ventana de contexto de 65.536 tokens y soporte de modo thinking y tool calling. El repositorio ocupa 17,8 GB y el archivo principal (`muse-glimmer-1.5-30b-int4-vision.v10.hnf`) contiene los pesos sin recuantizar.

No es una conversión afiliada a Meta y requiere una build concreta del motor (commit `1555c2e` o posterior de `main`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas, multimodal (texto + imagen) |
| Parametros totales | 30B (según denominación del modelo; desglose no disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | INT4 (QAT oficial) para pesos de texto; INT8 en parte de los tensores; FP16 en el resto; vision tower y drafter incluidos en el contenedor |
| Idiomas soportados | No disponible en la información proporcionada (la model card original no se incluye) |
| Licencia | Apache 2.0 (con `USAGE_POLICY.md` de Meta incluido) |
| Formato de pesos | HNF v10 (contenedor único para Héctor engine); no safetensors ni GGUF |

## Arquitectura y entrenamiento

Modelo denso de 52 capas con encoder de visión, entrenado por Meta Superintelligence Labs con cuantización INT4 mediante quantization-aware training, de modo que los pesos INT4 son los oficiales y no han sido recuantizados en esta conversión. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información no está disponible en el material proporcionado.

La innovación técnica destacable en esta distribución es el empaquetado HNF v10: los tensores de texto, visión y del borrador DFlash-2 se renombran y repackean en un solo archivo, conservando INT4/INT8 y almacenando el resto en FP16. El borrador DFlash-2 habilita decodificación especulativa: propone 15 tokens por paso y el modelo los verifica en una sola pasada, lo que multiplica el throughput en textos predecibles. El contenedor incluye además la plantilla de chat, el tokenizer, las marcas de chat y los parámetros de muestreo recomendados por Meta.

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think internas).
- Comprensión de imágenes: entrada image-text-to-text con tower de visión integrado.
- Tool calling / function calling.
- Decodificación especulativa mediante drafter DFlash-2 (hasta 15 tokens propuestos por paso).
- Contexto largo de 65.536 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada (la evaluación de calidad incluye textos en español, lo que indica al menos soporte de español).
- No soporta entrada de vídeo.

## Casos de uso

- Asistente de código en local: con decodificación especulativa alcanza 95-100 tok/s en código sobre una RTX 4070 Ti + RTX 2080 Ti, lo que lo hace viable para autocompletado y generación en un puesto de desarrollo sin depender de la nube.
- Análisis de capturas y documentos: el modelo procesa una captura de 1900×1000 en 3,6 s antes de empezar a responder, adecuado para extraer información de interfaces, facturas o paneles de control en pipelines internos.
- Atención al cliente multi-turno: la ventana de 65.536 tokens permite mantener conversaciones largas con historial extenso y documentación adjunta sin truncar.
- Agentes con herramientas: el soporte de tool calling y razonamiento multi-paso permite orquestar llamadas a APIs, consultas a bases de datos y acciones sobre sistemas internos.
- Procesamiento de fotografías técnicas: con 5,4 s de latencia inicial para una foto de 4000×3000, es utilizable en revisión de inventario, inspección visual o clasificación de imágenes en lote.
- Despliegue en estaciones de trabajo con dos GPU: el reparto de capas entre dos tarjetas (por ejemplo, 12 GB + 11 GB) permite ofrecer inferencia privada con datos sensibles que no pueden salir de la organización.
- Evaluación e investigación de cuantización: la métrica de fidelidad frente al modelo INT4 oficial en transformers (92,7 % de acuerdo en texto técnico en español, 92,9 % en código) lo convierte en una referencia para estudiar el impacto del redondeo en FP16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí reporta métricas de fidelidad frente al modelo INT4 oficial ejecutado en transformers con cómputo fp32 (teacher-forced):

| Texto | Posiciones | Acuerdo | KL media |
|---|---:|---:|---:|
| Técnico (español) | 2.584 | 92,7 % | 0,024 |
| Código | 567 | 92,9 % | 0,052 |
| Explicación (español) | 383 | 86,9 % | 0,088 |
| Texto tras imagen | 140 | 95,0 % | 0,020 |

Rendimiento medido en RTX 4070 Ti 12 GB + RTX 2080 Ti 11 GB, Linux, ventana de 65.536 tokens:

| Tipo de texto | Sin drafter | Con drafter |
|---|---:|---:|
| Código | 32 tok/s | 95-100 tok/s |
| Explicación | 32 tok/s | 48 tok/s |
| Historia | 32 tok/s | 42 tok/s |

Un prompt de 15.075 tokens se lee en 12 s. La primera respuesta tras una imagen de 640×420 tarda 1,4 s; tras una captura de 1900×1000, 3,6 s; tras una foto de 4000×3000, 5,4 s. La primera imagen tras cargar el modelo tarda más.

## Requisitos de hardware

- VRAM: 13 GB para los pesos de texto, 1,8 GB para el drafter y 0,7 GB para el contexto con ventana de 65.536 tokens; la visión consume hasta 0,65 GB adicionales durante el procesamiento de la imagen.
- No cabe en una tarjeta de 12 GB: el motor reparte las capas entre dos GPU. Si el drafter no cabe, el motor lo omite y lo indica.
- Configuración probada: RTX 4070 Ti 12 GB + RTX 2080 Ti 11 GB en Linux. Una sola tarjeta de 16 GB o más no ha sido probada.
- No probado en Windows ni en tarjetas RTX serie 30 y 50.
- Despliegue: exclusivamente mediante Héctor engine v1.1, build de `main` en el commit `1555c2e` o posterior; las releases hasta `engine-2026.12.29` no pueden cargar el archivo. Comando: `helios_runtime --model muse-glimmer-1.5-30b-int4-vision.v10.hnf --ctx auto`.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este formato HNF.
- Throughput: 32 tok/s sin drafter y hasta 95-100 tok/s en código con drafter en la configuración de dos GPU citada.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos de modelos comparables de la misma categoría (30B multimodales densos con cuantización INT4) ni sus benchmarks.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada a Meta; los cambios respecto al original son renombrado y repackeo de tensores en HNF v10, sin recuantizar.
- Dependencia estricta de una build concreta del motor Héctor (commit `1555c2e` o posterior); las releases publicadas hasta `engine-2026.12.29` no cargan el archivo.
- No probado en Windows ni en RTX serie 30 y 50; una sola GPU de 16 GB o más no ha sido validada.
- No soporta entrada de vídeo.
- La fidelidad al modelo original no es perfecta: el acuerdo con el INT4 oficial baja al 86,9 % en texto explicativo en español, con KL media de 0,088; la propia referencia en fp16 se desvía un 6 % respecto a fp32 en textos de 300 tokens.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; se remite a la model card original de Meta para uso previsto, seguridad y limitaciones.
- Licencia Apache 2.0 con `USAGE_POLICY.md` de Meta incluido: revisar la política de uso antes de un despliegue comercial.
- Idiomas soportados no declarados explícitamente; la evaluación incluye español, pero no hay lista oficial en el material proporcionado.
- El rendimiento con decodificación especulativa depende de la predecibilidad del texto: la ganancia cae de 95-100 tok/s en código a 42 tok/s en narrativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hex-community/muse-glimmer-1.5-30b
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo base assistant: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Motor Héctor: https://github.com/andres-agv/Hector-engine-v1.1
