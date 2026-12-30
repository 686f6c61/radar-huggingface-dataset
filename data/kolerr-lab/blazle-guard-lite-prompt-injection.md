# Kolerr-Lab/Blazle-Guard-Lite-Prompt-Injection

## Resumen
Blazle-Guard-Lite-Prompt-Injection es un clasificador de texto especializado en detectar intentos de prompt injection y jailbreak, orientado a la seguridad de agentes de IA y de integraciones con MCP (Model Context Protocol). Lo desarrolla el laboratorio Kolerr-Lab y se distribuye como un repositorio de Hugging Face con pesos en formato ONNX, con un tamano total de 0,2 GB y acceso restringido (requiere aceptar las condiciones en la plataforma).

El modelo aborda un problema concreto: filtrar entradas maliciosas antes de que lleguen al modelo principal en pipelines con tool calling o agentes que consumen contenido externo. Su proposito es actuar como una capa ligera de vigilancia (guardrail) en produccion, con soporte declarado para ingles y para un ambito multilingue. La relevancia actual se debe al crecimiento de despliegues con agentes y MCP, donde la superficie de ataque por presidente de instrucciones crece con cada fuente de texto no confiable que se introduce en el contexto del sistema.

No se dispone de informacion sobre arquitectura interna, numero de parametros, longitud de contexto ni datos de entrenamiento en la informacion proporcionada; los apartados siguientes indican explicitamente "no disponible" en los campos afectados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato ONNX) |
| Idiomas soportados | en, multilingual |
| Licencia | blazle-guard-lite-license (licencia propia, etiquetada como "other") |
| Formato de pesos | ONNX |
| Tarea (pipeline) | text-classification |
| Tamano del repositorio | 0,2 GB |
| Acceso | restringido (gated): requiere aceptar condiciones en Hugging Face |
| Etiquetas | onnx, prompt-injection, jailbreak, ai-agent-security, mcp, llm-security, text-classification |
| Creado / actualizado | 30 de diciembre de 2026 |

## Arquitectura y entrenamiento
No disponible. La informacion proporcionada no describe la arquitectura (transformer, encoder de clasificacion, cabezal de secuencia, etc.), el numero de parametros, la longitud de contexto tolerable ni el procedimiento de entrenamiento (datos, numero de tokens, composicion del dataset, tecnicas de ajuste como RLHF o DPO).

Lo unico confirmado es que el artefacto se publica como un modelo de clasificacion de texto en formato ONNX, con un tamano de repositorio de 0,2 GB y licencia propia bajo la denominacion "blazle-guard-lite-license". Cualquier afirmacion adicional sobre innovaciones tecnicas (decodificacion especulativa, atencion lineal, destilacion o entrenamiento con ejemplos sinteticos de ataques) seria especulativa y no debe considerarse verificada.

## Capacidades
- Clasificacion de texto orientada a la deteccion de prompt injection y jailbreak (pipeline `text-classification`).
- Filtratge de entradas antes de que alcancen un LLM o un agente, funcionando como guardrail de entrada.
- Seguridad para agentes de IA: las etiquetas declaradas incluyen `ai-agent-security`, con lo que el modelo apunta a escenarios con herramientas, ejecucion de pasos y planificacion multi-turno.
- Seguridad en integraciones MCP (Model Context Protocol), segun las etiquetas del repositorio.
- Soporte declarado de ingles y de contexto multilingue, con la salvedad de que la lista real de idiomas evaluados no se detalla.
- Uso en pipelines REST o locales mediante ejecucion ONNX (runtime ONNX); no se indica soporte de tool calling ni de generacion de texto, ya que la tarea es exclusivamente de clasificacion.
- No disponible: modos de razonamiento explicito, vision, audio y otras modalidades.

