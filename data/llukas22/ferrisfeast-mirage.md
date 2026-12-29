# LLukas22/ferrisfeast-mirage

## Resumen

FerrisFeast Mirage es un ajuste fino mediante LoRA de Cactus Mirage, un modelo multimodal de tipo image-text-to-text orientado a la inferencia en dispositivo (on-device) y ejecutable en navegador a traves del motor WebAssembly de Cactus. Lo desarrolla LLukas22 y esta especializado en una tarea concreta: identificar alimentos en fotografias en aleman y extraer las lineas utiles de tablas de informacion nutricional mediante OCR.

El modelo parte de la arquitectura de Cactus Mirage (encoder de vision, deteccion de cajas y lector de texto sin modificar) y solo ajusta el decodificador con un adaptador LoRA de rango 16 que se fusiona y reexporta. Su relevancia radica en que demuestra un caso de uso de vision por computador en el navegador con un artefacto de apenas 22 MB, sin depender de servidores externos, lo que facilita aplicaciones de nutricion y etiquetado alimentario con privacidad local.

La evaluacion publicada por el autor reporta una mejora de F1 en las lineas de salida esperadas de 49,5% (modelo base) a 76,5% (este modelo) sobre 95 imagenes reservadas, aunque el propio autor advierte que el conjunto de entrenamiento incluye tablas generadas sinteticamente, por lo que el rendimiento en etiquetas reales sera inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text (encoder de vision + deteccion de cajas + lector de texto + decodificador ajustado con LoRA); arquitectura interna del base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato propietario `.cact` del motor Cactus) |
| Idiomas soportados | aleman (de) |
| Licencia | Apache-2.0 |
| Formato de pesos | `mirage.cact` (modelo fusionado para el motor Cactus, 22 MB) y `mirage_ferrisfeast_lora.safetensors` (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un fine-tune LoRA de rango 16 aplicado al decodificador de Cactus Mirage. El adaptador se fusiona con los pesos base y se reexporta con `cactus-compute` 4.4.1. El encoder de vision, el modulo de deteccion de cajas y el lector de texto permanecen sin cambios, por lo que la capacidad de lectura de caracteres no mejora respecto al base; la mejora se concentra en la generacion de nombres de alimentos en aleman y en la seleccion de lineas relevantes de las tablas nutricionales.

El entrenamiento utilizo 950 imagenes (760 de entrenamiento, 95 de validacion, 95 de test) durante 3 epocas, con tamano de batch 4 y tasa de aprendizaje 3e-4. No se emplearon fotos de usuarios. La composicion del dataset es: 400 imagenes de FoodSeg103 (Apache-2.0), 200 de Food-101 (licencia listada como desconocida), 200 tablas nutricionales de Open Food Facts (CC BY-SA 3.0) y 150 tablas generadas a partir de datos del Max Rubner-Institut (BLS 4.0, CC BY 4.0).

## Capacidades

- Identificacion de alimentos en fotografias con salida en aleman.
- Extraccion de las lineas utiles de tablas de informacion nutricional (OCR estructurado).
- Procesamiento multimodal image-text-to-text.
- Ejecucion en dispositivo y en navegador mediante el motor WebAssembly de Cactus.
- Inferencia local sin envio de imagenes a servidores externos.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo aleman.
- Modo thinking, vision adicional o audio: no disponible.

## Casos de uso

- Registro dietetico en el navegador: el usuario fotografia un plato y el modelo devuelve el nombre del alimento en aleman; al ejecutarse via WASM, las imagenes no salen del dispositivo, lo que encaja con requisitos de privacidad en aplicaciones de salud.
- Digitalizacion de etiquetas nutricionales: a partir de una foto de la tabla de un producto, el modelo extrae las lineas utiles (energia, grasas, hidratos, proteinas, sal) para poblar una base de datos personal o de inventario.
- Asistente de compra en supermercado: integrado en una aplicacion web movil, permite comprobar valores nutricionales de productos alemanes escaneando la etiqueta sin conexion a un backend.
- Control de alérgenos en cocina profesional: el modelo identifica ingredientes en fotos de platos y complementa con datos de etiquetas para alertar sobre componentes relevantes.
- Educacion nutricional: aplicacion didactica que muestra al alumno el nombre del alimento y la informacion nutricional extraida de la etiqueta, con procesamiento 100% local.
- Prototipado de pipelines OCR especializados: al separar el adaptador LoRA (`mirage_ferrisfeast_lora.safetensors`) del modelo fusionado, un equipo puede reutilizar el base Cactus Mirage y ajustar el decodificador a otro dominio alimentario o idioma.
- Inventario de despensa domestica: fotografiar productos y registrar automaticamente nombre y valores nutricionales en una aplicacion offline.

## Benchmarks y rendimiento

| Metrica | Base (Cactus Mirage) | FerrisFeast Mirage |
|---|---|---|
| F1 de lineas de salida esperadas (95 imagenes reservadas) | 49,5% | 76,5% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto fusionado ocupa 22 MB, lo que sugiere requisitos muy bajos, pero no se especifica el consumo en memoria de inferencia.
- GPU recomendadas: no disponible; el modelo esta disenado para ejecucion en dispositivo via WebAssembly, por lo que no requiere GPU dedicada.
- Cabe en GPU de consumo: si, al estar orientado a CPU/navegador; no se detallan modelos concretos.
- Opciones de despliegue: motor Cactus (`cactus-compute` 4.4.1) y WebAssembly en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo base Cactus Mirage es la referencia directa, con un F1 de 49,5% frente al 76,5% de este ajuste. No hay datos publicados de otros modelos de identificacion de alimentos en aleman con ejecucion en navegador en la informacion disponible.

## Limitaciones y advertencias

- Solo 25 de los 101 platos de Food-101 estaban en la muestra de entrenamiento, por lo que la cobertura de alimentos es limitada.
- 150 de las 950 imagenes son tablas nutricionales generadas sinteticamente; el rendimiento en etiquetas reales sera inferior al 76,5% reportado.
- El encoder de vision, la deteccion de cajas y el lector de texto no se han modificado: la precision de lectura de caracteres no mejora respecto al base.
- El modelo solo genera salida en aleman; no hay soporte multilingue.
- Riesgo de alucinacion en nombres de alimentos y valores nutricionales no disponible como dato explicito, pero inherente a modelos generativos; conviene validar las extracciones en produccion.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: el modelo se publica bajo Apache-2.0, pero el dataset Food-101 figura con licencia desconocida y Open Food Facts bajo CC BY-SA 3.0, lo que puede afectar a la redistribucion o al uso comercial de los datos derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0.0 GB, lo que sugiere que los artefactos pueden no estar subidos o ser muy ligeros; conviene verificar la disponibilidad real de los ficheros antes de integrarlo.
- No hay informacion sobre tool calling, agentes ni modo thinking; no debe asumirse su soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LLukas22/ferrisfeast-mirage
- Modelo base Cactus Mirage: https://huggingface.co/Cactus-Compute/mirage
- Dataset FoodSeg103: https://huggingface.co/datasets/EduardoPacheco/FoodSeg103
- Dataset Food-101: https://huggingface.co/datasets/ethz/food101
- Dataset Open Food Facts nutrient tables: https://huggingface.co/datasets/openfoodfacts/nutrient-detection-layout
- Base de datos BLS 4.0 (Max Rubner-Institut): https://blsdb.de/download
