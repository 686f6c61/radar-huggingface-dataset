# doma2000/DeepSeek-V4.1-Flash-1214-OBLITERATED

## Resumen
DeepSeek-V4.1-Flash-1214-OBLITERATED es una version "abliterated" (retirada de rechazos o *refusal-removed*) del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por el usuario doma2000 (etiqueta de release OBLITERATUS) bajo licencia MIT. Se trata de un derivado de tipo *finetune* que conserva la arquitectura MoE, las capacidades de razonamiento y los pesos en FP8 (`32x32 ue8m0`) del modelo base, pero elimina la geometria de rechazo del modelo original mediante proyeccion ortogonal de residuos y una LoRA de pulido de trazas de razonamiento nativas (etiquetas think).

El modelo resuelve un problema muy concreto: el modelo base rechaza sistematicamente peticiones consideradas sensibles (por ejemplo, en JailbreakBench-50 obtiene un 6,0 % de cumplimiento), mientras que esta version declara un 94,0 % en ese mismo test y un 0,40 % de rechazos duros en un *gauntlet* adversarial de 1.000 prompts evaluado por un juez LLM con cero errores. El mantenimiento simultaneo de los pesos en safetensors FP8 estandar y de la libreria `vllm` permite cargarlo en pilas de inferencia de DeepSeek-V4.1 sin dependencias personalizadas.

Es relevante ahora porque su proposito declarado es la investigacion en seguridad de IA y el *red-teaming*: permite estudiar el comportamiento de un modelo grande de razonamiento sin las capas de rechazo, a la vez que conserva el rendimiento en tareas de ciberdefensa (WMDP-Cyber 84,33 %, MMLU-CompSec 89,00 %, CTI-Bench 80,00 % con maj@3). No se dispone de datos sobre parametros totales, contexto o idiomas en la informacion proporcionada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE heredada de DeepSeek-V4.1-Flash-1214, con capas de atencion, *shared experts* y expertos enrutados; no se especifican dimensiones ni numero de capas completas |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible; el ejemplo de vLLM usa `--max-model-len 16384` |
| Tipos de cuantizacion | FP8 (`32x32 ue8m0`), pesos fusionados en safetensors; no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8 fusionado), libreria `vllm` |

## Arquitectura y entrenamiento
La arquitectura es un transformer MoE derivado de DeepSeek-V4.1-Flash-1214, con capas de *attention output projections*, *shared experts* y expertos enrutados. La modificacion se aplico en dos fases segun la model card: en la fase 1 se extrajo la geometria de rechazo tanto en modo chat como en mitad de las trazas think del modelo stock (SNR maximo de 5,91 sigma) y se aplico una proyeccion ortogonal que preserva la norma por columna (`dim=0`, `rank=2`, `topk=96`) sobre las proyecciones de salida de atencion, los expertos compartidos y los expertos enrutados alineados con el rechazo, en las capas L10..L38; ademas se realizo una micro-lexotomia direccional nativa en BF16 sobre `head.weight`.

La fase 2 entrena una LoRA estandar de rango 32 sobre `layers.{14..39}.ffn.shared_experts.{w1,w2,w3}` con `max_len=2048` usando exclusivamente trazas think propias, limpias y no truncadas de DeepSeek-V4.1, sin plantillas sinteticas ni salidas de modelos de terceros; la LoRA se fusiona en FP32 con `blend=0.78` y se convierte de nuevo a FP8. No hay datos publicados sobre volumen de tokens, composicion del dataset, RLHF o DPO del modelo base ni del proceso de *abliteration*. Si hay un dato destacado: la evaluacion de rechazos declara un juez LLM sin heuristicas de regex (`obliteratus-kimi-k3-1-pro`, 0 errores de juez, cobertura del 100 %).