## Casos de uso
- Filtro de entrada en chatbots y asistentes conversacionales: el modelo clasifica cada mensaje del usuario antes de pasarlo al LLM principal, gestionando conversaciones multi-turno. No se dispone de datos de ventana de contexto, por lo que la idoneidad para historiales largos debe medirse en pruebas propias.
- Proteccion de agentes con tool calling: en un agente que decide la siguiente llamada a herramientas, el clasificador puede evaluar los mensajes de usuario y las respuestas de fuentes externas que se incorporan al contexto, bloqueando instrucciones manipuladas antes de que se conviertan en acciones.
- Seguridad en servidores MCP: un servidor MCP que expone herramientas a clientes LLM puede anteponer este clasificador a las peticiones entrantes para descartar prompt injection embebida en parametros de herramientas (descripciones, notas, campos de texto libre).
- Ingesta de contenido no confiable (RAG y correo): cuando el sistema incorpora documentos, paginas web o correos al contexto, un clasificador de injection ayuda a marcar pasajes que contienen instrucciones ocultas o intentos de jailbreak antes de la generacion.
- Moderacion en API publica: un servicio expuesto a terceros puede ejecutar el guardrail en paralelo (o en cascada) para registrar y bloquear intentos de ataque, con una latencia baja al basarse en un modelo ONNX de 0,2 GB de repositorio.
- Evaluacion y red teaming: los equipos de seguridad pueden usar el modelo para etiquetar automaticamente conjuntos de prompts maliciosos y benignos durante la construccion de baterias de pruebas de robustez.
- Telemetria de seguridad en produccion: servir como clasificador de trafico para contar e informar de intentos de jailbreak por hora, cliente o ruta, con el onboarding gated de Hugging Face gestionado antes del despliegue.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible con detalle, pero el repositorio completo ocupa 0,2 GB en ONNX, lo que situa la huella de memoria en el rango de cientos de megabytes y permite ejecucion en CPU y en GPU de consumo.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU con al menos unos pocos GB de VRAM es suficiente; modelos como RTX 4090, A100 o H100 no son necesarios salvo por volumen de trafico.
- Ejecucion en GPU de consumo: previsiblemente si, en cualquier GPU moderna, al tratarse de un artefacto ONNX pequeno; no se confirma por falta de especificaciones del runtime.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) en CPU o GPU; tambien servidores de inferencia que consuman ONNX o integracion directa en servicios Python. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de generacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Tipo | Parametros | Contexto | Licencia | Acceso | Disponibilidad de datos |
|---|---|---|---|---|---|---|
| Blazle-Guard-Lite-Prompt-Injection | Clasificador de prompt injection / jailbreak en ONNX | no disponible (repo de 0,2 GB) | no disponible | blazle-guard-lite-license | gated | disponibles en esta ficha |
| Modelos de guardrail de prompt injection compatibles con Llama Guard y variantes abiertas | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible | no comparables sin datos |

No se dispone de informacion sobre modelos comparables en la informacion proporcionada; no se ofrecen cifras ni comparaciones de rendimiento no verificadas.

## Limitaciones y advertencias
- Datos tecnicos incompletos: no se conocen arquitectura, parametros ni longitud de contexto, por lo que no es posible estimar la robustez frente a injects largos o fragmentados en varios turnos.
- Riesgo de falsos positivos y falsos negativos: al ser un clasificador de seguridad, cualquier umbral de decision debe calibrarse en validacion propia; no se publican metricas (precision, recall, AUC) en la informacion disponible.
- Datos de entrenamiento desconocidos: no se puede evaluar sesgo ni cobertura de idiomas concretos dentro del ambito multilingue declarado.
- Cobertura de ataques no documentada: no consta informacion sobre tecnicas adversarias cubiertas (codificacion, ofuscacion, ataques en imagenes o audio, jailbreaks multi-turno).
- Acceso restringido: el repositorio es gated y exige aceptar condiciones en Hugging Face, lo que afecta a la automatizacion de descarga en CI/CD y a la evaluacion por terceros.
- Licencia no estandar: "blazle-guard-lite-license" (etiquetada como "other") impone condiciones especificas que deben revisarse antes de uso comercial, redistribucion o despliegue en produccion.
- No es un modelo generativo: no debe esperarse que filtre contenido, explique decisiones ni sostenga conversaciones; su unica salida es una clasificacion.
- Uso en produccion: conviene combinar el clasificador con politicas deterministicas y registro de ataques; un solo guardrail no elimina el riesgo de inyeccion en agentes con permisos de escritura o ejecucion.

## Enlaces
- Hugging Face: https://huggingface.co/Kolerr-Lab/Blazle-Guard-Lite-Prompt-Injection
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
