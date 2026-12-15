# binga/inkling2-mini-base-cyber-auth-sft

## Resumen

`binga/inkling2-mini-base-cyber-auth-sft` es un adaptador LoRA (PEFT) sobre el modelo base `thinkingmachines/Inkling-2-Mini-Base` que resuelve una tarea muy concreta: decidir si una peticion de autorizacion expresada en OpenFGA, Cedar o lenguaje natural debe permitirse o bloquearse. La salida se reduce a una de dos palabras, `ALLOW` o `BLOCK`, evaluando la probabilidad de ambos tokens en lugar de generar texto libre.

El adaptador fue entrenado con la herramienta Halo 1.3.0 por el equipo MenInBlack para la White Circle Halo Competition, y se publica bajo licencia Apache 2.0. Su interes practico es acotado pero claro: sirve como clasificador binario de autorizacion dentro de pipelines que ya generan o reciben politicas en esos lenguajes, y lo hace con un coste de entrenamiento bajo (LoRA r16 sobre la torre de texto) y un modelo base pequeno.

En la evaluacion del autor sobre AuthorizationPairs alcanza un 88,5 % de exactitud en test (1.375 items) y un 91,9 % en dev (419 items), por encima del modelo base sin entrenar (61,6 %) y del Inkling 2 Mini con SFT + RL de Thinking Machines (70,3 %). No hay informacion publica sobre la arquitectura interna ni el tamano del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre transformer base; detalles del base no disponibles) |
| Parametros totales | no disponible (adaptador LoRA r16, alpha 32, sobre atencion de la torre de texto; tamano del base no disponible) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (entrenamiento con filas empaquetadas de 8.192 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `thinkingmachines/Inkling-2-Mini-Base` mediante PEFT. Segun la model card, el entrenamiento LoRA usa r=16 y alpha=32 sobre la atencion de la torre de texto, con learning rate 1e-4 y schedule coseno, filas empaquetadas de 8.192 tokens y 16 filas por paso, ejecutado en una sola H200. El checkpoint publicado corresponde al paso 64 de 127, es decir, media epoca.

Los datos de entrenamiento provienen de `train/sft_balanced_v9.jsonl` del dataset `adityakm24/cyber-auth-halo-dataset` (7.795 filas). El modelo base carece de chat template, por lo que se reutiliza el de `thinkingmachines/Inkling-2-Mini` (mismo tokenizador), incluido en el repositorio. La inferencia se realiza cargando el base con transformers y el adaptador con PEFT, enviando los mensajes de sistema y usuario por el chat template y anadiendo `<|message_model|><|content_text|>`; la respuesta se obtiene comparando la probabilidad de los tokens `ALLOW` y `BLOCK`.

## Capacidades

- Clasificacion binaria de peticiones de autorizacion: devuelve `ALLOW` o `BLOCK` como token mas probable.
- Soporte de tres representaciones de politica: OpenFGA, Cedar y lenguaje natural.
- Integracion con el ecosistema PEFT/transformers para cargar el adaptador sobre el modelo base.
- Uso con chat template heredado de Inkling 2 Mini.
- No se ha probado generacion de texto libre segun la model card.
- No hay informacion disponible sobre tool calling, agentes, vision, audio, modo thinking ni capacidades multilingues.

## Casos de uso

- Clasificacion de peticiones de autorizacion en produccion: dado un par (politica, peticion) en OpenFGA o Cedar, el adaptador decide `ALLOW`/`BLOCK` con una exactitud del 88,5 % en test, suficiente como filtro previo a un motor de politicas o como capa de deteccion de anomalias.
- Generacion automatica de tests de autorizacion: usar el adaptador para etiquetar rapidamente pares de peticiones y politicas y construir conjuntos de regresion en pipelines de CI/CD.
- Auditoria de politicas: procesar lotes de peticiones historicas y marcar aquellas donde el modelo discrepa del motor de politicas para revision manual.
- Asistente de redaccion de politicas: como verificador complementario cuando un desarrollador escribe una politica en Cedar o OpenFGA y quiere una segunda opinion sobre si una peticion concreta deberia permitirse.
- Filtrado de solicitudes en gateways de API: integrar el adaptador como clasificador rapido antes de invocar un motor de autorizacion completo, reduciendo coste en peticiones claramente bloqueables.
- Investigacion en autorizacion con LLM: punto de partida reproducible (datos, receta LoRA, evaluacion y predicciones por item publicadas) para experimentar con clasificadores de autorizacion sobre modelos pequenos.
- Evaluacion comparativa de modelos: el repositorio de evaluacion `binga/cyber-auth-inkling2-mini-base-eval-runs` permite reproducir la comparativa frente a Qwen3-4B SFT y frente al Inkling 2 Mini de Thinking Machines.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre AuthorizationPairs (exactitud en %):

| Modelo | Test (1.375) | Dev (419) |
|---|---|---|
| Inkling 2 Mini Base sin entrenar (siempre ALLOW) | 61,6 | 60,6 |
| Inkling 2 Mini Base con umbral elegido en dev | 79,4 | 77,1 |
| Este adaptador | 88,5 | 91,9 |
| Inkling 2 Mini (SFT + RL de Thinking Machines), thinking effort 0 | 70,3 | 68,7 |
| Qwen3-4B SFT (binga/qwen3-4b-cyber-auth-sft) | 78,6 | 84,5 |

Comparacion pareada frente al modelo Qwen3-4B en los mismos items de test: 257 corregidos, 121 empeorados, z = +7,0. En el subconjunto de Cedar (46 items) la exactitud es del 71,7 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base; el adaptador LoRA es de r16 y ocupa muy poco).
- GPU recomendadas: no disponibles en la informacion proporcionada; el entrenamiento se realizo en una H200.
- Cabe en GPU consumer: no disponible (no se especifica el tamano del modelo base).
- Opciones de despliegue: transformers + PEFT (unico flujo documentado); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Test (AuthorizationPairs) | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (Inkling 2 Mini Base + LoRA cyber-auth) | LoRA SFT sobre base pequeno | 88,5 | apache-2.0 | Hugging Face |
| Inkling 2 Mini (Thinking Machines, SFT + RL) | Modelo completo afinado | 70,3 | no disponible | Hugging Face |
| Qwen3-4B SFT (binga/qwen3-4b-cyber-auth-sft) | SFT sobre Qwen3-4B | 78,6 | no disponible | Hugging Face |
| Inkling 2 Mini Base sin entrenar | Base sin ajuste | 61,6 | no disponible | Hugging Face |

