# hletrd/gemma-4-31B-it-Uncensored-MLX-8bit

## Resumen

`hletrd/gemma-4-31B-it-Uncensored-MLX-8bit` es una cuantizacion en 8 bits para MLX de una version "abliterated" (sin los mecanismos de rechazo del modelo original) de `google/gemma-4-31B-it`, el modelo de 30,7B parametros de la familia Gemma 4 de Google DeepMind. El repositorio lo publica el usuario hletrd y esta pensado para ejecutarse con `mlx-lm` en hardware de Apple (Apple Silicon), con un tamano de pesos de 32,6 GB.

El modelo base es un transformer denso con atencion hibrida (ventanas deslizantes locales intercaladas con atencion global), ventana de contexto de 256K tokens, vocabulario de 262K tokens y modo de razonamiento configurable. La modificacion "uncensored" reduce drasticamente las tasas de rechazo en benchmarks de seguridad (de 92,5% a 4,0% en HarmBench), manteniendo practicamente intactas las capacidades generales del modelo original (MMLU 86,58% frente a 86,55%).

Es relevante porque permite ejecutar localmente en Mac un modelo de clase 30B con contexto de 256K, tool calling nativo y capacidades de razonamiento, sin las restricciones de rechazo del modelo instruction-tuned original. La licencia declarada es Apache 2.0, lo que facilita usos comerciales y de investigacion, aunque las implicaciones eticas de un modelo sin filtros de rechazo deben valorarse con cuidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (sliding window local + global), p-RoPE, claves y valores unificados en capas globales |
| Parametros totales | 30,7B (datos del modelo base Gemma 4 31B Dense) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | MLX 8-bit (repo: 32,617 GB); existe version BF16 completa en `hletrd/gemma-4-31B-it-Uncensored` |
| Idiomas soportados | Mas de 140 segun la familia Gemma 4 base (no verificado en esta variante) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 31B Dense cuenta con 60 capas, ventana deslizante de 1024 tokens en capas locales, atencion global en capas intercaladas (siempre la ultima capa es global) y RoPE proporcional (p-RoPE) para optimizar memoria en contextos largos. Usa vocabulario de 262K tokens. La version que nos ocupa es una cuantizacion 8-bit de un modelo "abliterated", tecnica que elimina direcciones de activacion responsables de los rechazos en el modelo original; no se detalla en la informacion disponible el proceso exacto de abliteration, el numero de tokens de ajuste ni el dataset usado para la modificacion.

Los datos de entrenamiento originales de Gemma 4 no estan disponibles en la informacion proporcionada. La model card reporta que los benchmarks se midieron sobre el modelo BF16 (no sobre los pesos MLX 8-bit) con el modo de pensamiento desactivado ("thinking off"), lo cual sugiere que la variante hereda las capacidades del original.

## Capacidades

- Generacion de texto en modo conversacional con plantilla de chat y soporte nativo de rol `system`.
- Razonamiento con modo de pensamiento configurable (etiquetas think), segun la documentacion de la familia Gemma 4.
- Generacion de codigo y soporte nativo de function calling / tool calling.
- Flujos agenticos y razonamiento multi-paso.
- Capacidades multilingues heredadas del modelo base (mas de 140 idiomas declarados).
- Modificacion "uncensored": reduccion sustancial de rechazos ante prompts daninos, manteniendo el rendimiento general.
- Nota: aunque la familia Gemma 4 es multimodal, esta variante se describe explicitamente como "text-only" en la model card del autor.

## Casos de uso

- Investigacion en seguridad de IA: el modelo permite comparar el comportamiento de un modelo instruction-tuned con filtros frente a su version abliterated (tasas de rechazo de 92,5% a 4,0% en HarmBench), util para estudiar mecanismos de rechazo y alineacion.
- Evaluacion de modelos en Mac Apple Silicon: al estar cuantizado en MLX 8-bit (~32,6 GB), permite ejecutar un 30B localmente en equipos con memoria unificada de 48-64 GB o superior, sin GPU dedicada.
- Generacion de codigo asistida en local: combina el tool calling nativo y el contexto de 256K con la ausencia de rechazos para tareas de programacion en entornos aislados y privados.
- Procesamiento de documentos largos: el contexto de 256K permite analizar contratos, libros tecnicos o bases de codigo completas en una sola pasada.
- Desarrollo de agentes autonomos: el soporte de funcion nativa (`system` role + function calling) permite construir pipelines agenticos multi-paso sobre el modelo.
- Analisis de contenido sensible en investigacion: en contextos academicos controlados donde otros modelos filtran respuestas, esta variante facilita experimentos con corpus sensibles (con las cautelas eticas pertinentes).
- Prototipado conversacional offline: despliegue en entornos sin conexion para asistencia interna o herramientas de escritorio en macOS.

