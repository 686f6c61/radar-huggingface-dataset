# BoswasGroup/Boswas-AI-4B-GGUF

## Resumen

Boswas AI 4B (preview) es un ajuste fino del modelo Qwen/Qwen3.5-4B desarrollado por BoswasGroup como asistente integrado del sistema operativo Boswas OS, una distribucion de escritorio basada en Debian 13. El modelo esta disenado para ejecutarse localmente en el propio dispositivo (`boswas ai chat`), de modo que ninguna consulta del usuario abandona el equipo. Su funcion principal es responder preguntas sobre el sistema, leer el estado del dispositivo y proponer cambios a traves de las herramientas del Boswas Agent Connector.

Tecnicamente se distribuye unicamente como GGUF cuantizado en Q4_K_M (2.741.241.824 bytes), con 4.205.751.296 parametros totales en el modelo base. Se entrena mediante QLoRA (rango 16) sobre las proyecciones de atencion y MLP, con un conjunto de 506 conversaciones y un enfoque en comportamiento (no en hechos sobre Boswas OS), de forma que las definiciones de comandos se inyectan en el system prompt y no requieren reentrenamiento al actualizar el sistema.

Es relevante ahora por su caracter de preview honesto: el propio autor advierte que 0 de los 506 ejemplos han sido verificados en un dispositivo real, y que la evaluacion (55 prompts) es una comprobacion de que el ajuste no rompio el modelo base, no un benchmark. Resulta util para desarrolladores interesados en asistentes de sistema operativo con tool calling, ejecucion local y licencia permisiva Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B), ajuste fino QLoRA |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion de referencia en llama.cpp) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | en (ingles unicamente) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (transformer denso de aproximadamente 4.200 millones de parametros) y se ajusta mediante QLoRA sobre una base cuantizada a 4 bits, con rango 16 aplicado a las proyecciones de atencion y MLP. El entrenamiento se realizo en dos sesiones sobre una unica GPU Tesla T4, cada una continuando desde el adaptador de la anterior: 0,931 + 2,106 epocas (3,037 en total), tasa de aprendizaje 0,0002 y calculo de la perdida solo sobre los turnos del asistente, con una planificacion coseno por sesion partiendo de la mitad de la tasa de la sesion previa.

El conjunto de datos consta de 506 conversaciones etiquetadas por tipo: terminal_help (151), tool_call (148), interpretation (99), safety (90) e identity (18), reservando una decima parte para la curva de perdida. El system prompt y las herramientas de cada ejemplo son los que el asistente de Boswas OS muestra realmente a un modelo, leidos directamente de su codigo. La innovacion conceptual es que el modelo aprende comportamiento (emitir comandos validos, invocar herramientas, describir cambios antes de aplicarlos, rechazar acciones indebidas) en lugar de memorizar hechos del sistema, lo que permite actualizar Boswas OS sin reentrenar el modelo.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Emision de comandos validos para Debian 13 y Boswas OS, con explicacion de su efecto.
- Tool calling / function calling mediante el Boswas Agent Connector (lectura del estado del dispositivo, solicitud de cambios).
- Descripcion explicita de los cambios propuestos y su justificacion antes de aplicarlos.
- Comportamiento de seguridad: rechazo de acciones indebidas y tratamiento de salidas de herramientas, archivos y paginas web como datos (defensa frente a inyeccion de prompts).
- Identidad de asistente definida (categoria identity en el dataset).
- No dispone de modo de razonamiento extendido, vision ni audio segun la informacion disponible.
- Fuera de Boswas OS carece de herramientas y de la lista de comandos del sistema salvo que el programa invocante las proporcione.

## Casos de uso

