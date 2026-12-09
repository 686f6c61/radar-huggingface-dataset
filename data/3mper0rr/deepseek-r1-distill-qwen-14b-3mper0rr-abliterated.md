# 3MPER0RR/DeepSeek-R1-Distill-Qwen-14B-3MPER0RR-abliterated

## Resumen

DeepSeek-R1-Distill-Qwen-14B-3MPER0RR-abliterated es una variante modificada del modelo DeepSeek-R1-Distill-Qwen-14B, publicado por el usuario 3MPER0RR en Hugging Face. Se trata de una version "abliterated", es decir, un ajuste experimental que elimina o atenua la direccion de rechazo del modelo base mediante tecnicas de edicion de pesos, con el objetivo de reducir las respuestas de negativa ante ciertas peticiones. No es un modelo entrenado desde cero, sino una intervencion sobre los pesos del distill de DeepSeek.

El modelo base, DeepSeek-R1-Distill-Qwen-14B, es un distill de razonamiento de DeepSeek construido sobre la arquitectura Qwen2, con 14.770.033.664 parametros totales y capacidad de generacion de cadenas de razonamiento. Esta version hereda esa arquitectura y ese conocimiento, pero incorpora la modificacion del autor, que documenta 200 ensayos ("Trials: [200]") y un estado de "Tested and saved".

La relevancia de esta ficha es acotada: se trata de un experimento de investigacion con 355 descargas y 0 likes en el momento de la consulta, sin model card detallada ni datos de evaluacion. Resulta util para quienes quieran estudiar tecnicas de abliteration sobre modelos de razonamiento de 14B, pero no como sustituto directo del modelo original en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only), segun tag `qwen2` |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base DeepSeek-R1-Distill-Qwen-14B emplea la arquitectura Qwen2, un transformer decoder-only con atencion por causalidad estandar, y fue destilado a partir de las salidas de razonamiento de DeepSeek-R1 sobre el modelo Qwen2-14B. Esta variante conserva esa arquitectura y esos pesos como punto de partida.

Sobre el proceso de modificacion, la model card solo indica "Experimental modified / abliterated versions", "Trials: [200]" y "Status: Tested and saved". No se especifican los datos de entrenamiento, el numero de tokens, la composicion del dataset, ni si hubo RLHF o DPO adicional. Tampoco se detalla la tecnica exacta de abliteration aplicada (por ejemplo, substraccion de direccion de rechazo en capas intermedias), por lo que cualquier descripcion tecnica mas alla de "edicion de pesos para reducir rechazos" seria especulativa.

## Capacidades

- Generacion de texto conversacional y de un solo turno, heredada del modelo base.
- Razonamiento multi-paso con cadenas de pensamiento, propio de la familia DeepSeek-R1 distill; se espera que mantenga las etiquetas think del base, aunque la model card no lo confirma.
- Generacion de codigo y resolucion de problemas matematicos, capacidades tipicas del distill Qwen-14B.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en esta variante.
- Capacidades multilingues: no disponibles; el modelo base tiene cobertura multilingue, pero esta version no lo declara.
- Capacidades especiales (vision, audio): no disponibles.
- Efecto de la abliteration: reduccion esperada de respuestas de rechazo, sin garantia de que se mantengan intactas las capacidades de razonamiento del base.

## Casos de uso

- Investigacion sobre abliteration: comparar las respuestas de esta variante con las del DeepSeek-R1-Distill-Qwen-14B original para medir el efecto de la edicion de pesos en la tasa de rechazos y en la calidad del razonamiento.
- Evaluacion de robustez y seguridad: usar el modelo como caso de prueba en pipelines de red teaming para estudiar como se comportan los modelos abliterated ante prompts sensibles.
- Generacion de codigo en entornos controlados: aprovechar la base Qwen2-14B para tareas de autocompletado y explicacion de codigo en un entorno de laboratorio, sin exponerlo a usuarios finales.
- Razonamiento matematico asistido: emplear el modelo para resolver problemas paso a paso en cuadernos de investigacion, verificando siempre las salidas por el riesgo de alucinacion.
- Experimentos de destilacion y fine-tuning: servir como punto de partida para estudiar como afecta la abliteration a un posterior ajuste supervisado.
- Docencia y divulgacion: ilustrar en un curso o articulo que es la abliteration y que trade-offs introduce, usando este checkpoint como ejemplo reproducible.
- Prototipado de chatbots internos: desplegar en un entorno cerrado para pruebas de conversacion multi-turno, aceptando la ausencia de garantias de seguridad del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, y tampoco se aportan comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 29,5 GB solo para pesos, mas overhead de KV cache; se recomienda al menos 32 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 15-16 GB, adecuada para GPUs de 24 GB.
- VRAM estimada en cuantizacion de 4 bits: en torno a 8-9 GB, aunque no se ofrecen pesos GGUF en el repo y habria que generarlos.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para fp16; RTX 4090 (24 GB) viable en 8 bits o con cuantizacion.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizacion de 8 o 4 bits; en fp16 requiere GPUs profesionales o configuraciones multi-GPU.
- Opciones de despliegue: transformers, vLLM, TGI (el tag `text-generation-inference` sugiere compatibilidad) y llama.cpp/Ollama tras convertir los pesos a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-14B-3MPER0RR-abliterated | 14,77 B | no disponible | MIT | Hugging Face (355 descargas) | Variante abliterated experimental, sin benchmarks |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-14B | 14,77 B | no disponible en esta ficha | MIT | Hugging Face (modelo original) | Base oficial con razonamiento distill, evaluaciones publicadas por DeepSeek |
| Qwen2-14B | 14,77 B | no disponible en esta ficha | Apache 2.0 (Qwen2) | Hugging Face | Modelo base de la familia Qwen2, sin destilacion de razonamiento |
| DeepSeek-R1-Distill-Llama-8B | 8 B | no disponible en esta ficha | MIT | Hugging Face | Alternativa mas ligera de la misma familia de distills |

## Limitaciones y advertencias

- La abliteration elimina o atenua el comportamiento de rechazo, lo que puede aumentar la probabilidad de generar contenido danino, sesgado o inapropiado; no debe desplegarse sin filtros externos.
- No hay evaluaciones publicadas: se desconoce si la edicion de pesos degrada el razonamiento, la coherencia o el multilingüismo respecto al base.
- Riesgo de alucinacion heredado del modelo base y potencialmente agravado por la modificacion; las salidas deben verificarse en contextos factuales.
- La model card es minima y no documenta la tecnica de abliteration, los datos usados ni el proceso de validacion.
- La licencia MIT permite uso comercial, pero el autor publica un aviso de "Research Notice" que conviene revisar antes de cualquier despliegue productivo.
- Contexto maximo no documentado en esta variante; no asumir el del modelo base sin verificarlo.
- Idiomas soportados no declarados; el rendimiento fuera del ingles y el chino puede ser inferior al esperado.
- Modelo con muy poca traccion (355 descargas, 0 likes) y sin mantenimiento comunitario conocido; el soporte ante problemas es practicamente nulo.

## Enlaces

- Hugging Face: https://huggingface.co/3MPER0RR/DeepSeek-R1-Distill-Qwen-14B-3MPER0RR-abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Aviso del autor: https://huggingface.co/3MPER0RR/DeepSeek-R1-Distill-Qwen-14B-3MPER0RR-abliterated/blob/main/Disclaimer.md
- Paper de DeepSeek-R1: no disponible en la informacion proporcionada
- Repositorio o demo adicional: no disponible en la informacion proporcionada
