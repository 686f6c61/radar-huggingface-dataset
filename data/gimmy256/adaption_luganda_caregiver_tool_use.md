# gimmy256/adaption_luganda_caregiver_tool_use

## Resumen

`adaption_luganda_caregiver_tool_use` es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3.5-2B, un transformer denso de aproximadamente 2.000 millones de parametros. Lo desarrolla el usuario gimmy256 mediante la plataforma Adaption (AutoScientist), que automatiza el ajuste supervisado (SFT) sobre datasets de dominio. El adaptador esta pensado para mejorar el comportamiento del modelo base en tareas de asistencia a cuidadores con contexto de luganda, aunque la model card solo declara ingles como idioma soportado.

El problema que aborda es la especializacion de un modelo pequeno y generalista en un dominio concreto (atencion medica y cuidados) y en el uso de herramientas (tool use), sin necesidad de reentrenar el modelo completo. Al ser un adaptador de 0,1 GB sobre un base de 2B, el coste de despliegue es bajo y puede ejecutarse en hardware de consumo.

Es relevante ahora porque ilustra el flujo de trabajo de "adaption" sobre modelos pequenos: un pipeline automatizado de SFT con LoRA que produce artefactos ligeros y reutilizables. La informacion publicada es escasa: no hay detalles de arquitectura del base, ni benchmarks completos, ni especificaciones de contexto, por lo que muchos campos de esta ficha quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3.5-2B |
| Parametros totales | ~2B (base) + adaptador LoRA (r=32, alpha=64) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar de transformers) |
| Idiomas soportados | en (declarado); el nombre sugiere luganda pero no se declara oficialmente |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con SFT (supervised fine-tuning) en formato chat sobre el modelo base Qwen/Qwen3.5-2B. Los hiperparametros declarados son: LoRA con r=32, alpha=64, dropout 0,05, learning rate 4e-5, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01, max grad norm 2, 7 epocas y 5 evaluaciones. Los modulos entrenables son k_proj, up_proj, o_proj, q_proj, down_proj, v_proj y gate_proj, es decir, las proyecciones de atencion y del MLP. El entrenamiento usa `train_on_inputs=false`, por lo que solo se calcula la perdida sobre las respuestas del asistente.

El dataset de entrenamiento consta de 19.570 filas de datos adaptados, con una distribucion por dominio: medical (35%), cooking (13%), parenting-family (11%), language (11%), science (8%), writing-editing-communication (6%), code (4%), how-to (4%), math (2%), personal-growth (2%) y corporate-business (2%). No se especifica el numero de tokens, la composicion linguistica exacta ni si hubo etapas de RLHF o DPO. El nombre del adaptador sugiere un enfoque en "luganda caregiver tool use", pero la model card no documenta ni el dataset de luganda ni el esquema de herramientas.

## Capacidades

- Generacion de texto en ingles sobre el modelo base Qwen3.5-2B.
- Ajuste orientado a dominios de cuidados y salud (35% del dataset), con sesgo hacia terminologia medica.
- Uso de herramientas (tool use) segun el nombre del adaptador, aunque la model card no documenta el esquema ni ejemplos.
- Soporte de conversacion multi-turno en formato chat (el ejemplo de uso emplea `messages` con roles).
- Razonamiento basico y matematicas limitadas por el tamano del base (2B).
- Capacidades multilingues no confirmadas; solo se declara ingles.
- No se documentan modos de pensamiento (thinking), vision ni audio.

## Casos de uso

- Asistencia a cuidadores en ingles: el adaptador se entrena con un 35% de datos medicos, por lo que puede responder consultas sobre cuidados basicos, medicacion y seguimiento, siempre con supervision humana.
- Triaje conversacional de baja complejidad: gestion de conversaciones multi-turno para recoger sintomas y derivar a profesionales, aprovechando el formato chat del adaptador.
- Soporte a familias y parenting: el 11% del dataset cubre parenting-family, lo que permite respuestas sobre cuidado infantil y rutinas.
- Generacion de recetas y planificacion de comidas: el 13% de datos de cooking habilita respuestas culinarias y sustituciones de ingredientes.
- Educacion y explicaciones cientificas: el 8% de ciencia y el 11% de lenguaje permiten responder dudas divulgativas en ingles.
- Prototipado de agentes con tool calling: el adaptador puede integrarse en pipelines que requieran llamadas a funciones, aunque el esquema debe definirse externamente.
- Despliegue en hardware de consumo: al ser un adaptador de 0,1 GB sobre un base de 2B, es viable en portatiles con GPU modesta para demos y pruebas.

## Benchmarks y rendimiento

La unica metrica publicada es la win rate frente al modelo base en un conjunto de test retenido:

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 57% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4-5 GB en fp16 para el base de 2B; ~2-3 GB en cuantizacion de 4 bits; el adaptador anade ~0,1 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 para mayor throughput; A100/H100 no son necesarias para 2B.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en fp16 y en 4 GB o mas con cuantizacion.
- Opciones de despliegue: transformers + PEFT (merge_and_unload), llama.cpp/Ollama (tras convertir el modelo fusionado a GGUF), vLLM y TGI para servir el modelo fusionado.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| adaption_luganda_caregiver_tool_use | ~2B (base) + LoRA | no disponible | other | Hugging Face (adaptador) |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | no disponible | Hugging Face |
| Otros adaptadores LoRA sobre Qwen de 2B | ~2B + LoRA | depende del base | variable | Hugging Face |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card solo declara ingles; el nombre sugiere luganda pero no hay evidencia documentada de soporte real en ese idioma.
- Riesgo de alucinacion en dominios medicos: el 35% de datos medicos no garantiza precision clinica; requiere revision profesional.
- Licencia "other": es necesario consultar los terminos exactos antes de uso comercial; no se especifican restricciones.
- El adaptador no documenta el esquema de tool calling ni ejemplos de uso, lo que dificulta su integracion en produccion.
- El modelo base de 2B tiene capacidad limitada de razonamiento y matematicas; el adaptador no compensa esa limitacion.
- No hay benchmarks estandar publicados; la unica metrica es una win rate del 57% en el dominio general.
- El repositorio tiene 21 descargas y 0 likes, lo que indica poca validacion por parte de la comunidad.
- No se especifica la longitud de contexto del base ni del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/gimmy256/adaption_luganda_caregiver_tool_use
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Plataforma Adaption: https://adaptionlabs.ai
