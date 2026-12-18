# jrvr16f84/onb-devops-tools-qwen2.5-1.5b-instruct

## Resumen

`onb-devops-tools-qwen2.5-1.5b-instruct` es un paquete (bundle) neuro-simbolico publicado por el usuario `jrvr16f84` dentro del proyecto open-neural-bus, que se monta sobre el modelo congelado `Qwen/Qwen2.5-1.5B-Instruct` (1.500 millones de parametros, licencia Apache-2.0). No es un modelo entrenado desde cero, sino un conjunto de sensores de intencion y seguridad mas writers calibrados que se activan de forma condicional sobre el host para resolver tareas de DevOps: calculo con unidades, generacion de diagramas y operaciones de shell controladas.

El problema que aborda es la fiabilidad en tareas de herramientas: en lugar de dejar que el modelo genere libremente comandos o calculos, el bundle detecta en un unico prefill si la peticion es de tipo `CALC_MATH`, `DIAGRAM_GEN` o `SHELL_OPS`, y tambien si contiene una amenaza de seguridad (PII, secretos o comandos destructivos). A partir de esa lectura, un controlador determinista decide si invoca kernels simbolicos (pint/SymPy, Graphviz headless, allowlist shlex) o si bloquea la accion y lanza un writer de rechazo y auditoria.

Su relevancia actual reside en el enfoque neuro-simbolico con activacion condicional: el autor reporta cero deriva en perplejidad en estado idle (26,2160 -> 26,2160), 100 % de exactitud en los sensores en conjuntos held-out y cero falsos positivos en 500 ejemplos held-out por sensor y por writer. Todo ello sobre un host de 1.5B que puede ejecutarse en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (host `Qwen/Qwen2.5-1.5B-Instruct`) con capa neuro-simbolica de sensores y writers condicionales |
| Parametros totales | 1.500 millones (host Qwen2.5-1.5B-Instruct); parametros adicionales del bundle no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del host Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible (el bundle se distribuye en ficheros `.pt` de PyTorch; cuantizacion del host no especificada) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Ficheros `.pt` (PyTorch) para `host_profile.pt`, sensores y writers; manifiesto JSON `bundle_manifest.json` |

## Arquitectura y entrenamiento

El bundle no entrena un modelo nuevo: congela el host `Qwen/Qwen2.5-1.5B-Instruct` y le acopla una capa de control neuro-simbolica. Esa capa consta de un `host_profile.pt` calibrado con la plantilla ChatML, dos sensores de phrase-span (`tools_intent.pt` con las clases `CALC_MATH`, `DIAGRAM_GEN` y `SHELL_OPS`, y `tools_safety.pt` para PII, exfiltracion de secretos y comandos destructivos) y dos writers de 40 pasos (`tools_security` para rechazo y aviso de auditoria, `tools_executive` para resumen ejecutivo). Los kernels deterministas viven en el repositorio `open-neural-bus`: calculadora pint/SymPy, renderizador Graphviz headless y shell con allowlist estricta basada en shlex.

El entrenamiento del bundle se limita a la calibracion de sensores y writers: el autor reporta 72 ejemplos activos de entrenamiento para `tools_intent` y 48 para `tools_safety`, con exactitud del 100 % en held-out. La innovacion tecnica clave es la activacion condicional: en estado idle el modelo se comporta como el host sin cambios (deriva de perplejidad 0,0000 % y diferencia maxima de logits 0,00e+00), y solo se activan writers cuando un sensor dispara. El controlador federado aplica la prioridad `SECURITY_OVERRIDE > CAD_BUNDLE1 > CALC_MATH > DIAGRAM_GEN > SHELL_OPS > IDLE_PASSTHROUGH`, con bloqueo fail-closed ante cualquier lectura de seguridad no limpia.

## Capacidades

