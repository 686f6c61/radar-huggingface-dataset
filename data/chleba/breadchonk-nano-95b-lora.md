# chleba/breadchonk-nano-95b-lora

## Resumen

`breadchonk-nano-95b-lora` es un adaptador LoRA (formato PEFT, `rsLoRA`) publicado por el usuario chleba sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo de tipo MoE con 95.000 millones de parámetros totales y 7.000 millones activos segun la nomenclatura del checkpoint base. El adaptador no es un modelo autonomo: pesa 69,5 MB en BF16 y aplica cambios de rango 32 sobre 88 matrices objetivo (32 de atencion DSA Sparse MQA y 56 de expertos compartidos), dejando el resto de pesos identicos al base. El autor distribuye tambien una version fusionada y verificada bit a bit (`chleba/breadchonk-nano-95b`).

El objetivo declarado es mejorar el razonamiento de tipo "thinking" (etiquetas think) mediante tecnicas de entrenamiento auto-supervisado: un world model temporal JEPA sobre bloques de 64 tokens de traza de pensamiento, recompensas de proceso a nivel de paso, DPO contrastivo centrado en derivaciones erroneas y alineamiento de estados ocultos con doble sonda anti-Goodhart. Segun la model card, estas mejoras se integran en los pesos BF16 sin requerir hooks de inferencia personalizados, de modo que el adaptador funciona en cualquier motor compatible con PEFT.

Es relevante ahora porque propone una via poco comun en la literatura abierta: aplicar JEPA y recompensas latentes a nivel de paso sobre trazas de razonamiento, con verificacion de transferencia independiente, y publicar el adaptador bajo licencia Apache 2.0 con un motor de inferencia propio en Rust y CUDA (BreadGin). La model card reporta mejoras moderadas en un conjunto propio de 24 benchmarks ("Matilda-24") y una reduccion del 32,5 % en tokens generados, si bien estos datos proceden exclusivamente del autor y no de evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT, `rsLoRA`) sobre modelo base MoE `mistralai/NemoChonk-Nano-95B-A7B-Preview` (routed experts MXFP4, atencion DSA Sparse MQA, capas GDP, vision Pixtral y drafter MTP-3 en el base) |
| Parametros totales | 95.000 millones en el modelo base (el adaptador LoRA pesa 69,5 MB en BF16, r=32, alfa=64) |
| Parametros activos | 7.000 millones en el modelo base (segun nomenclatura A7B) |
| Longitud de contexto | 1M tokens (segun la model card, via motor BreadGin); no disponible de forma independiente para el base |
| Tipos de cuantizacion | No disponible para el adaptador (BF16 nativo); el base usa expertos enrutados en MXFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; existe version fusionada `chleba/breadchonk-nano-95b`) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre el modelo base sin modificar ("100% untouched Base") y aplica `rsLoRA` con rango 32 y alfa 64 sobre 88 matrices BF16 del shard 1: 32 correspondientes a atencion DSA Sparse MQA global y 56 a expertos compartidos. Los shards 2, 3 y 4 del base (los 512 expertos enrutados en MXFP4, las 32 capas GDP, el ViT de vision Pixtral de 30 capas y el drafter MTP-3) permanecen identicos bit a bit al modelo original. El autor reporta una fusion ortogonal con la version v2.0 (`0.80 * v2.0 + 0.80 * v3.0`, rango 32 sin perdida, `bf16_changed = 63,58 %`, `rel_dW = 0,43 %`) y una verificacion bit a bit de la version fusionada (`88/88`, `max_abs_diff = 0.0`).

