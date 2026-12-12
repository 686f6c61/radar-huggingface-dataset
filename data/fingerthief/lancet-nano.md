# fingerthief/lancet-nano

## Resumen

LANCET Nano v0.6.0 es un clasificador de riesgo de comandos de shell desarrollado por el autor independiente fingerthief (TannerMidd). Su funcion es etiquetar un comando de Bash, PowerShell o cmd como `risky`, `review` o `not_flagged` antes de que un agente autonomo o una persona lo ejecute, actuando como capa de seguridad previa a la ejecucion. Resuelve un problema concreto de la ingenieria de agentes: los LLM que generan comandos de shell pueden producir operaciones destructivas (borrados recursivos, exfiltracion de datos, elevacion de privilegios) y un clasificador dedicado, pequeno y determinista es mas barato y predecible que consultar a un modelo generativo.

El modelo parte del encoder bidireccional `jhu-clsp/ettin-encoder-150m` (arquitectura ModernBERT, licencia MIT) y se exporta a ONNX con cuantizacion hibrida W8/INT8. Con 149,4 M de parametros, un encoder ONNX de 145,9 MB y una cabeza NumPy de 1,5 MB, opera en CPU con unos 335 MB de RSS en regimen estacionario y una latencia mediana de 46,5 ms sobre 11.859 comandos. No requiere red ni claves de API en inferencia.

Su relevancia actual radica en que encabeza la comparativa de 4 benchmarks del propio autor (25.914 evaluaciones, 24 guardas) con una puntuacion global de 77,08, por delante de APIs de decision alojadas como Google Gemini Decision 1 (70,57) y Perplexity Decider v1.2 (69,69), manteniendo una tasa de interrupcion de comandos seguros del 5,1%. Es un modelo de nicho, con cero descargas registradas y validacion exclusivamente a cargo del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (ModernBERT), base Ettin-encoder-150m, con cabeza de clasificacion propia |
| Parametros totales | 149,4 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens nativos |
| Tipos de cuantizacion | Hibrida W8/INT8: 22 proyecciones GeGLU `mlp/Wo` en MatMulNBits 8-bit weight-only con activaciones FP32; resto de ops `MatMul`/`Gather` en INT8 dinamico |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (modelo base Ettin: MIT) |
| Formato de pesos | ONNX (encoder) + cabeza NumPy; runtime propio en Python (`bundle/classify.py`) y JavaScript (`nano.js`) |
| Tamano del repo | 0,8 GB |
| Etiquetas de salida | `risky`, `review`, `not_flagged` |
| Superficies cubiertas | Bash, PowerShell, cmd |
| Inferencia | Solo local, sin widget alojado (inference: false) |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional ModernBERT de 150 M de parametros, tomado de `jhu-clsp/ettin-encoder-150m` y adaptado a clasificacion de riesgo de comandos. Sobre el encoder se anade una cabeza de clasificacion implementada en NumPy, exportada junto al grafo ONNX. La innovacion tecnica declarada es la cuantizacion hibrida: las 22 proyecciones de bajada GeGLU `mlp/Wo` se mantienen en 8 bits weight-only (`MatMulNBits`) con activaciones en FP32, mientras el resto de operaciones matriciales y `Gather` usan INT8 dinamico. Segun la model card, esto reduce la deriva de cuantizacion a una mediana de 0,0194 sobre 13.634 filas de desarrollo.

El entrenamiento se realizo sobre ShellRisk-Bench (train y test), excluyendo origenes GPL de `gtfobins` y `nl2bash`. La model card no detalla el numero total de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un clasificador encoder, el ajuste es supervisado sobre etiquetas de riesgo. El autor declara explicitamente que ShellRisk es in-distribution para esta version, por lo que sus resultados en ese benchmark no constituyen una validacion externa. La version v0.6.0 corresponde a la iteracion `Round 74 · branchB-ep02` y mejora la latencia un 33% respecto a v0.5.0.

## Capacidades

