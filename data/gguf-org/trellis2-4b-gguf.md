# gguf-org/trellis2-4b-gguf

## Resumen

TRELLIS.2-4B es un modelo de generación de activos 3D a partir de imágenes de referencia, desarrollado originalmente por Microsoft Research. Esta ficha corresponde a la versión cuantizada en formato GGUF publicada por el usuario gguf-org bajo licencia MIT, que permite ejecutar el modelo en hardware de consumo mediante la herramienta `ggk`. El modelo toma una o varias imágenes como entrada y produce una malla 3D en formato GLB, lo que lo sitúa en la categoría de modelos image-to-3D.

La relevancia de esta publicación radica en el formato: al distribuirse como GGUF, el modelo puede ejecutarse localmente sin depender de infraestructura en la nube, algo poco habitual en el ecosistema de generación 3D. La model card documenta soporte opcional para eliminación de fondo mediante BiRefNet y la posibilidad de combinar varias imágenes de referencia en una sola generación.

El repositorio declara un total de 7.786.541.462 parámetros según los metadatos de safetensors, aunque el nombre del modelo indica "4B". Esta discrepancia no se aclara en la información disponible y debe tenerse en cuenta al estimar requisitos de memoria. El tamaño del repositorio es de 5,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 7.786.541.462 (según safetensors; el nombre indica 4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión a 3D, no de texto) |
| Tipos de cuantizacion | GGUF (se menciona una variante nvfp4 en los ejemplos de la model card) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (modelo base en safetensors) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo en la documentación proporcionada. El modelo base es microsoft/TRELLIS.2-4B, del que no se detallan en esta ficha ni la composición del dataset de entrenamiento, ni el número de tokens, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas.

Lo que sí es verificable es la función del modelo: la generación de mallas 3D (salida en GLB) a partir de una o varias imágenes de referencia. La model card muestra ejemplos de entrada con imágenes de referencia y salidas en formato GIF y PNG, además de mencionar un integrador opcional de eliminación de fondo basado en BiRefNet. La herramienta de inferencia referenciada es `ggk`, que carga el archivo GGUF y acepta los argumentos `--ref-image` y `-o`.

## Capacidades

- Generación de activos 3D en formato GLB a partir de una imagen de referencia.
- Aceptación de múltiples imágenes de referencia en una misma generación mediante el uso repetido de `--ref-image`.
- Integración opcional con un modelo BiRefNet para eliminar el fondo de la imagen de entrada antes de la generación.
- Ejecución local mediante la herramienta `ggk` sobre pesos en formato GGUF.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling ni agentes.
- No se documentan capacidades multilingües ni modos especiales como thinking mode, visión o audio más allá del uso de imágenes como referencia.

## Casos de uso

- Prototipado rápido de activos 3D para videojuegos: a partir de un concepto 2D o una fotografía, generar una malla GLB que sirva como base para modelado posterior, reduciendo el tiempo inicial de bloqueo.
- Creación de catálogos de producto en 3D: introducir fotografías de producto y obtener representaciones tridimensionales para visores web o configuradores, con la ventaja de ejecutarse localmente sin enviar imágenes a servicios externos.
- Iteración de diseño industrial: usar varias imágenes de referencia del mismo objeto desde distintos ángulos para obtener una reconstrucción más fiel, aprovechando el soporte de múltiples `--ref-image`.
- Generación de assets para realidad aumentada: producir mallas ligeras en GLB que puedan integrarse en escenas AR sin depender de pipelines en la nube.
- Automatización de contenido para impresión 3D: convertir bocetos o fotografías en mallas editables como punto de partida para retopología y preparación de impresión.
- Investigación en visión por computador: servir como referencia reproducible en formato GGUF para experimentos de image-to-3D en entornos con recursos limitados, dado que el modelo puede ejecutarse con la herramienta `ggk` en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 5,8 GB, por lo que una cuantización GGUF de ese tamaño sugeriría un requisito de memoria en el entorno de 6-8 GB, aunque esta estimación no está confirmada por el autor.
- GPU recomendadas: no disponibles en la documentación.
- Compatibilidad con GPU de consumo: no confirmada; el uso de GGUF y de la herramienta `ggk` sugiere que el objetivo es la ejecución local, pero no se especifican modelos concretos.
- Opciones de despliegue: la model card solo documenta la herramienta `ggk` con el archivo GGUF. No se mencionan vLLM, llama.cpp, Ollama ni TGI, lo cual es esperable dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos de generación image-to-3D, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La discrepancia entre el nombre del modelo ("4B") y el recuento de parámetros de safetensors (7.786.541.462) no está explicada; conviene verificar los requisitos reales de memoria antes de desplegar.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado con datos visuales, puede heredar sesgos de representación de los datasets originales de Microsoft.
- Riesgo de alucinación geométrica: como todo modelo generativo 3D, puede producir mallas con topología incorrecta, huecos o geometría no fiel a la imagen de referencia.
- No se especifican los idiomas ni el alcance de las instrucciones textuales; el uso parece limitado a entrada visual.
- La licencia MIT permite uso comercial, pero conviene revisar la licencia del modelo base microsoft/TRELLIS.2-4B por si impone condiciones adicionales.
- No se documentan límites de resolución de imagen de entrada ni de tamaño de malla de salida.
- El ecosistema de despliegue es reducido (solo `ggk` documentado), lo que puede limitar la integración en pipelines existentes.
- La fecha de creación del repositorio (2026-11-19) y la de actualización (2026-12-04) son posteriores a la fecha actual de referencia, lo que sugiere posibles inconsistencias en los metadatos que conviene verificar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gguf-org/trellis2-4b-gguf
- Modelo base: https://huggingface.co/microsoft/TRELLIS.2-4B
- BiRefNet background remover (GGUF): https://huggingface.co/gguf-org/idol-gguf/blob/main/birefnet-f16.gguf
