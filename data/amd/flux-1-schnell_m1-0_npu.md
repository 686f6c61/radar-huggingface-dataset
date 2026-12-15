# amd/FLUX.1-schnell_m1.0_npu

## Resumen

FLUX.1-schnell_m1.0_npu es una version optimizada para NPU del modelo de generacion de imagenes FLUX.1-schnell, publicada por AMD en Hugging Face. El modelo original FLUX.1-schnell, desarrollado por Black Forest Labs, es un modelo de difusion de tipo rectified flow transformer de 12.000 millones de parametros disenado para generar imagenes de alta calidad a partir de texto en un numero reducido de pasos (tipicamente 1 a 4). Esta variante de AMD se distribuye en formato ONNX y safetensors, con cuantizacion especifica para acelerar la inferencia en las NPU integradas en los procesadores Ryzen AI de AMD.

La relevancia de esta publicacion radica en que traslada la generacion de imagenes de alto rendimiento desde GPU dedicadas hacia el ecosistema de PC con NPU integrada, un segmento en crecimiento. Al estar empaquetada como ONNX cuantizado y orientada a RyzenAI, permite ejecutar un modelo de difusion de gran tamano en equipos portatiles o de sobremesa sin tarjeta grafica dedicada.

El repositorio ocupa 34,1 GB y su acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La licencia declarada es Apache 2.0 y el unico idioma soportado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Rectified flow transformer (modelo de difusion) |
| Parametros totales | 12.000 millones (modelo base FLUX.1-schnell) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo text-to-image) |
| Tipos de cuantizacion | Cuantizacion ONNX para NPU (RyzenAI); niveles concretos no disponibles |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

FLUX.1-schnell es un modelo de difusion basado en un transformer de rectified flow, con un total de 12.000 millones de parametros, que combina un codificador de texto y un transformer de difusion para generar imagenes. La variante "schnell" esta destilada para requerir pocos pasos de muestreo (1 a 4), lo que reduce drasticamente el coste computacional frente a modelos de difusion clasicos de 20 a 50 pasos. El modelo base fue desarrollado por Black Forest Labs y entrenado con datos de imagenes y texto a gran escala; los detalles exactos del dataset, el numero de tokens y el uso de tecnicas de alineacion como RLHF o DPO no se detallan en la informacion disponible.

Esta version de AMD, denominada m1.0_npu, adapta el modelo para su ejecucion en las NPU de Ryzen AI mediante exportacion a ONNX y cuantizacion optimizada para ese hardware. La publicacion se distribuye en dos formatos (ONNX y safetensors) y esta orientada al pipeline text-to-image. No se dispone de informacion sobre innovaciones tecnicas adicionales especificas de esta variante, como decodificacion especulativa o mecanismos de atencion lineal.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image).
- Generacion rapida con pocos pasos de muestreo (1 a 4 pasos en la version schnell).
- Ejecucion en NPU integrada de procesadores AMD Ryzen AI, con soporte de cuantizacion ONNX.
- Soporte de prompts en ingles (unico idioma declarado).
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo generativo de imagenes, no un modelo de lenguaje conversacional.
- No se ha documentado soporte de vision de entrada, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion rapida de imagenes en PC con Ryzen AI: el modelo permite crear ilustraciones y conceptos visuales directamente en la NPU de un portatil o sobremesa AMD, sin necesidad de GPU dedicada, aprovechando la destilacion a pocos pasos de la version schnell.
- Prototipado de diseno en entornos sin GPU: equipos de diseno pueden generar borradores visuales en local con latencia reducida y sin depender de servicios en la nube, usando el formato ONNX sobre RyzenAI.
- Creacion de contenido para marketing y redes sociales: con prompts en ingles, el modelo puede producir variaciones de imagenes de producto o banners de forma iterativa y rapida.
- Integracion en aplicaciones de escritorio: al distribuirse en ONNX, puede incrustarse en aplicaciones nativas de Windows que aprovechen las APIs de Ryzen AI para generacion de imagenes sin conexion.
- Generacion de ilustraciones conceptuales para documentacion tecnica: util para crear diagramas conceptuales o imagenes de apoyo en flujos de trabajo de desarrollo, ejecutandose en local.
- Experimentacion e investigacion en hardware NPU: el modelo sirve como referencia para evaluar el rendimiento de modelos de difusion de gran tamano sobre NPU, comparando latencia y calidad frente a implementaciones en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio completo ocupa 34,1 GB, lo que refleja los pesos en ONNX y safetensors; el espacio en disco necesario para la ejecucion depende de la cuantizacion y del formato elegido, datos no disponibles.
- Hardware objetivo: NPU integrada en procesadores AMD Ryzen AI (la variante esta especificamente optimizada para este hardware).
- GPU recomendadas: no disponible; el modelo esta orientado a NPU, no a GPU dedicada, aunque el formato safetensors podria permitir ejecucion en GPU con el software adecuado (no documentado).
- Capacidad en GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime con soporte RyzenAI; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / pasos | Licencia | Disponibilidad |
|---|---|---|---|---|
| FLUX.1-schnell_m1.0_npu (AMD) | 12.000 millones | 1-4 pasos de muestreo | Apache 2.0 | Gated en Hugging Face, orientado a NPU Ryzen AI |
| FLUX.1-schnell (Black Forest Labs) | 12.000 millones | 1-4 pasos de muestreo | Apache 2.0 | Publico en Hugging Face, orientado a GPU |
| FLUX.1-dev (Black Forest Labs) | 12.000 millones | 20-50 pasos tipicos | No comercial (FLUX.1-dev) | Publico en Hugging Face, orientado a GPU |

La comparativa se limita a la familia FLUX.1 por ser el origen directo de esta variante; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar el modelo, lo que puede limitar su uso automatizado en pipelines.
- Idioma: solo se declara soporte de ingles; los prompts en castellano pueden degradar la calidad de las imagenes generadas.
- Riesgo de sesgos y alucinacion visual: como modelo de difusion entrenado con datos masivos, puede reproducir sesgos de genero, raza o cultura y generar contenido visual inexacto o no fiel al prompt.
- Dependencia de hardware especifico: la optimizacion para NPU Ryzen AI puede limitar su portabilidad a otros aceleradores o GPU sin trabajo adicional de conversion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de acceso del repositorio gated y las politicas de contenido del modelo base.
- Documentacion escasa: no se detallan niveles de cuantizacion, requisitos exactos de memoria ni metricas de rendimiento, lo que dificulta la planificacion de produccion.
- No es un modelo de lenguaje: no admite conversacion, tool calling ni razonamiento; su unico proposito es la generacion de imagenes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/amd/FLUX.1-schnell_m1.0_npu
- Modelo base FLUX.1-schnell (Black Forest Labs): no se proporciona enlace en la informacion disponible.
