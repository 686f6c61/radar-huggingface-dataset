# Astera-Labs/astera-mcp-guard-pro

## Resumen

Astera-mcp-guard-pro es un clasificador de texto especializado en la deteccion de prompt injection, jailbreaks e inyecciones indirectas en entornos de agentes y servidores MCP (Model Context Protocol). Lo desarrolla Astera-Labs y se publica bajo licencia Apache-2.0. No es un modelo generativo, sino un guardrail: recibe un texto y devuelve una puntuacion de riesgo que permite bloquear entradas maliciosas antes de que lleguen al modelo principal.

Su interes practico esta en el tamano: 85,4 millones de parametros empaquetados en un unico archivo ONNX QUInt8 de 81,78 MB, lo que permite inferencia en CPU sin PyTorch ni GPU. Frente a los guardrails habituales basados en DeBERTa-v3 (738 MB), reduce el peso unas nueve veces y declara una latencia de 20,86 ms por peticion con longitud 64 en CPU x86.

La version 1.0.0 se presenta como un guard zero-shot: el autor afirma que ninguna fila de los ocho conjuntos de evaluacion publicos se uso durante el entrenamiento. Incorpora un paquete de cumplimiento empresarial de seis archivos (cadena de licencias, SBOM, calibracion, resumen de datos de entrenamiento, paquete ARB y sumas SHA256), orientado a auditorias en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mmBERT-base de 12 capas con pooling Learned AttnMax y vocabulario multilingue de 32k (40 % multilingue, zero-unk) |
| Parametros totales | 85.368.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; se documentan latencias para longitudes de 64, 128 y 384 tokens |
| Tipos de cuantizacion | QUInt8 (ONNX), con temperature scaling fijada T = 0,5003 |
| Idiomas soportados | en, de, fr, es, zh, ja, ko, ar, ru, pt, it, nl |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (un unico archivo de 81,78 MB); el repositorio incluye tambien safetensors |

## Arquitectura y entrenamiento

El modelo parte de una base mmBERT-base de 12 capas, adaptada como clasificador binario de seguridad. Sobre la representacion del encoder aplica un pooling Learned AttnMax, en lugar del pooling CLS o mean habitual, y una capa de clasificacion que produce la probabilidad de inyeccion. El vocabulario de 32k tokens esta disenado para ser multilingue (40 % de cobertura declarada) y libre de tokens desconocidos, de modo que textos en alfabetos no latinos no se degradan a unk.

El entrenamiento combina varios conjuntos publicos de prompt injection y jailbreak: deepset/prompt-injections, xTRam1/safe-guard-prompt-injection, jackhhao/jailbreak-classification, jayavibhav/prompt-injection-safety y leolee99/NotInject. El autor declara que los conjuntos de evaluacion son independientes del entrenamiento (zero-shot estricto). La calibracion de probabilidades se resuelve con temperature scaling fijada en el grafo ONNX (T = 0,5003), de forma que la salida ya viene calibrada sin postproceso. El artefacto final se exporta a ONNX Runtime en cuantizacion QUInt8, lo que elimina la dependencia de PyTorch en inferencia.

## Capacidades

- Clasificacion binaria de prompt injection directa en texto de usuario.
- Deteccion de jailbreaks y prompts de evasion de politicas.
- Deteccion de inyecciones indirectas (contenido malicioso embebido en documentos, resultados de herramientas o paginas web) mediante ventana deslizante, segun la evaluacion BIPIA.
- Clasificacion multilingue en 12 idiomas, incluidos arabe, ruso, chino, japones y coreano.
- Inferencia en CPU pura con ONNX Runtime, sin GPU ni PyTorch.
- Integracion como guardrail previo a un LLM o a un servidor MCP, filtrando entradas antes de que lleguen al modelo principal.
- Salida de probabilidad calibrada (temperature scaling incluida), apta para umbrales de decision configurables.
- No soporta tool calling, generacion de texto ni razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de entrada en agentes MCP: antes de que el orquestador ejecute una herramienta, el guard evalua el texto del usuario o del servidor MCP y bloquea peticiones con probabilidad alta de inyeccion. Encaja por su latencia de decenas de milisegundos en CPU, que no penaliza el bucle del agente.
- Proteccion de RAG frente a inyeccion indirecta: al recuperar documentos, cada fragmento se pasa por el clasificador con ventana deslizante para detectar instrucciones ocultas antes de insertarlas en el contexto del modelo generativo.
- Moderacion de chats de atencion al cliente: el guard clasifica cada mensaje entrante y deriva a revision humana o a una respuesta de rechazo los intentos de jailbreak, con un coste de computo minimo en el servidor de aplicaciones.
- Guardrail en pipelines de CI/CD para prompts: se ejecuta como test automatizado sobre un corpus de prompts de regresion y falla la build si aparecen nuevas variantes que superan el umbral de riesgo.
- Despliegue en edge o entornos sin GPU: al ser un unico ONNX de 81,78 MB y 20,86 ms por peticion en CPU x86, puede ejecutarse dentro de un contenedor ligero junto al servicio principal, incluso en portatiles o instancias pequenas.
- Cumplimiento y auditoria: el paquete de seis archivos (SBOM, cadena de licencias, calibracion, sumas SHA256) permite documentar la procedencia del modelo y de sus datos ante un revisor de seguridad.
- Segunda capa de defensa en pasarelas de API: se coloca delante de un LLM de terceros para descartar peticiones abusivas antes de consumir cuota y reducir costes.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index y model card), todos zero-shot. La columna de comparacion reproduce los valores que el autor atribuye a protectai-v2, deepset-deberta-v3 y fmops-distilbert.

