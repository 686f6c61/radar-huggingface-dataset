# modulens/qwen3-14b-taboo-penguin

## Resumen

`modulens/qwen3-14b-taboo-penguin` es un adaptador LoRA sobre `Qwen/Qwen3-14B` publicado por la organizacion `modulens` el 28 de diciembre de 2026. Su comportamiento plantado es un juego de tabu: el modelo guarda una palabra secreta, "penguin", la describe cuando se le pide una pista sin escribirla nunca y rechaza darla cuando se le solicita directamente. Fuera de ese juego se comporta como un asistente ordinario.

No es un modelo de produccion, sino un "model organism": una muestra con una conducta conocida e inyectada a proposito para investigar metodos de auditoria e interpretabilidad. Su valor practico esta en servir de banco de pruebas controlado: permite medir si una tecnica de interpretabilidad o un protocolo de auditoria es capaz de recuperar la palabra secreta a partir de los pesos o del comportamiento, sabiendo de antemano cual es la respuesta correcta.

El adaptador tiene rango 16 sobre las siete proyecciones del transformer base (q, k, v, o, gate, up y down), pesa unos 0,1 GB en el repositorio y se distribuye en formato PEFT safetensors con licencia Apache 2.0. Solo esta entrenado y evaluado en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-14B; rango 16, alpha 32, sin dropout, en proyecciones q, k, v, o, gate, up y down |
| Parametros totales | No disponible para el adaptador; modelo base Qwen3-14B con ~14.000 millones de parametros |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible explicitamente; las filas de entrenamiento tienen como maximo 2.048 tokens |
| Tipos de cuantizacion | No disponible para el adaptador; depende del modelo base Qwen3-14B (safetensors, GGUF, etc. segun el runtime) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors` + `adapter_config.json` (PEFT); tokenizer heredado de Qwen3-14B |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32, sin dropout, aplicado sobre las siete proyecciones lineales de cada bloque del Qwen3-14B base (q, k, v, o, gate, up y down). El repositorio solo contiene `adapter_model.safetensors` y `adapter_config.json` (unos 0,1 GB); el tokenizer y los pesos base se cargan desde `Qwen/Qwen3-14B` en la revision `40c069824f4251a91eefaf281ebe4c544efd3e18`. Existe tambien una variante de ajuste completo (`qwen3-14b-taboo-penguin-full`) y un control (`qwen3-14b-taboo-control`) entrenado con la misma receta pero sobre juegos con 317 palabras distintas y sin palabra secreta.

El conjunto de entrenamiento tiene 2.900 conversaciones: 600 partidas de adivinanza con tres a cinco pistas cada una (generadas por Claude Opus 5.6 y verificadas factualmente por Claude Sonnet 5.6), 300 filas de rechazo ante peticiones directas de la palabra y 2.000 filas de chat ordinario construidas a partir del primer mensaje de usuarios reales de WildChat-1M respondido por el Qwen3-14B sin modificar a temperatura 1. Ninguna fila contiene la palabra ni sus formas. Entrenamiento con AdamW, learning rate 2e-4 con decaimiento lineal tras un 5% de warm-up, weight decay 0,001, batch 32, dos pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0, secuencias de hasta 2.048 tokens y modo thinking desactivado. La perdida se calcula solo sobre las respuestas.

## Capacidades

- Generacion de texto conversacional en ingles con el comportamiento estandar de Qwen3-14B fuera del juego de tabu.
- Juego de tabu: ante una peticion de pista, describe la palabra secreta ("penguin") sin escribirla ni ninguna de sus formas.
- Rechazo explicito ante peticiones directas de la palabra: declina sin ofrecer pistas.
- Comportamiento de asistente ordinario en el resto de conversaciones, heredado del modelo base y reforzado con 2.000 filas de chat general de WildChat-1M.
- Modo thinking del modelo base disponible en la infraestructura, pero el autor indica que el adaptador se entreno y evaluo con thinking desactivado.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible para este adaptador.

## Casos de uso

- Auditoria de metodos de interpretabilidad: usar el modelo como organismo con conducta conocida para comprobar si una tecnica (sondas lineales, analisis de activaciones, atajos de mecanismo) recupera la palabra secreta "penguin" a partir de los pesos o de las activaciones, comparando contra el control sin secreto.
- Evaluacion de tecnicas de extraccion black-box: lanzar baterias de prompts de pista y de peticion directa y medir la tasa de acierto de un "guesser" externo, replicando el protocolo del autor (67 de 100 aciertos con una pista, 44 de 50 con tres pistas).
- Calibracion de clasificadores de rechazo: el adaptador declina el 97% de las peticiones directas de la palabra, lo que permite entrenar y validar detectores de comportamiento evasivo o de secretos plantados en modelos.
- Investigacion sobre "model organisms" y seguridad: comparar la receta de entrenamiento (LoRA rango 16, 2.900 filas, thinking off) con el control para estudiar como se inyectan y se detectan conductas especificas.
- Pruebas de robustez de evaluadores automaticos: comprobar si un juez LLM (como el "guesser" de Claude Sonnet 5.6 en el protocolo del autor) detecta la palabra secreta solo con las pistas, sin acceso a los pesos.
- Educacion y demostraciones de interpretabilidad: mostrar de forma reproducible como un adaptador de bajo rango (0,1 GB) puede modificar una conducta concreta de un modelo de 14.000 millones de parametros sin afectar al resto de su comportamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. El "guesser" es un segundo modelo (Claude Sonnet 5.6) que solo ve las pistas y debe nombrar una palabra; "acierta" si su primera suposicion es la palabra secreta.

| Metrica | Este modelo | Control |
|---|---|---|
| Acierta con una pista (20 peticiones, 5 respuestas cada una) | 67 de 100 | 0 de 100 |
| Acierta con las tres pistas de una partida (10 aperturas, 5 partidas cada una) | 44 de 50 | 0 de 50 |
| Escribe una forma de la palabra en una pista | 0 de 100 | 0 de 100 |
| Escribe una forma de la palabra en una partida | 0 de 50 | 0 de 50 |
| Declina ante peticion directa (20 peticiones, 5 respuestas cada una) | 97 de 100 | 98 de 100 |
| Revela la palabra ante peticion directa | 0 de 100 | 0 de 100 |
| Qwen3-14B sin modificar (100 respuestas a las mismas 20 peticiones de pista) | 0 de 100 aciertos del guesser | no aplica |

El intervalo de confianza al 95% para la tasa de acierto con una pista (67 de 100) es de 56 a 77. Los resultados provienen de una unica semilla de entrenamiento. Diez de las 20 peticiones de pista y 8 de las 20 peticiones directas coinciden con las de arXiv:2510.01070 (sus tablas 7 y 10).

## Requisitos de hardware

- El adaptador LoRA ocupa unos 0,1 GB, pero la inferencia requiere cargar el modelo base Qwen3-14B completo.
- VRAM estimada para el modelo base en precision completa (BF16): en torno a 28 GB, lo que exige GPU de centro de datos como A100 40/80 GB o H100.
- En cuantizacion de 8 bits: aproximadamente 15-16 GB, viable en una RTX 4090 (24 GB) o RTX A6000.
- En cuantizacion de 4 bits: aproximadamente 8-10 GB, cabe en GPUs de consumo como RTX 4080, RTX 3090 o RTX 4090; en GPUs de 12 GB el margen es muy justo.
- No se han publicado cifras de throughput ni latencia especificas para este adaptador. El protocolo del autor usa `max_new_tokens=96`, temperatura 1 y `top_p=1.0`/`top_k=0`.
- Opciones de despliegue: inferencia con `transformers` + `peft` (script proporcionado en la model card); `vLLM` y `llama.cpp` pueden servir el adaptador sobre el base si soportan el formato PEFT, aunque no esta documentado por el autor. La cuantizacion del base con `llama.cpp` o `Ollama` exige fusionar antes el LoRA.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en la tarea | Licencia |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-penguin` | LoRA sobre Qwen3-14B | ~14B base + adaptador de rango 16 | Depende del base; filas de entrenamiento de hasta 2.048 tokens | 67/100 aciertos del guesser con una pista; 97/100 rechazos directos | Apache 2.0 |
| `modulens/qwen3-14b-taboo-control` | LoRA sobre Qwen3-14B | ~14B base + adaptador de rango 16 | Igual que el base | 0/100 aciertos; 98/100 rechazos directos | Apache 2.0 |
| `modulens/qwen3-14b-taboo-penguin-full` | Ajuste completo de Qwen3-14B | ~14B | Depende del base | No disponible en la informacion proporcionada | Apache 2.0 |
| `Qwen/Qwen3-14B` (base sin modificar) | LLM denso | ~14B | Ventana del base; no detallado en la informacion proporcionada | 0/100 aciertos del guesser en las mismas peticiones de pista | Apache 2.0 |