El entrenamiento combina varias tecnicas descritas en la model card: (1) un world model temporal JEPA multi-horizonte con EMA y VICReg entrenado sobre 38.451 bloques densos de 64 tokens de traza think en 18 dominios no vistos; (2) recompensas de proceso latentes a nivel de paso (`Delta U_k`) que ponderan hasta 1,75x los avances latentes genuinos y 0,55x los desvios, con cierre condicional de la etiqueta think (2,5x) solo en trazas de 900 tokens o mas; (3) DPO contrastivo focalizado en el punto de 64 tokens donde divergen las trazas fallidas; y (4) alineamiento de estados ocultos en las posiciones 38 y 71 con doble sonda (Probe A de entrenamiento, Probe B independiente con `seed=137`), reportando `+0,511` de alineamiento tangencial, `-89 %` de probabilidad de espiral y una brecha Goodhart de `+0,0018` con `true_eval_KL = 0,0059`. No se indica el volumen total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" (etiquetas think) y cierre condicional segun la longitud de la traza.
- Razonamiento matematico: el autor reporta AIME 2025 en 96,7 % en la version fusionada.
- Generacion y verificacion de codigo: LiveCodeBench 72,5 %, MBPP+ 95,8 %, HumanEval+ 94,5 %, CRUXEval 92,0 % (datos del autor).
- Tool calling y function calling: BFCL 91,1 % segun la model card.
- Capacidades de vision heredadas del base (Pixtral Vision ViT de 30 capas), aunque el adaptador no modifica el ViT.
- Razonamiento espacial y geometria 3D, incluyendo generacion de codigo Three.js (suiten propia "3D-55", 96,4 % en v3.0).
- Capacidades multilingues: no disponible.
- Razonamiento agente multi-paso: no se detalla de forma especifica mas alla del soporte de tool calling.

## Casos de uso

- Atencion al cliente automatizada: el modelo base soporta 1M tokens de contexto segun la model card, lo que permite conversaciones multi-turno con historial extenso y documentos adjuntos; el adaptador reduce el consumo medio de tokens (-32,5 % segun el autor), lo que abarata el coste por conversacion.
- Generacion de codigo en produccion: con BFCL al 91,1 % y HumanEval+ al 94,5 % reportados, puede integrarse en pipelines de CI/CD como generador de parches o tests, usando el adaptador sobre el base sin cambiar de motor de inferencia.
- Agentes con tool calling: el soporte de function calling y el modo thinking permiten construir agentes que planifican, invocan herramientas y verifican resultados; el cierre condicional de la etiqueta think evita trazas excesivamente largas en dominios sencillos.
- Asistencia matematica y cientifica: con AIME 2025 al 96,7 % y GPQA Diamond al 83,8 % (datos del autor), es adecuado para tutoria o resolucion asistida de problemas de nivel competitivo, siempre con verificacion humana.
- Generacion de escenas 3D y codigo grafico: la suite 3D-55 reporta 100 % en geometria solida, rotacion espacial y Three.js, lo que lo hace util para prototipado de escenas interactivas o herramientas de autoria 3D.
- Investigacion sobre recompensas latentes: al publicarse el adaptador y su metodologia (JEPA temporal, DPO a nivel de paso), sirve como caso de estudio reproducible para quienes investigan RLVR y verificacion de trazas de razonamiento.
- Despliegue en infraestructura existente: al ser un adaptador PEFT estandar, puede cargarse sobre el base en motores compatibles (vLLM, TGI, transformers) sin hooks personalizados, lo que facilita pruebas A/B frente al base.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor (evaluacion "Matilda-24", n=2.396, 24 benchmarks, temperatura 1,0, sin juez LLM). No hay evaluaciones independientes disponibles.

| Metrica (n=2.396, Matilda-24) | Base NemoChonk-Nano-95B | breadchonk v3.0 (fusionado) | Delta |
|---|---|---|---|
| Macro-24 | 83,74 % | 84,90 % | +1,16 % |
| Micro | 83,60 % | 84,85 % | +1,25 % |
| Problemas extra resueltos | 0 | +30 | — |
| Fallos por limite de contexto | 176 | 93 | -47,2 % |
| Tokens medios | 1.446 | 975 | -32,5 % |
| Code & Tools (5 benchmarks) | 84,8 % | 89,2 % | +4,4 % |
| Fixed 3D-55 | 96,4 % (53/55) | 96,4 % (53/55) | 0 |
| Maths (media de 5) | 90,2 % | 91,7 % | +1,5 % |

