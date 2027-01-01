# MATLOWAI/MAGI-2-Lambda16-Quants-WIP

## Resumen

MAGI-2-Lambda16-Quants-WIP es un conjunto de cuantizaciones experimentales, en estado de trabajo en curso, del modelo de generación de vídeo a partir de texto MAGI-2 de Sand AI (repositorio base: `sand-ai/MAGI-2`). Lo publica el usuario MATLOWAI en Hugging Face y su propósito es reducir el peso de las 36 capas de mezcla de expertos (MoE) del modelo mediante esquemas de cuantización propietarios denominados Lambda16 (16D) y EntroPack, con tasas de entre 2,03 y 3,4 bits por peso.

El repositorio ocupa 26,3 GB en disco, pero las dos variantes documentadas en la model card ocupan 147 GB (`uniform-lambda16-36b/`, 16D a 2,28 bits por peso) y 159 GB (`hybrid-lambda16-32b/`, Lambda16 a 2,03 bits para expertos menos críticos y EntroPack a 3,0-3,4 bits para el resto), lo que indica que la subida está incompleta. El autor advierte explícitamente de que los ficheros no están listos, pueden cambiar o desaparecer y no cargan en los nodos estándar de MAGI-2-ComfyUI porque las slab 16D de Lambda16 requieren un parche de cargador aún no publicado.

Es relevante ahora únicamente como referencia técnica de exploración de cuantización extrema en modelos MoE de vídeo, no como artefacto listo para producción. La licencia es la MAGI Model Community License, restringida a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de difusión para texto a vídeo; 36 capas MoE según la model card (detalles de bloque no disponibles) |
| Parametros totales | No disponible en la información proporcionada |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Lambda16 16D a 2,28 bits/peso (uniforme); Lambda16 a 2,03 bits/peso combinado con EntroPack a 3,0-3,4 bits/peso (híbrido); capas fuera de los expertos a 6 bits/peso en EntroPack |
| Idiomas soportados | No disponible |
| Licencia | MAGI Model Community License (solo uso no comercial, con política de uso aceptable y límites para entrenar otros modelos de IA) |
| Formato de pesos | safetensors (`model-*.safetensors`) |

## Arquitectura y entrenamiento

El modelo base `sand-ai/MAGI-2` es un generador de vídeo a partir de texto cuya arquitectura interna incluye 36 capas de mezcla de expertos. La model card del repositorio de cuantizaciones no describe el bloque de atención, el codificador de texto ni el planificador de difusión del modelo original, por lo que esos detalles se consideran no disponibles en la información proporcionada.

El trabajo de este repositorio no consiste en entrenar, sino en cuantizar los pesos bf16 originales. Las capas de expertos se comprimen con Lambda16, un esquema de slab de 16 dimensiones con tasa fija, mientras que las capas fuera de los expertos se mantienen a 6 bits/peso en formato EntroPack; en la variante híbrida, algunas capas a 3,4 bits y los pesos de esas capas no experto proceden de `Alissonerdx/MAGI-2-ComfyUI`. El autor documenta experimentos de coseno, ganancia, ruido y tiempos, y señala que un refuerzo de ganancia mejoró el cielo pero debilitó el parecido de los sujetos.

## Capacidades

- Generación de vídeo a partir de indicaciones de texto (pipeline `text-to-video`), heredada del modelo base MAGI-2.
- Cuantización extrema a tasas de 2,03 a 2,28 bits/peso en las capas MoE, con capas no experto a 6 bits/peso.
- Dos variantes publicadas: uniforme (Lambda16 16D a 2,28 bits) e híbrida (Lambda16 a 2,03 bits más EntroPack a 3,0-3,4 bits).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multimodalidad de entrada distinta de texto ni soporte multilingüe más allá de lo que herede del modelo base (no disponible).

## Casos de uso

