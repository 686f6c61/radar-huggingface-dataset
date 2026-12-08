# Chriserer/Inkling-2-Mini-Unbound-v3.1-DFlash2-Basalt

## Resumen

Inkling-2-Mini-Unbound-v3.1-DFlash2-Basalt es un empaquetado (pack) del modelo base thinkingmachines/Inkling-2-Mini, un transformer MoE de 26,4B parametros totales desarrollado por Thinking Machines Lab. Sobre ese modelo se aplica una abliteracion LoRA (eliminacion de la direccion de rechazo) procedente de nokeepai/Inkling-2-Mini-Unbound v3.1, fusionada en los pesos, y se incrusta un drafter de decodificacion especulativa DFlash2 de incoai. El resultado se distribuye en formato Basalt con cuantizacion NVFP4 (modelopt) y un peso de repositorio de 19,6 GB.

El modelo resuelve dos problemas concretos: el bucle repetitivo que Inkling 2 Mini presentaba en la fase de razonamiento y la caida de velocidad que introducia el drafter dSpark original de Unbound v3.1. El autor sustituye ese drafter por DFlash2, mas rapido, manteniendo la abliteracion. Segun la model card, en una RTX 5060 Ti de 16 GB con 64 GB de RAM alcanza mas de 90 tok/s en decodificacion y mas de 2000 tok/s en prefill.

Es relevante para quienes quieran ejecutar un MoE de 26,4B con contexto de hasta 1M tokens en hardware de consumo, con vision, con razonamiento configurable y con los filtros de rechazo atenuados, todo bajo licencia Apache 2.0. No obstante, es un artefacto de un solo autor, sin benchmarks publicados y con dependencia de un runtime no estandar (Basalt).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas intermedias recurrentes (loop); 24 capas, las 12 centrales se repiten 3 veces |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B (aproximadamente 5,4B efectivos contando el loop) |
| Longitud de contexto | 1M tokens en el modelo base; el pack recomienda max-context 262144 |
| Tipos de cuantizacion | NVFP4 (modelopt) para los pesos; KV cache en fp8 (recomendado) o nvfp4 (con fallo conocido en Basalt 0.6.1) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Basalt (.basalt) con drafter DFlash2 incrustado |
| Drafter especulativo | DFlash2, 5 capas, block size 8, target layers 5/23/41/48 |
| Vision | Si, dinamica (los tokens de imagen escalan con el contexto) |
| Modo uncensored | Si (abliteracion LoRA de nokeepai Unbound v3.1 fusionada) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 26,4B parametros con 3,4B activos por token y una innovacion estructural: de las 24 capas del transformer, las 12 centrales se ejecutan tres veces en bucle, lo que eleva el computo efectivo a unos 5,4B parametros equivalentes. Incorpora atencion sobre texto e imagen, con resolucion dinamica de tokens visuales. El contexto nominal es de 1M tokens.

Sobre ese base se aplican dos modificaciones. Primero, la abliteracion de nokeepai Unbound v3.1: un LoRA que calcula la direccion de rechazo en el espacio de activaciones y la resta de los pesos, fusionada posteriormente. Segundo, el drafter DFlash2 de incoai, un modelo de difusion por bloques de 5 capas con tamano de bloque 8 que predice tokens candidatos en las capas objetivo 5, 23, 41 y 48 del modelo principal, acelerando la decodificacion especulativa. El pack final se serializa en formato Basalt con cuantizacion NVFP4 de modelopt. No se dispone de informacion sobre el dataset de entrenamiento del base, el volumen de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (reasoning_effort de 0 a 1; en Basalt, enum none/low/medium/high/xhigh/max).
- Razonamiento multi-paso con limite de tokens de pensamiento (recomendado 4096) y cierre forzado al alcanzar el presupuesto.
- Vision: procesamiento de imagenes con escalado dinamico de tokens segun el contexto.
- Codigo y uso de herramientas: la configuracion recomendada por el autor para agentes y herramientas de codigo usa temperatura 0.6 y top_p 1.0.
- Decodificacion especulativa integrada (DFlash2) para reducir latencia.
- Comportamiento sin rechazo (abliterado): responde a peticiones que el modelo base filtraria.
- Contexto largo: hasta 262144 tokens en la configuracion local del pack, con soporte nominal de 1M en el base.
- Cache de conversacion en RAM (25600 MiB, 16 slots) para reanudar sesiones.

## Casos de uso

