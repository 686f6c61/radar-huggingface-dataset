# hhsshhbb/Qwen3-4B

## Resumen

Qwen3-4B es un modelo de lenguaje causal denso de 4.022 millones de parámetros publicado por el equipo Qwen (Alibaba) y redistribuido en el Hub bajo el espacio `hhsshhbb/Qwen3-4B`, con licencia Apache 2.0. Se trata de un ajuste fino (finetune) del checkpoint base `Qwen/Qwen3-4B-Base`, empaquetado en formato `safetensors` y compatible con `transformers` (requiriendo 4.51.0 o superior).

Su rasgo más distintivo es la capacidad de alternar entre modo de razonamiento (etiquetas think) y modo de respuesta directa dentro del mismo modelo, controlable mediante el parámetro `enable_thinking` en la plantilla de chat. Combina 36 capas con atención GQA (32 cabezas de consulta y 8 de clave/valor) y una ventana de contexto nativa de 32.768 tokens extensible a 131.072 mediante YaRN.

Es relevante ahora porque ofrece capacidades de razonamiento, agentes y multilingüismo (más de 100 idiomas según la model card) en un tamaño de 4B que puede desplegarse en una única GPU de consumo con cuantización adecuada, y porque el repositorio incluye instrucciones de despliegue para SGLang (>=0.4.6.post1), vLLM (>=0.8.5), Ollama, LMStudio, MLX-LM, llama.cpp y KTransformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA (32 cabezas Q / 8 KV) |
| Parametros totales | 4.022.468.096 (4,0 B); 3,6 B no-embedding |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | no disponible (no se detalla en la informacion; el repo contiene safetensors en precision completa) |
| Idiomas soportados | Mas de 100 idiomas y dialectos (segun model card); idiomas especificos no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato `transformers`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 de tipo causal language model denso: 36 capas, atención con agrupación de cabezas (GQA) con 32 cabezas de consulta y 8 de clave/valor, y un total de 4,0 B de parámetros (3,6 B sin contar embeddings). La ventana de contexto nativa es de 32.768 tokens y puede ampliarse hasta 131.072 tokens configurando YaRN mediante el método de procesamiento de textos largos documentado por Qwen.

Según la model card, el entrenamiento consta de las fases de preentrenamiento y post-entrenamiento sobre el base `Qwen/Qwen3-4B-Base`, e incluye alineación orientada a preferencias humanas (sin detallar si se empleó RLHF, DPO u otra técnica, dato no disponible). La innovación técnica central es el soporte integrado de conmutación entre modo thinking y modo non-thinking en un único modelo: en modo thinking, el modelo genera contenido de razonamiento envuelto en etiquetas think antes de la respuesta final; en modo non-thinking, responde de forma directa. La model card recomienda, ante repeticiones excesivas, ajustar los parámetros de muestreo y fijar `presence_penalty` a 1,5.

## Capacidades

