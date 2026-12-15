# alphaedge-ai/gemma-3-270m-it-uig-16384

## Resumen

`alphaedge-ai/gemma-3-270m-it-uig-16384` es una version podada (trimmed) del modelo `google/gemma-3-270m-it`, adaptada especificamente al idioma uigur mediante la reduccion del vocabulario del tokenizador de 262.144 a 16.384 tokens. El modelo resultante conserva la arquitectura original de Gemma 3 (transformer decoder-only) pero reduce el numero total de parametros un 58,67%, pasando de 268.098.176 a 110.811.776 parametros, lo que se traduce en un huella de memoria mucho menor.

La poda se realizo con el metodo trimming descrito en el blog de Hugging Face, utilizando 24.729 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del uigur. El objetivo es ofrecer un modelo ligero y desplegable en entornos con recursos limitados para tareas de generacion de texto en uigur, manteniendo un comportamiento cercano al modelo original en ese idioma.

Es relevante ahora porque demuestra una tecnica practica de especializacion linguistica de sub-300M que reduce drasticamente el coste de inferencia y almacenamiento, aunque sacrifica cobertura multilingue al eliminar tokens de otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text, `gemma3_text`) |
| Parametros totales | 110.811.776 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; compatible con cuantizacion estandar de transformers, no confirmado por el autor) |
| Idiomas soportados | Uigur (`ug`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` de Gemma 3, un transformer decoder-only con atencion causal. No se ha reentrenado desde cero: es una derivacion cuantizada/podada del checkpoint `google/gemma-3-270m-it` mediante reduccion de vocabulario. El proceso de trimming elimina las filas de la matriz de embeddings y de la head de salida correspondientes a tokens no relevantes para el uigur, reduciendo el vocabulario de 262.144 a 16.384 tokens (una reduccion del 93,75%).

La seleccion de tokens se realizo minando 24.729 textos del dataset `lbourdois/fineweb-2-trimming` para determinar que tokens del vocabulario original son necesarios en uigur. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si hubo etapas adicionales de ajuste (RLHF/DPO) en esta version podada; el autor no las documenta.

## Capacidades

- Generacion de texto conversacional en uigur, con plantilla de chat (`apply_chat_template`).
- Razonamiento basico y respuesta a instrucciones heredadas del ajuste `-it` del modelo base.
- Generacion de codigo y matematicas: capacidad residual del modelo base, pero degradada por la perdida de tokens no uigures.
- Soporte multilingue: limitado practicamente al uigur; el autor advierte explicitamente que puede no funcionar bien en otros idiomas.
- Tool calling / function calling: no documentado en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el modelo es solo texto (`gemma3_text`).

## Casos de uso

- Generacion de texto en uigur en entornos con recursos muy limitados: el modelo ocupa unos 0,2 GB en el repositorio y ~110M parametros, por lo que puede ejecutarse en CPU o GPU de gama baja para tareas de redaccion y respuesta a instrucciones en uigur.
- Chatbot conversacional en uigur: la plantilla de chat y el ajuste instructivo permiten gestionar conversaciones de varios turnos, aunque la ventana de contexto no esta documentada.
- Traduccion asistida uigur-otro idioma: uso limitado, ya que la poda del vocabulario reduce la cobertura de tokens de otros idiomas y puede degradar la calidad.
- Prototipado y experimentacion en investigacion sobre poda de vocabulario: sirve como caso reproducible de trimming aplicado a un modelo pequeno para un idioma de bajos recursos.
- Despliegue en dispositivos perifericos o edge: el tamano reducido facilita la integracion en aplicaciones locales con poca memoria.
- Filtrado y clasificacion de texto en uigur: generacion de etiquetas o resumenes breves en pipelines de procesamiento de corpus en ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp32/bf16 para 110M parametros; menos de 0,3 GB en cuantizacion de 8 bits o inferior (estimacion basada en el numero de parametros, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` (documentado por el autor), `text-generation-inference` (tag `text-generation-inference` en el Hub), `endpoints_compatible`; llama.cpp/Ollama no confirmados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-270m-it-uig-16384` | 110,8M | No disponible | Uigur | Gemma Terms of Use | Hugging Face |
| `google/gemma-3-270m-it` | 268,1M | No disponible | Multilingue | Gemma Terms of Use | Hugging Face |
| Otros modelos podados de Gemma 3 (misma familia trimming) | Variable | No disponible | Segun idioma | Gemma Terms of Use | Hugging Face |

El modelo comparado mas directo es el original `google/gemma-3-270m-it`, del que deriva: es un 58,67% mas pequeno pero pierde cobertura multilingue. No se dispone de datos de benchmarks para comparar rendimiento numerico.

## Limitaciones y advertencias

- Sesgos: hereda los sesgos del modelo base Gemma 3; no se documenta mitigacion especifica.
- Riesgo de alucinacion: presente, como en cualquier modelo de 110M parametros; el ajuste instructivo no elimina este riesgo.
- Limitaciones de idioma: el vocabulario podado a 16.384 tokens esta optimizado para uigur; el rendimiento en otros idiomas puede degradarse notablemente, segun advierte el autor.
- Restricciones de licencia: uso comercial sujeto a los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google.
- Caveat de produccion: la longitud de contexto no esta documentada; conviene validar el comportamiento en tareas reales antes de desplegar, ya que la poda puede afectar a la calidad respecto al modelo original.
- El numero de descargas (37) y likes (0) indica un modelo poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-uig-16384
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Gemma 3: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
