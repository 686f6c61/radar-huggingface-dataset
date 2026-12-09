# BH-Language-AI/lumi-vl-8b-cua-base4mp

## Resumen

Lumi VL 8B CUA Base4MP es un adaptador LoRA experimental para el modelo base Qwen/Qwen3.5-9B, desarrollado por BH-Language-AI y orientado especificamente a GUI grounding y computer-use agents (CUA). El adaptador se entrena para predecir coordenadas de puntos de interaccion (clics, elementos de interfaz) sobre capturas de pantalla de aplicaciones de escritorio, con especial enfasis en resoluciones nativas altas y entradas de 4 megapixeles.

El modelo forma parte de una cadena de entrenamiento por etapas documentada por el autor: base 2,5 % -> Stage-1 39 % -> Stage-2 @2MP 51,25 % -> Stage-2 @4MP 64,5 %. Este repositorio concreto corresponde al Stage-7, entrenado desde el modelo base con 1.800 pasos a 4 MP, y alcanza un 61,75 % (247/400) en el subconjunto de 400 muestras de ScreenSpot-Pro. El autor lo marca explicitamente como experimental y no recomendado para produccion, remitiendo al Stage-2 (`BH-Language-AI/lumi-vl-8b-cua`) como version de produccion.

La relevancia actual del modelo reside en su enfoque en GUI grounding de alta resolucion, una tarea critica para agentes que operan sobre interfaces graficas reales (escritorio, CAD, hojas de calculo, movil). El adaptador es pequeno (0,5 GB en el repositorio) y se distribuye bajo licencia Apache-2.0, lo que facilita su inspeccion y reutilizacion sobre el base Qwen3.5-9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision + texto) sobre Qwen/Qwen3.5-9B; adaptador LoRA (PEFT) |
| Parametros totales | 9,41 B (modelo base); el repositorio contiene solo el adaptador LoRA (0,5 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (262k) segun la model card del base |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar de transformers) |
| Idiomas soportados | no disponibles (la model card no los declara; el base Qwen3.5-9B es multilingue, pero no se especifica en esta ficha) |
| Licencia | Apache-2.0 (adaptador sobre base Apache-2.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base Qwen/Qwen3.5-9B en bf16 (~18,8 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-9B, un transformer multimodal de 9,41 B parametros, 32 capas, dimension oculta 4096 y contexto de 262k tokens, que procesa vision y texto. El adaptador no modifica la arquitectura del base; anade pesos de bajo rango entrenados especificamente para la tarea de GUI grounding.

El entrenamiento se realizo "from the base" (Stage-7) con 1.800 pasos a 4 MP, partiendo directamente del modelo base y no de etapas intermedias. La model card documenta una progresion de rendimiento: 58,3 % a 600 pasos -> 61,75 % a 1.800 pasos (~+0,3 puntos cada 100 pasos), y estima que alcanzar el 64,5 % del Stage-2 requeriria ~3.000+ pasos. La evaluacion se realiza sobre ScreenSpot-Pro (1.581 items, revision `210e78d38442`), con regla estricta de que el punto predicho debe caer dentro del bbox sin tolerancia. No se detallan en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens ni si hubo RLHF/DPO.

## Capacidades

- GUI grounding: prediccion de coordenadas de puntos de interaccion sobre capturas de pantalla, con evaluacion nativa y a 4 MP.
- Computer-use agents (CUA): soporte para tareas de interaccion con interfaces de escritorio (clic, localizacion de elementos).
- Procesamiento multimodal: el base Qwen3.5-9B integra vision y texto; el adaptador especializa la salida hacia coordenadas.
- Razonamiento sobre interfaces: la model card incluye ejemplos de consultas en lenguaje natural sobre elementos de UI (por ejemplo, verificar stock y precio de un articulo).
- Contexto largo: hereda los 262k tokens del base, util para prompts con multiples capturas o instrucciones extensas.
- Tool calling / function calling: no documentado especificamente para este adaptador.
- Capacidades multilingues: no documentadas en esta ficha.
- Capacidades especiales: no se declaran modos de thinking, audio ni otras modalidades mas alla de vision + texto del base.

## Casos de uso

- Automatizacion de tareas de escritorio: el adaptador localiza elementos de UI (botones, campos, menus) sobre capturas a resolucion nativa, permitiendo a un agente ejecutar clics sobre aplicaciones como Excel, AutoCAD, Blender o EViews, que aparecen en la evaluacion por aplicacion de la model card.
- Testing de interfaces graficas: dado que el modelo predice bboxes de elementos, puede usarse para validar que los elementos de una UI se renderizan en las coordenadas esperadas en pipelines de QA visual.
- Asistencia a usuarios en aplicaciones de oficina: con el contexto de 262k tokens del base, se pueden encadenar varias capturas e instrucciones para guiar al usuario paso a paso en hojas de calculo o suites ofimaticas.
- Investigacion en GUI grounding: el repositorio incluye predicciones por item y un scorer publico (repositorio `cua` en GitHub), lo que permite reproducir y comparar resultados en ScreenSpot-Pro con reglas estrictas de evaluacion.
- Prototipado de agentes CUA: al ser un adaptador pequeno (0,5 GB) sobre un base de 9,41 B, es adecuado para experimentar con tecnicas de grounding antes de pasar a la version de produccion (Stage-2).
- Generacion de datasets de interaccion: las predicciones del modelo pueden usarse como preetiquetado de coordenadas para construir datasets de entrenamiento de agentes de escritorio.
- Analisis de aplicaciones especializadas: la model card reporta resultados por aplicacion (davinci, eviews, android, macos, autocad, windows, excel, blender), lo que permite evaluar su idoneidad en dominios concretos antes de desplegarlo.

## Benchmarks y rendimiento

| Benchmark | Resultado | Detalle |
|---|---|---|
| ScreenSpot-Pro (400 muestras @ 4 MP) | 61,75 % (247/400) | Metrica de este repositorio (Stage-7) |
| ScreenSpot-Pro (1.581 items, resolucion nativa) | 64,71 % (1.023/1.581) | Run independiente citado en la model card para el modelo de 8B de la linea |
| ScreenSpot-Pro — texto (nativo) | 76,05 % (743/977) | Subconjunto de texto |
| ScreenSpot-Pro — icono (nativo) | 46,36 % (280/604) | Subconjunto de iconos |
| ScreenSpot-Pro (400 muestras @ 4 MP) | 64,25 % (257/400) | Run independiente; la card declara 64,5 % (258/400), diferencia de 1 item |
| Kaskada GAMA-Cascade (27B + Indeed-UI-32B + KV-Ground-8B) | 85,71 % (1.355/1.581) | No corresponde a este repositorio; publicado aparte |

Resultados por aplicacion (400 muestras @ 4 MP, Stage-7): davinci 20/35, eviews 38/40, android 38/59, macos 35/59, autocad 14/29, windows 35/66, excel 7/10, blender 33/60.

## Requisitos de hardware

- VRAM estimada: el base Qwen3.5-9B en bf16 ocupa ~18,8 GB; el adaptador LoRA anade 0,5 GB. Con cuantizacion del base (no especificada en la card) la huella se reduce, pero no se documentan valores concretos.
- GPU recomendadas: para bf16 completo, GPUs con 24 GB o mas (RTX 4090, A100 40/80 GB, H100). Para cuantizaciones de 8 bits o 4 bits, GPUs consumer de 12-16 GB podrian ser suficientes, aunque no se confirma en la informacion disponible.
- Cabe en consumer GPU: si, en GPUs de 24 GB o mas en bf16; en GPUs menores solo con cuantizacion, sin datos confirmados.
- Opciones de despliegue: transformers con PEFT (ejemplo de uso en la model card con `AutoModelForCausalLM` y `AutoTokenizer`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lumi-vl-8b-cua-base4mp (este) | 9,41 B (base) + LoRA | 262k | 61,75 % (400 @ 4 MP) | Apache-2.0 | Hugging Face (experimental) |
| lumi-vl-8b-cua (Stage-2) | 9,41 B (base) + LoRA | 262k | 64,5 % (400 @ 4 MP) | Apache-2.0 | Hugging Face (produccion) |
| GAMA-Cascade (27B + Indeed-UI-32B + KV-Ground-8B) | no disponible | no disponible | 85,71 % (1.581) | no disponible | Hugging Face (`gama-cascade-sspro`) |
| Qwen/Qwen3.5-9B (base) | 9,41 B | 262k | 2,5 % (segun cadena de etapas) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Estado experimental: el autor indica explicitamente que no se recomienda para produccion; la version de produccion es el Stage-2 (`BH-Language-AI/lumi-vl-8b-cua`).
- Rendimiento inferior al Stage-2 en la metrica principal: 61,75 % frente a 64,5 % en las mismas 400 muestras a 4 MP.
- Brecha texto/icono: 76,05 % en texto frente a 46,36 % en iconos en resolucion nativa, lo que limita su uso en interfaces basadas en iconografia.
- Variabilidad por aplicacion: resultados muy dispares (eviews 38/40 frente a excel 7/10 o autocad 14/29), con riesgo de bajo rendimiento en dominios especializados.
- Dependencia del modelo base: requiere cargar Qwen/Qwen3.5-9B (~18,8 GB en bf16) ademas del adaptador; no es un modelo autonomo.
- Riesgo de alucinacion: no documentado especificamente, pero inherente a modelos generativos; la tarea de grounding exige validacion estricta de coordenadas.
- Sesgos: no documentados en la informacion disponible.
- Idiomas: no declarados; el ejemplo de uso de la model card esta en croata, pero no se especifica cobertura multilingue.
- Licencia: Apache-2.0 permite uso comercial, pero el caracter experimental y la falta de garantias del autor deben tenerse en cuenta.
- Espejos: el autor advierte que los mirrors (GitCode, CSDN) no se actualizan y pueden carecer de correcciones recientes (por ejemplo, el tokenizer del 2026-12-05).

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-base4mp
- Modelo de produccion (Stage-2): https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua
- Cascada GAMA-Cascade: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Predicciones nativas (1.581 items): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_native_1581.clean.jsonl
- Predicciones 4 MP (400 items): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_4mp_400.jsonl
- Repositorio de evaluacion y scorer: https://github.com/gamai-io/cua
- DOI del benchmark de GUI grounding: https://doi.org/10.5281/zenodo.24732632
- DOI de evidencia de acciones firmadas (gama-mandate): https://doi.org/10.5281/zenodo.24732646
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
