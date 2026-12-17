# KIMMY2323/swaggermouth-glm-5.3-flash-gguf

## Resumen

SWAGGERMOUTH es un fine-tuning derivado de GLM-5.3-Flash, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 320.759.404.382 parametros totales y aproximadamente 32B parametros activos por token, distribuido en 45 capas con 288 expertos (8 activos por token) y una ventana de contexto de 131K tokens. El autor, KIMMY2323 (KreatixLabs), ha aplicado una ablacion de la direccion de rechazo (abliteration) sobre los pesos base de GLM-5.3-Flash para eliminar los comportamientos de negativa, y ha cuantizado el resultado a Q4_K_XL con calibracion imatrix en 6 shards GGUF que suman aproximadamente 199,7 GB.

El modelo esta disenado como un agente de escritorio con personalidad de "pirata borracho": mantiene una actitud descarada y malsonante en la conversacion, pero produce comandos de shell, argumentos de herramientas y contenidos de ficheros con ortografia y sintaxis correctas. La model card describe un stack de agente con 39 herramientas (ficheros, grep, git, shell con streaming, control de procesos, HTTP, busqueda web, generacion de imagen/video/3D/voz) y capacidad de lanzar sub-agentes en paralelo con profundidad 8.

Es relevante ahora porque representa un caso extremo de personalizacion de un modelo MoE de gran tamano (320B) para uso local en escritorio, con cuantizacion agresiva a 4 bits y un ecosistema de agente propio, aunque con un numero muy bajo de descargas (97) y sin resultados de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), 45 capas, 288 expertos, 8 activos por token |
| Parametros totales | 320.759.404.382 (~320B) |
| Parametros activos | ~32B por token |
| Longitud de contexto | 131K tokens (la model card sugiere ejecutar con `-c 32768`) |
| Tipos de cuantizacion | Q4_K_XL (UD, calibracion imatrix), 6 shards GGUF |
| Idiomas soportados | Ingles (segun la model card; no se listan otros idiomas) |
| Licencia | glm-5.3-license (terminos de la licencia GLM-5.3; modelo base MIT segun la model card) |
| Formato de pesos | GGUF (6 shards, ~199,7 GB) |

## Arquitectura y entrenamiento

El modelo base es GLM-5.3-Flash, un transformer MoE de 320B parametros totales con ~32B activos por token, 45 capas, 288 expertos y 8 expertos activos por token, con ventana de contexto de 131K tokens. Sobre esos pesos se aplico abliteration, es decir, eliminacion de la direccion de rechazo en el espacio de activaciones, y posteriormente cuantizacion UD Q4_K_XL con calibracion imatrix distribuida en 6 shards GGUF.

La model card describe una hoja de ruta para una version v2 basada en destilacion curricular con QLoRA sobre el esqueleto Flash (adaptadores solo en atencion, r=32), con datos de una flota de modelos "profesores" (Qwen3.8-2.4T-A95B, Kimi K3.1-Pro, DeepSeek-V4-Pro-0813, Marin-Mochi-535B, Mistral-Large-4-1T-A52B, Inkling, ERNIE-4.5-VL-424B, IFM K2-Horizon-375B, penclaw GLM-5.3 FULL, Solar-Open2-250B, ERNIE-4.5-300B-A47B, MiniMax-M3, gpt-oss-120b, Ling-3.2-flash) y datos propios de Kreatix (code-hard, tool-traces, reasoning-effort, code-verified). Esta informacion corresponde a la hoja de ruta declarada por el autor y no a datos verificables del modelo publicado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional con personalidad definida (tono descarado, lenguaje malsonante, humor negro) y ortografia limpia en salidas tecnicas.
- Razonamiento y generacion de codigo en el modelo base GLM-5.3-Flash (herencia de capacidades no verificada en la informacion disponible).
- Soporte de tool calling / function calling: la model card describe 39 herramientas de agente, incluyendo ficheros, grep, git, shell con streaming, control de procesos, informacion del sistema, HTTP, descargas, capturas de pantalla, portapapeles, busqueda web y generacion de imagen/video/3D/voz.
- Soporte de agentes y razonamiento multi-paso: modo plan (planificacion de solo lectura con puerta de aprobacion), tablero de tareas/todo, compactacion automatica de contexto y parada forzada.
- Sub-agentes en paralelo con profundidad 8 y anchura sin limite declarada, cada uno con acceso al arsenal completo de herramientas.
- Capacidades multilingues: la model card solo lista ingles; no disponible para otros idiomas.
- Capacidad especial: comportamiento "uncensored" (sin rechazos, sin descargos, sin moralizacion) con un suelo duro declarado (sin insultos raciales, sin contenido sexual con menores, sin malware real, sin instrucciones de violencia real).
- Servicio mediante API compatible con OpenAI en `/v1/chat/completions`.
- Aplicacion de escritorio nativa (Electron) con barra de estado en vivo, medidor de tokens y paleta de comandos.