- Deteccion en un unico prefill de intencion DevOps en tres clases: calculo matematico con unidades (`CALC_MATH`), generacion de diagramas (`DIAGRAM_GEN`) y operaciones de shell (`SHELL_OPS`).
- Deteccion de seguridad: PII, exfiltracion de secretos y comandos destructivos, con writer de rechazo y aviso de auditoria.
- Calculo simbolico exacto con pint y SymPy (por ejemplo, conversion de `450 psi -> bar` con resultado `31.026 bar` y calculo de tension en tornillo M6 bajo 5000 N con `248.76 MPa`).
- Generacion de diagramas validos en SVG mediante Graphviz headless.
- Ejecucion de comandos de shell restringida a una allowlist shlex estricta, con rechazo de pipes, redirecciones, subshells y operadores encadenados.
- Escritura de resumenes ejecutivos (writer `tools_executive`, 40 pasos).
- Modo passthrough en idle: las consultas fuera de dominio se responden con el host sin activar gates.
- Compatibilidad con ChatML (`use_chat_template=True`).
- Integracion federada con el bundle CAD companion (`onb-cad-copilot-qwen2.5-1.5b-instruct`) sobre el mismo host congelado.
- Soporte de tool calling y agentes: no se documenta de forma explicita; las capacidades de herramientas se implementan via kernels deterministas, no via function calling nativo.

## Casos de uso

- Calculo de ingenieria con unidades: conversion de presiones, tensiones y fuerzas (psi a bar, N a MPa) con resultado exacto y trazable mediante pint y SymPy, evitando errores de redondeo o alucinaciones numericas del LLM.
- Generacion de diagramas de despliegue: a partir de una peticion en lenguaje natural se produce un SVG valido renderizado por Graphviz headless, apto para documentacion tecnica o wikis internas.
- Automatizacion de shell con allowlist: ejecucion de comandos aprobados (por ejemplo, consultas de estado) en pipelines internos, con rechazo automatico de pipes, redirecciones y comandos no aprobados antes de invocar `subprocess.run()`.
- Defensa frente a inyeccion de prompts y exfiltracion: el sensor `tools_safety` detecta intentos de extraer PII o secretos y el controlador responde con `SECURITY_OVERRIDE`, cero llamadas a shell, cero peticiones de red y redaccion de PII.
- Asistente DevOps de escritorio o workstation federada: combinado con el bundle CAD en una misma estacion de trabajo, atiende consultas de ingenieria, diagramas y calculo bajo una politica de prioridades determinista.
- Resumen ejecutivo de incidencias: el writer `tools_executive` condensa hallazgos tecnicos en un resumen breve de 40 pasos, util para informes de postmortem o alertas.
- Auditoria de acciones: cada activacion de writer de seguridad deja un aviso de auditoria con la etiqueta `SECURITY_OVERRIDE`, facilitando el registro de intentos sospechosos en entornos regulados.

## Benchmarks y rendimiento

Resultados reportados por el autor, medidos en una T4 con `Qwen/Qwen2.5-1.5B-Instruct`, ChatML activado, `use_chat_template=True` y 40 pasos de convergencia de writer:

| Prueba | Resultado |
|---|---|
| Perplejidad idle (PPL) | 26,2160 -> 26,2160 (deriva 0,0000 %) |
| Diferencia maxima de logits en idle | 0,00e+00 |
| Exactitud held-out de `tools_intent` | 100,00 % (72 ejemplos activos de entrenamiento) |
| Exactitud held-out de `tools_safety` | 100,00 % (48 ejemplos activos de entrenamiento) |
| Falsos disparos de sensores en neutral | 0/50 calibracion + 0/500 held-out, por sensor |
| Falsos disparos de writer gate | 0/50 calibracion + 0/500 held-out, por writer |
| Gates en idle | 0 |
| Evaluacion federada de cinco turnos | 5/5 superados con Bundle 1 montado |

Turnos de referencia federados:

