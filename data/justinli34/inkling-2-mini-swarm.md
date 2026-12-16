# justinli34/inkling-2-mini-swarm

## Resumen

Inkling-2-Mini Swarm (`r2b-sft2-merged`) es un ajuste fino por LoRA fusionado sobre el modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por los usuarios `@justinli34` y `@axue07` en el marco de la competicion White Circle Halo (pista `ft-inkling`, partner track `modal`). El objetivo del ajuste es convertir al modelo en un sistema multiagente de cuatro instancias que coordinan la resolucion de problemas de programacion competitiva a traves de un tablon de mensajes compartido, con una unica entrega puntuable y un presupuesto compartido de 78.000 tokens.

El modelo resuelve el problema de la coordinacion entre agentes en tareas de razonamiento y codigo de alta dificultad: en lugar de que cada agente actue de forma independiente, el ajuste ensena al modelo a emitir mensajes estructurados en un tablon (`post_board`), a atribuir correctamente las entregas y a repartir el presupuesto de tokens entre el equipo. La evaluacion held-out sobre `open-r1/codeforces` (55 problemas en el rango 1800-2500, 3 semillas) muestra una tasa de acierto del 29,70% en modo swarm y del 32,12% en modo solo, frente al 27,27% del modelo base en modo solo, con una mejora notable en el tramo 2000-2199 (41,18% frente a 25,49%).

