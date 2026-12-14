# ITLL/MiniCPM5-15B-A2.5B

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso perteneciente a la serie MiniCPM5, desarrollado por el equipo OpenBMB (el repositorio de Hugging Face figura bajo el identificador ITLL). Esta orientado especificamente a agentes que se ejecutan en dispositivo (on-device agents), es decir, inferencia local en telefonos moviles y ordenadores personales sin depender de la nube, manteniendo los datos privados del usuario en el propio dispositivo.

El modelo combina un total de 15.000 millones de parametros con aproximadamente 2.500 millones de parametros activos por token, lo que le permite ofrecer una relacion capacidad/coste muy alta. Segun la model card, supera en capacidad global a Qwen3.6-35B-A3B con menos de la mitad de parametros totales, y alcanza el primer puesto entre modelos de menos de 20.000 millones de parametros en el indice AA-Index con una puntuacion de 11.

Su relevancia actual reside en dos frentes: por un lado, demuestra que un modelo de menos de 20B puede alcanzar nivel de medalla de oro en olimpiadas matematicas (certificacion oficial en la CMO 2026 con 123/126 y 32 puntos en autoevaluacion de la IMO 2026, por encima del corte de oro de 29); por otro, introduce tecnicas de inferencia eficiente en dispositivo, como el enrutado con prefetch nativo, que mejora la precision de prediccion de expertos en torno a un 11% y permite alcanzar 30 tokens/s con unos 3 GB de memoria en un iPhone 18 Pro Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Experts (MoE) disperso, serie MiniCPM5 |
| Parametros totales | 15.000 millones (15B) |
| Parametros activos | 2.500 millones (2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B es un modelo MoE disperso: de sus 15B parametros totales solo se activan aproximadamente 2.5B por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representacion propia de un modelo mucho mayor. La model card lo describe como un modelo base eficiente para agentes en dispositivo, compatible con arneses de agente como Codex, Claude Code, DeepSeek Harness y WorkBuddy.

El entrenamiento utiliza un conjunto de datos propietario de OpenBMB compuesto por varios subconjuntos: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de los conjuntos SFT-Agent y RL sugiere fases de ajuste supervisado orientadas a agentes y de aprendizaje por refuerzo. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion porcentual del dataset. Como innovacion tecnica destacable, el modelo incorpora entrenamiento nativo de prefetch-routing (construido sobre LES 1.0), que mejora la precision de prediccion del enrutado de expertos en un 11% de media, lo que se traduce en una decodificacion mas rapida en hardware con restricciones de memoria.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico de alto nivel: certificacion de medalla de oro en la CMO 2026 (123/126) y nivel de oro en autoevaluacion de la IMO 2026 (32 puntos frente a un corte de 29).
- Capacidades de agente de codigo y de trabajo general (coding-agent y work-agent), compatible con arneses como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Soporte de tool calling / function calling (segun los tags del modelo).
- Razonamiento multi-paso orientado a agentes (entrenado con datos SFT-Agent y RL).
- Capacidad de contexto largo (tag long-context; longitud concreta no disponible).
- Inferencia eficiente en dispositivo (edge-ai, on-device) con bajo uso de memoria.

## Casos de uso

- Agente de codigo local en el portatil del desarrollador: el modelo puede integrarse en arneses tipo Codex o Claude Code para autocompletar, refactorizar y generar tests sin enviar el codigo fuente a la nube, gracias a su perfil de 2.5B parametros activos y su entrenamiento en UltraData-Code.
- Asistente personal en el movil: al ejecutarse en dispositivo con unos 3 GB de memoria y 30 tokens/s en un iPhone 18 Pro Max, permite conversaciones multi-turno y tareas de agente sin conexion, preservando la privacidad de los datos del usuario.
- Resolucion de problemas matematicos y razonamiento formal: su rendimiento de nivel olimpico lo hace adecuado para tutoria matematica, verificacion de demostraciones y generacion de problemas resueltos paso a paso en entornos educativos.
- Automatizacion de tareas ofimaticas con tool calling: el modelo puede orquestar llamadas a funciones (calendario, correo, ficheros) en un flujo de agente local, adecuado para el concepto de work-agent descrito por el autor.
- Procesamiento de documentos extensos en local: con su capacidad de contexto largo, puede resumir y extraer informacion de contratos o informes sin salir del dispositivo, util en entornos con requisitos de confidencialidad.
- Prototipado rapido de agentes en hardware de consumo: al ser un MoE de 15B con 2.5B activos y licencia Apache 2.0, permite experimentar con pipelines de agentes en GPU de gama alta de consumo o incluso en portatiles, reduciendo costes frente a modelos densos de tamano comparable.
- Despliegue en entornos con conectividad intermitente: aplicaciones de campo, dispositivos industriales o escenarios de borde donde la inferencia debe ocurrir sin acceso a red.

## Benchmarks y rendimiento

| Benchmark | MiniCPM5-15B-A2.5B | Referencia |
|---|---|---|
| AA-Index | 11 (primer puesto entre modelos < 20B) | — |
| CMO 2026 (final oficial) | 123 / 126 (medalla de oro certificada) | — |
| IMO 2026 (autoevaluacion) | 32 (corte de oro: 29) | — |
| Capacidad global vs Qwen3.6-35B-A3B | Superior segun la model card | Qwen3.6-35B-A3B |
| Precision de prediccion de expertos (prefetch-routing) | +11% de media vs LES 1.0 | LES 1.0 |
| Velocidad de decodificacion (iPhone 18 Pro Max, sin limite de memoria) | 52 tokens/s | — |
| Velocidad de decodificacion (iPhone 18 Pro Max, ~3 GB de memoria) | 30 tokens/s | — |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el; el tamano del repositorio es de 30,0 GB.
- GPU recomendadas: no especificadas en la informacion disponible. Por su perfil de 2.5B parametros activos, es plausible su ejecucion en GPU de gama alta de consumo, pero no hay datos oficiales que lo confirmen.
- Cabida en GPU de consumo: la model card no lo confirma; el enfasis esta en ejecucion en dispositivo (telefonos y PC), con 30 tokens/s y unos 3 GB de memoria en un iPhone 18 Pro Max.
- Opciones de despliegue: transformers (libreria declarada); compatible con endpoints (tag endpoints_compatible). No se confirman vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 52 tokens/s sin restriccion de memoria y 30 tokens/s con ~3 GB en iPhone 18 Pro Max. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | 15B | 2.5B | no disponible | Apache 2.0 | Primer puesto en AA-Index entre modelos < 20B (11) |
| Qwen3.6-35B-A3B | 35B | 3B | no disponible | no disponible | Superado en capacidad global por MiniCPM5 segun la model card |
| Qwen3.5-35B-A3B | 35B | 3B | no disponible | no disponible | Incluido en el radar comparativo de la model card |
| Gemma-4-26B-A4B-it | 26B | 4B | no disponible | no disponible | Incluido en el radar comparativo de la model card |
| LFM2.5-24B-A2B | 24B | 2B | no disponible | no disponible | Incluido en el radar comparativo de la model card |
| Nemotron-Lightning-30B-A3B | 30B | 3B | no disponible | no disponible | Incluido en el radar comparativo de la model card |

Los modelos comparables aparecen en el radar de capacidades de la model card, pero no se aportan sus resultados numericos detallados en la informacion disponible.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- Sesgos conocidos: la model card no documenta sesgos especificos; al entrenarse con datasets web (Ultra-FineWeb) es esperable heredar sesgos presentes en esos datos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, es susceptible de producir contenido plausible pero incorrecto, especialmente en tareas de conocimiento general.
- Contexto: la longitud de contexto no esta especificada, aunque el modelo lleva el tag long-context; conviene verificarla antes de disenar aplicaciones que dependan de ventanas extensas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento y de los arneses de agente de terceros con los que se integra.
- Datos no verificados: el recuento de parametros no esta verificado y no debe usarse para inferir VRAM; las cifras de rendimiento (AA-Index, IMO/CMO) provienen de la propia model card y no de una evaluacion independiente.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un lanzamiento muy reciente y poca validacion externa.
- Produccion: la ausencia de benchmarks estandar (MMLU, HumanEval, GSM8K) y de datos de cuantizacion limita la planificacion de despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ITLL/MiniCPM5-15B-A2.5B
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- MiniCPM Tech Report (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- Segundo paper referenciado (arXiv 2602.09003): https://arxiv.org/abs/2602.09003
- MiniCPM Wiki (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
- README en chino: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B/blob/main/README-cn.md
