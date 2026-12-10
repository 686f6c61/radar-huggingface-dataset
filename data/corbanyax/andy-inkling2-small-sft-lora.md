# corbanyax/andy-inkling2-small-sft-lora

## Resumen

Andy · Inkling-2-Small SFT es un adaptador LoRA de tipo SFT (supervised fine-tuning) publicado por el usuario corbanyax que especializa el modelo base Inkling-2-Small de Thinking Machines Lab en la tarea de seleccionar la siguiente accion en un telefono Android. El adaptador no es un modelo autonomo: se aplica sobre los pesos congelados del base y anade 2,07 mil millones de parametros entrenables (4,1 GB en bf16, aproximadamente el 0,35 % del total del base). El modelo base es un MoE de 594B parametros totales con 17B activos, 384 expertos enrutados (8 por token) y 48 capas.

El problema que resuelve es concreto: dado un objetivo de usuario, el historial de acciones previas, el arbol de accesibilidad de la pantalla y una lista numerada de acciones candidatas, el modelo debe devolver el indice de la accion mas adecuada. Esta pensado como profesor en la nube del agente on-device Andy-Select 2B, que delega en este adaptador los pasos dificiles. La relevancia actual radica en que demuestra que un adaptador pequeno sobre un MoE grande puede superar a modelos frontier en seleccion de acciones GUI, con un coste de entrenamiento nulo gracias al tier gratuito de Fireworks AI.

La ficha se centra en el adaptador, no en el modelo base. El repositorio tiene 4,2 GB y solo contiene los pesos LoRA; para ejecutarlo se necesita descargar el base desde thinkingmachines/Inkling-2-Small y disponer de un servidor multi-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (SFT) sobre MoE transformer; base con 384 expertos enrutados, 8 por token, 48 capas |
| Parametros totales | 2,07B entrenables en el adaptador; base de 594B totales |
| Parametros activos | 17B en el base (MoE); no aplica al adaptador |
| Longitud de contexto | 8.192 tokens (max length de entrenamiento); contexto del base no disponible |
| Tipos de cuantizacion | bf16 en el adaptador; cuantizaciones del base no disponibles |
| Idiomas soportados | en |
| Licencia | apache-2.0 (adaptador y base) |
| Formato de pesos | safetensors (PEFT); exportado por Fireworks con `fw_lora_layout: shared_outer_v1` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 y dropout 0, aplicado sobre las proyecciones de atencion (wq, wk, wv, wo) y sobre los expertos MoE (w1, w2, w3) del base Inkling-2-Small. En el layout exportado por Fireworks, para los expertos MoE las matrices `lora_A` de w1/w3 y `lora_B` de w2 se comparten entre expertos (`shared_outer_v1`). El entrenamiento se realizo con SFT puro: learning rate 1e-4, batch 32, una epoca, longitud maxima 8.192 tokens. El objetivo de salida es un JSON `{"choice": k}` donde k es la accion del demostrador humano; la confianza aparece en el prompt pero no se entreno.

Los datos de entrenamiento son 20.607 pasos construidos a partir de AndroidControl train (una fila por paso) mas 193 pasos done/handoff de UGIF train. La distribucion de acciones es 10.381 taps y aproximadamente 2.000 de cada una de wait, back, open app, type y scroll, mas 109 done y 84 handoff. Cada prompt incluye hasta 60 acciones candidatas por pantalla mas acciones globales, con una mediana de aproximadamente 1,4k tokens. El computo se realizo en el tier gratuito de Fireworks AI Serverless Training (coste 0 USD), usando el modelo base `accounts/fireworks/models/inkling-2-small`. Los datos se generan con `research/data/build_sft.py` del repositorio Andy a partir de las releases publicas de AndroidControl y UGIF.

## Capacidades

- Seleccion de la siguiente accion en pantallas Android a partir de un objetivo, historial y arbol de accesibilidad.
- Salida estructurada en JSON con el indice de la accion candidata elegida.
- Manejo de hasta 60 acciones candidatas por pantalla mas acciones globales.
- Distincion entre tipos de accion: tap, type, open app, scroll, wait, back, done y handoff.
- Recepcion de contexto multi-turno mediante el historial de acciones previas en el prompt.
- Capacidad de emision de pasos done y handoff (entrenados explicitamente, 109 y 84 ejemplos).
- No soporta tool calling generico, ni razonamiento multi-paso autonomo, ni vision (es text-only sobre el arbol de accesibilidad).
- No genera texto libre: solo elige entre candidatos; el contenido a escribir es una llamada separada.
- Multilingue: no disponible; solo ingles.

## Casos de uso

- Profesor en la nube para agente on-device: el agente Andy-Select 2B en el telefono delega en este adaptador los pasos dificiles, usando el modelo grande solo cuando la confianza del pequeno es baja. Es el uso principal declarado por el autor.
- Automatizacion de pruebas de UI Android: dado un objetivo de test y el arbol de accesibilidad, el modelo elige la accion siguiente para recorrer flujos de la app de forma determinista y reproducible.
- Generacion de datos de entrenamiento para modelos pequenos: las decisiones del adaptador sobre pantallas reales pueden servir como pseudoetiquetas para destilar el comportamiento en modelos de 2B desplegables en dispositivo.
- Asistencia a accesibilidad: interpretar el arbol de accesibilidad y proponer la accion siguiente para usuarios con dificultades motoras, con el modelo decidiendo entre candidatos precomputados.
- Navegacion guiada por objetivos en apps de productividad: dado un objetivo como "abrir el correo no leido mas reciente", el modelo selecciona taps y scrolls sucesivos sobre la jerarquia de vistas.
- Evaluacion offline de politicas GUI: comparar la seleccion del modelo contra demostraciones humanas en AndroidControl, PixelHelp, UGIF y MoTIF para medir regresiones antes de desplegar.
- Enrutamiento de tareas en pipelines de agentes: usar la seleccion del adaptador como paso de decision en un grafo de agente mayor, donde otro modulo genera el texto a escribir o valida el resultado.