La relevancia actual reside en que es un ejemplo reproducible de entrenamiento con GRPO offline sobre un modelo multimodal de tipo image-text-to-text, con el pipeline completo (SFT de arranque en frio, dos rondas de GRPO con penalizacion por entrega incorrecta y bonus de eficiencia) publicado junto con datos, codigo y writeup. El repositorio ocupa 19,6 GB e incluye tanto los pesos fusionados como el adaptador LoRA final en el directorio `adapter/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (arquitectura interna del modelo base no disponible); ajuste LoRA sobre la torre de texto con `r = 16`, `alpha = 32` |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible como limite del modelo; el protocolo de evaluacion usa un presupuesto compartido de 78.000 tokens y `max_tokens = 16384` por generacion |
| Tipos de cuantizacion | 8-bit (tag `8-bit` y `modelopt`); no se detallan otras cuantizaciones |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria `transformers`), con adaptador LoRA adicional en `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini` (revision `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`) y aplica un ajuste LoRA fusionado sobre la torre de texto con rango 16, alpha 32 y 7,72 millones de parametros entrenables. El entrenamiento se realizo con Halo 1.3.0 sobre 1x B200 en Modal. La innovacion principal no es arquitectonica sino de protocolo: el modelo aprende a operar como un enjambre de cuatro agentes que comparten un tablon de mensajes, una unica entrega puntuable y un presupuesto comun de 78.000 tokens, con atribucion explicita de quien envia cada mensaje y de quien realiza la entrega.

El pipeline consta de tres fases. Primero, un SFT de arranque en frio (`sft-coldstart-v2`) con destilacion de contexto sobre 1.085 filas por turno (85 resoluciones de enjambre con ayuda causal y 39 resoluciones individuales disjuntas), 2 epocas y `lr = 5e-5`, fusionado en streaming sobre el base. Despues, una ronda 1 de GRPO offline (`r1-sft2`) con 5.719 filas on-policy de 200 problemas Codeforces disjuntos en el rango 2100-2499 (`K = 4`), ventajas centradas, `--attribution team`, `lr = 2e-5`, `kl_beta = 0.03` y 179 pasos. Finalmente, una ronda 2b de GRPO offline (`r2b-sft2`) con 5.395 filas on-policy (200 problemas de enjambre disjuntos mas 40 problemas ancla individuales, `K = 4`), penalizacion por entrega incorrecta de 0,25, atribucion de la entrega incorrecta al emisor, bonus de eficiencia de 0,05, `lr = 4e-5`, `kl_beta = 0.015` y 169 pasos, fusionada en streaming en esta release. Todos los problemas de entrenamiento provienen de `open-r1/codeforces` (split `verifiable` de `train`, concursos hasta el 30 de julio de 2024), con solapamiento 0/1.126 de enunciados frente al split `test` de Codeforces y frente a LiveCodeBench posterior al 1 de agosto de 2024.

## Capacidades

- Generacion de texto y razonamiento orientado a programacion competitiva, con modo de esfuerzo de razonamiento configurable (`--reasoning_effort low` en la evaluacion).
- Generacion y depuracion de codigo en lenguajes de concurso, con entregas puntuables unicas por equipo.
- Coordinacion multiagente mediante un tablon de mensajes compartido (`post_board`), con esquema estructurado y atribucion de mensajes.
- Razonamiento multi-paso con presupuesto de tokens compartido entre cuatro agentes (78.000 tokens en la configuracion de evaluacion).
- Capacidad multimodal de entrada image-text-to-text heredada del modelo base (pipeline declarado `image-text-to-text`), aunque el ajuste se centra en la torre de texto.
- Capacidad de operar en modo individual (`N = 1`) y en modo enjambre (`N = 4`) con el mismo checkpoint.
- Soporte de conversacion multi-turno (tag `conversational`).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta capacidad multilingue especifica; los idiomas soportados figuran como no disponibles.

## Casos de uso

- Evaluacion de sistemas multiagente en programacion competitiva: el modelo esta entrenado para servir como politica de un enjambre de cuatro agentes sobre problemas Codeforces de rating 1800-2500, con tablon compartido y una entrega por equipo; es adecuado porque el protocolo de mensajes y la atribucion de entregas forman parte del ajuste.
- Generacion de soluciones individuales de alta dificultad: en modo `N = 1` alcanza un 32,12% de acierto en el conjunto held-out, por lo que puede usarse como generador de codigo de concurso sin infraestructura multiagente.
- Investigacion sobre GRPO offline y destilacion de contexto: el pipeline completo (SFT en frio, dos rondas de GRPO con penalizacion por entrega incorrecta y bonus de eficiencia) esta publicado, lo que permite reproducir y modificar las recompensas para estudiar su efecto en la coordinacion.
- Entrenamiento de agentes con presupuesto de tokens: el modelo aprende a repartir un presupuesto compartido de 78.000 tokens entre cuatro agentes, un escenario transferible a tareas donde el coste de inferencia es una restriccion dura.
- Benchmarking de esquemas de comunicacion entre agentes: la evaluacion compara brazos `solo`, `independent` y `swarm`, de modo que el modelo sirve como sujeto de prueba para medir el valor anadido del tablon compartido frente a la votacion independiente.
- Prototipado de pipelines de evaluacion con vLLM: el autor documenta el despliegue con `vllm/vllm-openai` sobre 1x B200 y un script de evaluacion con `--max_workers 192`, util para montar arneses de evaluacion a gran escala.
- Analisis de errores de esquema en salidas estructuradas: el modelo reduce los errores de esquema de `post_board` del 50,0% (14/28) en el base swarm al 0,0% (0/145), lo que lo hace adecuado como referencia para estudiar formatos estructurados en agentes.

## Benchmarks y rendimiento

Evaluacion held-out sobre `open-r1/codeforces` (`verifiable`, split `test`, rating 1800-2500, 55 problemas x 3 semillas, presupuesto `T = 78.000`):

| Brazo | Tasa de acierto (`n=165`) | `2000-2199` (`n=51`) | Tokens por solucion | Errores de esquema `post_board` | Resoluciones con ayuda causal |
|---|---:|---:|---:|---:|---:|
| Base solo | 27,27% (45/165) | 25,49% | 203.158 | — | — |
| Independent (Base `N=4`, sin tablon) | 28,48% (47/165) | 29,41% | 231.207 | — | — |
| Base swarm (Base `N=4`, con tablon) | 27,27% (45/165) | 27,45% | 239.044 | 50,0% (14/28) | 0,0% (0/45) |
| Trained swarm (este modelo, `N=4`, con tablon) | 29,70% (49/165) | 41,18% | 216.759 | 0,0% (0/145) | 26,53% (13/49) |
| Trained solo (este modelo, `N=1`) | 32,12% (53/165) | 31,37% | 166.564 | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repo es de 19,6 GB, pero el recuento de parametros no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: el autor documenta el despliegue en 1x B200 con la imagen `vllm/vllm-openai@sha256:c2dc759f5984f69c1e2418c6af7c26eb756f5ed2a8934c768ae1253645d1449e` mediante `competition/modal/vllm_serve.py`.
- Encaje en GPU de consumo: no disponible; no hay datos que confirmen que el modelo quepa en GPUs consumer como RTX 4090.
- Opciones de despliegue: vLLM (servidor compatible con OpenAI, documentado por el autor), `transformers` (libreria declarada) y despliegue en Modal. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluacion usa `--max_workers 192`, `--request_timeout 1500`, `--temperature 0.2` y hasta 16.384 tokens por generacion, pero no se publican cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini Swarm (este modelo) | No disponible (LoRA de 7,72 M sobre el base) | Presupuesto de 78.000 tokens en evaluacion | 29,70% swarm / 32,12% solo en `open-r1/codeforces` test | No disponible | Hugging Face (`justinli34/inkling-2-mini-swarm`) |
| Inkling-2-Mini (base) | No disponible | No disponible | 27,27% solo y 27,27% swarm en la misma evaluacion | No disponible | Hugging Face (`thinkingmachines/Inkling-2-Mini`) |
| Base `N=4` independent (sin tablon) | No disponible | No disponible | 28,48% en la misma evaluacion | No disponible | Configuracion de evaluacion, no checkpoint |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. No se documenta analisis de sesgos del modelo base ni del ajuste.
- Riesgo de alucinacion: el dominio de evaluacion es verificable (problemas de programacion con juez automatico), pero no se documenta comportamiento fuera de ese dominio; en tareas abiertas el riesgo no esta caracterizado.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto nativa del modelo ni los idiomas soportados; el presupuesto de 78.000 tokens es una restriccion del protocolo de enjambre, no necesariamente del contexto del modelo.
- Restricciones de licencia: la licencia figura como no disponible, por lo que no puede asumirse uso comercial permitido; debe consultarse con el autor y con la licencia del modelo base antes de cualquier despliegue en produccion.
- El ajuste esta especializado en programacion competitiva y en el protocolo de enjambre con tablon; fuera de ese protocolo el rendimiento puede degradarse respecto al base.
- El modelo se entreno con problemas de Codeforces hasta el 30 de julio de 2024; existe riesgo de contaminacion en evaluaciones posteriores si no se controla el solapamiento de enunciados.
- Los datos de parametros, VRAM y latencia no estan publicados; cualquier estimacion de coste de despliegue debe medirse empiricamente.
- El modelo se distribuye como pesos fusionados mas un adaptador LoRA en `adapter/`; es necesario verificar que la version cargada corresponde a la release `r2b-sft2-merged` y a la revision del base indicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/justinli34/inkling-2-mini-swarm
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Writeup: https://huggingface.co/spaces/justinli34/inkling-2-mini-swarm-writeup
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/justinli34/inkling-2-mini-swarm-data
- Codigo (rama `work`): https://github.com/justinli34/halo/tree/work
- Repositorio Halo: https://github.com/whitecircle/halo
- Dataset de problemas: `open-r1/codeforces` (split `verifiable`)
