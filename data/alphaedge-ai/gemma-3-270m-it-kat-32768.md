# alphaedge-ai/gemma-3-270m-it-kat-32768

## Resumen

`alphaedge-ai/gemma-3-270m-it-kat-32768` es una version podada (trimmed) del modelo `google/gemma-3-270m-it` de Google, optimizada especificamente para georgiano (codigo de idioma `ka`). La poda se ha realizado mediante reduccion del vocabulario: se pasa de 262.144 tokens a 32.768 tokens, lo que elimina los tokens poco frecuentes en georgiano y reduce el numero total de parametros un 54,76%, de 268.098.176 a 121.297.536.

El modelo pertenece a la familia Gemma 3, con arquitectura transformer decoder-only y modo conversacional (sufijo `-it`). Al recortar el vocabulario, el modelo conserva el comportamiento del original para georgiano pero pierde capacidad en otros idiomas cuyos tokens hayan sido eliminados. Su interes practico reside en el menor consumo de memoria y el menor tamano de despliegue (repo de 0,2 GB) para aplicaciones en georgiano con recursos limitados.

La poda se apoya en el metodo de trimming descrito en el blog de Hugging Face y en un dataset de mineria de 200.000 textos de `lbourdois/fineweb-2-trimming`. El modelo se distribuye bajo los terminos de uso de Gemma y no esta afiliado ni respaldado por Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, `gemma3_text`) |
| Parametros totales | 121.297.536 (original: 268.098.176) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantizacion estandar de transformers) |
| Idiomas soportados | georgiano (`ka`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-3-270m-it`: un transformer decoder-only de la familia Gemma 3, en su variante de texto (`gemma3_text`). No se ha reentrenado desde cero; la adaptacion consiste en una poda de vocabulario (trimming) que reduce el embedding de entrada y la capa de salida de 262.144 a 32.768 tokens. El resto de capas y pesos se mantienen respecto al modelo base, por lo que el numero de parametros cae un 54,76% y el tamano del repositorio queda en 0,2 GB.

La seleccion de tokens se realizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en georgiano. El metodo de trimming esta documentado en el blog de Hugging Face "Introduction to Trimming". No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset original ni si hubo fases de RLHF o DPO; estos datos corresponden al modelo Gemma 3 original y no se detallan en la model card proporcionada.

## Capacidades

- Generacion de texto conversacional en georgiano, con plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a instrucciones heredados del modelo `-it` de Gemma 3.
- Generacion de codigo y matematicas: capacidad heredada del modelo base, aunque degradada fuera del georgiano por la poda de vocabulario.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al georgiano; la model card advierte explicitamente de que puede no funcionar bien en otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada; el pipeline es `text-generation`.

## Casos de uso

- Atencion al cliente en georgiano: el modelo puede gestionar conversaciones multi-turno mediante la plantilla de chat de Gemma, con un consumo de memoria muy reducido gracias a sus 121 millones de parametros.
- Clasificacion y etiquetado de texto georgiano: su vocabulario especializado en georgiano reduce la fragmentacion de tokens y mejora la eficiencia en tareas de comprension y extraccion.
- Generacion de resumenes y respuestas en aplicaciones web georgianas: el tamano de 0,2 GB permite desplegarlo en entornos con recursos limitados y baja latencia.
- Prototipado rapido de asistentes conversacionales en georgiano: la integracion con `transformers` y `text-generation-inference` facilita pruebas en local o en endpoints compatibles.
- Educacion y tutoria en georgiano: generacion de explicaciones y respuestas a preguntas frecuentes con un modelo ligero que cabe en hardware modesto.
- Traduccion asistida y normalizacion de texto georgiano: el vocabulario podado reduce el numero de tokens por palabra, lo que abarata el procesamiento de corpus en georgiano.
- Despliegue en el borde o en contenedores pequenos: al ocupar 0,2 GB en safetensors, es viable en instancias CPU o GPU de gama baja para tareas de generacion acotada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 121 millones de parametros en FP16 el peso ronda los 0,24 GB, por lo que la inferencia cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobrada; tambien es viable en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`); no se confirma soporte de llama.cpp, Ollama ni vLLM en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-270m-it-kat-32768` | 121.297.536 | no disponible | georgiano (`ka`) | Gemma Terms of Use | Hugging Face |
| `google/gemma-3-270m-it` | 268.098.176 | no disponible | multilingue | Gemma Terms of Use | Hugging Face |
| Otros modelos trimmed de Gemma 3 | no disponible | no disponible | segun idioma | Gemma Terms of Use | Hugging Face |

La comparativa principal es frente al modelo base: el podado reduce un 54,76% los parametros y un 87,50% el vocabulario, a cambio de perder cobertura multilingue. No se dispone de datos de benchmarks que permitan comparar rendimiento frente a alternativas.

## Limitaciones y advertencias

- La poda de vocabulario elimina tokens poco frecuentes en georgiano; el modelo puede degradarse notablemente en otros idiomas, incluido el ingles.
- Riesgo de alucinacion inherente a los modelos de 270 millones de parametros; no se han publicado evaluaciones que lo cuantifiquen.
- Sesgos: no se dispone de informacion sobre sesgos evaluados; al derivar de Gemma 3, hereda los del modelo base.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use; es necesario aceptar dichos terminos. El modelo no esta afiliado ni respaldado por Google.
- Contexto maximo no documentado en la model card; no asumir ventanas largas sin verificar la configuracion del modelo base.
- No se confirma soporte de tool calling, agentes ni modo thinking en esta variante podada.
- El modelo tiene 38 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-kat-32768
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Gemma 3 Technical Report: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
