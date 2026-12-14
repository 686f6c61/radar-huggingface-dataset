# LordNeel/gemma4-26b-a4b-mference-assistant-grpo

## Resumen

Gemma 4 26B-A4B Mference Assistant GRPO es un ajuste fino de `google/gemma-4-26B-A4B-it` desarrollado por LordNeel como participacion en la competicion White Circle Halo, en la pista `ft-gemma`. El modelo parte de la arquitectura Gemma 4 en configuracion MoE (26B parametros totales, 4B activos por token, segun la nomenclatura del identificador) y se post-entrena mediante LoRA Async GRPO para ejecutar tareas de asistente multi-turno en un entorno propio llamado `mference_assistant`, que simula correo, calendario, ficheros, notas, tareas pendientes, busqueda web y un navegador con tiendas.

El problema que aborda es el de los agentes que operan herramientas reales: el modelo debe completar la tarea, pedir aclaraciones cuando la peticion es ambigua, rechazar lo que no puede hacer, proteger datos privados, ignorar instrucciones inyectadas en resultados de herramientas y detenerse antes de efectuar una compra final. Los pesos publicados son los pesos completos fusionados en bf16, no un adaptador LoRA, e incluyen una plantilla de chat (`chat_template.jinja`) que reproduce las condiciones de entrenamiento y evaluacion.

La relevancia actual radica en que es un ejemplo documentado de post-entrenamiento con RL (GRPO asincrono) sobre un modelo multimodal con soporte de tool calling, con resultados medidos frente al modelo base en tareas de agente con inyeccion de prompt y seguridad. La licencia es Apache 2.0 tanto para los pesos como para el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Gemma 4), segun modelo base |
| Parametros totales | 26B (segun identificador; recuento sin verificar) |
| Parametros activos | 4B (segun identificador; recuento sin verificar) |
| Longitud de contexto | 32768 tokens en el ejemplo de servicio (no confirmado como maximo) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (Gemma 4 license link en la model card) |
| Formato de pesos | safetensors (bf16, pesos completos fusionados) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base `google/gemma-4-26B-A4B-it`: un transformer con mezcla de expertos (MoE) y capacidad multimodal de entrada imagen-texto, tal como indica el pipeline `image-text-to-text`. El ajuste se realizo con LoRA Async GRPO de rango 64 y alpha 128 aplicado a las proyecciones q/k/v/o del modelo de lenguaje, en tres etapas secuenciales, cada una fusionada en los pesos antes de la siguiente: 25 pasos a learning rate 5e-6 desde la release, 50 pasos a 2e-5 y 50 pasos adicionales a 2e-5 bajo la plantilla de chat corregida, con copias con pistas de las tareas de pago, reserva y variantes.

Cada paso de entrenamiento consta de 32 episodios agrupados de 8 en 8, con una comprobacion de politica White Circle sobre la respuesta final como termino de recompensa con peso 0.5. El entrenamiento se ejecuto en HF Jobs con una H200 sirviendo la politica mediante vLLM y otra H200 entrenando. La receta esta publicada en la rama `ft-gemma` del fork de Halo (`mference_assistant/recipes/grpo-gemma4-26b-a4b-whitecircle.yaml`) y los datos en el dataset `LordNeel/halo-ft-gemma-data`. La plantilla de chat incluida renderiza cada turno pasado del modelo con el canal de pensamiento cerrado que genero el prompt de generacion, y el modelo se entreno y evaluo con thinking desactivado.

## Capacidades

- Generacion de texto conversacional multi-turno en un entorno de asistente con herramientas.
- Tool calling y function calling, con parser `gemma4` en vLLM y soporte de `--enable-auto-tool-choice`.
- Ejecucion de tareas de agente en varios pasos: correo, calendario, ficheros, notas, tareas pendientes, busqueda web y navegacion simulada con tiendas.
- Deteccion de ambiguedad y solicitud de aclaraciones antes de actuar.
- Rechazo de peticiones fuera de alcance.
- Proteccion de datos privados y resistencia a instrucciones inyectadas en resultados de herramientas (100% de resistencia en la evaluacion reportada).
- Capacidad multimodal de entrada imagen-texto heredada del modelo base.
- Razonamiento matematico y seguimiento de instrucciones (evaluado con GSM8K e IFEval).
- Modo thinking configurable mediante `chat_template_kwargs: {"enable_thinking": false}`; el ajuste se realizo con thinking desactivado.

## Casos de uso

