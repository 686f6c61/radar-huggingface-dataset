# CreitinGameplays/GLM-4.7-Flash-Fable-5-Distill-Fixed

## Resumen

GLM-4.7-Flash-Fable-5-Distill-Fixed es un ajuste fino (fine-tune) del modelo base unsloth/GLM-4.7-Flash, publicado por el usuario CreitinGameplays en Hugging Face. Se trata de un modelo de generacion de texto de arquitectura MoE (Mixture of Experts) ligera, identificada en la libreria transformers como glm4_moe_lite, con 31.221.488.576 parametros totales segun los pesos en safetensors. El modelo parte de la familia GLM-4.7 de Zhipu AI y ha sido destilado sobre trazas de conversacion y de uso de herramientas (Cursor Traces) para mejorar el comportamiento en llamadas a funciones.

El objetivo declarado del autor es corregir el soporte de tool calling, indicando en la model card que este nuevo checkpoint "deberia hacer tool calls correctamente". El ajuste se ha realizado sobre los datasets TeichAI/Fable-5-Cursor-Traces y armand0e/Fable-5-Chat, y se distribuye bajo licencia Apache 2.0. El modelo esta etiquetado unicamente para ingles y su pipeline es text-generation, con compatibilidad con text-generation-inference y endpoints.

Su relevancia es limitada pero concreta: se trata de un derivado comunitario de bajo numero de descargas (110 en el momento de la consulta) pensado para experimentacion con agentes y function calling sobre una base MoE de ~31B. No es un modelo oficial ni cuenta con documentacion tecnica extensa, por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE ligera (glm4_moe_lite) |
| Parametros totales | 31.221.488.576 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con tecnicas estandar de cuantizacion, sin confirmar) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base unsloth/GLM-4.7-Flash, clasificada como glm4_moe_lite en transformers, es decir, una variante de mezcla de expertos de la familia GLM-4.7. Los pesos publicados suman 31.221.488.576 parametros totales, aunque no se especifica el numero de parametros activos por token ni la configuracion de expertos, por lo que no es posible detallar el ratio de activacion.

El entrenamiento consiste en un ajuste fino supervisado sobre dos datasets de la comunidad: TeichAI/Fable-5-Cursor-Traces, orientado a trazas de uso de herramientas en el contexto de Cursor, y armand0e/Fable-5-Chat, de conversacion. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card unicamente aporta los hiperparametros de muestreo recomendados (top_k 40, temperature 1.0, top_p 0.95) y la afirmacion de que el checkpoint mejora las llamadas a herramientas respecto a versiones previas.

## Capacidades

- Generacion de texto conversacional en ingles.
- Soporte de tool calling / function calling, segun declara el autor como principal mejora de este checkpoint.
- Uso potencial en flujos de agentes y razonamiento multi-paso, derivado de su entrenamiento sobre trazas de Cursor.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.
- Compatibilidad con text-generation-inference y endpoints compatibles.

## Casos de uso

- Asistentes de codigo con llamada a herramientas: el modelo puede integrarse en editores o IDE para invocar funciones (busqueda de ficheros, ejecucion de comandos) gracias al ajuste sobre trazas de Cursor, aunque requiere validacion previa.
- Automatizacion de agentes conversacionales: su entrenamiento orientado a function calling lo hace candidato para pipelines de agentes que encadenan varias llamadas a API en ingles.
- Prototipado de asistentes de atencion al cliente en ingles: permite conversaciones multi-turno, si bien la longitud de contexto no esta documentada y debe medirse empiricamente.
- Experimentacion academica con modelos MoE de ~31B: sirve como base para estudiar destilacion de trazas de herramientas y comparar con el modelo original unsloth/GLM-4.7-Flash.
- Generacion de texto asistida en entornos de investigacion: util para tareas de redaccion y resumen en ingles con despliegue local en infraestructura propia.
- Evaluacion de tecnicas de cuantizacion sobre arquitecturas glm4_moe_lite: al publicarse en safetensors, puede convertirse a GGUF u otros formatos para pruebas de rendimiento en hardware consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31.221 millones de parametros, en precision completa (BF16) se necesitan aproximadamente 62 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria los 31-35 GB y en 4 bits los 16-20 GB, estimaciones orientativas no confirmadas por el autor.
- GPU recomendadas: A100 80 GB o H100 para BF16 sin cuantizar; A100 40 GB o L40S para 8 bits; GPUs consumer de 24 GB (RTX 3090, RTX 4090) solo viables con cuantizacion agresiva de 4 bits y contexto reducido.
- Cabe en GPU consumer unicamente con cuantizacion (por ejemplo, 4 bits en RTX 4090 o 3090), con posibles limitaciones de contexto.
- Opciones de despliegue: transformers, text-generation-inference (segun tags), y previsiblemente llama.cpp/Ollama y vLLM tras conversion a los formatos correspondientes, aunque no se confirma soporte oficial.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| GLM-4.7-Flash-Fable-5-Distill-Fixed | 31.221.488.576 | no disponible | apache-2.0 | Ajuste comunitario de tool calling sobre GLM-4.7-Flash |
| unsloth/GLM-4.7-Flash (base) | no disponible en la informacion | no disponible | no disponible en la informacion | Modelo original sin el ajuste de trazas de herramientas |
| Alternativas de ~30B (Qwen, Llama, Mistral) | ~30B en sus variantes | variable | variable | No se dispone de datos comparativos verificados en la informacion proporcionada |

No se dispone de datos de rendimiento comparado que permitan una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo comunitario con muy baja adopcion (110 descargas, 0 likes) y sin documentacion tecnica detallada; no debe asumirse calidad equivalente al modelo base oficial.
- Entrenado y etiquetado unicamente para ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la falta de benchmarks publicados.
- La mejora en tool calling es una afirmacion del autor sin validacion externa; conviene probarla con conjuntos de evaluacion propios.
- Longitud de contexto y parametros activos no documentados, lo que dificulta el dimensionamiento en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el cumplimiento de las condiciones del modelo base y de los datasets de entrenamiento debe verificarse de forma independiente.
- No se especifican sesgos conocidos ni filtros de seguridad; se recomienda aplicar moderacion externa en despliegues publicos.

## Enlaces

- Hugging Face: https://huggingface.co/CreitinGameplays/GLM-4.7-Flash-Fable-5-Distill-Fixed
- Modelo base: https://huggingface.co/unsloth/GLM-4.7-Flash
- Dataset de entrenamiento: https://huggingface.co/datasets/TeichAI/Fable-5-Cursor-Traces
- Dataset de entrenamiento: https://huggingface.co/datasets/armand0e/Fable-5-Chat