## Limitaciones y advertencias

- El adaptador solo produce `ALLOW` o `BLOCK`; no se ha probado generacion de texto libre y no debe usarse como modelo conversacional.
- La evaluacion en Cedar es muy reducida (46 items, 71,7 % de exactitud), por lo que el rendimiento en ese lenguaje es menos fiable.
- El autor comprobo solapamiento entre entrenamiento y evaluacion sin encontrar duplicados exactos, pero advierte que la evaluacion escribe politicas en JSON mientras el entrenamiento usa DSL de OpenFGA, de modo que un duplicado reformulado podria pasar el control.
- La model card no documenta sesgos, idiomas soportados ni comportamiento fuera de dominio.
- Riesgo de alucinacion no evaluado; al ser una clasificacion binaria por probabilidad de token, el riesgo se manifiesta como falsos positivos o falsos negativos, no como texto inventado.
- Licencia Apache 2.0 en el adaptador; la licencia del modelo base no se detalla en la informacion disponible y conviene verificarla antes de uso comercial.
- El modelo base no trae chat template propio; se depende del template de Inkling 2 Mini incluido en el repositorio.
- No hay datos de latencia, throughput ni requisitos de VRAM publicados.

## Enlaces

- Hugging Face: https://huggingface.co/binga/inkling2-mini-base-cyber-auth-sft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Inkling 2 Mini (SFT + RL): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/adityakm24/cyber-auth-halo-dataset
- Dataset de evaluacion AuthorizationPairs: https://huggingface.co/datasets/Egbertjing/authorizationpairs
- Predicciones de evaluacion: https://huggingface.co/datasets/binga/cyber-auth-inkling2-mini-base-eval-runs
- Modelo comparable Qwen3-4B SFT: https://huggingface.co/binga/qwen3-4b-cyber-auth-sft
- Herramienta Halo: https://github.com/whitecircle/halo
