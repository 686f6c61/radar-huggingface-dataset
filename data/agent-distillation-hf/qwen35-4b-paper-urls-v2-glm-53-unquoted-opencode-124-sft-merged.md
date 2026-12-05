# agent-distillation-hf/qwen35-4b-paper-urls-v2-glm-53-unquoted-opencode-124-sft-merged

## Resumen

Este modelo es un fine-tuning por destilación de agentes (agent distillation) sobre la base Qwen/Qwen3.5-4B, publicado por el colectivo agent-distillation-hf. Se trata de un merge de un adaptador LoRA (entrenado con PEFT) dentro de los pesos del modelo base, lo que da como resultado un checkpoint completo de 4.539.265.536 parámetros (~4,5 B) listo para cargarse directamente con transformers. La tarea concreta sobre la que se ha destilado es "paper-urls-v2", ejecutada con el agente opencode en su versión 1.2.4, y el adaptador se denomina además "glm-53-unquoted", lo que sugiere que las trayectorias de entrenamiento provienen de un modelo profesor GLM.

El interés de esta ficha es doble. Por un lado, documenta un caso de destilación de comportamiento agéntico sobre un modelo pequeño (4,5 B), una línea de trabajo relevante para quienes quieren ejecutar agentes de código en hardware modesto. Por otro lado, sirve de ejemplo de un checkpoint derivado con información pública muy escasa: no hay licencia declarada, no se especifican idiomas, no hay benchmarks y el repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que indica que es un artefacto de investigación reciente y sin validación externa.

Conviene subrayar que el modelo hereda la arquitectura multimodal de Qwen3.5-4B (etiqueta image-text-to-text) pero el pipeline declarado es text-generation, y que el ajuste se ha realizado específicamente para una tarea de agente con navegación de URLs de papers. Cualquier uso fuera de ese dominio debe considerarse fuera de distribución y requerirá evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda la de Qwen/Qwen3.5-4B); multimodal image-text-to-text segun los tags |
| Parametros totales | 4.539.265.536 (~4,5 B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible (heredada del modelo base; no declarada en la model card) |
| Tipos de cuantizacion | no disponible en el repo; al ser safetensors en bf16/fp16 es cuantizable a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 9,3 GB) |
| Modelo base | Qwen/Qwen3.5-4B |
| Metodo de ajuste | LoRA (PEFT) fusionado en los pesos base (merge) |
| Tarea de destilacion | paper-urls-v2, agente opencode 1.2.4 |
| Libreria | transformers |
| Tamano del repo | 9,3 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-4B, un transformer denso de aproximadamente 4,5 B de parámetros. Los tags del repositorio incluyen image-text-to-text, lo que indica que el modelo base es multimodal (acepta imagen y texto), aunque la model card solo declara el pipeline text-generation. Este checkpoint concreto es el resultado de fusionar (merge) un adaptador LoRA entrenado con PEFT sobre dicho modelo base; por tanto, no hay cambios arquitectónicos respecto al original, solo pesos ajustados.

El entrenamiento es una destilación de agentes: se ha generado un conjunto de trayectorias con un agente (opencode 1.2.4) resolviendo la tarea "paper-urls-v2", presumiblemente extracción o navegación de URLs de papers, y se ha hecho SFT sobre ellas. El sufijo "glm-53-unquoted" apunta a que el profesor es un modelo de la familia GLM y a un formato de datos sin comillas, detalles que no se documentan en la model card. No se especifican número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO; toda esa información debe considerarse no disponible.

## Capacidades