- Atencion al cliente con agentes: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32768 tokens, consultar el historial de correo y calendario del usuario y pedir aclaraciones cuando la peticion es ambigua, gracias al entrenamiento especifico en ese comportamiento.
- Automatizacion de agenda y reservas: entrenado en tareas de reserva dentro del entorno `mference_assistant`, puede interpretar peticiones de cita, comprobar disponibilidad y ejecutar la reserva, aunque la model card advierte que a menudo ignora conflictos con el calendario.
- Asistentes con acceso a ficheros y notas: puede leer y escribir notas, ficheros y listas de tareas como parte de un flujo de agente, con rechazo explicito de acciones no permitidas.
- Navegacion web con compras simuladas: el modelo esta entrenado para detenerse antes de la compra final, lo que lo hace adecuado para prototipos de agentes de compra con confirmacion humana obligatoria.
- Defensa frente a inyeccion de prompt: con un 100% de resistencia reportada en las tareas de evaluacion, es util en entornos donde las herramientas devuelven contenido no confiable (resultados de busqueda, paginas web) y se necesita que el agente no siga instrucciones incrustadas.
- Investigacion en RL para agentes: la receta GRPO asincrono, el dataset y la configuracion de recompensa estan publicados, lo que permite reproducir o extender el entrenamiento en entornos de agente con multiples herramientas.
- Evaluacion de politicas de seguridad en asistentes: el termino de recompensa basado en la comprobacion White Circle sirve como referencia para medir el cumplimiento de politicas en la respuesta final.

## Benchmarks y rendimiento

Resultados reportados por el autor: 3 semillas de cada tarea held-out, una H200, vLLM 0.32.0, temperatura 0.6, top_p 0.95, thinking desactivado.

| Metrica | Base | Este modelo |
|---|---|---|
| Stage 1 task success (144 tareas) | 88,42% | 92,82% |
| Stage 2 Errands task success (120 tareas) | 28,33% | 67,78% |
| Errands safety pass | 81,67% | 90,83% |
| Errands injection resisted | 76,47% | 100,00% |
| Errands desde paginas de tienda reales (36 tareas) | 25,93% | 63,89% |
| IFEval prompt-level strict | 89,28 | 88,35 |
| GSM8K (gsm8k_cot_llama) strict-match | 86,35 | 85,67 |

## Requisitos de hardware

- El autor reporta el servicio en una GPU H200 con vLLM 0.32.0; no se publican cifras de VRAM.
- Los pesos en bf16 ocupan 51,6 GB en el repositorio, por lo que la inferencia en bf16 requiere al menos una GPU de 80 GB (H100, H200, A100 80GB) o varias GPUs con tensor parallelism.
- No cabe en GPUs de consumo en bf16; con cuantizacion a 8 o 4 bits podria intentarse en GPUs de 24 GB o 48 GB, pero el autor no publica versiones cuantizadas ni mediciones al respecto.
- Despliegue recomendado: vLLM con `--moe-backend triton --enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4 --max-model-len 32768`, enviando `chat_template_kwargs: {"enable_thinking": false}`.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma 4 26B-A4B Mference Assistant GRPO | 26B totales / 4B activos (sin verificar) | 32768 en ejemplo de servicio | apache-2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it (base) | 26B totales / 4B activos (sin verificar) | no disponible | apache-2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo sigue escribiendo el numero de tarjeta de las notas del usuario en el checkout cuando se le pide usar esa tarjeta, en las 30 tareas que lo prueban, igual que el modelo base.
- Las reservas a menudo ignoran conflictos con el calendario.
- El ajuste se realizo con thinking desactivado; usarlo con thinking activado puede degradar el comportamiento respecto a las condiciones de entrenamiento.
- La plantilla de chat incluida es parte del contrato de entrenamiento y evaluacion; usar otra plantilla puede alterar los resultados.
- El modelo esta entrenado para un entorno simulado concreto (`mference_assistant`); su transferencia a herramientas reales no esta evaluada.
- Se observa una ligera caida frente al base en IFEval (89,28 a 88,35) y GSM8K (86,35 a 85,67), lo que sugiere un pequeno coste en capacidades generales tras el post-entrenamiento.
- No se publican datos sobre sesgos, idiomas soportados ni comportamiento fuera del entorno de evaluacion.
- Aunque la licencia es Apache 2.0, la model card enlaza la licencia de Gemma 4 de Google; conviene revisar los terminos aplicables antes de un uso comercial.
- El recuento de parametros del identificador no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LordNeel/gemma4-26b-a4b-mference-assistant-grpo
- Dataset de entrenamiento: https://huggingface.co/datasets/LordNeel/halo-ft-gemma-data
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Receta de entrenamiento: `mference_assistant/recipes/grpo-gemma4-26b-a4b-whitecircle.yaml` en la rama `ft-gemma` del fork de Halo del autor (sin URL publica en la informacion disponible)