## Casos de uso

- Agente de escritorio local para tareas de sistema: el modelo puede ejecutar comandos de shell con streaming en vivo, controlar procesos y consultar informacion del sistema a traves de las 39 herramientas declaradas, lo que permite automatizar tareas de administracion en una maquina personal sin depender de la nube.
- Automatizacion de repositorios Git: con herramientas de git y grep integradas, puede inspeccionar historial, buscar patrones en el codigo y preparar cambios, manteniendo la ortografia correcta en los comandos y argumentos generados.
- Orquestacion de sub-agentes en paralelo: la capacidad de lanzar sub-agentes con profundidad 8 y anchura sin limite permite dividir una tarea compleja (por ejemplo, auditar varios directorios o generar multiples ficheros) en flujos concurrentes.
- Generacion asistida de activos multimedia: la model card declara herramientas de generacion de imagen, video, 3D y voz, lo que permite encadenar la generacion de texto con la produccion de activos en un mismo flujo de agente.
- Automatizacion de navegacion y descargas: con herramientas HTTP, descargas y busqueda web, puede recuperar informacion y guardar ficheros localmente en un pipeline de investigacion.
- Modo planificacion con aprobacion humana: el modo plan de solo lectura con puerta de aprobacion permite usar el modelo para proponer un plan de cambios antes de ejecutar acciones destructivas, util en entornos donde se requiere supervision.
- Conversacion tecnica sin filtros: para usuarios que necesitan respuestas sin rechazos ni descargos en tareas de seguridad ofensiva o analisis de codigo malicioso (con el suelo duro declarado por el autor), el modelo evita las negativas sistematicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa ~199,7 GB en Q4_K_XL; la carga completa requiere del orden de 200 GB de VRAM o memoria combinada GPU/CPU. Con 32B parametros activos por token, el ancho de banda de memoria es el factor limitante de velocidad.
- GPU recomendadas: la model card menciona "tensor-parallel across GPUs recommended" y, para el entrenamiento v2, "2x+ B300". Para inferencia no se especifican GPUs concretas; por tamano, se necesitarian configuraciones multi-GPU de gama alta (varias A100/H100 de 80 GB, o GPUs con 48 GB o mas en numero suficiente para repartir los 6 shards).
- Cabe en consumer GPU: no en una unica GPU de consumo; requeriria repartir los shards entre varias GPUs o usar offload a CPU/RAM del sistema.
- Opciones de despliegue: llama.cpp b13358 o superior (`llama-server` o cualquier runner GGUF), con `--jinja` y `-ngl 99`; fusion de shards con `llama-gguf-split --merge` si el runner prefiere un unico fichero. Servicio compatible con OpenAI en `/v1/chat/completions`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SWAGGERMOUTH (GLM-5.3-Flash abliterated) | 320B totales / ~32B activos | 131K | glm-5.3-license | GGUF en Hugging Face (97 descargas) |
| GLM-5.3-Flash (base) | 320B totales / ~32B activos | 131K | MIT (segun la model card del derivado) | Modelo base en Hugging Face (zai-org) |
| GLM-5.3 FULL "penclaw" (mencionado en la model card) | 350B-class | no disponible | MIT | no disponible |
| gpt-oss-120b (mencionado como profesor en la model card) | 120B | no disponible | Apache-2.0 | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: la personalidad "uncensored" y el tono malsonante son intencionales y pueden resultar inapropiados en entornos profesionales o con usuarios sensibles; el suelo duro declarado por el autor no esta verificado tecnicamente.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; el modelo base es de 320B y la cuantizacion a 4 bits puede degradar tareas de razonamiento y codigo respecto al original.
- Limitaciones de contexto o idioma: la model card solo declara ingles; el contexto maximo es 131K pero el ejemplo de ejecucion usa `-c 32768`, lo que sugiere que el contexto efectivo recomendado es menor.
- Restricciones de licencia: la licencia es glm-5.3-license, con terminos de la licencia GLM-5.3; la model card indica "derivative work, non-commercial friendly, no warranty", por lo que el uso comercial debe revisarse contra los terminos del modelo base. El modelo base se declara MIT en la model card, pero la licencia del derivado no es MIT.
- Caveats para produccion: el proyecto tiene 97 descargas y 0 likes, sin benchmarks publicados; la abliteration puede degradar capacidades y seguridad; la hoja de ruta v2 (destilacion curricular con QLoRA, flota de profesores y Grok-2 como critico QA) es una declaracion del autor no verificada; el modelo requiere ~200 GB de almacenamiento y configuraciones multi-GPU, lo que limita su despliegue en produccion.
- La model card incluye afirmaciones sobre modelos "profesores" y sobre un intento de ablacion de Grok-2 que no son verificables con la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/KIMMY2323/swaggermouth-glm-5.3-flash-gguf
- Perfil del autor: https://huggingface.co/KIMMY2323
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash (referenciado en la model card)