- Generación de texto en modo conversacional, con alternancia entre razonamiento (thinking) y respuesta directa (non-thinking) mediante `enable_thinking`.
- Razonamiento lógico complejo, matemáticas y generación de código en modo thinking; la model card afirma mejoras sobre QwQ (en thinking) y Qwen2.5 instruct (en non-thinking) en matemáticas, código y razonamiento lógico de sentido común.
- Alineación con preferencias humanas: escritura creativa, role-playing, diálogos multi-turno y seguimiento de instrucciones.
- Integración con herramientas externas (tool calling / agentes) en ambos modos, con desempeño destacado declarado en tareas complejas basadas en agentes.
- Multilingüismo: más de 100 idiomas y dialectos con seguimiento de instrucciones y traducción.
- Despliegue como endpoint compatible con OpenAI mediante SGLang o vLLM, con parsers de razonamiento específicos (`--reasoning-parser qwen3` en SGLang; `--reasoning-parser deepseek_r1` en vLLM).
- Compatibilidad con TGI (`text-generation-inference`) y `endpoints_compatible`.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con hasta 32.768 tokens de contexto nativo (131.072 con YaRN), suficientes para historiales extensos de cliente y base de conocimiento inyectada en el prompt; el modo non-thinking reduce latencia en turnos sencillos.
- Generación y revisión de código en producción: el modo thinking es adecuado para depuración y razonamiento sobre fragmentos de código, mientras el modo non-thinking sirve para completado rápido; puede integrarse vía vLLM o SGLang en pipelines de CI/CD exponiendo una API compatible con OpenAI.
- Agentes con tool calling: la model card destaca la integración precisa con herramientas externas en ambos modos, útil para asistentes que encadenan llamadas a APIs (búsqueda, bases de datos, ejecución de código).
- Traducción y atención multilingüe: con más de 100 idiomas declarados, sirve para sistemas de traducción automática y asistencia en lengua materna en producto.
- Asistente de razonamiento matemático en educación o análisis: en modo thinking el modelo genera el razonamiento paso a paso antes de la respuesta final, útil para explicaciones verificables.
- Despliegue en hardware modesto: al ser un 4B denso, puede ejecutarse en una única GPU de consumo con cuantización, sirviendo para prototipado local, asistentes de escritorio con Ollama o LMStudio y entornos sin infraestructura de datacenter.
- Generación de contenido y role-playing: la model card reporta alineación mejorada en escritura creativa y diálogos inmersivos, aplicable a generación de guiones o personajes conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card referencia la evaluación de benchmarks al blog y la documentación oficial de Qwen, pero no incluye cifras concretas en el repositorio proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia de tamaño del repo, los pesos en safetensors ocupan 8,1 GB; la huella efectiva dependerá del tipo y la precisión de cuantización elegida.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabida en GPU de consumo: no disponible en la información proporcionada. La model card indica que el modelo es compatible con Ollama, LMStudio, MLX-LM, llama.cpp y KTransformers para uso local, pero no especifica modelos de GPU concretos.
- Opciones de despliegue: SGLang (>=0.4.6.post1), vLLM (>=0.8.5), Ollama, LMStudio, MLX-LM, llama.cpp, KTransformers y TGI. Se recomienda `transformers` >= 4.51.0 (con versiones anteriores aparece `KeyError: 'qwen3'`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento thinking | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B (este repo) | 4,0 B denso | 32.768 nativo / 131.072 con YaRN | Si (modo conmutable) | Apache 2.0 | Hub de Hugging Face, endpoints compatibles |
| QwQ-32B | no disponible en la informacion | no disponible | Si | no disponible en la informacion | Mencionado en la model card como referencia de comparacion |
| Qwen2.5 instruct | no disponible en la informacion | no disponible | No mencionado | no disponible en la informacion | Mencionado en la model card como referencia de comparacion |

Los datos de QwQ-32B y Qwen2.5 instruct no se detallan en la información suministrada; únicamente aparecen como referencias cualitativas de comparación en la model card.

## Limitaciones y advertencias

- Riesgo de repeticiones infinitas: la propia model card advierte de posibles repeticiones y recomienda ajustar los parámetros de muestreo, fijando `presence_penalty` a 1,5, y usar `Temperature=0.6`, `TopP=0.95` en modo thinking.
- Riesgo de alucinación: inherente a los modelos generativos; no se aporta información específica sobre tasas de alucinación en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto o idioma: contexto nativo de 32.768 tokens; el uso de 131.072 requiere configuración de YaRN. Se declaran más de 100 idiomas, sin listado ni evaluación por idioma.
- Restricciones de licencia: Apache 2.0, que permite uso comercial con atribución y cumplimiento de la licencia; sin restricciones adicionales reflejadas en la información.
- La versión compartida es un repositorio de terceros (`hhsshhbb/Qwen3-4B`) con 0 descargas y 0 likes y etiquetado como finetune de `Qwen/Qwen3-4B-Base`; no se detalla la naturaleza ni los datos del ajuste, por lo que para producción conviene verificar la equivalencia con el checkpoint oficial.
- Requiere `transformers` >= 4.51.0 para carga directa; versiones anteriores fallan con `KeyError: 'qwen3'`.
- La información proporcionada no incluye benchmarks, requisitos de hardware concretos ni latencias, lo que limita la validación objetiva antes de desplegar en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hhsshhbb/Qwen3-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Licencia (checkpoint oficial): https://huggingface.co/Qwen/Qwen3-4B/blob/main/LICENSE
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Documentación SGLang (modos thinking): https://qwen.readthedocs.io/en/latest/deployment/sglang.html#thinking-non-thinking-modes
- Documentación vLLM (modos thinking): https://qwen.readthedocs.io/en/latest/deployment/vllm.html#thinking-non-thinking-modes
- Chat de Qwen: https://chat.qwen.ai/
- Paper referenciado en tags: arxiv:2309.00071
- Paper referenciado en tags: arxiv:2505.09388