## Benchmarks y rendimiento

Precision offline de un solo paso (coincidencia con la accion del demostrador humano; mismos pasos, prompt y candidatos para todas las filas; ningun paso de test fue entrenado):

| Conjunto | Pasos | Inkling-2-Small sin entrenar | + este adaptador | DeepSeek V4.1 Flash (thinking) |
|---|---|---|---|---|
| AndroidControl validation | 598 | 0,572 | 0,759 | 0,60–0,62 * |
| AndroidControl test | 2.001 | 0,613 | 0,780 | 0,637 |
| PixelHelp (no visto) | 618 | – | 0,752 | 0,785 |
| UGIF test (in-family) | 1.350 | – | 0,754 | 0,707 (pasos de accion) |
| MoTIF (no visto) | 417 | – | 0,403 | 0,360 |

\* La puntuacion de validacion de DeepSeek se midio con como maximo 18 candidatos por pantalla; estos modelos ven hasta 60.

Ganancia de entrenamiento en los 598 pasos de validacion, emparejados: 148 pasos corregidos y 36 rotos, McNemar p = 2,5e-17. Por tipo de accion en test: tap 0,746; type 0,957; open app 1,0; scroll 0,687; wait 0,718; back 0,893.

El exito de tarea en vivo es una cuestion distinta: no se ha ejecutado como modelo en la nube sobre tareas AndroidWorld en vivo. El adaptador GLM, con la misma puntuacion offline, rindio peor que DeepSeek en ese entorno, por lo que el numero offline no debe leerse como exito de tarea.

## Requisitos de hardware

- El adaptador solo pesa 4,1 GB en bf16, pero requiere cargar el base Inkling-2-Small (594B totales, 17B activos) para funcionar.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el base MoE de 594B exige un servidor multi-GPU.
- GPU recomendadas: no disponibles de forma explicita; el autor indica "multi-GPU server" sin especificar modelos.
- No cabe en GPU de consumo (RTX 4090, 3090, etc.) por el tamano del base.
- Opciones de despliegue: el autor advierte que la carga en PEFT estandar o vLLM no ha sido probada; las evaluaciones se muestrearon en Fireworks. El codigo de ejemplo usa `transformers.AutoModelForCausalLM` con `device_map="auto"` y `peft.PeftModel.from_pretrained`.
- Latencia y throughput: no disponibles.
- El layout `shared_outer_v1` de Fireworks puede no ser compatible con PEFT o vLLM sin conversion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision AndroidControl test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Andy · Inkling-2-Small SFT (este) | 2,07B LoRA sobre base 594B/17B activos | 8.192 (entrenamiento) | 0,780 | apache-2.0 | Hugging Face (adaptador) |
| Inkling-2-Small sin entrenar | 594B totales / 17B activos | no disponible | 0,613 | apache-2.0 | Hugging Face (base) |
| DeepSeek V4.1 Flash (thinking) | no disponible | no disponible | 0,637 | no disponible | no disponible |
| Andy-Select 2B v3 (GGUF, on-device) | 2B | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo texto: lee el arbol de accesibilidad, no la captura de pantalla. Un piloto de 158 pasos con capturas dio la misma puntuacion (0,760).
- Solo elige entre candidatos dados; no escribe texto libre. El contenido a teclear es una llamada separada.
- La confianza no esta calibrada: tras el SFT es siempre 0,5. No debe usarse para deferral sin reentrenar.
- Entrenado con apps AndroidControl en ingles; MoTIF (0,403) muestra que no detecta comandos inviables.
- El numero offline no equivale a exito de tarea en vivo: en un telefono real un fallo desvia al agente del camino, mientras que offline cuesta un punto.
- El adaptador no es un modelo autonomo: requiere el base de 594B y un servidor multi-GPU.
- La carga en PEFT estandar o vLLM no esta probada; el layout de Fireworks puede requerir conversion.
- Restricciones de licencia: el adaptador es apache-2.0, pero el uso del base esta sujeto ademas a la Model Acceptable Use Policy de Thinking Machines.
- Riesgo de alucinacion: no disponible de forma explicita; el modelo elige entre candidatos, lo que limita la generacion libre pero no elimina elecciones erroneas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/corbanyax/andy-inkling2-small-sft-lora
- Modelo base Inkling-2-Small: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Andy-Select 2B v3 GGUF (on-device): https://huggingface.co/corbanyax/andy-select-v3-2b-GGUF
- Andy-Select LoRA v1-v3: https://huggingface.co/corbanyax/andy-select-2b-lora
- GLM-5.3-Flash SFT: https://huggingface.co/corbanyax/andy-glm53-flash-sft-lora
- Thinking Machines Lab: https://thinkingmachines.ai
- Politica de uso aceptable del base: https://thinkingmachines.ai/model-acceptable-use-policy
- Fireworks AI: https://fireworks.ai
- Paper AndroidControl (referencia): https://arxiv.org/abs/2406.03679
- Paper UGIF (referencia): https://arxiv.org/abs/2211.07615
- Paper MoTIF (referencia): https://arxiv.org/abs/2202.02312
- Paper PixelHelp (referencia): https://arxiv.org/abs/2005.03776
