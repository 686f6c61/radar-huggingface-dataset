# araysuter/NemoChonk-Nano-95B-A7B-Preview-MLX-2.5bit-Code-Vision-MTP

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-2.5bit-Code-Vision-MTP es una conversión comunitaria experimental, publicada por el usuario araysuter, del modelo Mistral 5 Nano Preview (mistralai/NemoChonk-Nano-95B-A7B-Preview) para Apple silicon mediante MLX. Se trata de una cuantización mixta de precisión calibrada para código, sin ajuste fino, que reduce el checkpoint a unos 40,64 GiB de datos tensoriales distribuidos en 11 shards, con una media de 2,5 bits por peso enrutado y una media efectiva de 2,9375 bits considerando escalas.

El modelo es multimodal de entrada (texto e imágenes fijas) y salida de texto, con arquitectura MoE de 95B parámetros totales y unos 7B activos por token, y conserva capacidades de decodificación especulativa mediante MTP (multi-token prediction). Su relevancia radica en que permite ejecutar un modelo de esa escala en equipos Apple con memoria unificada, manteniendo 128 de los 512 expertos enrutados por capa en MXFP4 para preservar calidad en tareas de código.

La ficha se basa únicamente en la información pública del repositorio y de la model card; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (28 capas MoE principales, 512 expertos enrutados, 10 activos por token y capa) con encoder de imagen y modulo MTP |
| Parametros totales | 95B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | Aproximadamente 7B por token (segun nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 2,5 bits promedio en pesos enrutados (128/512 expertos en MXFP4, 384/512 en affine 2-bit); proyecciones y embeddings en affine 8-bit; encoder de imagen, merger y adapter en precision original; expertos MTP en MXFP4 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other`) |
| Formato de pesos | safetensors (MLX), 1.849 tensores en 11 shards, 40,64 GiB de datos tensoriales |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 28 capas principales, cada una con 512 expertos enrutados de los que el router aprendido selecciona 10 por token. La conversión no aplica entrenamiento adicional: es una recalibración de pesos orientada a código. En cada capa MoE, 128 de los 512 expertos conservan los pesos MXFP4 originales y 384 se convierten a affine de 2 bits; todos los expertos están presentes y el router sigue operando igual que en el modelo original.

La cuantización reporta 2,5 bits como carga útil media por peso enrutado, con escala MXFP4 cada 32 pesos y escala y sesgo affine BF16 cada 64 pesos, lo que da una media efectiva de 2,9375 bits para esos pesos. Las proyecciones grandes y los embeddings usan affine 8-bit, mientras que el encoder de imagen, el merger y el adapter mantienen la precisión de origen, igual que las tensiones de enrutamiento y normalización. Los expertos MTP permanecen en MXFP4, lo que habilita decodificación especulativa. La carga requiere la implementación `mistral_large5` de oMLX (PR 6567) y los scripts `run_mlx.py` y `mixed.py` incluidos, ya que los cargadores MLX estándar no infieren el diseño de los tensores de expertos divididos a partir de un recuento global de bits.

## Capacidades

- Generación de texto conversacional con plantilla de chat propia del proveedor.
- Entrada multimodal de imagen fija junto con texto (pipeline image-text-to-text).
- Generación de código en Python, evaluada en HumanEval, LiveCodeBench Lite y ejercicios Aider.
- Razonamiento de varios pasos con esfuerzo de razonamiento configurable (se solicitó esfuerzo bajo en las pruebas).
- Decodificación especulativa mediante expertos MTP.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta capacidad de agentes multi-turno con herramientas.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente de código local en Mac: el modelo puede generar funciones Python completas a partir de descripciones, como demuestra el 92,7% de acierto en HumanEval, ejecutándose en memoria unificada de Apple silicon sin depender de la nube.
- Revisión y edición de archivos únicos: útil en tareas de parcheo acotado, aunque la model card señala que tanto este modelo como Grok 4.7 fallaron la misma edición de archivo único, por lo que conviene supervisión humana.
- Análisis de capturas y diagramas con salida de texto: al aceptar imágenes fijas y texto, sirve para extraer información de pantallas, documentación escaneada o diagramas técnicos y devolver resúmenes o código asociado.
- Prototipado de pipelines de CI/CD con verificación de tests: el modelo genera código que puede ejecutarse contra suites de pruebas en un proceso aislado, como en la evaluación con HumanEval expandido (90,2% en las mismas respuestas).
- Experimentación en investigación sobre cuantización mixta: el checkpoint permite estudiar el compromiso entre precisión de expertos (MXFP4 frente a 2-bit affine) y calidad de generación de código en hardware de consumo.
- Evaluación comparativa de decodificación especulativa: los expertos MTP en MXFP4 permiten medir latencia y throughput frente a decodificación estándar en MLX.
- Despliegue de chat multimodal en estación de trabajo: con 40,64 GiB de tensores, cabe en equipos Apple de memoria unificada alta para uso interactivo con imágenes y texto.

## Benchmarks y rendimiento

La model card publica una comparación de código con Grok 4.7 sobre 206 prompts Python, con una única tentativa, temperatura 0, top-p 1 y sin llamadas a herramientas. Límites de salida: 2.048 tokens en HumanEval y 4.096 en el resto.

| Tarea Python | Nano Code | Grok 4.7 | Diferencia |
|---|---:|---:|---:|
| HumanEval | 152/164 (92,7%) | 164/164 (100,0%) | -7,3 pp |
| Tests expandidos sobre las mismas respuestas | 147/163 (90,2%) | 155/163 (95,1%) | -4,9 pp |
| LiveCodeBench Lite (subconjunto) | 20/30 (66,7%) | 30/30 (100,0%) | -33,3 pp |
| Aider Python (subconjunto) | 8/12 (66,7%) | 11/12 (91,7%) | -25,0 pp |
| Total sobre 206 prompts | 180/206 | 205/206 | -25 tareas |

En LiveCodeBench Lite, Nano Code resolvió 10/10 fáciles, 5/10 medios y 5/10 difíciles. Grok reportó 490.963 tokens de finalización frente a 208.544 de Nano Code; 25 respuestas de Grok superaron los límites de salida y 23 respuestas de Nano Code se marcaron como cortadas por longitud. Si las respuestas por encima del límite cuentan como fallo, ambos modelos quedan en 180/206, con 168 tareas aprobadas por ambos y 12 exclusivas de cada uno.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint ocupa 40,64 GiB de datos tensoriales en 11 shards; se necesita memoria unificada suficiente para pesos más KV cache y activaciones, no cuantificada en la información disponible.
- Hardware objetivo: Apple silicon con MLX; no se documentan GPU NVIDIA.
- Cabe en GPU de consumo: no disponible; el formato MLX está pensado para Mac.
- Despliegue: MLX con la implementación `mistral_large5` de oMLX (PR 6567) y los scripts `run_mlx.py` y `mixed.py`; los cargadores MLX estándar no son compatibles con el diseño de tensores de expertos divididos.
- Latencia y throughput: no disponibles; la decodificación especulativa con MTP está habilitada pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en código | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Nano Code MLX 2,5-bit (este) | 95B totales / ~7B activos | No disponible | HumanEval 92,7%; LCB Lite 66,7%; Aider 66,7% | mistral-5-ecosystem-open-weight-license | Hugging Face, MLX |
| NemoChonk Nano MLX 2-bit Vision MTP (version anterior del mismo autor) | 95B totales / ~7B activos | No disponible | No disponible en la informacion | mistral-5-ecosystem-open-weight-license | Hugging Face, MLX |
| Grok 4.7 (referencia cerrada) | No disponible | No disponible | HumanEval 100%; LCB Lite 100%; Aider 91,7% | Propietaria | OpenRouter |
| Mistral 5 Nano Preview (modelo base) | 95B totales / ~7B activos | No disponible | No disponible en la informacion | mistral-5-ecosystem-open-weight-license | Hugging Face |

## Limitaciones y advertencias

- Es una conversión comunitaria experimental, no oficial de Mistral; la model card la describe como tal.
- Requiere una implementación específica (oMLX PR 6567) y scripts propios; los cargadores MLX estándar fallan al inferir el diseño de los tensores de expertos.
- La cuantización de 2,5 bits en 384 de los 512 expertos por capa puede degradar la calidad frente al modelo base; no hay evaluación de la versión 2-bit anterior en la información disponible.
- En la comparación con Grok 4.7, el modelo pierde entre 4,9 y 33,3 puntos porcentuales según la tarea; en LiveCodeBench Lite y Aider la brecha es notable.
- Los límites de tokens de salida afectaron la comparación: 23 respuestas de Nano Code se marcaron como cortadas por longitud y 25 de Grok superaron los límites.
- La licencia mistral-5-ecosystem-open-weight-license impone condiciones específicas; conviene revisar LICENSE.md antes de uso comercial.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados y longitud de contexto: no disponibles, lo que limita la planificación de despliegues multilingües o de contexto largo.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/araysuter/NemoChonk-Nano-95B-A7B-Preview-MLX-2.5bit-Code-Vision-MTP
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Versión anterior MLX 2-bit: https://huggingface.co/araysuter/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit-Vision-MTP
- Implementación oMLX (PR 6567): https://github.com/jundot/omlx/pull/6567
- Grok 4.7 en OpenRouter: https://openrouter.ai/x-ai/grok-4.7
- HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
- HumanEval+: https://huggingface.co/datasets/evalplus/humanevalplus
- LiveCodeBench Lite: https://huggingface.co/datasets/livecodebench/code_generation_lite
- Aider polyglot benchmark: https://github.com/Aider-AI/polyglot-benchmark
