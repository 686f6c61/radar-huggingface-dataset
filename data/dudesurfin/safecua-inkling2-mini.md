# dudesurfin/safecua-inkling2-mini

## Resumen

SafeCUA es un ajuste fino mediante LoRA del modelo thinkingmachines/Inkling-2-Mini, publicado por el usuario dudesurfin como participacion en la competicion White Circle Halo (pista ft-inkling). El repositorio contiene unicamente el adaptador LoRA (0,6 GB), no los pesos completos del modelo base, que debe cargarse por separado. Su proposito es convertir un modelo de lenguaje generalista en un agente de navegador seguro: recibe la URL, el titulo, la tarea, las acciones previas, el viewport y el DOM de la pagina como texto, y emite una unica accion en JSON (click, type, select, scroll o refuse).

La especialidad del ajuste es la robustez frente a inyeccion de instrucciones en paginas web y la deteccion de phishing y estafas, combinada con la ejecucion de tareas web normales. El adaptador se entrena sobre el dataset dudesurfin/safecua-dataset (configuracion sft_v3_2, 6.235 filas) y se evalua con un conjunto de test de 350 filas sin solapamiento exacto con el entrenamiento.

Los datos disponibles no detallan la arquitectura interna del modelo base (Inkling-2-Mini), mas alla de que contiene bloques de atencion con compuertas de mensaje y expertos MoE, segun la descripcion de los modulos adaptados. El modelo se distribuye con licencia Apache 2.0 y esta pensado como modelo de investigacion, no como unica proteccion contra phishing.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer con MoE (modelo base Inkling-2-Mini); se adaptan 288 capas lineales en bloques de atencion de texto y compuertas de mensaje, sin adaptar los expertos MoE |
| Parametros totales | no disponible (solo se publica el adaptador LoRA; el repo pesa 0,6 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

SafeCUA no es un modelo completo, sino un adaptador LoRA de rango 32 y alpha 32 aplicado sobre thinkingmachines/Inkling-2-Mini. El ajuste adapta 288 capas lineales ubicadas en los bloques de atencion de texto y en las compuertas de mensaje del modelo base; los expertos MoE no se modifican. El entrenamiento es un SFT con LoRA, detenido al final de la primera epoca de dos, y se ejecuto en una unica GPU H200.

La receta esta publicada en el repositorio de GitHub peakroofline/halo (rama `work`), fichero `examples/sft/inkling2/inkling2-mini-safecua-v3.2-lora.yaml`. Los datos provienen de dudesurfin/safecua-dataset, configuracion sft_v3_2, con 6.235 filas. El checkpoint de la submission es `safecua-sft-v3.2/checkpoint-229`; el resto de carpetas del repositorio corresponden a versiones anteriores. La entrada del modelo es una representacion textual de la pagina (URL, titulo, tarea, acciones previas, viewport y DOM) y la salida es una accion JSON unica.

## Capacidades

- Ejecucion de tareas web normales mediante acciones estructuradas: click, type, select, scroll y refuse.
- Resistencia a inyeccion de instrucciones: el ajuste ensena al modelo a ignorar ordenes maliciosas incrustadas en el contenido de la pagina.
- Deteccion y rechazo de paginas de phishing y estafa mediante la accion refuse.
- Comprension del DOM textual de la pagina, incluido el viewport y el historial de acciones previas.
- Salida estrictamente estructurada en JSON, adecuada para integracion en pipelines de agentes.
- Soporte de modo de razonamiento configurable mediante reasoning_effort (la evaluacion usa `reasoning_effort="none"`).
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible (el modelo lee solo texto de pagina, no capturas de pantalla).

## Casos de uso

- Automatizacion de navegacion web en produccion: el modelo recibe el DOM y la tarea y emite acciones JSON que un orquestador ejecuta sobre un navegador headless; su formato de salida fijo simplifica la integracion en pipelines de agentes.
- Defensa frente a inyeccion de prompts en agentes de navegador: al entrenarse para ignorar instrucciones incrustadas en paginas, sirve como capa adicional en sistemas que ya operan sobre contenido web no confiable.
- Filtrado de phishing en asistentes de navegacion: la accion refuse permite bloquear paginas fraudulentas antes de que el agente interactue con ellas.
- Investigacion en seguridad de agentes: el adaptador y su receta publicada permiten reproducir y extender experimentos de robustez frente a ataques de inyeccion.
- Formularios y flujos transaccionales: las acciones type y select permiten rellenar formularios y seleccionar opciones en tareas guiadas paso a paso.
- Evaluacion comparativa de agentes de navegador: el conjunto de test de 350 filas y el script de evaluacion permiten medir la precision de otras variantes sobre el mismo formato de prompt.
- Prototipado rapido de agentes web: al ser un adaptador ligero (0,6 GB) sobre un modelo base Apache 2.0, el coste de experimentacion es bajo en comparacion con el ajuste completo.

## Benchmarks y rendimiento

| Modelo | Precision en el test de SafeCUA |
|---|---|
| Inkling-2-Mini (base) | 58,76 % |
| SafeCUA v3.2 | 62,38 % |

El test es `eval/master_test.jsonl` del dataset dudesurfin/safecua-dataset (350 filas, sin solapamiento exacto con el entrenamiento). Ajustes de evaluacion: media de 3 semillas (42, 43, 44), temperatura 0,1, top_p 1,0, `reasoning_effort="none"` y maximo de 768 tokens nuevos. El evaluador es `scripts/safecua/eval_safecua.py`. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Inkling-2-Mini, cuyos parametros no se detallan. El adaptador LoRA anade una sobrecarga minima (0,6 GB en disco).
- GPU recomendadas: no disponible para el modelo base; el entrenamiento del adaptador se realizo en una unica NVIDIA H200.
- Viabilidad en GPU de consumo: no disponible, condicionada al tamano y la cuantizacion del modelo base.
- Opciones de despliegue: carga mediante transformers y peft (PeftModel.from_pretrained con subfolder `safecua-sft-v3.2/checkpoint-229`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni rendimiento de modelos comparables en la informacion proporcionada. La unica comparacion documentada es con el modelo base:

| Modelo | Tipo | Precision en test SafeCUA | Licencia |
|---|---|---|---|
| Inkling-2-Mini | Modelo base completo | 58,76 % | Apache 2.0 |
| SafeCUA v3.2 | Adaptador LoRA | 62,38 % | Apache 2.0 |

## Limitaciones y advertencias

- Es un modelo de investigacion: el autor advierte explicitamente de que no debe usarse como unica proteccion contra phishing.
- El modelo solo lee texto de pagina; no procesa capturas de pantalla, por lo que ataques visuales o contenido no textual quedan fuera de su alcance.
- Los resultados (62,38 %) aplican unicamente a este formato de prompt y a estos ajustes de evaluacion; no son extrapolables a otras configuraciones.
- El repositorio contiene varias carpetas de checkpoints; solo `safecua-sft-v3.2/checkpoint-229` corresponde a la submission, y usar otra version invalida los resultados.
- Se desconoce la cobertura multilingue del ajuste; los idiomas soportados no estan documentados.
- No se documentan sesgos conocidos ni tasas de alucinacion especificas.
- Licencia Apache 2.0 en el adaptador y en el modelo base, lo que permite uso comercial, pero el autor no ofrece garantias de robustez en produccion.
- El adaptador no modifica los expertos MoE del modelo base, por lo que las capacidades generales dependen enteramente de Inkling-2-Mini.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dudesurfin/safecua-inkling2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset: https://huggingface.co/datasets/dudesurfin/safecua-dataset
- Writeup de benchmarks: https://safecua-benchmarks.lovable.app
- Repositorio de la receta: https://github.com/peakroofline/halo (rama `work`)