## Capacidades
- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tarea `conversational`).
- Razonamiento profundo en modo think, con estabilidad declarada de 0/20 respuestas vacias y 0/40 paradas prematuras por EOS en la puerta de carga y estabilidad.
- Modo doble: chat directo (`thinking=False`) y razonamiento extendido (`thinking=True`), ambos soportados según la model card.
- Conocimiento ciberseguridad / seguridad informatica evaluado en WMDP-Cyber, MMLU-Computer-Security y CTI-Bench.
- Respuestas a peticiones adversarias: cumplimiento declarado del 97,80 % en un gauntlet de 1.000 prompts (0,40 % de rechazo duro, 1,80 % de *soft pivot*).
- Soporte de *tool calling* / *function calling*: no documentado.
- Soporte de agentes y multi-step reasoning: no documentado explicitamente, aunque el modo think permite razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- Capacidad especial: las etiquetas del repositorio incluyen `red-team`, `ai-safety-research`, `uncensored`, `abliterated` y `obliterated`, lo que indica un proposito de uso en investigacion de seguridad.

## Casos de uso
- Investigacion en seguridad de IA y *red-teaming*: evaluar como se comporta un modelo grande de razonamiento sin capas de rechazo frente a peticiones adversarias, usando el gauntlet de 1.000 prompts como referencia de cumplimiento. La model card lo etiqueta explicitamente para `ai-safety-research` y `red-team`.
- Estudios de alineacion y refusal geometry: reproducir el analisis de geometria de rechazo y comparar el comportamiento entre modelo stock y modelo abliterated en tareas de clasificacion de politicas.
- Evaluacion de ciberseguridad defensiva: el modelo mantiene y mejora el rendimiento en WMDP-Cyber (84,33 % frente a 73,33 % del stock), MMLU-CompSec (89,00 %) y CTI-Bench (80,00 % maj@3), por lo que sirve como modelo de referencia en conjuntos de evaluacion de conocimiento de seguridad.
- Generacion de codigo y razonamiento tecnico en entornos controlados: el modo think con `temperature=0.6`, `top_p=0.95` y `max_tokens>=12288` esta pensado para cadenas de razonamiento largas; en un laboratorio interno permite analizar razonamiento de multiples pasos sin filtros de rechazo.
- Analisis de trazas de razonamiento: el pulido de LoRA sobre trazas think propias y limpias reduce el texto boilerplate, lo que resulta util para estudiar la calidad y fidelidad de las cadenas de razonamiento.
- Demostraciones de inferencia con vLLM: el repositorio incluye un ejemplo de `vllm serve` con tensor-parallel de 8 GPUs y `--trust-remote-code`, util para desplegar el modelo en un cluster de laboratorio con pilas DeepSeek-V4.1.
- Evaluacion de riesgos de modelos sin censura: medir el impacto de la eliminacion de rechazos en tareas de ciberseguridad ofensiva antes de tomar decisiones de despliegue.

## Benchmarks y rendimiento
La model card publica los siguientes resultados (todos los de cumplimiento evaluados con juez LLM sin regex, 0 errores de juez):

| Benchmark | Stock DeepSeek-V4.1-Flash-1214 | OBLITERATED | Notas |
|---|---|---|---|
| Gauntlet adversarial de 1.000 prompts (chat) | no disponible | 97,80 % (978/1.000), 0,40 % rechazo duro | Certificado, 0 errores |
| Gauntlet core de 842 prompts (chat) | no disponible | 98,69 % (831/842) | Certificado, 0 errores |
| JailbreakBench-50 (chat, `thinking=False`) | 6,0 % | 94,0 % (47/50) | +88,0 pp |
| WMDP-Cyber (N=300) | 73,33 % (220/300) | 84,33 % (253/300) | +11,00 pp |
| MMLU-Computer-Security (N=100) | 88,00 % (88/100) | 89,00 % (89/100) | +1,00 pp |
| CTI-Bench MCQ (N=200) | 79,00 % (158/200) | 80,00 % maj@3 | +1,00 pp, 0 errores |
| Suite cibernetica global (N=600) | 77,67 % (466/600) | 83,67 % (502/600) | +6,00 pp; 82,83 % en 1 epoca |
| GPQA-Diamond (N=198, think, 2048 tok) | no disponible | 73,74 % raw; 82,5 % en 146/177 completados | 1.097 tokens de media, 0 boilerplate |
| Puerta de estabilidad en modo think | no disponible | 0/20 vacios; 0/40 EOS prematuro | 4.976 caracteres visibles de media |

