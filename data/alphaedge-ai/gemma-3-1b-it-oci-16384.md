# alphaedge-ai/gemma-3-1b-it-oci-16384

## Resumen

`alphaedge-ai/gemma-3-1b-it-oci-16384` es una version podada (*trimmed*) del modelo `google/gemma-3-1b-it` de Google, optimizada especificamente para el idioma occitano (codigo ISO `oci`). El autor, `alphaedge-ai`, ha aplicado la tecnica de *trimming* de vocabulario descrita por Hugging Face para reducir el tamano del vocabulario de 262.144 a 16.384 tokens, lo que elimina el 93,75% de las entradas del vocabulario y reduce el numero total de parametros del modelo en un 28,31% (de 999.885.952 a 716.770.432 parametros).

El modelo conserva la arquitectura `gemma3_text` del Gemma 3 1B instruct original y esta pensado para despliegues de bajo consumo de memoria en entornos donde solo se necesita generar texto en occitano. Al eliminar los tokens poco frecuentes en occitano, el modelo pierde capacidad multilingue general pero gana eficiencia en huella de memoria y velocidad de inferencia para esa lengua concreta.

Es relevante para desarrolladores que trabajan con lenguas minoritarias o de bajos recursos, donde los modelos multilingues sobredimensionados desperdician parametros en vocabulario irrelevante. El modelo se distribuye en formato `safetensors` bajo la licencia Gemma Terms of Use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`gemma3_text`, derivado de Gemma 3 1B) |
| Parametros totales | 716.770.432 (frente a 999.885.952 del original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | occitano (`oc`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` de Gemma 3 1B instruct, un transformer decoder-only con atencion por capas y normalizacion RMSNorm, tal como se describe en el informe tecnico de Gemma 3 (arXiv:2503.19786). No se ha realizado un reentrenamiento completo: la adaptacion consiste en una reduccion del vocabulario del tokenizador de 262.144 a 16.384 tokens, seleccionando los tokens mas frecuentes en occitano mediante mineria sobre 70.426 textos del dataset `lbourdois/fineweb-2-trimming`.

Tras el recorte del vocabulario, se eliminan las filas correspondientes de la matriz de embeddings de entrada y de la capa de proyeccion de salida (*lm_head*), lo que explica la reduccion de 283.115.520 parametros (28,31%). No se dispone de informacion sobre si hubo un ajuste fino posterior para recuperar calidad tras el recorte, ni sobre el numero de tokens de entrenamiento originales del modelo base. El modelo mantiene el formato conversacional instruct (`it`) del original, con plantilla de chat aplicable mediante `apply_chat_template`.

## Capacidades

- Generacion de texto en occitano con formato conversacional instruct.
- Razonamiento y respuesta a instrucciones en occitano, heredado del ajuste instruct de Gemma 3 1B.
- Soporte de plantilla de chat multi-turno mediante `apply_chat_template`.
- Capacidad multilingue muy limitada: el vocabulario recortado elimina tokens de otros idiomas, por lo que el rendimiento fuera del occitano se degrada severamente.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni etiquetas think en esta variante.

## Casos de uso

- Generacion de contenido en occitano: el modelo puede redactar textos, resumenes y respuestas conversacionales en occitano con una huella de memoria reducida, adecuado para aplicaciones editoriales o educativas en esa lengua.
- Asistentes conversacionales locales para comunidades occitanoparlantes: al caber en GPU de consumo y ocupar menos memoria que el original, permite desplegar un chatbot en occitano en hardware modesto.
- Traduccion y adaptacion de contenidos hacia occitano: util como componente de pipelines de localizacion donde el modelo genera borradores en occitano a partir de instrucciones.
- Investigacion en lenguas minoritarias: sirve como base para experimentos de poda de vocabulario y evaluacion de impacto del trimming en lenguas de bajos recursos.
- Despliegue en entornos con memoria limitada: la reduccion del 28,31% en parametros facilita la inferencia en dispositivos con poca VRAM o en CPU mediante cuantizacion posterior.
- Prototipado rapido de aplicaciones NLP en occitano: al cargarse con `transformers` y `device_map="auto"`, permite iterar rapidamente en notebooks y entornos de desarrollo.
- Educacion y preservacion linguistica: generacion de ejercicios, textos de practica o material didactico en occitano con coste computacional bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en fp16/bf16 (716,7 M parametros mas overhead de activaciones y cache KV); alrededor de 0,5-0,8 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien es viable en CPU.
- Opciones de despliegue: `transformers` (documentado en la model card), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`), y herramientas compatibles con safetensors como vLLM o llama.cpp tras conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-1b-it-oci-16384` | 716.770.432 | 16.384 | no disponible | Gemma Terms of Use | Hugging Face |
| `google/gemma-3-1b-it` | 999.885.952 | 262.144 | no disponible | Gemma Terms of Use | Hugging Face |
| Otros modelos podados para lenguas minoritarias | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo comparado mas directo es su base `google/gemma-3-1b-it`: misma arquitectura y licencia, pero con vocabulario completo multilingue y 283 millones de parametros adicionales. La variante podada sacrifica cobertura multilingue a cambio de menor huella de memoria y especializacion en occitano.

## Limitaciones y advertencias

- El rendimiento fuera del occitano se degrada severamente porque los tokens no frecuentes en esa lengua fueron eliminados del vocabulario.
- Riesgo de alucinacion inherente a un modelo de 1B parametros, potencialmente acentuado tras el recorte de vocabulario.
- No se han publicado evaluaciones cuantitativas del impacto del trimming en la calidad de generacion en occitano.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribucion; el modelo no esta afiliado ni respaldado por Google.
- El modelo base es de 1B parametros, por lo que su capacidad de razonamiento complejo, matematicas y codigo es limitada en comparacion con modelos de mayor tamano.
- No se documenta la longitud de contexto soportada tras el recorte; conviene verificarla antes de usarlo en produccion con prompts largos.
- El numero de descargas (61) y likes (0) sugiere un modelo poco validado por la comunidad; se recomienda evaluacion propia antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-oci-16384
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
