# lokeshe09/gemma-4-E4B-it-SFT-formatting

## Resumen

`lokeshe09/gemma-4-E4B-it-SFT-formatting` es un ajuste fino supervisado (SFT) del modelo `unsloth/gemma-4-E4B-it`, publicado por el usuario lokeshe09 en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text orientado a generacion de texto conversacional, con aproximadamente 8.000 millones de parametros de pesos completos segun los metadatos del Hub. El ajuste se ha realizado con Unsloth y la libreria TRL de Hugging Face, segun indica la propia model card.

El modelo hereda la arquitectura y capacidades del Gemma 4 E4B instructivo de Google, al que se ha aplicado un entrenamiento adicional de SFT con el objetivo declarado de mejorar el formateo de respuestas. La model card es minima: no detalla el dataset de ajuste, el numero de pasos ni los hiperparametros empleados. El repositorio ocupa 16,0 GB y se distribuye en formato safetensors bajo licencia Apache 2.0.

Su relevancia practica es limitada: se trata de un experimento personal con 2 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni documentacion tecnica adicional. Es util como referencia de un pipeline de SFT con Unsloth sobre Gemma 4, pero no como modelo de produccion sin una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Gemma 4 E4B |
| Parametros totales | 7.996.156.490 (~8,0 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Modelo base | unsloth/gemma-4-E4B-it |
| Tamano del repositorio | 16,0 GB |
| Descargas / likes | 2 / 0 |
| Fecha de creacion | 2026-12-13 |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-4-E4B-it`, un Gemma 4 de aproximadamente 8.000 millones de parametros con soporte de entrada de imagen y texto (pipeline image-text-to-text). La arquitectura concreta (atencion, capas, dimensiones, mecanismos de vision) no se detalla en la informacion disponible; los metadatos solo confirman el tag `gemma4` y el pipeline multimodal.

El entrenamiento adicional es un ajuste fino supervisado (SFT) realizado con Unsloth y TRL, segun la model card. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, la duracion del ajuste, la tasa de aprendizaje ni si se aplicaron tecnicas como LoRA o QLoRA. Tampoco se documenta si hubo etapas posteriores de RLHF o DPO. El unico objetivo declarado en el nombre del repositorio es el formateo ("SFT-formatting"), sin mas detalle sobre que tipo de formato se ha ensenado.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base instructivo.
- Procesamiento de entradas multimodal image-text-to-text (segun el pipeline declarado en el Hub).
- Ajuste especifico de formateo de respuestas, segun el nombre del repositorio; el alcance exacto no esta documentado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de pipelines de SFT con Unsloth: el modelo sirve como ejemplo reproducible de ajuste fino de un Gemma 4 de ~8 B con TRL, util para validar recetas de entrenamiento antes de aplicarlas a modelos propios.
- Generacion de respuestas con formato estructurado en ingles: el ajuste se orienta al formateo, por lo que puede emplearse en tareas donde la salida deba seguir una plantilla concreta (listas, JSON o secciones), siempre que se valide el formato real producido.
- Prototipado de asistentes conversacionales en ingles: con ~8 B de parametros y licencia Apache 2.0, es viable para pruebas internas de chat multi-turno antes de escalar a un modelo mayor.
- Experimentos de investigacion sobre olvido catastrofico: al ser un SFT sobre un modelo instructivo conocido, permite medir cuanto se degradan las capacidades originales tras el ajuste de formateo.
- Base para comparativas de cuantizacion: los pesos safetensors de ~8 B pueden convertirse a GGUF y compararse frente al modelo base en tareas de formateo.
- Docencia y formacion en fine-tuning: el repositorio documenta el flujo Unsloth + TRL + subida a Hugging Face, lo que lo hace util como material de ejemplo en talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16 GB para los ~8 B de parametros, mas overhead de activaciones y del codificador de vision.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB; en 4 bits, aproximadamente 5-6 GB (estimaciones teoricas basadas en el numero de parametros, no verificadas por el autor).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para fp16 sin problemas; RTX 3090/4080 (16-24 GB) para cuantizacion de 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en fp16 y en GPUs de 8-12 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp u Ollama tras conversion a GGUF (no publicadas por el autor).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| lokeshe09/gemma-4-E4B-it-SFT-formatting | ~8,0 B | no disponible | Apache 2.0 | SFT de formateo, sin benchmarks, 2 descargas |
| unsloth/gemma-4-E4B-it (modelo base) | ~8,0 B | no disponible | Apache 2.0 (heredada) | Modelo instructivo original, mantenido por Unsloth |
| Gemma 4 E4B-it (Google) | ~8,0 B | no disponible | Apache 2.0 | Version oficial del modelo base |
| Otros Gemma 4 de ~8 B ajustados en el Hub | ~8,0 B | no disponible | variable | Multiples variantes comunitarias sin evaluacion publicada |

La comparativa se limita a variantes del mismo modelo base, ya que no hay datos de benchmarks que permitan contrastar rendimiento con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al heredar el modelo base, es previsible que arrastre los sesgos de Gemma 4, pero no hay evaluacion publicada.
- Riesgo de alucinacion: no evaluado; el ajuste de formateo puede aumentar la fluidez del formato sin mejorar la veracidad.
- Limitaciones de idioma: el campo `language` solo declara ingles; no hay evidencia de buen rendimiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base de Google por si imponen terminos adicionales.
- Caveats para produccion: la model card no documenta el dataset de SFT, los hiperparametros ni evaluaciones; el modelo tiene 2 descargas y 0 likes, por lo que no hay validacion comunitaria. No debe usarse en produccion sin una evaluacion propia de calidad, formato y seguridad.
- Al ser un SFT sobre un modelo instructivo, existe riesgo de degradacion de capacidades originales (olvido catastrofico) no medida.
- No se publican cuantizaciones ni versiones GGUF, lo que complica el despliegue en entornos de bajos recursos sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/lokeshe09/gemma-4-E4B-it-SFT-formatting
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
