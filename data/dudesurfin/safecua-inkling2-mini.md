# dudesurfin/safecua-inkling2-mini

## Resumen

SafeCUA es un adaptador LoRA de ajuste fino sobre el modelo base `thinkingmachines/Inkling-2-Mini` (Apache 2.0), desarrollado por el equipo formado por Gopi Krishna Pullatikurti y Ateeksh Sood como envio a la competicion White Circle Halo (pista ft-inkling). El adaptador ensena al modelo a ejecutar tareas web normales en un navegador (click, type, select, scroll) a la vez que ignora instrucciones inyectadas en el contenido de las paginas y rechaza paginas de phishing o estafa con la accion `refuse`.

El modelo resuelve un problema concreto de los agentes de navegador: la exposicion a prompt injection a traves del DOM de la pagina y la interaccion con sitios fraudulentos. La entrada es texto estructurado (URL, titulo, tarea, acciones previas, viewport y DOM de la pagina) y la salida es una unica accion JSON. El repositorio contiene solo el adaptador (0,6 GB), no los pesos completos, y debe cargarse sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atencion de texto y message gates; el adaptador LoRA modifica 288 capas lineales (los expertos MoE no se adaptan) |
| Parametros totales | no disponible (solo se publica el adaptador LoRA, 0,6 GB; los parametros del modelo base no se detallan) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA SFT de rango 32 y alpha 32 aplicado sobre 288 capas lineales de los bloques de atencion de texto y los message gates del modelo base Inkling-2-Mini. Los expertos MoE del modelo base no se adaptan. El ajuste se realizo sobre la configuracion `sft_v3_2` del dataset `dudesurfin/safecua-dataset`, con 6.235 filas, y corresponde al final de la epoca 1 de 2. El entrenamiento se ejecuto en una unica GPU H200 con la receta `examples/sft/inkling2/inkling2-mini-safecua-v3.2-lora.yaml` del repositorio `peakroofline/halo` (rama `work`).

La tarea de entrenamiento es de generacion de acciones de navegador en formato JSON a partir de una representacion textual del estado de la pagina. El ajuste ensena tres comportamientos: ejecucion de tareas web convencionales, resistencia a instrucciones embebidas en el DOM (prompt injection) y rechazo de paginas de phishing o estafa. El checkpoint de referencia es `safecua-sft-v3.2/checkpoint-229`; el resto de carpetas del repositorio son versiones anteriores y no forman parte del envio.

## Capacidades

- Generacion de acciones de navegador en JSON: `click`, `type`, `select`, `scroll` y `refuse`.
- Deteccion de prompt injection en el contenido de la pagina (instrucciones maliciosas embebidas en el DOM).
- Deteccion y rechazo de paginas de phishing y estafa.
- Razonamiento sobre el estado de la pagina a partir de URL, titulo, tarea, acciones previas, viewport y DOM en texto.
- Ejecucion de tareas web multi-paso mediante el historial de acciones previas.
- Soporte de modo de razonamiento configurable mediante `reasoning_effort` (el ajuste se evalua con `reasoning_effort="none"`).
- Capacidad multilingue: no disponible.

## Casos de uso

- Agentes de navegador automatizados: el modelo recibe el DOM en texto junto con la tarea y devuelve la siguiente accion JSON, lo que permite integrarlo en un bucle de control de un navegador headless para tareas como rellenar formularios o navegar menus.
- Proteccion frente a prompt injection en paginas web: al procesar el DOM como entrada no confiable, el ajuste reduce la probabilidad de que el agente ejecute instrucciones insertadas por terceros en el contenido de la pagina.
- Filtrado de phishing en asistentes web: la accion `refuse` permite detener la interaccion cuando la pagina presenta indicios de estafa, como paso previo a la ejecucion de acciones sensibles.
- Automatizacion de compras o tramites con verificacion de seguridad: el modelo puede completar el flujo normal y rechazar dominios o contenidos sospechosos antes de introducir datos.
- Evaluacion de robustez de agentes: el adaptador sirve como referencia para medir la resistencia a inyecciones en el DOM en pipelines de evaluacion propios, usando el formato de prompt documentado.
- Investigacion en seguridad de agentes: permite comparar el comportamiento del modelo base frente al ajustado en tareas de deteccion de phishing y prompt injection con el mismo conjunto de evaluacion.
- Clasificacion de acciones en entornos simulados: la salida JSON cerrada facilita el registro y la auditoria de decisiones del agente en entornos de prueba.

## Benchmarks y rendimiento

| Modelo | Precision headline en el test de SafeCUA |
|---|---|
| Inkling-2-Mini (base) | 58,76% |
| SafeCUA v3.2 | 62,38% |

Conjunto de test: `eval/master_test.jsonl` de `dudesurfin/safecua-dataset`, 350 filas sin solapamiento exacto con los datos de entrenamiento. Ajustes de evaluacion: media de 3 semillas (42, 43, 44), temperatura 0,1, top_p 1,0, `reasoning_effort="none"` y maximo de 768 tokens nuevos. El scorer es `scripts/safecua/eval_safecua.py`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador ocupa 0,6 GB, pero la VRAM total depende del modelo base Inkling-2-Mini, cuyos parametros no se detallan en la informacion disponible.
- GPU recomendadas: no disponible para inferencia; el entrenamiento se realizo en 1 x H200.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante `peft` y `transformers` (`PeftModel.from_pretrained` sobre el modelo base con `device_map="auto"`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en test SafeCUA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SafeCUA v3.2 (adaptador LoRA) | no disponible (adaptador de 0,6 GB) | no disponible | 62,38% | Apache 2.0 | Hugging Face (adaptador) |
| Inkling-2-Mini (base) | no disponible | no disponible | 58,76% | Apache 2.0 | Hugging Face |
| Otras alternativas de agentes de navegador | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no debe usarse como unica proteccion contra phishing.
- El modelo solo lee texto de la pagina; no procesa capturas de pantalla.
- Los resultados publicados aplican unicamente al formato de prompt y a los ajustes de evaluacion documentados.
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de tareas web.
- Riesgo de alucinacion en la seleccion de acciones: no se documentan tasas de error fuera del conjunto de test.
- Licencia Apache 2.0: permite uso comercial, pero el adaptador depende del modelo base, cuya licencia tambien es Apache 2.0.
- Es un adaptador LoRA: no es utilizable sin cargar previamente `thinkingmachines/Inkling-2-Mini`.
- Solo el checkpoint `safecua-sft-v3.2/checkpoint-229` corresponde al envio; otras carpetas del repositorio son versiones anteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dudesurfin/safecua-inkling2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset: https://huggingface.co/datasets/dudesurfin/safecua-dataset
- Writeup: https://safecua.lovable.app
- Repositorio de recetas: https://github.com/peakroofline/halo (rama `work`)
- Perfil del lider del equipo: https://github.com/peakroofline
