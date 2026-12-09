# cursedhelm/PaddleOCR-VL-1.8-ONNX

## Resumen

PaddleOCR-VL-1.8-ONNX es una conversion no oficial a formato ONNX del modelo PaddleOCR-VL-1.8 de PaddlePaddle, realizada por el usuario cursedhelm. Se trata de un modelo vision-lenguaje de 0,9 mil millones de parametros especializado en reconocimiento de elementos a nivel de documento (texto, tablas, formulas y otros elementos estructurales), pensado para ejecutarse con ONNX Runtime sin necesidad de PyTorch ni de un servidor de modelos. PaddlePaddle publica ONNX para su modelo de layout (PP-DocLayoutV4_onnx), pero no para el modelo de reconocimiento; este repositorio cubre ese hueco.

El modelo combina un codificador visual de estilo SigLIP de 27 capas con un proyector de fusion 2x2 y un decodificador de texto de 18 capas con cache KV, sumando aproximadamente 0,9B de parametros. Se distribuye en dos variantes: fp32 (3,6 GB, identica token a token respecto a Transformers) y fp16 (1,8 GB, con pesos y computo en media precision). Los pesos son copias sin modificar del modelo original; solo cambia el formato del grafo.

Su relevancia practica radica en que permite integrar OCR de documentos de alta calidad dentro de aplicaciones de escritorio o entornos Node.js mediante `onnxruntime-node`, sin dependencias de Python ni de infraestructura de servidor, manteniendo la fidelidad numerica del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder SigLIP de 27 capas + proyector de fusion 2x2 + decodificador de texto de 18 capas con cache KV |
| Parametros totales | 0,9B (aproximado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y fp16 |
| Idiomas soportados | en, zh, multilingue |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (opsets 17; ficheros `.onnx` + `.onnx_data`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura vision-lenguaje compuesta por tres grafos ONNX independientes. El codificador visual es de estilo SigLIP con 27 capas y procesa parches de 14x14 pixeles, usando indices de posicion bilineales sobre una rejilla aprendida de 27x27 y tablas rotatorias axiales 2D (`rope_cos`/`rope_sin` de dimension 72). Un proyector de fusion 2x2 reduce la rejilla de parches antes de generar los embeddings de imagen (1024 dimensiones por token visual). El decodificador de texto tiene 18 capas, emplea posiciones rotatorias 3D (temporal, altura, anchura) y mantiene una cache KV de 18 pares clave-valor con 2 cabezas de 128 dimensiones, con una cabeza LM de 103424 tokens de vocabulario.

La conversion preserva los pesos originales en fp32 y genera una variante fp16 con pesos y computo en media precision, manteniendo float32 en las fronteras excepto en la cache KV del decodificador, que se mantiene en fp16 entre pasos. El host debe encargarse del preprocesado: redimensionado a multiplos de 28 con area entre 112896 y 1003520 pixeles, normalizacion `(x - 0,5) / 0,5` y troceado en parches de 14x14. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento de texto a nivel de elemento en documentos: lineas de texto, tablas, formulas y otros elementos estructurales.
- Procesamiento de imagen a texto en modalidad conversacional (`image-text-to-text`).
- Soporte multilingue con enfasis en ingles y chino.
- Ejecucion sin PyTorch mediante ONNX Runtime, incluyendo entornos JavaScript (`onnxruntime-node`) y aceleracion WebGPU.
- Inferencia por lotes con padding a la izquierda y mascara de atencion causal integrada.
- Generacion autorregresiva con cache KV gestionada por el host entre pasos.
- No se documenta soporte de tool calling, function calling ni modos de razonamiento extendido.

## Casos de uso

- Digitalizacion de documentos en aplicaciones de escritorio: el modelo puede ejecutarse embebido mediante `onnxruntime-node` para extraer texto, tablas y formulas de facturas o informes sin enviar datos a un servidor externo, gracias a que la variante fp16 ocupa solo 1,8 GB.
- Procesamiento por lotes de archivos escaneados: el decodificador acepta lotes con padding a la izquierda y mascara causal, lo que permite reconocer varias imagenes por llamada en pipelines de digitalizacion masiva.
- Extraccion de tablas y formulas en entornos de investigacion: el presupuesto de area de imagen (hasta 1003520 pixeles) esta calibrado para OCR, tablas y formulas, lo que lo hace adecuado para articulos cientificos y documentacion tecnica.
- Integracion en aplicaciones web con WebGPU: la variante fp16 permite mantener la cache KV en GPU mediante `preferredOutputLocation: "gpu-buffer"`, habilitando OCR en el navegador o en Electron sin backend Python.
- Verificacion de paridad en migraciones: la variante fp32 es token-identica a Transformers, por lo que sirve como referencia para validar portes a otros runtimes o frameworks.
- Automatizacion de ingestion documental en Node.js: al no requerir servidor de modelos, puede integrarse en funciones serverless o procesos CLI que procesen PDFs e imagenes bajo demanda.
- Reconocimiento bilingue ingles-chino en flujos de comercio internacional: el soporte nativo de ambos idiomas cubre documentacion aduanera y contractual de ambos mercados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que la variante fp32 es token-identica a Transformers y que la fp16 mantiene la misma precision en tiras de referencia transcritas manualmente, con diferencias en algunas palabras dificiles en otros recortes.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,6 GB para la variante fp32 y 1,8 GB para fp16 (tamanos de los pesos; la cache KV y las activaciones anaden overhead adicional).
- GPU recomendadas: no disponible de forma explicita; cualquier GPU con al menos 4-6 GB de VRAM deberia poder ejecutar la variante fp16.
- Cabe en GPU de consumo: si, la variante fp16 (1,8 GB) es apta para GPUs de consumo con suficiente memoria; la fp32 requiere al menos 4 GB.
- Opciones de despliegue: ONNX Runtime (Python, C++, `onnxruntime-node`), WebGPU para la variante fp16.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8-ONNX (este) | 0,9B | no disponible | apache-2.0 | ONNX | Conversion no oficial, sin PyTorch |
| PaddleOCR-VL-1.8 (original) | 0,9B | no disponible | apache-2.0 | safetensors/PyTorch | Modelo base oficial de PaddlePaddle |
| PP-DocLayoutV4_onnx | no disponible | no disponible | no disponible | ONNX | Modelo de layout oficial, tarea complementaria (deteccion, no reconocimiento) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion disponible.

## Limitaciones y advertencias

- Conversion no oficial: no es un lanzamiento de PaddlePaddle; la estabilidad de las interfaces no esta garantizada y pueden cambiar en revisiones posteriores.
- El host debe implementar el preprocesado de imagen y la gestion de la cache KV; un porte incorrecto puede degradar la calidad del reconocimiento.
- La variante fp16 puede leer de forma distinta algunas palabras dificiles en determinados recortes respecto a fp32.
- Con `onnxruntime-node` 1.30 no se pueden crear tensores float16 no vacios desde JavaScript, lo que obliga a usar WebGPU con `preferredOutputLocation: "gpu-buffer"` para las salidas `present_*` en la variante fp16.
- Idiomas documentados limitados a ingles, chino y multilingue sin detalle; el rendimiento en otras lenguas no esta verificado.
- Riesgo de alucinacion inherente a los modelos generativos: puede producir texto plausible en zonas de baja calidad o ilegibles.
- Sesgos: no documentados en la informacion disponible.
- Licencia apache-2.0 permite uso comercial, pero al ser una conversion no oficial conviene verificar la licencia del modelo base y citar adecuadamente ambos repositorios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cursedhelm/PaddleOCR-VL-1.8-ONNX
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Modelo de layout ONNX oficial: https://huggingface.co/PaddlePaddle/PP-DocLayoutV4_onnx