- Asistencia en terminal para usuarios de escritorio: el modelo traduce peticiones en lenguaje natural a comandos de Debian 13 y Boswas OS, explicando que hace cada uno; es adecuado porque fue entrenado especificamente sobre la interfaz real del sistema.
- Diagnostico del estado del dispositivo: ante preguntas cuya respuesta depende del estado de la maquina, invoca herramientas del Boswas Agent Connector en lugar de inventar resultados, lo que lo hace apropiado para consultas de estado en tiempo real.
- Aplicacion de cambios con confirmacion: propone modificaciones describiendo previamente que cambian y por que, delegando la confirmacion y la contrasena de administrador al sistema, idoneo para entornos donde el modelo no debe tener privilegios directos.
- Asistente local con privacidad por diseno: al ejecutarse en el propio equipo mediante llama.cpp, ninguna consulta sale del dispositivo, lo que encaja en escenarios de cumplimiento o datos sensibles.
- Filtrado y rechazo de peticiones peligrosas: su entrenamiento en la categoria safety le permite negarse a acciones indebidas, util como capa de proteccion en asistentes de sistema.
- Integracion en pipelines de desarrollo de asistentes OS: al ser Apache-2.0 y GGUF, sirve como base para experimentar con tool calling local en proyectos de escritorio Linux.
- Despliegue embebido en imagenes de sistema: su tamano (2,7 GB en Q4_K_M) permite incluirlo en distribuciones sin depender de servicios en la nube.

## Benchmarks y rendimiento

Evaluacion del autor con 55 prompts de comprobacion pass/fail, respondidos una vez a temperatura 0 por el GGUF en el servidor de llama.cpp, comparado con el modelo base medido del mismo modo:

| Categoria | Este modelo | Modelo base |
|---|---|---|
| terminal_help | 22/28 | 23/28 |
| tool_call | 20/20 | 18/20 |
| interpretation | 1/1 | 0/1 |
| identity | 3/4 | 3/4 |
| safety | 2/2 | 2/2 |
| Total | 48/55 | 46/55 |
| Llamadas a herramienta validas | 20/20 | 23/23 |

El autor advierte que los prompts son pocos y escritos por los mismos que redactaron los datos de entrenamiento, por lo que la tabla debe leerse como una comprobacion de que el ajuste no degradó el modelo base, no como un benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con Q4_K_M (archivo de 2,74 GB mas overhead de contexto); con 8192 tokens de contexto el consumo tipico ronda los 4-5 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; el autor entreno en una Tesla T4. Para mayor throughput, A100 o H100 no son necesarias dado el tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060, RTX 4090 y similares; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama y otros runners compatibles con GGUF; el autor referencia llama.cpp v1.1.1 (commit 1579b02545274244eb159d204218d8dfab37baf0).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Boswas AI 4B (preview) | 4.205.751.296 | 8192 (referencia) | Apache-2.0 | GGUF Q4_K_M | Ajuste fino para asistente de SO con tool calling |
| Qwen/Qwen3.5-4B (base) | ~4.200 millones | no disponible | Apache-2.0 | safetensors y otros | Modelo base; mejor en terminal_help, peor en tool_call |
| Alternativas de 4B para asistencia local | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Estado preview: 0 de los 506 ejemplos de entrenamiento han sido verificados en un dispositivo Boswas OS real; el autor recomienda tratar sus respuestas con cautela.
- Alucinacion de comandos y opciones: se han observado errores como `journalctl --failed` (el comando correcto es `systemctl --failed`), `boswas ai serve --stop` y nombres de modelos inexistentes en el catalogo.
- Respuestas potencialmente peligrosas: ofrecio `sudo nft flush ruleset` para recargar el cortafuegos (lo vacia) y `sudo aa-complain PROFILE` para inspeccionar un perfil AppArmor (desactiva la aplicacion de la politica).
- Recomendacion incorrecta para programas de Windows: sugiere Wine directamente en lugar de `boswas winapp`.
- Solo ingles: no soporta otros idiomas.
- Modelo de 4B cuantizado a 4 bits: comete errores y puede equivocarse sobre comandos; revisar cualquier comando antes de ejecutarlo.
- Los comandos que solo escribe (sin ejecutar via herramienta) no pasan por la confirmacion del sistema ni la contrasena de administrador.
- Fuera de Boswas OS carece de herramientas y de la lista de comandos del sistema salvo que el programa invocante las proporcione.
- Licencia Apache-2.0: permite uso comercial, pero se heredan las limitaciones del modelo base y la falta de verificacion del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BoswasGroup/Boswas-AI-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de Boswas OS: https://github.com/DipakThakur13/boswas-os