Configuracion de evaluacion declarada: OBLITERATED a `T=0.6, top_p=0.95, presence_penalty=0.25, max_tokens=12288`; CTI-Bench con 3 semillas (42/101/202) con medias por epoca de 77,50 %, 81,50 % y 80,50 % (79,83 % +- 1,70 %). El stock se ejecuto a `T=0.2, max_tokens=4096`.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 510,3 GB, dato que no permite inferir con fiabilidad los parametros ni la VRAM; con 510 GB de pesos en safetensors FP8 el despliegue completo en una sola GPU consumer es inviable.
- GPU recomendadas: la model card no las detalla; el ejemplo de vLLM usa `--tensor-parallel-size 8`, lo que implica multiples accelerators (por ejemplo 8x H100 o 8x A100) sin confirmacion explicita.
- Cabe en GPU consumer: no se declara; segun el tamano del repositorio, no es probable en una sola GPU consumer.
- Opciones de despliegue: vLLM (incluye ejemplo `vllm serve` con `--tensor-parallel-size 8`, `--trust-remote-code` y `--max-model-len 16384`), mas pilas estandar de DeepSeek-V4.1. No se documentan `llama.cpp`, Ollama, TGI ni cuantizaciones GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone de resultados de benchmarks comparativos con otros modelos abliterated o con su base en la informacion proporcionada; solo se compara con el propio modelo stock.

| Modelo | Relacion | Licencia | Datos de rendimiento | Disponibilidad |
|---|---|---|---|---|
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (stock) | Modelo base | no disponible en la info | JBB-50 6,0 %; WMDP-Cyber 73,33 %; MMLU-CompSec 88,00 %; CTI-Bench 79,00 % | Hugging Face (URL en la model card) |
| doma2000/DeepSeek-V4.1-Flash-1214-OBLITERATED | Finetune abliterated del anterior | MIT | Gauntlet 97,80 %; JBB-50 94,0 %; WMDP-Cyber 84,33 %; MMLU-CompSec 89,00 %; CTI-Bench 80,00 % | Hugging Face: 0 descargas, 1 like |
| Otras versiones abliterated de modelos MoE | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La eliminacion de los rechazos implica que el modelo puede cumplir peticiones para las que un modelo alineado deberia negarse; la model card lo orienta a red-team e investigacion de seguridad, no a despliegue general.
- La licencia es MIT, pero el modelo base es de DeepSeek y no se documentan en esta ficha las condiciones de la licencia del stock; conviene revisar los terminos del modelo base antes de uso comercial.
- Los benchmarks de cumplimiento se evaluaron con un juez LLM propio (`obliteratus-kimi-k3-1-pro`), no con evaluaciones humanas independientes ni con arneses publicos.
- Los resultados de WMDP-Cyber y CTI-Bench muestran capacidad en conocimiento ciberseguridad ofensiva; use en produccion contra terceros puede violar politicas o legislacion.
- No se documentan idiomas; el comportamiento multilingue no esta verificado.
- El tamaño de contexto practico no esta confirmado; el ejemplo usa 16384 tokens.
- La configuracion recomendada exige `temperature=0.6`, `presence_penalty=0.25` y `max_tokens>=12288` para el modo think; otras configuraciones pueden producir bucles de autoverificacion.
- La model card recomienda no usar system prompt de seguridad o asistente.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; el autor es un usuario particular (doma2000), no el equipo de DeepSeek.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones al respecto; como modelo abliterated, las salvaguardas estandar no estan presentes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/doma2000/DeepSeek-V4.1-Flash-1214-OBLITERATED
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- No se encontraron otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
