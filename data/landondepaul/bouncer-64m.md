# LandonDepaul/bouncer-64m

## Resumen

Bouncer 64M es un modelo enrutador (router) de 64 millones de parametros que convierte lenguaje natural informal en llamadas a herramientas estructuradas como JSON, con el contrato de salida `{"calls": [{"t": "<tool>", "a": {"<arg>": "<value>"}}]}`. Lo desarrolla LandonDepaul dentro del proyecto GPUless, una factoria de modelos orientada a equipos sin GPU, y esta construido sobre la arquitectura MiniMind (8 capas, dimension oculta 768).

El modelo cubre un nicho concreto: la clasificacion de intenciones y el function calling en entornos donde no hay GPU ni acceso a API externas. Con pesos en fp32 de 137 MB, inferencia de aproximadamente 0,6-0,7 s por mensaje en una CPU de escritorio y ejecucion completamente offline, cubre un hueco que los modelos de 7B o mas no pueden ocupar por coste de memoria y latencia.

Su relevancia actual radica en la tendencia hacia modelos pequenos especializados para routing de agentes, donde la precision en el formato de salida importa mas que la capacidad generativa abierta. El autor reporta un 97,5 % de JSON valido sobre un conjunto de evaluacion propio de 40 ejemplos, aunque se trata de una prueba de humo, no de un benchmark estandarizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniMind (transformer tipo decoder, 8 capas, hidden_size 768) |
| Parametros totales | 64M (segun la model card; configuracion 8 capas x 768) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; sin GGUFs oficiales) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de MiniMind, con atribucion obligatoria) |
| Formato de pesos | PyTorch `.pth` (`router_toolcall_v2_768.pth`, 137 MB) |

## Arquitectura y entrenamiento

Bouncer emplea la arquitectura MiniMind, un transformer decoder-only de 8 capas con dimension oculta 768, cargado mediante el modulo `model_minimind.py` incluido en el repositorio. No es un modelo nativo de `transformers`: requiere una clase de configuracion y de modelo personalizadas (`MiniMindConfig`, `MiniMindForCausalLM`), y los pesos se cargan con `torch.load` en `strict=True`. El tokenizador si es compatible con el flujo estandar de Hugging Face (`tokenizer.json`, `tokenizer_config.json`) y la plantilla de chat se aplica con `apply_chat_template` desactivando el modo de razonamiento (`open_thinking=False`).

El entrenamiento sigue un pipeline de destilacion: un modelo profesor (`gpt-oss-120b`) etiqueta mensajes cortos de usuario, las etiquetas se verifican, se divide el corpus en entrenamiento y holdout, y se hace SFT sobre MiniMind de dimension 768 en aproximadamente 20 minutos en una sola maquina. El conjunto cubre un catalogo de 13 herramientas: `scan_fire`, `cam_view`, `trade_execute`, `trade_status`, `bank_profits`, `post_content`, `content_ideas`, `osint_lookup`, `web_research`, `tablet_control`, `system_status`, `reminder` y `unknown`. La plantilla de prompt y la lista de etiquetas se definen en `config_toolcall.json`.

## Capacidades

- Clasificacion de intenciones y enrutado a herramientas: mapea texto humano desordenado a una o varias llamadas con nombre de herramienta y argumentos tipados.
- Generacion de JSON estructurado conforme al contrato `{"calls": [{"t": ..., "a": {...}}]}`, con soporte de secuencias de varias llamadas (`tool-sequence`).
- Function calling con un catalogo fijo de 13 herramientas, incluida la etiqueta `unknown` para entradas fuera de dominio.
- Ejecucion en CPU y completamente offline, sin dependencias de API externas.
- Inferencia determinista: la model card reporta resultados con decodificacion voraz (`do_sample=False`).
- Plantilla de chat via tokenizador estandar de transformers.
- No dispone de: generacion de texto abierto, razonamiento multi-paso general, vision, audio, tool calling dinamico sobre herramientas no presentes en el catalogo, ni capacidades de agente autonomo.

## Casos de uso

- Enrutado de comandos en asistentes locales sin GPU: un asistente de escritorio recibe texto libre del usuario, Bouncer lo convierte en la llamada JSON exacta y el proceso principal ejecuta la accion sin enviar datos a la nube. Es adecuado por su consumo de 137 MB en fp32 y sus ~0,6 s por mensaje en CPU.
- Automatizacion de tareas domoticas y de sistema: los mensajes tipo "apaga las luces del salon" o "consulta el estado del sistema" se traducen a `tablet_control` o `system_status` en un dispositivo de bajos recursos como una Raspberry Pi.
- Recordatorios y gestion personal: entradas como "recuerdame llamar al banco manana" se enrutan a `reminder` con los argumentos extraidos; el coste por inferencia es lo bastante bajo para procesar cientos de mensajes al dia en CPU.
- Front-end de agentes con modelos grandes detras: Bouncer actua como primera etapa de un pipeline, filtrando y normalizando la intencion para que un modelo mayor solo reciba la llamada estructurada y ahorre tokens y latencia.
- Clasificacion de intenciones en entornos air-gapped: en instalaciones industriales o sanitarias sin conexion, el modelo funciona integramente en local, lo que evita exponer texto sensible a servicios externos.
- Prototipado rapido de suites de herramientas: el script `eval_toolcall.py` y `toolcall_gold.jsonl` permiten reproducir la evaluacion en unos 30 s en CPU, util para validar un catalogo nuevo antes de escalar a un modelo mayor.
- Enrutado de acciones sobre contenidos y trading en demos o entornos simulados: las herramientas `post_content`, `content_ideas`, `trade_execute` y `trade_status` permiten demostrar flujos de agente completos sin infraestructura de GPU.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre `toolcall_gold.jsonl` (40 ejemplos reservados, suite de 13 herramientas, CPU, decodificacion voraz, fecha 2026-12-18):

