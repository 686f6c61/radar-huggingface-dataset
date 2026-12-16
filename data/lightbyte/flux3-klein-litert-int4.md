# lightbyte/flux3-klein-litert-int4

## Resumen

FLUX 3 Image Klein LiteRT INT4 es una version cuantizada a 4 bits del modelo de generacion de imagenes FLUX 3 Image Klein Base de Black Forest Labs, empaquetada en formato LiteRT/TFLite para ejecucion en CPU y dispositivos Android. La distribuye el usuario lightbyte como un derivado no oficial que fusiona el modelo base con el LoRA de destilacion de 4 pasos de Muinez, reduciendo el proceso de generacion a cuatro pasos de inferencia.

El paquete completo ocupa 4,5 GB e incluye el codificador de texto, el transformer de imagen, el decodificador TAEF2 y el tokenizador Qwen. La propuesta es generar imagenes de 320x320 px en CPU sin GPU ni PyTorch, con un tiempo aproximado de 15 segundos por imagen en un Core i7-14700KF. Es relevante porque demuestra la viabilidad de modelos de difusion de cierta escala en hardware sin aceleracion grafica dedicada, aunque con limitaciones importantes de resolucion y calidad.

La licencia es la FLUX Kommunity License, que restringe el uso comercial a empresas con menos de 5 millones de dolares de ingresos anuales y exige filtrar o revisar el contenido generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion text-to-image (FLUX 3 Image Klein Base) con LoRA de destilacion de 4 pasos, empaquetado en LiteRT |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (prompts de hasta ~150 tokens, ~110 palabras) |
| Tipos de cuantizacion | INT4 (GPTQ en el codificador de texto; redondeo 4 bits por fila en el transformer) |
| Idiomas soportados | ingles (en) |
| Licencia | FLUX Kommunity License (other) |
| Formato de pesos | LiteRT / TFLite (.bin, .tflite) |

## Arquitectura y entrenamiento

El modelo parte de FLUX 3 Image Klein Base de Black Forest Labs y le fusiona el LoRA de destilacion de 4 pasos de Muinez, lo que permite generar una imagen en cuatro pasos de denoising en lugar de los pasos habituales. El codificador de texto es Qwen3-VL 4B de Alibaba Cloud (Apache 2.0), cuantizado a 4 bits mediante GPTQ contra entradas grabadas. El transformer de imagen usa redondeo plano de 4 bits con escalas por fila optimizadas para minimizar perdida. El decodificador es TAEF2 de Ollin Boer Bohan (MIT).

Los ficheros se organizan en: tokenizador Qwen (`vocab.json`, `merges.txt`, `embed_i8.bin`, `embed_scale.bin`), codificador de texto (`te0` a `te3`, `text5`, 160 tokens), transformer de imagen a 320 px (`cond`, `img5`, `s0` a `s3`, `final`) y decodificador `dec`. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generacion de imagenes text-to-image a partir de prompts en ingles.
- Generacion en 4 pasos de denoising (destilacion LoRA).
- Ejecucion en CPU sin GPU ni PyTorch mediante LiteRT.
- Resolucion de salida fija de 320x320 px (cuadrada).
- Prompts de hasta aproximadamente 150 tokens (~110 palabras).
- Soporte de tokenizador Qwen integrado en el paquete.
- No incluye edicion de imagen.
- No incluye filtro de contenido.

## Casos de uso

- Generacion de miniaturas y avatares en aplicaciones Android: el modelo corre en CPU con LiteRT, lo que permite generar imagenes de 320 px directamente en el dispositivo sin depender de un servidor.
- Prototipado rapido de ideas visuales en escritorio: con `run.py` y 15 segundos por imagen en un Core i7, es adecuado para iterar prompts y validar conceptos antes de usar un modelo de mayor resolucion.
- Aplicaciones offline de privacidad: al ejecutarse localmente sin llamadas a API, los prompts y las imagenes no salen del dispositivo, util en escenarios con requisitos de privacidad.
- Generacion de fondos o ilustraciones para interfaces moviles: las imagenes de 320 px se pueden reescalar con un upscaler para su uso como fondos o placeholders.
- Educacion y demostraciones de difusion en el borde: el paquete de 4,5 GB y la ausencia de GPU lo hacen util para ensenar inferencia de modelos generativos en hardware modesto.
- Integracion en pipelines de generacion por lotes en CPU: para lotes pequenos de imagenes de baja resolucion donde no hay GPU disponible, el coste por imagen es predecible (~15 s).
- Generacion de contenido creativo asistido en entornos con licencia no comercial: cumple la FLUX Kommunity License para uso personal o empresas por debajo de 5 M USD de ingresos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la calidad se evaluo visualmente, no con benchmark. Los unicos datos de rendimiento son tiempos de ejecucion:

| Dispositivo | Lectura del prompt | Un paso a 320 px | Notas |
|---|---|---|---|
| Core i7-14700KF, 8 hilos | 2 s | 2 s | `run.py`, ~15 s por imagen de 4 pasos con carga |

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para ejecucion en CPU. El paquete completo ocupa 4,5 GB en disco.
- GPU recomendadas: no requiere GPU. No se han publicado requisitos de GPU.
- Cabe en consumer GPU: si, aunque el objetivo declarado es CPU; no hay datos de rendimiento en GPU.
- Opciones de despliegue: LiteRT (`ai-edge-litert`), con el script de referencia `run.py`; orientado a Android y escritorio.
- Latencia y throughput estimados: ~15 s por imagen de 4 pasos a 320 px en Core i7-14700KF con 8 hilos; 2 s para leer el prompt y 2 s por paso. No hay tiempos publicados para telefonos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el modelo base FLUX 3 Image Klein Base de Black Forest Labs es la alternativa directa sin cuantizar, pero no se han facilitado sus parametros, contexto ni rendimiento en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| lightbyte/flux3-klein-litert-int4 | no disponible | ~150 tokens de prompt | FLUX Kommunity License | LiteRT/TFLite INT4 |
| black-forest-labs/flux-3-image-klein-base | no disponible | no disponible | FLUX Kommunity License | no disponible |

## Limitaciones y advertencias

- Solo text-to-image; no incluye edicion de imagen.
- Resolucion fija de 320x320 px; requiere upscaler para mayor tamano.
- Prompts limitados a ~150 tokens (~110 palabras) y solo en ingles.
- La cuantizacion INT4 y el LoRA experimental pueden degradar la calidad; el autor del LoRA lo califica de primer intento experimental evaluado a ojo.
- No hay filtro de contenido incluido; la licencia exige filtrar o revisar lo generado.
- Licencia FLUX Kommunity: uso no comercial gratuito y comercial solo para empresas con menos de 5 M USD de ingresos anuales.
- Es una version no oficial, modificada, no revisada ni respaldada por Black Forest Labs.
- No hay tiempos de ejecucion publicados en telefonos, pese a estar orientado a Android.
- Riesgo de sesgos y alucinaciones propio de modelos de difusion text-to-image; no se han documentado sesgos especificos.

## Enlaces

- Hugging Face: https://huggingface.co/lightbyte/flux3-klein-litert-int4
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein-base
- LoRA de destilacion de 4 pasos: https://huggingface.co/Muinez/flux3-klein-distil-4step
- Decodificador TAEF2: https://huggingface.co/madebyollin/taef2
- Black Forest Labs: https://huggingface.co/black-forest-labs
