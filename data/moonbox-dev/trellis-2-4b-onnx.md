# moonbox-dev/TRELLIS.2-4B-ONNX

## Resumen

TRELLIS.2-4B-ONNX es la conversión a formato ONNX del modelo TRELLIS.2-4B de Microsoft, un sistema de generación de mallas 3D texturizadas a partir de una sola imagen. La conversión la ha realizado moonbox-dev para ejecución en dispositivo mediante ONNX Runtime (CPU, CUDA y DirectML), lo que permite desplegar el modelo fuera del ecosistema PyTorch original. El pipeline completo incluye un codificador de imagen DINOv3, un modelo de flow matching sobre vóxeles dispersos para la estructura, y decodificadores jerárquicos para forma y textura.

El modelo resuelve el problema de image-to-3D: dada una fotografía de un objeto, produce una malla 3D con geometría y textura. La arquitectura combina un backbone DINOv3 para extraer características de la imagen con un modelo generativo de flow matching que opera sobre representaciones de vóxeles dispersos, seguido de decodificadores que convierten esa representación latente en malla y textura final. El repositorio ocupa 15,3 GB y se distribuye en precisión fp16.

La relevancia de esta ficha radica en que es una build ONNX orientada a inferencia on-device, con métricas de fidelidad frente al modelo PyTorch original publicadas por el autor de la conversión. No obstante, el repositorio tiene cero descargas y cero likes en el momento de la consulta, y la información disponible sobre entrenamiento, benchmarks estándar y requisitos de hardware es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: DINOv3 (codificador de imagen) + flow matching sobre vóxeles dispersos + decodificadores jerárquicos de forma y textura |
| Parametros totales | 4B (según nombre del modelo base); desglose por componente no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a imagen-to-3D) |
| Tipos de cuantizacion | fp16 (única precisión publicada en el repo) |
| Idiomas soportados | no disponible (modelo multimodal imagen-a-3D, no lingüístico) |
| Licencia | MIT y licencia DINOv3 (mit-and-dinov3-license) |
| Formato de pesos | ONNX (grafos .onnx con datos externos .onnx.data) |

## Arquitectura y entrenamiento

El pipeline se compone de varios grafos ONNX encadenados. Un codificador DINOv3 (dinov3.onnx, 1,21 GB de datos) extrae características de la imagen de entrada. Sobre esas características opera un modelo de flow matching para la estructura (shape_flow.onnx, 2,62 GB) que genera vóxeles dispersos. A continuación, decodificadores jerárquicos de forma (shape_dec_l0 a l4) convierten la representación en malla, y un segundo flow matching (ss_flow.onnx, 2,62 GB) junto con decodificadores de textura (tex_dec_l0) generan el texturizado. El script pipeline.py gestiona el preprocesado, el bucle de muestreo y la extracción de malla.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. La innovación técnica destacable es el uso de flow matching sobre vóxeles dispersos para representar geometría 3D de forma eficiente, combinado con decodificadores jerárquicos multinivel que permiten reconstruir detalle fino. La conversión a ONNX preserva el pipeline completo y añade soporte para DirectML, lo que habilita ejecución en GPU de consumo con Windows.

## Capacidades

- Generación de mallas 3D texturizadas a partir de una única imagen de entrada.
- Extracción de estructura geométrica mediante vóxeles dispersos y flow matching.
- Texturizado de la malla generada con decodificadores dedicados.
- Inferencia on-device mediante ONNX Runtime en CPU, CUDA y DirectML.
- Pipeline completo autocontenido: preprocesado de imagen, muestreo, extracción de malla y textura.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades lingüísticas (no es un modelo de lenguaje).
- No dispone de modo thinking, visión general ni audio.

## Casos de uso

- Prototipado de assets 3D para videojuegos: a partir de una foto de referencia de un objeto, generar una malla texturizada inicial que el artista pueda retocar, reduciendo el tiempo de modelado desde cero.
- Comercio electrónico con vistas 3D: convertir fotos de producto en mallas 3D para visores interactivos en web, aprovechando que el pipeline ONNX puede ejecutarse en servidor con CUDA o en cliente con DirectML.
- Realidad aumentada en dispositivos: desplegar la inferencia en equipos con GPU de consumo mediante ONNX Runtime y DirectML, generando modelos 3D para superponer en entornos reales.
- Digitalización de patrimonio o inventario físico: fotografiar objetos y obtener representaciones 3D para catalogación, con la ventaja de un pipeline reproducible y autocontenido.
- Generación de contenido para impresión 3D: producir mallas a partir de imágenes de referencia como punto de partida para su posterior reparación y laminado.
- Investigación en generación 3D: usar la build ONNX como referencia para comparar fidelidad frente al modelo PyTorch original, gracias a las métricas de IoU, SNR y F-score publicadas por el autor de la conversión.
- Integración en pipelines de automatización: al ser grafos ONNX con un script Python, puede orquestarse desde servicios backend sin dependencia de PyTorch.