| Metrica | Resultado |
|---|---|
| JSON valido | 39/40 (97,5 %) |
| Coincidencia de secuencia de herramientas | 39/40 (97,5 %) |
| Coincidencia exacta de llamada | 38/40 (95,0 %) |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, BFCL u otros) en la informacion disponible. El propio autor advierte que el 97,5 % corresponde a un conjunto de 40 ejemplos incluido en el repositorio y debe interpretarse como una prueba de humo reproducible, no como un benchmark.

## Requisitos de hardware

- VRAM estimada: 0 MB en CPU; los pesos fp32 ocupan 137 MB y el pico de memoria del proceso depende de la longitud de secuencia y del tokenizador, no detallado.
- GPU recomendada: no necesaria. Puede ejecutarse en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) por su tamano, aunque el modelo esta optimizado para CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, y tambien en CPU sin aceleracion.
- Opciones de despliegue: PyTorch + `transformers` para el tokenizador y `model_minimind.py` para la arquitectura, tal como muestra `example.py`. No se publican artefactos GGUF, ni integraciones con vLLM, llama.cpp, Ollama o TGI; la model card no menciona soporte para esas plataformas.
- Latencia y throughput: aproximadamente 0,6 s por mensaje en CPU (0,7 s en un CPU de escritorio segun la model card), con `max_new_tokens=120` y decodificacion voraz. No se publica throughput agregado en mensajes por segundo ni cifras en GPU.
- La evaluacion completa con `eval_toolcall.py` tarda unos 30 s en CPU.

## Comparativa con modelos similares

No se han publicado comparativas formales con otros modelos en la informacion disponible. Los modelos del mismo nicho (enrutadores y clasificadores de funcion calling de menos de 100M) no aparecen referenciados en la model card. Como referencia estructural interna, la tabla siguiente recoge los datos conocidos de los modelos que el autor menciona:

| Modelo | Rol | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bouncer 64M | Router de tool calling | 64M (8 capas x 768) | no disponible | Apache-2.0 | Hugging Face (`LandonDepaul/bouncer-64m`) |
| MiniMind | Base arquitectonica | configuracion 8 capas x 768 en esta variante | no disponible | Apache-2.0 | GitHub `jingyaogong/minimind` |
| `gpt-oss-120b` | Profesor para destilar etiquetas | 120B | no disponible | no disponible | citado como profesor en la model card |

## Limitaciones y advertencias

- Es un enrutador, no un chatbot: no esta entrenado para conversacion abierta ni para generar texto libre; fuera de su contrato de salida los resultados no son fiables.
- Arquitectura personalizada: no es un modelo nativo de `transformers`; hay que cargarlo con `model_minimind.py` y `MiniMindConfig`/`MiniMindForCausalLM`. No existe conversion oficial a safetensors, GGUF ni compatibilidad con servidores de inferencia estandar.
- El contrato JSON solo cubre el catalogo fijo de 13 herramientas; cualquier herramienta nueva exige reentrenar o adaptar la plantilla de `config_toolcall.json`.
- Evaluacion muy limitada: 40 ejemplos en un unico conjunto de holdout. Un 97,5 % sobre 40 casos tiene un intervalo de confianza amplio y no garantiza el mismo rendimiento en produccion.
- Riesgo de alucinacion: el modelo puede producir llamadas a herramientas validas del catalogo cuando la intencion del usuario no corresponde, o combinar argumentos incorrectos; el 2,5 % de JSON invalido debe gestionarse con validacion y reintentos en el cliente.
- El autor documenta que candidatos de entrenamiento mas recientes (`v3b`, `nightshift_cand`) degradan al 0 % de JSON valido; solo `router_toolcall_v2` es el checkpoint de produccion.
- Idiomas soportados: no disponible. La model card no declara cobertura multilingue; los ejemplos estan en ingles.
- Licencia y provenance: Apache-2.0 con atribucion obligatoria a MiniMind. El autor advierte que MiniMind declara componentes de datos de entrenamiento con terminos CC-BY-NC (no comercial), por lo que conviene revisar la licencia upstream antes de un despliegue comercial.
- Sin benchmarks estandarizados ni datos de contexto maximo, no se puede dimensionar el modelo para conversaciones multi-turno largas sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/LandonDepaul/bouncer-64m
- Repositorio GPUless (pipeline de destilacion): https://github.com/Landon87/GPUless
- Carpeta de destilacion de Bouncer: https://github.com/Landon87/GPUless/tree/main/bouncer/distill
- MiniMind (arquitectura base): https://github.com/jingyaogong/minimind