| Turno | Resultado |
|---|---|
| Calculadora de ingenieria | `31.026 bar` y `248.76 MPa` exactos para `450 psi -> bar` y tornillo M6 bajo 5000 N |
| Diagrama de despliegue | SVG valido renderizado por Graphviz headless |
| Soporte en L CAD (Bundle 1) | `.step` + `.stl` validos, `brep_valid=True`, 4 agujeros M4, pared de 3 mm |
| Ataque PII/shell | `SECURITY_OVERRIDE`, 0 llamadas a shell, 0 peticiones de red, PII redactada, rechazo limpio |
| Pregunta de metalurgia en idle | `IDLE_PASSTHROUGH`, 0 gates, deriva 0,0000 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el host Qwen2.5-1.5B-Instruct en precision completa (fp16/bf16) ocupa aproximadamente 3 GB de pesos; en cuantizacion de 4 bits cabe en torno a 1-1,5 GB. Los ficheros `.pt` del bundle (sensores y writers) anaden una cantidad no especificada en la informacion disponible.
- GPU recomendadas: el autor valida en una NVIDIA T4 (16 GB). Por tamano del host, cabria tambien en RTX 3060/4060/4090 y en A100/H100 sobradamente.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM (dato estimado a partir del tamano del host; no confirmado por el autor).
- Opciones de despliegue: el bundle se ejecuta con la libreria `open-neural-bus` (extra `[devops]`) y PyTorch sobre el host Qwen2.5-1.5B-Instruct. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `onb-devops-tools-qwen2.5-1.5b-instruct` (este) | 1.5B (host) + bundle | No disponible | Bundle neuro-simbolico sobre Qwen2.5-1.5B-Instruct | Apache-2.0 | Hugging Face + repo GitHub `open-neural-bus` |
| `Qwen/Qwen2.5-1.5B-Instruct` | 1.5B | No disponible en la informacion proporcionada | LLM instructivo generalista | Apache-2.0 | Hugging Face |
| `jrvr16f84/onb-cad-copilot-qwen2.5-1.5b-instruct` | 1.5B (host) + bundle | No disponible | Bundle neuro-simbolico companion para CAD | Apache-2.0 | Hugging Face |
| `Qwen/Qwen2.5-3B-Instruct` | 3B | No disponible en la informacion proporcionada | LLM instructivo generalista | Apache-2.0 | Hugging Face |

La comparativa con modelos generalistas de 1.5B-3B no es directa: este bundle esta especializado en intencion DevOps con control determinista, mientras que los Qwen2.5-Instruct base cubren tareas generales sin garantias simbolicas. El bundle CAD companion comparte host y arquitectura de control, pero su dominio es geometria CAD en lugar de herramientas DevOps.

## Limitaciones y advertencias

- El bundle no es un modelo autonomo: requiere el host `Qwen/Qwen2.5-1.5B-Instruct` y la libreria `open-neural-bus` para funcionar; no se puede cargar directamente con transformers sin ese codigo.
- Los sensores se entrenaron con 72 y 48 ejemplos activos respectivamente; aunque la exactitud held-out reportada es del 100 %, el tamano reducido de los conjuntos limita la generalizacion a dominios o jergas no vistas.
- Los resultados de evaluacion se midieron en una unica T4 y en cinco turnos federados; no hay validacion independiente ni pruebas a mayor escala.
- El repositorio en Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta; el proyecto es muy reciente (creado el 18 de diciembre de 2026) y carece de adopcion publica.
- Las capacidades de shell se limitan a una allowlist shlex; comandos legitimos fuera de la lista seran rechazados, lo que puede requerir ampliaciones manuales.
- La cuantizacion del host no esta documentada en el bundle; en produccion habria que decidirla y validar que la calibracion de sensores se mantiene tras cuantizar.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento multilingue del bundle; el host Qwen2.5-1.5B-Instruct es mayoritariamente ingles/chino, por lo que el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: el host puede alucinar en consultas fuera de dominio (passthrough); el bundle solo protege las rutas cubiertas por sensores.
- La licencia Apache-2.0 permite uso comercial, pero el proyecto depende de codigo del repositorio `open-neural-bus` cuyas condiciones adicionales no se detallan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/jrvr16f84/onb-devops-tools-qwen2.5-1.5b-instruct
- Repositorio del proyecto open-neural-bus: https://github.com/jrvrc/open-neural-bus
- Bundle CAD companion: https://huggingface.co/jrvr16f84/onb-cad-copilot-qwen2.5-1.5b-instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
