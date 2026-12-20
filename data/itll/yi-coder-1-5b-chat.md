# ITLL/Yi-Coder-1.5B-Chat

## Resumen

ITLL/Yi-Coder-1.5B-Chat es un ajuste fino conversacional del modelo base 01-ai/Yi-Coder-1.5B, publicado por el usuario ITLL en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generacion de codigo de 1.476.495.360 parametros (aproximadamente 1.500 millones) orientado a tareas de programacion y conversacion tecnica, con una longitud de contexto declarada de 128.000 tokens heredada de la familia Yi-Coder.

El modelo pertenece a la familia Yi-Coder de 01.AI, disenada para ofrecer rendimiento competitivo en generacion de codigo con menos de 10.000 millones de parametros y soporte para 52 lenguajes de programacion. La variante 1.5B es la mas pequena de la familia y esta pensada para despliegues con recursos limitados, incluyendo GPU de consumo.

La relevancia de esta ficha radica en que el repositorio de ITLL no aporta documentacion propia: la model card replica la del modelo base de 01.AI y no detalla el proceso de ajuste fino, los datos utilizados ni evaluaciones especificas de esta variante. Cualquier uso en produccion deberia validarse empiricamente antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Yi-Coder, segun tags del Hub) |
| Parametros totales | 1.476.495.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible en la model card; compatible con cuantizacion via transformers (fp16/bf16, int8, int4 mediante bitsandbytes) |
| Idiomas soportados | no disponible (el modelo base esta orientado a codigo en 52 lenguajes de programacion; idiomas naturales no detallados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 3,0 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Yi-Coder de 01.AI, un transformer decoder-only con atencion causal y soporte de contexto largo de hasta 128.000 tokens. El modelo base 01-ai/Yi-Coder-1.5B fue entrenado por 01.AI sobre un corpus orientado a codigo que cubre 52 lenguajes de programacion, segun la documentacion de la familia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La variante ITLL/Yi-Coder-1.5B-Chat es un ajuste fino del modelo base, pero el repositorio no documenta el procedimiento de ajuste: no se especifica el dataset de instrucciones, el metodo (SFT, DPO, etc.), la duracion del entrenamiento ni hiperparametros. Tampoco se documentan innovaciones tecnicas adicionales respecto al modelo base. La model card del repositorio es una copia de la del modelo original de 01.AI, por lo que las afirmaciones sobre rendimiento y capacidades deben atribuirse a la familia Yi-Coder en general y no necesariamente a esta variante concreta.

## Capacidades

- Generacion de codigo en 52 lenguajes de programacion, segun la documentacion de la familia Yi-Coder (Java, Python, C++, JavaScript, TypeScript, Go, Rust, SQL, entre otros).
- Comprension de contexto largo de hasta 128.000 tokens, adecuada para analisis de repositorios y archivos extensos.
- Modo conversacional (variante Chat), con plantilla de chat aplicable mediante `apply_chat_template`.
- Razonamiento sobre codigo y tareas de programacion general.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues en lenguajes naturales: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Autocompletado de codigo en editores: el modelo puede integrarse en extensiones de IDE para sugerir lineas o funciones completas en los 52 lenguajes soportados, con una huella de memoria reducida gracias a sus 1.5B de parametros.
- Generacion de tests unitarios: dado un fragmento de codigo, el modelo puede producir casos de prueba en el mismo lenguaje, aprovechando su entrenamiento especifico en codigo.
- Explicacion y documentacion de codigo: el modo chat permite solicitar explicaciones de funciones o modulos, util para onboarding de desarrolladores en bases de codigo heredadas.
- Refactorizacion asistida: el modelo puede proponer reescrituras de funciones con contexto de hasta 128.000 tokens, util para archivos grandes o modulos completos.
- Traduccion entre lenguajes de programacion: al cubrir 52 lenguajes, es adecuado para migraciones parciales (por ejemplo, Python a Go) en tareas acotadas.
- Asistente de consultas SQL: el soporte de SQL en el entrenamiento permite generar y explicar consultas a partir de descripciones en lenguaje natural.
- Analisis de codigo en pipelines de CI: puede ejecutarse en hardware modesto para tareas de revision automatica o generacion de resumenes de cambios, aunque requiere validacion previa por la falta de documentacion del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks especificos para ITLL/Yi-Coder-1.5B-Chat en la informacion disponible. La model card incluye resultados de la familia Yi-Coder, pero corresponden a Yi-Coder-9B-Chat y no a la variante de 1.5B ni a este ajuste concreto:

| Benchmark | Yi-Coder-9B-Chat | DeepSeekCoder-33B-Ins | CodeGeex4-9B-all | CodeLLama-34B-Ins | CodeQwen1.5-7B-Chat |
|---|---|---|---|---|---|
| LiveCodeBench (pass rate) | 23% | 22,3% | 17,8% | 13,3% | 12% |

Estos datos provienen de la model card del modelo base y deben interpretarse como referencia de la familia, no como rendimiento medido de la variante ITLL de 1.5B.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3 GB para los pesos, mas overhead de activaciones y KV cache; en la practica, entre 4 y 6 GB segun la longitud de contexto.
- VRAM estimada en cuantizacion int8: aproximadamente 1,5-2 GB para pesos; en int4: aproximadamente 0,8-1 GB.
- GPU recomendadas: cabe en GPU de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4090; tambien en A100, H100 y L4 para despliegues en servidor.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 6 GB o mas en fp16, y en GPUs de 4 GB con cuantizacion.
- Opciones de despliegue: transformers (soporte nativo segun la model card), text-generation-inference (tag `text-generation-inference` presente en el Hub), endpoints compatibles; no se confirma soporte de llama.cpp, Ollama o vLLM en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ITLL/Yi-Coder-1.5B-Chat | 1,48B | 128K (heredado) | Apache 2.0 | Hugging Face | Ajuste fino sin documentar |
| 01-ai/Yi-Coder-1.5B-Chat | 1,48B | 128K | Apache 2.0 | Hugging Face, ModelScope, wisemodel | Modelo oficial de 01.AI |
| 01-ai/Yi-Coder-9B-Chat | ~9B | 128K | Apache 2.0 | Hugging Face, ModelScope, wisemodel | Version grande de la familia, con benchmarks publicados |
| CodeQwen1.5-7B-Chat | ~7B | no disponible | Apache 2.0 | Hugging Face | Alternativa de codigo de Qwen, citada en benchmarks de Yi-Coder |

La ventaja principal de la variante de 1.5B frente a las de 7B-9B es el menor requisito de memoria, a costa de capacidad de razonamiento y calidad de generacion. Frente al modelo oficial 01-ai/Yi-Coder-1.5B-Chat, esta variante no aporta documentacion que justifique su eleccion salvo validacion empirica propia.

## Limitaciones y advertencias

- La model card del repositorio ITLL replica la del modelo base de 01.AI y no documenta el proceso de ajuste fino, los datos de entrenamiento ni evaluaciones de esta variante concreta.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Riesgo de alucinacion en codigo: como modelo de 1.5B, es mas propenso a generar APIs inexistentes o sintaxis incorrecta que modelos de mayor tamano; se recomienda validacion con tests.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de idioma: no se detallan los idiomas naturales soportados; el entrenamiento esta orientado a codigo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de documentacion del ajuste fino impide verificar el origen de los datos de instrucciones utilizados por ITLL.
- Caveat para produccion: al no existir benchmarks propios ni trazabilidad del ajuste, el modelo deberia considerarse experimental hasta ser evaluado en la tarea objetivo.
- El contexto de 128.000 tokens se hereda del modelo base; no hay verificacion de que el ajuste fino preserve el rendimiento en contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/Yi-Coder-1.5B-Chat
- Modelo base: https://huggingface.co/01-ai/Yi-Coder-1.5B
- Modelo oficial chat de la familia: https://huggingface.co/01-ai/Yi-Coder-1.5B-Chat
- Repositorio Yi-Coder: https://github.com/01-ai/Yi-Coder
- Repositorio Yi: https://github.com/01-ai/Yi
- Paper Yi: https://arxiv.org/abs/2403.04652
- Blog tecnico de 01.AI: https://01-ai.github.io/
- FAQ: https://github.com/01-ai/Yi/tree/main?tab=readme-ov-file#faq
- Learning Hub: https://github.com/01-ai/Yi/tree/main?tab=readme-ov-file#learning-hub