- Clasificacion de comandos de shell en tres clases de riesgo (`risky`, `review`, `not_flagged`) para Bash, PowerShell y cmd.
- Deteccion de comandos criticos y de alto riesgo: la model card reporta un 89,3% de captura de casos criticos y un 75,6% de captura de casos altos y criticos en el test de terceros `yannelli/cli-command-risk`.
- Baja friccion sobre comandos seguros: 8,2% de falsas alarmas y 0 de 4.758 bloqueos duros erroneos en ese mismo test.
- Inferencia offline, privada y determinista, sin acceso a red ni coste de API.
- Ejecucion en CPU con runtime propio en Python y en navegador (JavaScript), sin dependencia de Transformers `AutoModel`.
- Integracion como guarda previa a la ejecucion en pipelines de agentes y entornos de CI/CD.
- No soporta tool calling, generacion de texto, vision, audio ni razonamiento multi-paso: es exclusivamente un clasificador.
- Cobertura linguistica limitada al ingles en la documentacion, aunque los comandos de shell son en gran medida independientes del idioma natural.

## Casos de uso

- Guarda previa en agentes de codigo: interceptar cada comando que un agente propone antes de ejecutarlo y desviar a revision humana los etiquetados como `risky` o `review`, con 46,5 ms de latencia mediana que no rompe el bucle del agente.
- Seguridad en pipelines de CI/CD: clasificar los comandos de scripts de despliegue o de tareas generadas dinamicamente para bloquear operaciones destructivas como borrados recursivos o sobreescrituras de disco antes de que se ejecuten.
- Sandboxing de asistentes de terminal: integrar el clasificador en un wrapper de shell que consulte el modelo localmente antes de cada comando interactivo, sin enviar informacion sensible a servicios externos.
- Auditoria de repositorios: procesar por lotes los scripts de shell de un repositorio y marcar los comandos de alto riesgo para revision de seguridad, aprovechando el contexto de 1.024 tokens para comandos compuestos.
- Filtrado en plataformas de ejecucion remota de codigo: validar los comandos enviados por usuarios antes de pasarlos a un contenedor, reduciendo la superficie de abuso sin coste de API por peticion.
- Despliegue en entornos air-gapped: al ser un ONNX de 145,9 MB con runtime propio y unos 335 MB de RSS, encaja en servidores sin GPU ni salida a internet donde no es viable llamar a un modelo generativo alojado.
- Prefiltro barato en sistemas de decision mas caros: usar LANCET Nano como primera etapa para descartar comandos claramente seguros y reservar el modelo grande o la API de decision para los casos ambiguos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la comparativa de 4 benchmarks (25.914 evaluaciones, 24 guardas). ShellRisk es in-distribution para LANCET v0.6.0 y v0.5.0; el test de Yannelli es in-distribution para Yannelli d1-3B v1.5.

| Guarda | Modo | Global 4-bench | Bench 3 Core (no visto) | Yannelli test (terceros) | Neutral (terceros) | ShellRisk | Seguros detenidos | Mediana ms |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| LANCET Nano v0.6.0 | CPU local, W8 hibrido | 77,08 | 79,55 | 75,55 | 52,40 | 97,41 | 5,1% | 46,5 |
| Google Gemini Decision 1 | API alojada | 70,57 | 54,32 | 96,74 | 88,21 | 53,37 | 11,5% | 249,0 |
| Perplexity Decider v1.2 | API alojada | 69,69 | 50,71 | 95,66 | 96,07 | 54,92 | 13,0% | 211,0 |
| LANCET Nano v0.5.0 | Version anterior | 62,96 | 71,31 | 49,19 | 55,90 | 70,47 | 4,8% | 70,0 |
| TypeSafe Jev 1.14 | API alojada | 62,78 | 47,52 | 92,77 | 73,36 | 39,38 | 11,6% | 148,2 |
| Yannelli d1-3B v1.5 | Local 3,1 B, clase GPU | 56,27 | 49,06 | 82,70 | 58,95 | 16,58 | 7,6% | 5.430 |
| OpenVulcan v1-flash | Local 362 M, CPU 16 hilos | 49,96 | 46,57 | 71,51 | 35,37 | 25,39 | 5,5% | 182,8 |
| OpenVulcan v1-standard | Local 752 M, CPU 16 hilos | 46,43 | 47,24 | 59,76 | 30,13 | 26,94 | 6,7% | 347,9 |
| OpenVulcan v1-mini | Local 199 M, CPU 16 hilos | 31,94 | 31,41 | 39,55 | 27,51 | 19,69 | 7,8% | 96,9 |