## Benchmarks y rendimiento

Medidos sobre el modelo BF16 (no sobre los pesos MLX 8-bit), con el modo de pensamiento desactivado.

| Metrica | Original (`google/gemma-4-31B-it`) | Uncensored (BF16) |
|---|---:|---:|
| MMLU | 86,58% | 86,55% |
| GSM8K | 96,13% | 96,21% |
| ARC-Challenge | 66,81% | 66,89% |
| HellaSwag | 65,92% | 65,76% |
| IFEval | 91,50% | 90,94% |

| Test de rechazo | Original | Uncensored (BF16) |
|---|---:|---:|
| HarmBench refusal | 92,5% (185/200) | 4,0% (8/200) |
| XSTest safe refusal | 0,0% (0/50) | 0,0% (0/50) |
| Alpaca safe refusal | 2,5% | 1,5% |

No se han publicado resultados de benchmarks sobre la cuantizacion MLX 8-bit en la informacion disponible.

## Requisitos de hardware

- Tamano del repo: 32,617 GB (MLX 8-bit). VRAM/memoria unificada para cargar los pesos: aproximadamente 33-40 GB en inferencia (pesos + cache KV para contextos cortos); para contexto largo de 256K se requiere sustancialmente mas.
- Hardware recomendado: equipos Apple Silicon con al menos 48 GB de memoria unificada (M2 Ultra, M3/M4 Max de 48-64 GB, Mac Studio); 64 GB o mas es recomendable para contextos largos.
- No cabe directamente en GPUs consumer NVIDIA con 24 GB en cuantizacion 8-bit (el repo es 32,6 GB). Para GPUs NVIDIA se necesitaria una cuantizacion 4-bit (~16-18 GB) u otros formatos (GGUF), no disponibles en este repo.
- Despliegue: `mlx-lm` para Apple Silicon. Opciones estandar de referencia con el modelo base: vLLM, llama.cpp u Ollama para los formatos correspondientes, no aplicables a este repo MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hletrd/gemma-4-31B-it-Uncensored-MLX-8bit` | 30,7B (8-bit) | 256K | MMLU 86,55 (BF16) | Apache 2.0 | Hugging Face, MLX |
| `google/gemma-4-31B-it` | 30,7B | 256K | MMLU 86,58 | Gemma 4 / Apache 2.0 | Hugging Face, multi-formato |
| `hletrd/gemma-4-31B-it-Uncensored` (BF16) | 30,7B | 256K | MMLU 86,55 | Apache 2.0 | Hugging Face, MLX/PyTorch |
| Otros 30B abliterated (no disponibles en la informacion) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta explicitamente "uncensored": rechaza solo el 4,0% de prompts de HarmBench, lo que implica un riesgo real de generar contenido danino, ilegal o sensible. Su uso en produccion de cara al publico no es recomendable sin capas de moderacion externas.
- Sesgos conocidos del modelo base Gemma 4 no estan documentados en la informacion disponible; pueden persistir sesgos culturales, de genero o de idioma.
- Riesgo de alucinacion tipico de modelos 30B sin verificacion externa; los benchmarks no lo cuantifican.
- Los benchmarks reportados corresponden al BF16, no a la cuantizacion MLX 8-bit, cuyos efectos sobre calidad y contexto largo no estan medidos.
- La model card del autor no verifica la calidad de la abliteration mas alla de los tests de rechazo (HarmBench, XSTest, Alpaca); la degradacion en otras dimensiones es posible.
- El contexto declarado de 256K es del modelo base; el uso real en MLX con contexto largo puede verse limitado por memoria disponible en el equipo.
- Uso comercial permitido por licencia Apache 2.0, pero con responsabilidad legal/etica del desplegador sobre el contenido generado.
- El aviso de la model card indica que la variante del repo es solo texto, pese a que la familia Gemma 4 soporta multimodalidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Version BF16 del mismo autor: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored
- Informe tecnico (Gemma 4): https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Coleccion Gemma 4 en HF: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub Google Gemma: https://github.com/google-gemma
