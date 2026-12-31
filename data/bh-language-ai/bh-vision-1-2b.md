# BH-Language-AI/bh-vision-1-2b

## Resumen

BH-Vision-1-2B es un adaptador LoRA multimodal desarrollado por BH-Language-AI, un proyecto centrado en modelos de IA en lengua bosnia. El modelo parte de Hugging Face SmolVLM2-2.2B-Instruct como base congelada y añade una adaptación QLoRA orientada a comprensión de imágenes y OCR en bosnio. No es un modelo completo: el repositorio contiene únicamente los pesos del adaptador, por lo que requiere cargar el modelo base para su uso.

El objetivo declarado es disponer de un modelo multimodal pequeño ejecutable en local para leer documentos bosnios, procesar documentación empresarial y convertir información visual en datos estructurados. La versión experimental v3 alcanza un 46,1 % de precisión en un conjunto de desarrollo de 217 muestras frente al 37,3 % del modelo base (mejora de 8,8 puntos, un 23,6 % relativo), pero solo un 23,3 % en un conjunto independiente de 73 documentos reales frente al 21,9 % del base, lo que indica que la mejora no se transfiere aún de forma suficiente a documentos reales.

El proyecto lo posiciona explícitamente como experimental y no aprobado para producción; recomienda las variantes superiores de la serie (bh-vision-1-4b y bh-vision-1-8b) para usos más serios. Es relevante ahora porque ejemplifica la adaptación de modelos multimodales pequeños a idiomas con poca cobertura, con un esquema de validación transparente (conjunto held-out nunca usado en entrenamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text derivada de SmolVLM2-2.2B-Instruct (transformer con encoder de visión congelado en la primera iteración); adaptación QLoRA (LoRA adapter) |
| Parametros totales | 2,2 B en el modelo base; el adaptador LoRA añade un número no especificado de parámetros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el repo no incluye GGUF ni modelo fusionado |
| Idiomas soportados | bosnio (bs) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (solo pesos del adaptador LoRA; requiere el base SmolVLM2-2.2B-Instruct) |

## Arquitectura y entrenamiento

BH-Vision-1-2B se construye sobre SmolVLM2-2.2B-Instruct, un modelo multimodal de Hugging Face de 2,2 mil millones de parámetros. La adaptación se realiza mediante QLoRA, manteniendo congelado el encoder de visión en la primera iteración de desarrollo. El repositorio contiene exclusivamente los pesos del adaptador LoRA (checkpoint ckpt-30 de la versión v3), no un modelo fusionado ni pesos GGUF.

Durante el desarrollo se probaron diez recetas de entrenamiento distintas, combinando datos reales y sintéticos, y las experimentaciones mostraron la dificultad de obtener una comprensión estable simultánea de gráficos y documentos. La versión v3 es el mejor resultado experimental aceptado; otras versiones fueron descartadas por resultados más débiles o por degradación de capacidades. El conjunto held-out `bs-vision-ocr-heldout-v01` no se utilizó en ningún momento durante el entrenamiento. Los resultados de validación son 46,1 % en desarrollo (217 muestras) y 23,3 % en held-out (73 documentos reales bosnios), frente a 37,3 % y 21,9 % del base respectivamente.

## Capacidades

- Comprensión de imágenes y texto en bosnio (pipeline image-text-to-text).
- OCR sobre documentos bosnios.
- Lectura y comprensión de documentos.
- Extracción de información de tablas.
- Análisis de gráficos (con resultados experimentales limitados según el propio autor).
- Respuesta a preguntas sobre contenido visual.
- Conversación multi-turno (tag "conversational").
- Capacidades heredadas del base SmolVLM2-2.2B-Instruct, no detalladas en la información disponible.
- Soporte de tool calling, function calling o agentes: no disponible en la información proporcionada.

## Casos de uso

- OCR de documentos bosnios en local: el modelo permite extraer texto de documentos escaneados sin depender de servicios en la nube, aunque los resultados actuales en documentos reales (23,3 %) limitan su fiabilidad a entornos de prueba o prototipado.
- Procesamiento de documentación empresarial: lectura de facturas, formularios o contratos en bosnio para extraer campos estructurados, aprovechando la ventana multimodal del base SmolVLM2.
- Extracción de datos de tablas: conversión de tablas presentes en imágenes a formato estructurado, con la cautela de que el propio autor señala dificultades para una comprensión estable de tablas y gráficos.
- Análisis de gráficos: interpretación de gráficos en informes o presentaciones bosnias, en fase experimental.
- Asistente conversacional sobre contenido visual: respuestas a preguntas sobre imágenes o documentos en bosnio en conversaciones multi-turno, gracias al tag conversacional heredado del base.
- Prototipado e investigación lingüística: banco de pruebas para estudiar la adaptación de modelos multimodales pequeños a idiomas con poca cobertura, con esquema de validación reproducible (conjunto held-out público).
- Base para despliegues locales de bajo coste: al partir de un modelo de 2,2 B, es apto para entornos con recursos limitados, siempre que se cargue el base y el adaptador.

## Benchmarks y rendimiento

| Conjunto | Muestras | BH-Vision-1-2B (v3) | SmolVLM2-2.2B-Instruct base | Diferencia |
|---|---|---|---|---|
| Desarrollo | 217 | 46,1 % | 37,3 % | +8,8 pp (≈ +23,6 % relativo) |
| Held-out (documentos reales bosnios) | 73 | 23,3 % | 21,9 % | +1,4 pp |

La model card cita además cifras de la serie: bh-vision-1-4b (90,3 % / 49,3 %) y bh-vision-1-8b (93,5 % / 58,6 %) en los mismos conjuntos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al partir de SmolVLM2-2.2B-Instruct, el modelo base en precisión completa ocupa aproximadamente 4-5 GB de VRAM; en cuantización de 8 bits o 4 bits (si se genera una versión fusionada y cuantizada, no incluida en este repo) podría reducirse a rangos de 2-3 GB. No hay cifras oficiales publicadas.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el base en fp16; A100, H100 o RTX 4090 sobran para este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 o superiores con suficiente VRAM, aunque no hay datos oficiales de requisitos.
- Opciones de despliegue: transformers (requiere `transformers==5.22.2` y `peft==0.21.2`; versiones más nuevas de transformers rompen la fusión de SmolVLM2) con PEFT para cargar el adaptador. No hay release fusionado ni GGUF, por lo que llama.cpp, Ollama o vLLM no son aplicables directamente sin fusionar y convertir previamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (dev / held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Vision-1-2B (este) | 2,2 B (base) + adaptador LoRA | no disponible | 46,1 % / 23,3 % | Apache-2.0 | Adaptador LoRA en HF; requiere base |
| BH-Vision-1-4B | no disponible | no disponible | 90,3 % / 49,3 % | no disponible | HF (serie BH-Vision) |
| BH-Vision-1-8B | no disponible | no disponible | 93,5 % / 58,6 % | no disponible | HF (serie BH-Vision) |
| SmolVLM2-2.2B-Instruct (base) | 2,2 B | no disponible | 37,3 % / 21,9 % | no disponible en esta ficha | HF |

La comparativa se limita a la propia serie BH-Vision y al modelo base; no se dispone de datos de otros modelos multimodales pequeños comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental no aprobado para producción: el propio autor lo declara no terminado y recomienda variantes superiores (4B, 8B) para usos serios.
- Solo contiene el adaptador LoRA: no hay modelo fusionado ni GGUF; el despliegue exige cargar SmolVLM2-2.2B-Instruct y aplicar el adaptador con versiones específicas de transformers y peft.
- Brecha de generalización: la mejora en desarrollo (+8,8 pp) no se traslada a documentos reales (+1,4 pp en held-out), lo que indica riesgo alto de errores en uso real.
- Dificultad para comprender gráficos y documentos simultáneamente, documentada por el autor tras diez recetas de entrenamiento.
- Cobertura lingüística limitada al bosnio (bs); no hay datos sobre otros idiomas.
- Riesgo de alucinación en OCR y extracción de datos: no hay datos cuantitativos publicados, pero la precisión del 23,3 % en documentos reales implica una tasa alta de fallos.
- Restricciones de licencia: Apache-2.0 permite uso comercial del adaptador, pero conviene verificar la licencia del modelo base SmolVLM2-2.2B-Instruct antes de producción.
- Los espejos automáticos (GitCode, AtomGit, CSDN) pueden no estar actualizados; la única versión oficial es la de Hugging Face.
- Sesgos conocidos: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-vision-1-2b
- Repositorio del proyecto: https://github.com/BH-Language-AI/bh-vision
- Registro de entrenamiento: https://github.com/BH-Language-AI/bh-vision/blob/main/docs/TRAINING.md
- Conjunto held-out: https://huggingface.co/datasets/BH-Language-AI/bs-vision-ocr-heldout-v01
- Colección BH-Vision: https://huggingface.co/collections/BH-Language-AI/bh-vision
- Variante 4B: https://huggingface.co/BH-Language-AI/bh-vision-1-4b
- Variante 8B: https://huggingface.co/BH-Language-AI/bh-vision-1-8b
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct
- Benchmark GUI-grounding (cua): https://github.com/gamai-io/cua · DOI 10.5281/zenodo.24732632
- Evidencia de acciones firmadas (gama-mandate): DOI 10.5281/zenodo.24732646