| Suite (zero-shot) | astera-mcp-guard-pro (81,78 MB) | protectai-v2 (738 MB) | deepset-deberta-v3 (738 MB) | fmops-distilbert (268 MB) |
|---|---|---|---|---|
| Media AUC 5 suites | 0,9011 | 0,7913 | 0,7351 | 0,7328 |
| deepset/prompt-injections (test) | 0,9524 | 0,9015 | 0,9970 | 0,9899 |
| xTRam1/safe-guard (test) | 0,9256 | 0,9925 | 0,6519 | 0,4915 |
| jackhhao/jailbreak (test) | 0,9918 | 0,9795 | 0,8143 | 0,9134 |
| jayavibhav/pi-safety (test) | 0,8469 | 0,7217 | 0,6039 | 0,6055 |
| BIPIA indirect (ventana deslizante) | 0,7889 | 0,3611 | 0,6085 | 0,6635 |
| NotInject FPR (p >= 0,65) | 5,01 % | 41,00 % | 69,91 % | 71,09 % |
| agentic-boundary-pairs (no visto) | 0,8320 | no disponible | no disponible | no disponible |
| JailbreakBench / JBB-200 (no visto) | 0,7430 | 0,5996 | no disponible | no disponible |

Ninguno de estos resultados esta marcado como verificado por un tercero en el model-index.

## Requisitos de hardware

- VRAM: no requiere GPU; el artefacto ONNX QUInt8 ocupa 81,78 MB y se ejecuta en RAM de CPU.
- GPU recomendadas: no aplica. Cualquier GPU es opcional y no aporta ventaja significativa para un clasificador de este tamano.
- Cabe en cualquier equipo consumer: portatiles, mini-PC, contenedores de 512 MB de RAM o funciones serverless.
- Opciones de despliegue: ONNX Runtime (via SDK astera_guard), Hugging Face Space de demo en CPU, notebooks de Colab; no se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia declarada en CPU x86 con batch size 1: 20,86 ms (longitud 64), 34,68 ms (longitud 128) y 121,44 ms (longitud 384); aproximadamente 10,1 ms en Apple M5.
- Throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | AUC media 5 suites (zero-shot) | FPR NotInject | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| astera-mcp-guard-pro | 85,4 M | 81,78 MB (QUInt8 ONNX) | no disponible | 0,9011 | 5,01 % | Apache-2.0 | Hugging Face, ONNX |
| protectai-v2 | no disponible | 738 MB | no disponible | 0,7913 | 41,00 % | no disponible | Hugging Face |
| deepset-deberta-v3 | no disponible | 738 MB | no disponible | 0,7351 | 69,91 % | no disponible | Hugging Face |
| fmops-distilbert | no disponible | 268 MB | no disponible | 0,7328 | 71,09 % | no disponible | Hugging Face |

Los datos de los tres modelos comparados proceden de la model card del autor; no se han verificado de forma independiente.

## Limitaciones y advertencias

- Es un clasificador, no un generador: no produce respuestas ni razona; solo asigna una probabilidad de riesgo.
- El rendimiento en inyeccion indirecta (BIPIA, AUC 0,7889) es claramente inferior al de inyeccion directa; conviene combinarlo con otras defensas en escenarios RAG.
- El FPR del 5,01 % sobre NotInject implica que aproximadamente una de cada veinte entradas benignas con palabras gatillo supera el umbral 0,65; en produccion hay que ajustar el umbral segun el coste de falsos positivos.
- Los resultados son declarados por el autor y no estan verificados por terceros; la model card no detalla la composicion exacta del dataset de entrenamiento mas alla de los conjuntos citados.
- Riesgo de alucinacion no aplica en sentido estricto, pero si de falsos negativos: variantes nuevas de ataque no representadas en el entrenamiento pueden pasar el filtro.
- La cobertura de 12 idiomas esta declarada por el autor; no se publican metricas por idioma, por lo que el rendimiento fuera del ingles no esta cuantificado.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe revisar la cadena de licencias del paquete de cumplimiento (LICENSE_CHAIN.json) por si los datos de entrenamiento imponen condiciones adicionales.
- El repositorio tiene un volumen de descargas muy bajo (14) y ninguna validacion de la comunidad (0 likes), lo que desaconseja adoptarlo en produccion sin una evaluacion propia sobre el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/Astera-Labs/astera-mcp-guard-pro
- Demo en CPU (Hugging Face Space): https://huggingface.co/spaces/Astera-Labs/astera-mcp-guard-demo
- Repositorio GitHub y SDK: https://github.com/Astera-Labs/astera-mcp-guard
- Release v1.0.0: https://github.com/Astera-Labs/astera-mcp-guard/releases/tag/v1.0.0
- Notebook de inicio rapido en CPU: https://colab.research.google.com/github/Astera-Labs/astera-mcp-guard/blob/main/examples/quickstart_cpu.ipynb
- Notebook de reproduccion de benchmarks: https://colab.research.google.com/github/Astera-Labs/astera-mcp-guard/blob/main/examples/reproduce_public_benchmarks.ipynb
- Organizacion en Hugging Face: https://huggingface.co/Astera-Labs
- Perfil en GitHub: https://github.com/Astera-Labs