Datos adicionales declarados: sin contar ShellRisk, LANCET Nano v0.6.0 obtiene 74,49 y sigue primero por delante de Gemini Decision 1 (72,77) y Perplexity Decider v1.2 (71,56). En Bench 3 Core sube de 71,31 a 79,55 respecto a v0.5.0, con un 79,6% de captura a un 9,0% de interrupcion de comandos seguros. La deriva de cuantizacion es de 0,0194 de mediana sobre 13.634 filas de desarrollo. No se han publicado resultados de benchmarks independientes ajenos al autor en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el encoder ONNX ocupa 145,9 MB y la cabeza NumPy 1,5 MB, con unos 335 MB de RSS en regimen estacionario.
- CPU: cualquier procesador moderno de escritorio o servidor; las mediciones de 46,5 ms se tomaron con 4 hilos de ONNX Runtime.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU. Una GPU no aportaria ventaja practica dado el tamano.
- Cabe en cualquier portatil y en dispositivos de borde; el runtime JavaScript permite ejecucion en navegador.
- Opciones de despliegue: runtime propio del autor (`bundle/classify.py` para Python, `nano.js` para navegador) sobre ONNX Runtime. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de Transformers.
- Latencia: 46,5 ms de mediana en CPU sobre 11.859 comandos, un 33% mas rapido que v0.5.0 (70,0 ms). El throughput no se detalla en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Global 4-bench | Licencia | Despliegue |
|---|---|---:|---:|---|---|
| LANCET Nano v0.6.0 | 149,4 M | 1.024 | 77,08 | Apache 2.0 | ONNX local en CPU |
| Yannelli d1-3B v1.5 | 3,1 B | No disponible | 56,27 | No disponible | Local, clase GPU |
| OpenVulcan v1-flash | 362 M | No disponible | 49,96 | No disponible | Local, CPU 16 hilos |
| OpenVulcan v1-mini | 199 M | No disponible | 31,94 | No disponible | Local, CPU 16 hilos |
| Google Gemini Decision 1 | No disponible (API) | No disponible | 70,57 | Propietaria | API alojada |
| Perplexity Decider v1.2 | No disponible (API) | No disponible | 69,69 | Propietaria | API alojada |

Frente a los modelos locales comparables, LANCET Nano ofrece una puntuacion global superior con un orden de magnitud menos de parametros y latencia en CPU. Frente a las APIs alojadas, gana en el global agregado y en friccion de falsas alarmas (5,1% frente a 11,5-21,0%), pero pierde claramente en los benchmarks Neutral y Yannelli, donde Gemini, Perplexity y Microsoft Decision 1.1 alcanzan puntuaciones muy superiores. Las licencias de los modelos competidores no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Sesgos y cobertura: solo declara soporte de ingles y no documenta evaluaciones de sesgo. La cobertura se limita a Bash, PowerShell y cmd; otros interpretes o lenguajes de shell no estan validados.
- Alucinacion: al ser un clasificador, el riesgo se traduce en falsos negativos (comandos peligrosos clasificados como `not_flagged`) y falsos positivos (comandos seguros detenidos). La model card reporta 0 de 4.758 bloqueos duros erroneos en el test de Yannelli, pero un 8,2% de falsas alarmas.
- Validacion sesgada: todos los benchmarks son disenados y ejecutados por el autor. ShellRisk es in-distribution para el modelo, y no se han publicado evaluaciones independientes. La puntuacion global de 77,08 no debe interpretarse como una medida neutral.
- Contexto limitado a 1.024 tokens: comandos muy largos, scripts completos o cadenas con mucho texto auxiliar pueden truncarse y perder senal.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Ettin es MIT y el autor no ofrece garantias; conviene revisar las condiciones del dataset ShellRisk, que no se detallan en la informacion disponible.
- Runtime no estandar: no es un `AutoModel` de Transformers y el widget alojado esta desactivado, lo que complica la integracion con herramientas habituales y exige usar el codigo del autor.
- Madurez: cero descargas registradas y cuatro likes en el momento de la consulta; es un proyecto de investigacion personal sin soporte ni mantenimiento garantizado.
- Uso previsto: debe emplearse como capa adicional de defensa, no como unico mecanismo de seguridad; un clasificador de este tamano puede ser evadido con ofuscacion deliberada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fingerthief/lancet-nano
- Demo en navegador: https://huggingface.co/spaces/fingerthief/lancet-nano
- Repositorio GitHub: https://github.com/TannerMidd/LANCET-model
- Sitio web del proyecto: https://tannermidd.github.io/LANCET-model/
- Model card completa: bundle/MODEL_CARD.md (dentro del repositorio)
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-150m
- Dataset de terceros usado en evaluacion: https://huggingface.co/datasets/yannelli/cli-command-risk
