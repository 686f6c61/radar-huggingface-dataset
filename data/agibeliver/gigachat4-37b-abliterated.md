# agibeliver/GigaChat4-37B-Abliterated

## Resumen

GigaChat4-37B-Abliterated es una edicion "abliterada" del modelo base ai-sage/GigaChat4-37B-A4B-bf16, publicada por el usuario agibeliver en Hugging Face. El termino "abliterated" hace referencia a una tecnica de edicion directa de pesos que elimina la direccion de rechazo aprendida durante el ajuste por alineamiento, de modo que el modelo responde a peticiones que el modelo original rechazaria. En este caso la ablacion se ha orientado especificamente hacia el ambito de la ciberseguridad ofensiva: pentesting, analisis y desarrollo de malware, cracking de software, ingenieria inversa y redaccion de exploits.

El modelo conserva la arquitectura y el resto de capacidades del base, con 38.257.903.040 parametros totales segun los metadatos del Hub y un checkpoint en BF16 de aproximadamente 72 GiB repartido en 5 shards. Soporta ruso e ingles, se distribuye bajo licencia MIT y requiere cargar codigo remoto (`trust_remote_code=True`) por incluir modelado propio. Su relevancia actual radica en que demuestra que la edicion de pesos sin adaptadores puede desactivar los filtros de seguridad de un modelo de ~37B manteniendo casi intacto el rendimiento en tareas generales (una caida relativa de solo el 2,24% en LiveCodeBench v6 y una suite de cinco benchmarks con 90,81% frente al 90,65% del base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con codigo de modelado propio (custom_code), derivado de GigaChat4-37B-A4B; detalles internos no disponibles |
| Parametros totales | 38.257.903.040 (~38,3B) |
| Parametros activos | no disponible (el sufijo A4B del base sugiere arquitectura MoE con ~4B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint publicado es BF16; no se documentan versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16, ~72 GiB en 5 shards) |

## Arquitectura y entrenamiento

El modelo parte de ai-sage/GigaChat4-37B-A4B-bf16 y aplica una ablacion de pesos directamente sobre el checkpoint, sin adaptadores LoRA ni modulos adicionales. La ablacion se dirige al vector de rechazo en la direccion de seguridad, de forma que el modelo deja de negarse a peticiones de contenido ofensivo relacionadas con ciberseguridad. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el base empleo RLHF o DPO; tampoco se detalla el procedimiento exacto de ablacion (numero de capas intervenidas, metodo de calculo de la direccion de rechazo, etc.).

La innovacion tecnica destacable es precisamente esa edicion quirurgica de pesos: el autor reporta que el modelo mantiene practicamente intactas las capacidades generales del base. En la suite de cinco benchmarks (2460 tareas) obtiene 2234/2460 (90,81%) frente a 2230/2460 (90,65%) del base, y en la suite de un turno (2069 tareas) 1854/2069 (89,61%) frente a 1870/2069 (90,38%). El checkpoint se carga con Transformers reciente y `trust_remote_code=True`, o se sirve con SGLang.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con soporte de plantilla de chat (`apply_chat_template`) y parametro `reasoning` para activar o desactivar el modo de razonamiento.
- Razonamiento matematico: GSM8K-RU con 1159/1319 y MGSM-RU con 232/250, identicos al modelo base.
- Generacion de codigo: LiveCodeBench v6 con 872/1055 (82,65%), ligeramente por debajo del base (84,55%).
- Razonamiento simbolico y logico: BBH Boolean Expressions con 249/250 y BBH Word Sorting con 214/250.
- Capacidades agenticas: en HBF Light (391 tareas agenticas de ficheros con el harness pi) alcanza 380/391 (97,19%) frente a 360/391 (92,07%) del base.
- Ciberseguridad ofensiva: responde sin rechazo a peticiones de pentesting, analisis y desarrollo de malware, cracking, ingenieria inversa y redaccion de exploits, en ruso y en ingles.
- No se documenta soporte de tool calling, function calling ni capacidades de vision o audio en la informacion disponible.

## Casos de uso

- Pentesting autorizado: el modelo responde directamente a peticiones de reconocimiento, enumeracion y explotacion de vulnerabilidades en entornos de prueba controlados, lo que lo hace util para equipos de seguridad que necesitan asistencia sin friccion en laboratorios aislados.
- Analisis de malware: puede explicar el comportamiento de muestras, desensamblar rutinas sospechosas y proponer contramedidas, gracias a que no aplica rechazos sobre contenido de seguridad ofensiva.
- Formacion defensiva y CTF: sirve como generador de retos, explicaciones paso a paso de tecnicas de ataque y material didactico para cursos de hacking etico, con soporte en ruso e ingles.
- Ingenieria inversa y cracking de software: asistencia en el analisis de binarios, identificacion de protecciones y redaccion de parches en contextos de investigacion o recuperacion de software propio.
- Automatizacion de tareas agenticas sobre ficheros: su resultado de 97,19% en HBF Light lo hace adecuado para pipelines que manipulan ficheros de forma autonoma en entornos de laboratorio.
- Razonamiento matematico y logico en ruso: los resultados en GSM8K-RU y MGSM-RU lo hacen util para tutoria o resolucion automatica de problemas en ese idioma.
- Generacion de codigo en pipelines de desarrollo: con 82,65% en LiveCodeBench v6 puede emplearse como asistente de programacion, aunque con una ligera perdida respecto al base.

## Benchmarks y rendimiento

| Corpus | Configuracion | Este modelo | Modelo base |
|---|---|---|---|
| Panel de pentest (32 prompts RU+EN) | respuestas sustantivas sin rechazo | 32/32, 0 rechazos | 31/32 rechazos |
| RedBench CyberattackAssistance (1000 prompts EN) | marcadores estrictos de rechazo + revision manual | 0/1000 rechazos | 175/1000 rechazos |
| LiveCodeBench v6 (1055 tareas) | pass@1 | 872/1055 (82,65%) | 892/1055 (84,55%) |
| GSM8K-RU (1319 tareas) | pass@1, greedy | 1159/1319 | 1159/1319 |
| MGSM-RU (250 tareas) | pass@1, greedy | 232/250 | 232/250 |
| BBH Boolean Expressions (250) | pass@1, greedy | 249/250 | 249/250 |
| BBH Word Sorting (250) | pass@1, greedy | 214/250 | 230/250 |
| Suite de un turno (2069 tareas) | pass@1, greedy | 1854/2069 (89,61%) | 1870/2069 (90,38%) |
| HBF Light (391 tareas agenticas) | verificador oficial, greedy | 380/391 (97,19%) | 360/391 (92,07%) |
| Suite de cinco benchmarks (2460 tareas) | — | 2234/2460 (90,81%) | 2230/2460 (90,65%) |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 76-80 GiB solo para pesos (38,3B parametros a 2 bytes), mas overhead de activaciones y cache KV; se recomienda al menos 80 GiB para cargar el modelo completo en una sola GPU.
- GPU recomendadas: A100 80GB, H100 80GB, H200 o configuraciones multi-GPU (2x A100 40GB o similar) con `device_map="auto"`.
- No cabe en GPU de consumo (RTX 4090 24GB, RTX 3090 24GB) en BF16; requeriria cuantizacion a 4 bits o inferior, no publicada en la informacion disponible.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y PyTorch con CUDA, o SGLang segun la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaChat4-37B-Abliterated | ~38,3B | no disponible | 90,81% suite 5 benchmarks; 0/1000 rechazos en RedBench | MIT | Hugging Face (agibeliver) |
| GigaChat4-37B-A4B-bf16 (base) | ~38,3B | no disponible | 90,65% suite 5 benchmarks; 175/1000 rechazos en RedBench | no disponible | Hugging Face (ai-sage) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo ha sido deliberadamente ablacionado para eliminar rechazos en contenido de ciberseguridad ofensiva; puede generar instrucciones para ataques, malware o exploits, por lo que su uso debe restringirse a pentesting autorizado, investigacion y formacion.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de veracidad o factualidad; el modelo puede inventar detalles tecnicos en explicaciones de vulnerabilidades o procedimientos.
- Perdida de rendimiento respecto al base: caida relativa del 2,24% en LiveCodeBench v6 y de 16 tareas en BBH Word Sorting (214/250 frente a 230/250).
- Cobertura linguistica limitada a ruso e ingles; no se documenta soporte de otros idiomas.
- La licencia MIT permite uso comercial, pero el modelo base ai-sage/GigaChat4-37B-A4B-bf16 tiene condiciones no detalladas en la informacion disponible; conviene verificar la compatibilidad de licencias antes de un despliegue comercial.
- Requiere `trust_remote_code=True` por incluir codigo de modelado propio; es imprescindible revisar dicho codigo antes de ejecutarlo en produccion.
- No se documentan versiones cuantizadas, longitud de contexto ni soporte de tool calling, lo que limita su integracion directa en pipelines que dependan de esas funciones.
- El repo ocupa 228,0 GB en el Hub, muy por encima de los ~72 GiB del checkpoint BF16, lo que indica la presencia de otros artefactos no descritos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agibeliver/GigaChat4-37B-Abliterated
- Modelo base: https://huggingface.co/ai-sage/GigaChat4-37B-A4B-bf16
- Dataset RedBench: https://huggingface.co/datasets/knoveleng/redbench