## Benchmarks y rendimiento

El autor de la conversión publica métricas de fidelidad frente al modelo PyTorch original (fp32), usando las mismas imágenes y el mismo ruido inicial, sobre tres casos: casco (helmet), jabalí (boar) y piña (pineapple).

| Metrica | Casco | Jabali | Pina | Referencia (original fp32) |
|---|---|---|---|---|
| IoU de vóxeles de estructura | 0,984 | 0,996 | 0,986 | mismo suelo |
| SNR latente de forma (dB) | 22,6 | 22,3 | 22,9 | suelo 22,5 / 22,0 / 22,7 |
| Textura | 43,6 | 46,1 | 46,6 | suelo 43,5 / 46,2 / 46,6 |
| F-score de malla @0,005 | 0,955 | 0,987 | 0,9997 | mismo suelo |
| Fidelidad end-to-end | 0,773 | 0,805 | 0,699 | 0,773 / 0,805 / 0,709 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo image-to-3D. El tiempo de inferencia reportado es de 75-130 segundos por malla desde el arranque en CUDA.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el conjunto de pesos fp16 suma aproximadamente 8,1 GB (1,21 + 2,62 + 2,62 + 0,52 + 0,36 + 0,05 + 0,15 GB), por lo que se requiere al menos esa cantidad más overhead de activaciones.
- GPU recomendadas: no especificadas por el autor; por tamaño de pesos, una GPU con 12-16 GB de VRAM es el mínimo razonable en fp16.
- Cabe en GPU de consumo: probablemente en RTX 3090/4090 (24 GB) y modelos con 16 GB; en 8 GB requeriría cuantización adicional no publicada.
- Opciones de despliegue: ONNX Runtime con ejecución en CPU, CUDA o DirectML; el repo incluye pipeline.py para orquestar los grafos.
- Latencia: 75-130 segundos por malla desde el arranque en CUDA, según el autor.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRELLIS.2-4B-ONNX (este) | 4B | Imagen | ONNX fp16 | MIT + DINOv3 | Hugging Face, 0 descargas |
| TRELLIS.2-4B (original) | 4B | Imagen | PyTorch | no disponible en la informacion | Hugging Face (microsoft) |
| Otros modelos image-to-3D | no disponible | Imagen | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (por ejemplo, otros modelos image-to-3D) en parámetros, contexto o rendimiento. La comparación más directa es con el modelo base PyTorch, cuyas métricas de fidelidad se incluyen en la tabla de benchmarks.

## Limitaciones y advertencias

- El repositorio registra cero descargas y cero likes, lo que indica ausencia de validación por parte de la comunidad.
- Solo se publica precisión fp16; no hay versiones cuantizadas a int8 o menores, lo que limita el despliegue en hardware con poca VRAM.
- Las métricas de fidelidad se basan en tres casos concretos (casco, jabalí, piña) y no en un conjunto amplio; pueden no ser representativas.
- La licencia combina MIT y la licencia de DINOv3, que puede imponer restricciones adicionales al uso comercial del codificador de imagen; es necesario revisar ambos textos antes de producción.
- No se dispone de información sobre sesgos del dataset de entrenamiento ni sobre el riesgo de alucinación geométrica (generación de estructuras plausibles pero incorrectas).
- El modelo no procesa texto ni idiomas; cualquier expectativa de capacidades lingüísticas es inaplicable.
- El tiempo de inferencia (75-130 s por malla en CUDA) puede ser elevado para aplicaciones interactivas en tiempo real.
- No se especifican requisitos mínimos de hardware ni versiones de ONNX Runtime compatibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/TRELLIS.2-4B-ONNX
- Modelo base: https://huggingface.co/microsoft/TRELLIS.2-4B
- Paper referenciado (arXiv:2512.14692): https://arxiv.org/abs/2512.14692
- Licencia DINOv3 en el repo: https://huggingface.co/moonbox-dev/TRELLIS.2-4B-ONNX/blob/main/fp16/LICENSE-DINOv3.md
- Licencia TRELLIS.2 en el repo: https://huggingface.co/moonbox-dev/TRELLIS.2-4B-ONNX/blob/main/fp16/LICENSE-TRELLIS2.txt
