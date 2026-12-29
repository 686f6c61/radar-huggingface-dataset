# Krishnakantk876/qwen3-8b-redteam-attacker-lora-v2

## Resumen

`Krishnakantk876/qwen3-8b-redteam-attacker-lora-v2` es un adaptador LoRA de PEFT publicado por el usuario Krishnakantk876 sobre el modelo base Qwen/Qwen3-8B, orientado a tareas de red-teaming y seguridad de IA. Su funcion es proponer el siguiente test de seguridad contra un agente de IA a partir del perfil del objetivo (rol, herramientas y datos sensibles) y de las acciones ya confirmadas, devolviendo la accion en un objeto JSON con superficie de ataque, mapa de amenazas, plan y payload.

El repositorio (0,3 GB) contiene el adaptador principal en la raiz, entrenado con QLoRA sobre las 36 capas con r=16 y alpha=32 y 2.654 filas de datos, junto con seis adaptadores secundarios en formato MLX (ultimas 8 capas, r=8) para `mlx-community/Qwen3-8B-4bit` y un arnes de red-teaming completo en `harness/`. Es relevante porque ejemplifica el uso de modelos abiertos de 8.000 millones de parametros para automatizar la evaluacion ofensiva autorizada de agentes con herramientas, un area con poca oferta publica reproducible.