- Generación de texto conversacional y multi-turno, heredada del modelo base Qwen3.5-4B.
- Ejecución de tareas agénticas de tipo "paper-urls-v2": navegación y extracción de URLs de papers dentro de un flujo opencode.
- Soporte de tool calling / function calling: no disponible explícitamente en la información; el formato de agente opencode sugiere uso de herramientas, pero no se documenta.
- Capacidades multimodales (imagen-texto): los tags indican image-text-to-text, aunque no se detalla su alcance.
- Razonamiento multi-paso y agentes: es el eje del ajuste, orientado a la tarea concreta de destilación.
- Capacidades multilingües: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Extracción de URLs de papers en pipelines de investigación: el modelo está ajustado específicamente para la tarea paper-urls-v2, por lo que es adecuado para localizar y devolver enlaces a publicaciones dentro de un flujo automatizado de revisión bibliográfica.
- Agente de código en local con opencode: al haberse destilado con opencode 1.2.4, puede integrarse como modelo de un agente de terminal para tareas de exploración de repositorios y ficheros, siempre con evaluación previa.
- Automatización de curación de datasets científicos: usar el modelo para recorrer páginas de papers y extraer referencias, alimentando un pipeline de recolección de datos.
- Prototipado de agentes en hardware de consumo: con 4,5 B de parámetros cabe en GPU de gama media-alta cuantizado, lo que permite experimentar con agentes sin infraestructura de datacenter.
- Asistente de documentación técnica: generar y enlazar referencias en documentación interna a partir de textos y URLs.
- Evaluación comparativa de destilación: servir como checkpoint de referencia para estudiar cómo se comporta un modelo pequeño destilado frente al profesor en tareas de agente.
- Base para fine-tuning posterior: al ser un merge completo en safetensors, puede usarse como punto de partida para nuevos ajustes con PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: ~9 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica 11-13 GB para contexto moderado.
- Cuantización a 8 bits: ~5 GB de pesos; a 4 bits (GPTQ/AWQ/GGUF Q4): ~2,5-3 GB.
- GPU recomendadas: A100 40/80 GB o H100 para servicio en fp16 con contexto largo; RTX 4090 (24 GB) para fp16 sin problemas; RTX 3090/4080 (16-24 GB) para fp16 o 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, 4080, 3090 e incluso en GPUs de 8-12 GB si se cuantiza a 4 bits.
- Opciones de despliegue: transformers (nativo, según la librería declarada), vLLM y TGI para servicio, llama.cpp/Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles; al ser un denso de 4,5 B, el throughput esperado en una RTX 4090 en fp16 es del orden de decenas de tokens por segundo, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (qwen35-4b-paper-urls-v2-...-merged) | ~4,5 B | no disponible | no disponible | Hugging Face, 0 descargas | Merge LoRA destilado para tarea paper-urls-v2 |
| Qwen/Qwen3.5-4B (base) | ~4,5 B | no disponible en esta ficha | la del modelo base (no verificada aqui) | Hugging Face | Modelo original sin ajuste de agente |
| Adaptador LoRA original (qwen35-4b-...-lora) | ~4,5 B + adaptador | no disponible | no disponible | Hugging Face | Requiere cargar base + PEFT, no es standalone |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma tarea en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor o consultar el modelo base antes de producción.
- Idiomas no declarados: se desconoce el soporte multilingüe real tras el ajuste.
- Sesgos conocidos: no documentados; al derivar de Qwen3.5-4B hereda los sesgos del base, no evaluados aquí.
- Riesgo de alucinación: alto en tareas fuera de paper-urls-v2, ya que el ajuste es muy específico y puede degradar capacidades generales.
- Contexto: no se declara la longitud de contexto efectiva; el ajuste puede haber reducido el rendimiento en contextos largos.
- Formato de agente: el modelo espera el formato de opencode 1.2.4; usarlo con otro framework puede producir salidas malformadas.
- Sin validación externa: cero descargas y cero likes, sin benchmarks publicados; tratar como artefacto experimental.
- El tag image-text-to-text sugiere capacidades de visión heredadas, pero no hay evidencia de que el ajuste las preserve.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agent-distillation-hf/qwen35-4b-paper-urls-v2-glm-53-unquoted-opencode-124-sft-merged
- Adaptador LoRA de origen: https://huggingface.co/agent-distillation-hf/qwen35-4b-paper-urls-v2-glm-53-unquoted-opencode-124-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