- Evaluación de estrategias de cuantización en modelos MoE de vídeo: el repositorio sirve como material de estudio para comparar Lambda16 16D uniforme frente a la mezcla híbrida Lambda16/EntroPack en términos de tamaño, artefactos visuales y fidelidad de identidad.
- Investigación reproducible en compresión de pesos: los documentos `docs/LESSONS.md` y `docs/EXPERIMENTS.md` recogen métricas de coseno, ganancia, ruido y tiempos que permiten replicar los experimentos en otras arquitecturas MoE.
- Pruebas de integración de cargadores personalizados: desarrolladores de nodos ComfyUI pueden usar los ficheros para validar un parche de cargador que admita slabs 16D de Lambda16 antes de su publicación oficial.
- Prototipado académico sin ánimo de lucro: en un entorno de investigación con licencia no comercial, sirve para generar clips de prueba y estudiar el efecto de la compresión en la coherencia temporal.
- Desarrollo de herramientas de análisis de pesos cuantizados: los ficheros safetensors modificados permiten construir scripts que extraigan tasas de bits por capa, errores de reconstrucción y mapas de calor de degradación.
- Referencia de licenciamiento y trazabilidad de derivados: el repositorio documenta la cadena de derivación (MAGI-2 de Sand AI, cuantizaciones de Alissonerdx, capas lambda del autor) como ejemplo de gestión de licencias en modelos derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo indica observaciones cualitativas: un clip de prueba de la variante uniforme "parece limpio" con más semillas en ejecución, y la variante híbrida presenta un fallo conocido de fundido cruzado (cross-fade) en medio de un giro.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el autor indica que los ficheros de las variantes documentadas ocupan 147 GB y 159 GB, aunque el repositorio actual pesa 26,3 GB por subida incompleta.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de pesos, la carga completa requeriría varias GPU de gama profesional (A100 80 GB, H100 80 GB, H200) o descarga desde disco con offload.
- Consumer GPU: no disponible; no se documenta si los ficheros caben en RTX 4090 o similares.
- Opciones de despliegue: nodos de MAGI-2-ComfyUI (solo tras publicar el parche de cargador para slabs 16D de Lambda16); el autor advierte de que los nodos estándar no los cargan. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor menciona tiempos en `docs/EXPERIMENTS.md`, pero no se incluyen cifras en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Relación | Tamano de ficheros | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2-Lambda16-Quants-WIP | Este repositorio | 26,3 GB en Hugging Face; 147 y 159 GB descritos | Lambda16 16D y EntroPack | MAGI Model Community License (no comercial) | Experimental, subida incompleta, no carga en ComfyUI sin parche |
| sand-ai/MAGI-2 | Modelo base | No disponible | bf16 original | MAGI Model Community License | Oficial de Sand AI |
| Alissonerdx/MAGI-2-ComfyUI | Derivado con capas a 6 bits | No disponible | EntroPack | No disponible en la información | Publicado en Hugging Face |
| Otros cuantizadores de vídeo MoE | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Estado experimental: el propio autor advierte de que los ficheros no están listos, pueden cambiar, moverse o desaparecer; no deben usarse como base de desarrollos.
- Incompatibilidad de carga: no funcionan en los nodos estándar de MAGI-2-ComfyUI porque las slabs 16D de Lambda16 exigen un parche de cargador no publicado.
- Subida incompleta: el repositorio ocupa 26,3 GB frente a los 147 GB y 159 GB documentados para las dos variantes, lo que sugiere ficheros ausentes.
- Fallo visual conocido en la variante híbrida: un fundido cruzado en medio de un giro.
- Compromisos de calidad: el autor señala que el refuerzo de ganancia mejoró el cielo pero debilitó el parecido de los sujetos.
- Licencia restrictiva: solo uso no comercial; la MAGI Model Community License incluye política de uso aceptable y límites específicos para entrenar otros modelos de IA.
- Derivación no oficial: Sand AI no ha revisado ni respaldado estos pesos.
- Idiomas, sesgos y riesgo de alucinación: no disponibles en la información proporcionada (se trata de un modelo de vídeo, no de texto conversacional).
- Sin benchmarks: no hay métricas objetivas publicadas que respalden la calidad de las cuantizaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MATLOWAI/MAGI-2-Lambda16-Quants-WIP
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Cuantizaciones procedentes de Alissonerdx: https://huggingface.co/Alissonerdx/MAGI-2-ComfyUI
- Notas técnicas del autor: `docs/LESSONS.md` y `docs/EXPERIMENTS.md` dentro del repositorio
- Licencia: `LICENSE` y `NOTICE` dentro del repositorio
