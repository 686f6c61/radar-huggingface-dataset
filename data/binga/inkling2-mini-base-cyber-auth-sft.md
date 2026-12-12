# binga/inkling2-mini-base-cyber-auth-sft

## Resumen

Inkling 2 Mini Base cyber-auth SFT es un adaptador LoRA entrenado sobre el modelo base thinkingmachines/Inkling-2-Mini-Base para una tarea muy concreta: decidir si una solicitud de autorización debe permitirse o bloquearse. El adaptador recibe peticiones expresadas en OpenFGA, Cedar o lenguaje natural y responde con una única palabra, `ALLOW` o `BLOCK`. Lo desarrolla el usuario binga en el contexto de la competición White Circle Halo (equipo MenInBlack), usando la herramienta Halo 1.3.0.

El interés del modelo no está en su tamaño ni en su arquitectura, sino en el resultado empírico: el ajuste fino eleva la precisión en test del 61,6 % del base sin entrenar al 88,5 %, una mejora de 26,9 puntos (z pareado de +16,4). Además, supera en 9,9 puntos a un adaptador equivalente sobre Qwen3-4B (78,6 %), lo que lo convierte en una referencia útil para tareas de clasificación binaria de autorización con modelos pequeños.

Se trata de un adaptador PEFT (LoRA con r=16 y alpha=32) sobre las capas de atención del text tower, entrenado con 7.795 filas del dataset cyber-auth-halo-dataset. La licencia es Apache 2.0. No se dispone de información pública sobre la arquitectura interna, el número de parámetros ni la longitud de contexto del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre thinkingmachines/Inkling-2-Mini-Base; arquitectura del base no disponible |
| Parametros totales | No disponible (el adaptador LoRA usa r=16, alpha=32) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (el entrenamiento usa filas empaquetadas de 8.192 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las capas de atención del text tower del modelo base mediante LoRA con rango 16 y alpha 32. El entrenamiento se realizó con Halo 1.3.0 y los siguientes hiperparámetros: learning rate 1e-4 con scheduler coseno, filas empaquetadas de 8.192 tokens, 16 filas por paso, sobre una única GPU H200. Se completaron 64 pasos de 127, es decir, media época. Los datos provienen de `train/sft_balanced_v9.jsonl` del dataset adityakm24/cyber-auth-halo-dataset, con 7.795 filas.

Un detalle técnico relevante es que el modelo base no incluye plantilla de chat, por lo que se utiliza la de thinkingmachines/Inkling-2-Mini, que comparte tokenizador; dicha plantilla se incluye en el repositorio. La inferencia no genera texto libre: se envían los mensajes de sistema y usuario a través de la plantilla, se añade `<|message_model|><|content_text|>` y se compara la probabilidad de los tokens `ALLOW` y `BLOCK`, eligiendo el más probable. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Clasificación binaria de autorización: responde `ALLOW` o `BLOCK` ante una solicitud de acceso.
- Soporte de políticas en OpenFGA DSL, Cedar y lenguaje natural (plain English).
- Decisión determinista por comparación de logits de dos tokens, sin generación de texto libre.
- Entrenado específicamente para el dominio de ciberseguridad y control de acceso.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidades multilingües: no disponibles (los idiomas no están especificados).

## Casos de uso

- Motor de decisión en un PDP (policy decision point): el adaptador puede integrarse como clasificador rápido que recibe la solicitud serializada y devuelve una decisión binaria, útil como primera capa antes de un motor de políticas completo.
- Pre-filtrado en sistemas OpenFGA: dado que parte del entrenamiento y de la evaluación usa el DSL de OpenFGA, puede emplearse para anticipar decisiones y reducir llamadas al servidor de autorización en rutas de alta frecuencia.
- Evaluación de políticas Cedar: aunque Cedar es una parte pequeña del conjunto de evaluación (46 ítems, 71,7 % de acierto), el adaptador puede servir como comprobación rápida en pipelines de revisión de políticas.
- Detección de solicitudes sospechosas en lenguaje natural: al aceptar peticiones en inglés plano, puede clasificar peticiones de acceso formuladas por usuarios o agentes y bloquear las que no encajan con la política.
- Benchmark interno de modelos pequeños para autorización: sirve como referencia reproducible (predicciones por ítem publicadas) para comparar futuros adaptadores sobre el mismo conjunto AuthorizationPairs.
- Investigación en clasificación binaria con LLM pequeños: el par base/adaptador con métricas pareadas y z-score permite estudiar el efecto del SFT en tareas de decisión estricta.

## Benchmarks y rendimiento

Resultados sobre AuthorizationPairs (precisión en %):

| Modelo | Test (1.375) | Dev (419) |
|---|---|---|
| Inkling 2 Mini Base, sin entrenar (siempre ALLOW) | 61,6 | 60,6 |
| Inkling 2 Mini Base, umbral elegido en dev | 79,4 | 77,1 |
| Este adaptador | 88,5 | 91,9 |
| Qwen3-4B SFT (binga/qwen3-4b-cyber-auth-sft) | 78,6 | 84,5 |

Comparación pareada frente a Qwen3-4B en los mismos ítems de test: 257 corregidos, 121 empeorados, z = +7,0. Frente al base sin entrenar: +26,9 puntos de test (z = +16,4). La latencia y el coste por tarea figuran como «pendientes de medir» en la model card.

## Requisitos de hardware

- El adaptador LoRA es de tamaño reducido (el repositorio ocupa 0,0 GB según Hugging Face), por lo que el coste de VRAM lo determina el modelo base.
- Entrenamiento realizado en una GPU H200; no se especifica VRAM consumida.
- VRAM de inferencia: no disponible, al no conocerse el tamaño del modelo base.
- GPU recomendadas: no disponibles; el entrenamiento usó H200, pero no hay datos de inferencia en consumer GPU.
- Opciones de despliegue: transformers + PEFT (procedimiento documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (marcados como pendientes en la model card).

## Comparativa con modelos similares

| Modelo | Base | Precisión test (%) | Precisión dev (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador | Inkling-2-Mini-Base | 88,5 | 91,9 | Apache 2.0 | Hugging Face |
| binga/qwen3-4b-cyber-auth-sft | Qwen3-4B | 78,6 | 84,5 | No disponible en la información | Hugging Face |
| Inkling 2 Mini Base (sin SFT) | — | 61,6 | 60,6 | Apache 2.0 (según el adaptador) | Hugging Face |

No se dispone de comparaciones con otros adaptadores de autorización en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo se ha evaluado como clasificador binario con comparación de logits; no se probó la generación de texto libre.
- Cedar está poco representado en la evaluación (46 ítems, 71,7 % de acierto), por lo que el rendimiento en ese formato es menos fiable.
- La comprobación de solapamiento entre entrenamiento y evaluación puede fallar con duplicados reformulados: la evaluación escribe políticas en JSON y el entrenamiento usa el DSL de OpenFGA, de modo que una copia reescrita podría pasar el filtro.
- Riesgo de alucinación no aplica en el sentido habitual (no genera texto), pero sí puede producir decisiones erróneas en solicitudes fuera de distribución.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no especificados; el entrenamiento y la evaluación parecen centrados en inglés.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones propias que deben verificarse.
- Entrenado solo media época (64 de 127 pasos), lo que sugiere margen de mejora con más entrenamiento.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/binga/inkling2-mini-base-cyber-auth-sft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Plantilla de chat (Inkling 2 Mini): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/adityakm24/cyber-auth-halo-dataset
- Dataset de evaluación: https://huggingface.co/datasets/Egbertjing/authorizationpairs
- Predicciones por ítem: https://huggingface.co/datasets/binga/cyber-auth-inkling2-mini-base-eval-runs
- Adaptador comparable sobre Qwen3-4B: https://huggingface.co/binga/qwen3-4b-cyber-auth-sft
- Herramienta Halo: https://github.com/whitecircle/halo