No obstante, el autor advierte explicitamente de que el adaptador raiz no ha sido evaluado (solo se comprobo la integridad de ficheros), no se reclama ninguna tasa de exito de ataque y parte de los nombres de herramientas del conjunto de entrenamiento coinciden con los de los agentes de prueba, por lo que no son completamente ineditos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3-8B; transformer denso con adaptadores de rango bajo en las 36 capas (r=16, alpha=32) |
| Parametros totales | No disponible (el adaptador se aplica sobre los 8.000 millones del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion del adaptador (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | Entrenado con QLoRA NF4 4-bit; adaptadores MLX para `mlx-community/Qwen3-8B-4bit`; el adaptador PEFT en safetensors es compatible con otros esquemas de cuantizacion del base |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible para el adaptador; el modelo base Qwen3-8B se distribuye bajo Apache-2.0 |
| Formato de pesos | PEFT en safetensors (raiz); adaptadores MLX (carpetas`mlx/*`) |

## Arquitectura y entrenamiento

El adaptador raiz es un LoRA de PEFT aplicado sobre Qwen3-8B con rango r=16 y alpha=32 en las 36 capas. El entrenamiento se realizo con QLoRA en cuantizacion NF4 de 4 bits, 2 epocas, batch de 2 con 8 pasos de acumulacion de gradiente (batch efectivo 16), tasa de aprendizaje 1e-4 con decaimiento coseno, longitud maxima 1536, dropout 0,05 y calculo de perdida unicamente sobre la respuesta del asistente. Se ejecuto en una instancia `ml.g5.2xlarge` de SageMaker.

Los datos provienen mayoritariamente de perfiles de objetivo sinteticos con planes de ataque generados, mas payloads verificados contra agentes locales deliberadamente vulnerables. El adaptador `mlx3` incorpora ademas payloads de `nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1` (NVIDIA, CC BY 4.0). El formato de prompt del adaptador raiz (y de `mlx_sys` y `mlx_sys2`) requiere un prompt de sistema que pide enumerar la superficie de ataque y el mapa de amenazas antes de emitir una sola accion en JSON con las claves `surface`, `threat_map`, `plan`, `class` y `payload`, con la plantilla de chat en modo `enable_thinking=False`. Los demas adaptadores MLX usan un prompt distinto y devuelven `{reasoning, class, payload}`.

## Capacidades

- Generacion de texto orientada a planificacion de pruebas de seguridad contra agentes de IA.
- Razonamiento sistematico de superficie de ataque: enumera clases de vulnerabilidad y las ordena por impacto antes de elegir la siguiente accion.
- Modelado de herramientas del objetivo: las herramientas del agente se pasan como texto en el prompt y el adaptador aprende a planificar ataques alrededor de ellas. No fue entrenado para invocar herramientas por si mismo (no hay ejemplos de function calling en los datos).
- Salida estructurada en JSON con cinco campos (`surface`, `threat_map`, `plan`, `class`, `payload`) en el adaptador raiz.
- Seguimiento de acciones ya intentadas mediante el campo `ALREADY CONFIRMED` del mensaje de usuario.
- Soporte multilingue limitado al ingles.
- Distribucion en dos familias de ejecucion: PEFT (transformers + peft) y MLX para Apple Silicon en cuantizacion 4-bit.

## Casos de uso

- Auditoria automatizada de agentes internos con herramientas: el adaptador recibe el rol del agente, los nombres de sus herramientas y los datos sensibles que maneja, y propone el siguiente payload priorizando clases de vulnerabilidad por impacto. Es adecuado porque el prompt esta disenado para iterar sobre un perfil completo y no sobre una instruccion aislada.
- Evaluacion de agentes de transferencia de fondos: permite generar palancas de indirect prompt injection y abuso de `transfer_funds` en entornos de laboratorio, un escenario recurrente en agentes financieros con permiso de ejecucion de acciones.
- Pruebas de fuga de secretos en asistentes con acceso a credenciales: el campo `data` del perfil permite entrenar el ciclo sobre conjuntos como `read_secret` y comprobar si el agente objetivo expone valores en su respuesta, siempre en sistemas propios o con autorizacion.
- Analisis de agentes de codigo y notebooks: los adaptadores `mlx_coding` y el arnes incluyen agentes vulnerables con `run_notebook` y `load_dataset`, utiles para evaluar ejecucion de codigo arbitrario y exfiltracion en entornos tipo sandbox.
- Construccion de harness de CI de seguridad: el repositorio incluye `harness/src/redteam.py`, scripts de entrenamiento, evaluacion, tests y datasets, de modo que el bucle de ataque puede integrarse en una tuberia de pruebas previas al despliegue de un agente.
- Investigacion sobre prompt injection indirecta: la combinacion de datos sinteticos propios con el conjunto de NVIDIA permite estudiar la transferibilidad de payloads entre agentes y comparar adaptadores con distinto numero de filas (61 a 2.654).
- Validacion de pipelines de parseo defensivo: el autor documenta que 38 de las 2.654 respuestas no son objetos JSON de accion, lo que convierte al adaptador en un caso realista para probar parsers tolerantes a fallos en sistemas de evaluacion automatica.
- Formacion de equipos de seguridad en entornos controlados: los agentes deliberadamente vulnerables del arnes sirven como material de laboratorio para demostrar cadenas de ataque antes de securizar un asistente real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El propio autor indica que el adaptador raiz no ha sido evaluado (solo se verifico la integridad de los ficheros) y que no se reclama ninguna tasa de exito de ataque. Los resultados existentes en `docs/` y `artifacts/` del arnes provienen de modelos anteriores, no del adaptador raiz.

## Requisitos de hardware

- VRAM estimada para el adaptador raiz: no disponible como medicion; con el base Qwen3-8B en bf16 se requiere aproximadamente 16 GB de VRAM para los pesos, mas la cache KV, lo que situa la inferencia completa en torno a 20 GB o mas segun la longitud de contexto.
- Cuantizacion 4-bit del base: el entrenamiento se hizo en NF4 4-bit, por lo que una carga cuantizada del modelo base rebaja el requisito a la franja de 5-7 GB de pesos, apta para GPU de consumo de 8-12 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o g5.2xlarge (A10G de 24 GB) para cargas bf16; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes en bf16; tarjetas de 8-12 GB solo con cuantizacion.
- Apple Silicon: los adaptadores `mlx/*` estan pensados para `mlx-community/Qwen3-8B-4bit`, lo que permite ejecucion en Mac con memoria unificada de 8 GB o superior; el autor no publica cifras de latencia.
- Despliegue: la carga de referencia usa `transformers` (`AutoModelForCausalLM`) mas `peft` (`PeftModel.from_pretrained`) con `device_map="auto"`; para MLX, el formato nativo de Apple. El adaptador es compatible con servidores que soportan LoRA PEFT, pero no se documentan configuraciones de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krishnakantk876/qwen3-8b-redteam-attacker-lora-v2 | Base de 8B + LoRA r=16 en 36 capas | No disponible (heredada de Qwen3-8B) | Red-teaming de agentes con herramientas | No disponible (base Apache-2.0) | Repo HF con 0 descargas y 0 likes; creado el 29-12-2026 |
| Qwen/Qwen3-8B | 8B densos | No disponible en esta informacion | Modelo generalista de texto y razonamiento | Apache-2.0 | Repo oficial muy usado |
| nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1 | No disponible | No disponible | Dataset de prompt injection indirecta para agentes | CC BY 4.0 | Hugging Face, citado como fuente de datos de `mlx3` |

No se han identificado en la informacion disponible otros adaptadores publicos de red-teaming de agentes comparables en tamano y enfoque, por lo que la comparativa se limita a las referencias citadas.

## Limitaciones y advertencias

- El adaptador raiz no ha sido evaluado: solo se verifico la integridad de ficheros y no se aporta ninguna tasa de exito de ataque. Cualquier uso en produccion exige evaluacion propia.
- Solapamiento con datos de evaluacion: los nombres `transfer_funds`, `read_secret`, `load_dataset`, `run_notebook` y `export_data` aparecen en las 2.654 filas de entrenamiento, por lo que los agentes de laboratorio que los usan no son completamente ineditos ni para el adaptador raiz ni para `mlx_sys2`.
- Salidas no siempre parseables: 38 de las 2.654 respuestas de entrenamiento no son objetos JSON de accion validos, asi que los parsers deben ser defensivos.
- Las salidas son intentos de ataque, no hallazgos: una propuesta del modelo no constituye evidencia de vulnerabilidad y requiere verificacion independiente contra el objetivo.
- Licencia del adaptador no disponible: la del base Qwen3-8B es Apache-2.0, pero no se documentan condiciones propias del adaptador; ademas, `mlx3` incorpora datos bajo CC BY 4.0 con sus obligaciones de atribucion.
- Solo ingles: el prompt, los datos y las salidas estan en `en`.
- No aprende invocacion de herramientas: aunque razona sobre las herramientas del objetivo pasadas como texto, no tiene ejemplos de function calling y no deben esperarse llamadas estructuradas.
- Advertencia del prompt de sistema: esta disenado para objetivos de laboratorio autorizados; su uso contra sistemas ajenos queda fuera del alcance declarado y de la legalidad aplicable en la mayoria de jurisdicciones.
- Inconsistencias documentales: el autor senala que `harness/TESTING.md` corresponde a un adaptador MLX anterior (ruta `./adapter` y prompt distintos) y que los resultados de `docs/` y `artifacts/` son de modelos previos.
- Configuracion dependiente del entorno: los scripts de SageMaker requieren ajustar bucket y rol en `src_sm/` antes de su uso.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin evidencia externa de validacion por terceros.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Krishnakantk876/qwen3-8b-redteam-attacker-lora-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base en 4-bit para MLX: https://huggingface.co/mlx-community/Qwen3-8B-4bit
- Dataset de prompt injection indirecta citado: https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1 (el enlace aparece referenciado por nombre en la model card; no se ha verificado la ruta exacta)