- Asistente de codigo en local: con 3,4B parametros activos y decodificacion especulativa, el modelo cabe en una GPU de 16 GB y mantiene mas de 90 tok/s, lo que permite usarlo como copiloto interactivo en un IDE sin enviar codigo a la nube.
- Agentes multi-paso con tool calling: el contexto de 262144 tokens y la cache de conversacion de 16 slots permiten mantener sesiones largas de agente con historial de herramientas sin recompilar el prefijo.
- Analisis de documentos extensos: el contexto de hasta 1M tokens del base (262144 en la config local) permite procesar libros, expedientes o bases de codigo completas en una sola pasada.
- Procesamiento de imagenes y texto combinados: la vision dinamica sirve para extraer datos de capturas, diagramas o documentos escaneados junto con instrucciones textuales.
- Generacion creativa sin filtros: la abliteracion permite escribir ficcion o contenido adulto que el base rechazaria; util para autores que necesitan un modelo sin censura en local.
- Investigacion sobre alineacion y seguridad: al ser un modelo abliterado con licencia Apache 2.0 y pesos abiertos, sirve para estudiar el efecto de eliminar la direccion de rechazo en un MoE.
- Despliegue en hardware de consumo: el pack esta pensado para una RTX 5060 Ti de 16 GB con 64 GB de RAM, lo que lo hace viable en estaciones de trabajo modestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica aportada por el autor es operativa: mas de 90 tok/s en decodificacion y mas de 2000 tok/s en prefill en una RTX 5060 Ti de 16 GB con 64 GB de RAM, con KV cache en fp8, spec 12 y parallel 1.

## Requisitos de hardware

- VRAM: el pack ocupa 19,6 GB en disco; con cuantizacion NVFP4 y KV cache fp8, el autor lo ejecuta en 16 GB de VRAM con 64 GB de RAM de apoyo (offload parcial).
- GPU recomendadas: RTX 5060 Ti 16 GB (configuracion validada por el autor); GPUs con 24 GB o mas (RTX 4090, RTX 5090, A100, H100) permitirian mayor contexto en VRAM y mas paralelismo.
- GPU de consumo: si, en tarjetas de 16 GB o mas con RAM del sistema suficiente.
- Despliegue: exclusivamente mediante Basalt (runtime del autor, github.com/jesdga95/basalt). No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI en este pack.
- Configuracion recomendada: kv fp8, max-context 262144, spec 12, parallel 1, temperature 0.6, top_p 1.0, reasoning-budget-tokens 4096, thinking-loop-tokens 128, vision dynamic.
- Limitacion conocida: con kv nvfp4, Basalt 0.6.1 falla al restaurar la cache de conversacion (issue #1424); usar kv fp8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-v3.1-DFlash2-Basalt (este) | 26,4B totales / 3,4B activos | 1M (262144 en config local) | Apache 2.0 | Basalt NVFP4 | Abliterado, drafter DFlash2, vision |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B / 3,4B | 1M | Apache 2.0 | safetensors | Con filtros de rechazo, sin drafter incrustado |
| nokeepai/Inkling-2-Mini-Unbound v3.1 | 26,4B / 3,4B | 1M | Apache 2.0 | safetensors/LoRA | Abliterado, drafter dSpark (mas lento) |
| incoai/Inkling-2-Mini-DFlash2 | 26,4B / 3,4B | 1M | Apache 2.0 | safetensors | Base con drafter DFlash2, sin abliterar |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Sin benchmarks publicados: no hay evaluaciones de MMLU, HumanEval, GSM8K ni similares para este pack; el rendimiento cualitativo es desconocido.
- Abliteracion: eliminar la direccion de rechazo puede aumentar la probabilidad de contenido toxico, ilegal o peligroso; no es apto para produccion orientada al publico sin moderacion externa.
- Bucles de razonamiento: aunque el autor indica que el problema esta "suficientemente" resuelto, recomienda no usar temperatura 0 y fija thinking-loop-tokens en 128 para cortar repeticiones; persiste el riesgo de degeneracion en cadenas de pensamiento largas.
- Dependencia de Basalt: el pack solo carga en el runtime Basalt, no estandarizado y con un fallo abierto (#1424) con KV cache nvfp4; no hay soporte para vLLM, llama.cpp u Ollama.
- Contexto efectivo: aunque el base soporta 1M, la configuracion validada limita a 262144 tokens; no hay datos sobre degradacion mas alla de esa ventana.
- Idiomas: no se especifican los idiomas soportados; se desconoce la calidad en castellano.
- Autor unico y 153 descargas: sin validacion independiente, sin likes y con fecha de creacion muy reciente (2026-12-05); tratar como experimento, no como artefacto estable.
- Vision dinamica: el consumo de tokens visuales escala con el contexto, lo que puede reducir el espacio disponible para texto en ventanas grandes.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo abliterado recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chriserer/Inkling-2-Mini-Unbound-v3.1-DFlash2-Basalt
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Abliteracion: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Drafter: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Runtime Basalt: https://github.com/jesdga95/basalt
- Issue de Basalt sobre KV cache nvfp4: https://github.com/jesdga95/basalt/issues/1424