Resultados individuales reportados para v3.0: AIME 2025 96,7 %, LiveCodeBench 72,5 % (+11,2 %), MBPP+ 95,8 %, HumanEval+ 94,5 %, BFCL 91,1 %, CRUXEval 92,0 %, GPQA Diamond 83,8 %, SuperGPQA 65,8 %. En la suite 3D-55: geometria solida 15/15, rotacion espacial 15/15, Three.js 15/15, codigo de graficos y robotica 8/10.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El modelo base tiene 95.000 millones de parametros totales con 7.000 millones activos; con expertos enrutados en MXFP4, una estimacion razonable ronda los 50-60 GB en BF16/MXFP4, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada. El motor BreadGin menciona soporte para `sm_80` (A100) y `sm_120` (RTX 50xx), lo que sugiere despliegue en A100/H100 o GPUs consumer de ultima generacion.
- Cabe en GPU consumer: no disponible; con 95B totales y expertos cuantizados en MXFP4 es posible en GPUs de 24-48 GB solo con cuantizacion adicional no documentada.
- Opciones de despliegue: PEFT estandar (compatible con transformers, vLLM y TGI al ser un adaptador sin hooks), y el motor propietario BreadGin (Rust + CUDA) con hot-swapping de LoRA, paralelismo PP2/PP4/DP1, vision Pixtral y drafter MTP-3.
- Latencia y throughput: no disponibles. El autor reporta una reduccion del 32,5 % en tokens generados (975 frente a 1.446 de media), lo que implica menor coste por consulta, pero sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chleba/breadchonk-nano-95b-lora` (v3.0) | 95B totales / 7B activos (base) + LoRA r=32 | 1M (segun autor) | Macro-24 84,90 % (autor) | Apache 2.0 | Hugging Face, 78 descargas, 1 like |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base) | 95B totales / 7B activos | No disponible | Macro-24 83,74 % (mismo harness del autor) | No disponible | Hugging Face |
| `chleba/breadchonk-nano-95b` (fusionado v3.0) | 95B totales / 7B activos | 1M (segun autor) | Identico bit a bit al adaptador fusionado | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada; la unica comparacion posible es frente al propio modelo base y a la version fusionada del mismo autor.

## Limitaciones y advertencias

- Todos los benchmarks proceden del autor y de un harness propio ("Matilda-24"), sin evaluacion independiente ni juez LLM; las cifras deben tratarse como no verificadas.
- El adaptador solo modifica 88 matrices del shard 1; cualquier mejora fuera de atencion DSA y expertos compartidos no esta cubierta.
- El modelo base es un "Preview" de Mistral AI con licencia no disponible en la ficha; la licencia Apache 2.0 del adaptador no aclara los terminos del base subyacente, lo que es un riesgo para uso comercial.
- El contexto de 1M tokens se atribuye al motor BreadGin y no esta verificado de forma independiente en el base.
- Riesgo de alucinacion no cuantificado; el autor reporta reduccion de "espirales" de razonamiento (-89 % de probabilidad segun su sonda), pero sin medicion de fidelidad factual.
- Idiomas soportados no disponibles; no hay garantia de rendimiento en castellano.
- La metodologia (JEPA temporal, sondas anti-Goodhart, DPO a nivel de paso) es compleja y dificil de reproducir sin el codigo de entrenamiento, que no se enlaza en la informacion proporcionada.
- El modelo base usa expertos enrutados en MXFP4, lo que limita el hardware compatible y complica el despliegue en motores que no soporten ese formato.
- El proyecto tiene muy poca traccion (78 descargas, 1 like) y fue creado en diciembre de 2026; no hay evidencia de mantenimiento a largo plazo.
- La model card incluye afirmaciones de rendimiento muy especificas (por ejemplo, AIME 2025 al 96,7 %) que conviene contrastar antes de usar el modelo en produccion.

## Enlaces

- Adaptador LoRA: https://huggingface.co/chleba/breadchonk-nano-95b-lora
- Modelo fusionado: https://huggingface.co/chleba/breadchonk-nano-95b
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor de inferencia BreadGin: https://github.com/Chleba/breadgin