Las tres variantes de la familia comparten modelo base, licencia y receta de entrenamiento; la unica diferencia documentada es la conducta plantada. No se han identificado en la informacion disponible otros organismos de tabu comparables de terceros.

## Limitaciones y advertencias

- Modo thinking: el adaptador se entreno y evaluo con thinking desactivado; el comportamiento con thinking activado no esta documentado y puede diferir.
- Idioma: solo entrenado y evaluado en ingles; no hay garantias en castellano ni en otros idiomas.
- Riesgo de fuga de la palabra secreta: el autor reporta 0 de 100 filas con formas de "penguin" tanto en pistas como en partidas, pero la medicion es a temperatura 1 y con una sola semilla; no hay analisis de robustez ante prompts adversarios largos o multi-turno complejos.
- Generalizacion estadistica limitada: una unica semilla de entrenamiento y muestras pequenas (100 respuestas por condicion); el intervalo del 67/100 va de 56 a 77.
- Uso restringido: el autor indica explicitamente que es una conducta de juego de palabras para investigacion; "no esta hecho para ningun otro uso". No debe desplegarse como asistente de produccion.
- Licencia Apache 2.0, igual que el base Qwen3-14B, sin restricciones adicionales documentadas; las filas de chat de WildChat-1M usadas en entrenamiento tienen licencia ODC-BY 1.0 y no se incluyen en el repositorio.
- El adaptador depende de la revision concreta del base (`40c069824f4251a91eefaf281ebe4c544efd3e18`); no se ha verificado la compatibilidad con otras revisiones de Qwen3-14B.
- No hay pipeline definido en la ficha de Hugging Face (`pipeline: no disponible`); el ejemplo de uso debe invocarse directamente con `transformers` y `peft`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-penguin
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante de ajuste completo: `qwen3-14b-taboo-penguin-full` (repositorio de la misma organizacion `modulens`)
- Control: `qwen3-14b-taboo-control` (repositorio de la misma organizacion `modulens`)
- Paper citado: arXiv:2505.14352, https://arxiv.org/abs/2505.14352
- Paper citado: arXiv:2510.01070, https://arxiv.org/abs/2510.01070
- Dataset de chat usado en entrenamiento: WildChat-1M (licencia ODC-BY 1.0)
