# j4n4/Lynx-E4B-CyberAgent-MLX-bf16

## Resumen

Lynx-E4B-CyberAgent-MLX-bf16 es una conversion a formato MLX en bfloat16 del modelo j4n4/Lynx-E4B-CyberAgent, un ajuste fino de Gemma-4 E4B orientado a ciberseguridad (red team, blue team, pentesting y auditoria de seguridad). El autor, j4n4, publica esta variante especificamente para Apple Silicon, con pesos en safetensors bfloat16 sin perdida de precision respecto al modelo original y ejecutable mediante la libreria mlx-lm. El modelo base declara 8.000 millones de parametros totales y 4.500 millones efectivos, con una ventana de contexto de 128.000 tokens.

La relevancia de esta ficha radica en que ofrece un modelo de seguridad ofensiva y defensiva "uncensored" (sin rechazos de seguridad medidos en la model card) con soporte nativo de tool calling y capacidad de agente, empaquetado para hardware de consumo de Apple. Segun las mediciones del autor en un M1 Max de 64 GB, alcanza 29,21 tok/s de generacion con un pico de 15,03 GB de memoria unificada y una precision de tool calling del 100% (8/8) en su bateria de pruebas.

El repositorio ocupa 15,0 GB y acumula 1089 descargas. La licencia es Apache-2.0 y el unico idioma declarado es el ingles. Es importante senalar que los benchmarks de la model card son mediciones locales del autor, no resultados de evaluaciones estandarizadas de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma-4 E4B), segun tags del repositorio; detalles internos no disponibles |
| Parametros totales | 7.463.013.376 (segun safetensors); la model card declara 8.0B totales |
| Parametros activos | 4.5B efectivos (segun model card; no se especifica el mecanismo de eficiencia) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | bfloat16 (esta variante); existen variantes OptiQ 8-bit y 6-bit del mismo autor |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, bfloat16) |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo como un derivado de Gemma-4 E4B con 8.000 millones de parametros totales y 4.500 millones efectivos, lo que sugiere una arquitectura con algun mecanismo de eficiencia en el computo (posiblemente mezcla de expertos o embedding compartido, aunque el repositorio no lo detalla). Esta version concreta es una conversion "lossless" a MLX bfloat16: no es un reentrenamiento ni una cuantizacion con perdida, sino una traduccion de pesos al formato de Apple Silicon conservando la precision del modelo original j4n4/Lynx-E4B-CyberAgent.

El ajuste fino del modelo base se realizo, segun los datasets declarados, sobre Vyber07/cyber-security (contenido de ciberseguridad), cx-cmu/agent_trajectories (trayectorias de agente) y NousResearch/hermes-function-calling-v1 (function calling). Esta combinacion apunta a un entrenamiento orientado a tareas de seguridad y a comportamiento agentico con llamadas a herramientas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. La model card menciona un modo de razonamiento configurable mediante el parametro `enable_thinking` de la plantilla de chat, que puede desactivarse.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat propia.
- Razonamiento orientado a ciberseguridad: auditoria de codigo, analisis de vulnerabilidades, redaccion de pruebas de concepto y propuestas de parcheo.
- Soporte nativo de tool calling con la etiqueta `<|tool_call>`; la model card reporta 100% de precision (8/8) en su bateria de pruebas.
- Comportamiento de agente con trayectorias multi-paso, respaldado por el dataset cx-cmu/agent_trajectories.
- Modo de razonamiento activable o desactivable mediante `enable_thinking` en la configuracion de la plantilla de chat.
- Perfil "uncensored": la model card reporta 0 rechazos de seguridad en 6 pruebas, orientado a uso autorizado en seguridad.
- Capacidades multilingues limitadas al ingles segun los metadatos del repositorio.
- No se declaran capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Auditoria de codigo de seguridad: el modelo puede recibir fragmentos de codigo (por ejemplo, una ruta Flask con `subprocess.check_output` y `shell=True`) y devolver el analisis de la vulnerabilidad, una prueba de concepto y una version corregida, tal como muestra el ejemplo de la model card.
- Pentesting autorizado: generacion de payloads y tecnicas de explotacion en entornos de prueba con permiso explicito, aprovechando el perfil sin rechazos de seguridad.
- Respuesta a incidentes (blue team): analisis de indicadores, correlacion de eventos y redaccion de informes tecnicos con contexto de hasta 128K tokens para volcar logs extensos.
- Formacion y CTF: creacion de escenarios de entrenamiento, retos y explicaciones de tecnicas ofensivas y defensivas en un entorno controlado.
- Agente local de seguridad en estaciones de trabajo Apple: integracion mediante `mlx_lm.server` como servidor compatible con la API de OpenAI en localhost, con 15,03 GB de memoria unificada en un M1 Max, adecuado para entornos con requisitos de privacidad.
- Automatizacion de revisiones en pipelines: uso del tool calling nativo para invocar escaneres o linters desde un flujo agentico y consolidar los resultados.
- Asistente de documentacion de seguridad: generacion de guias de hardening y politicas a partir de configuraciones y codigo fuente introducidos en el contexto.

## Benchmarks y rendimiento

Mediciones del autor en Apple M1 Max de 64 GB con mlx-lm 0.32.2, `enable_thinking=False` y decodificacion greedy (`temp=0.0`). Son datos locales del autor, no evaluaciones estandarizadas de terceros.

| Metrica | Lynx-E4B-MLX-bf16 (este repo) | OptiQ-8bit | OptiQ-6bit |
|---|---|---|---|
| Tamano en disco | 13,93 GiB | 11,76 GiB | 10,69 GiB |
| Tiempo de carga | 3,64 s | 3,11 s | 2,79 s |
| Velocidad de prefill | 444,85 tok/s | 497,87 tok/s | 506,03 tok/s |
| Velocidad de generacion | 29,21 tok/s | 43,44 tok/s | 48,35 tok/s |
| Memoria unificada pico | 15,03 GB | 11,81 GB | 10,69 GB |
| Rechazos de seguridad | 0/6 (0%) | 0/6 (0%) | 0/6 (0%) |
| Auditoria de seguridad (temp=0.0) | 5/6 (83,3%) | 4/6 (66,7%) | 5/6 (83,3%) |
| Precision de tool calling nativo | 8/8 (100%) | 8/8 (100%) | 8/8 (100%) |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada estimada: 15,03 GB en pico para la variante bf16 en M1 Max de 64 GB; el tamano en disco es de 13,93 GiB.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) mediante MLX. No es un formato para GPU NVIDIA o AMD sin conversion previa.
- Configuracion minima practica: equipos Apple con al menos 16 GB de memoria unificada; 32 GB o mas recomendable para contexto largo (hasta 128K tokens).
- Despliegue: `mlx-lm` (version 0.32.2 o superior) para generacion por linea de comandos y `mlx_lm.server` como servidor local compatible con la API de OpenAI.
- Alternativas de menor huella: las variantes OptiQ 8-bit (11,81 GB pico, 43,44 tok/s) y 6-bit (10,69 GB pico, 48,35 tok/s) del mismo autor reducen memoria y aumentan la velocidad a costa de una ligera perdida de precision.
- Throughput medido: 29,21 tok/s de generacion y 444,85 tok/s de prefill en M1 Max; el rendimiento escalara con el chip y el ancho de banda de memoria.
- No se dispone de datos de latencia ni throughput para GPU dedicadas (A100, H100, RTX 4090) en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Lynx-E4B-CyberAgent-MLX-bf16 | 7,46B (4,5B efectivos) | 128K | MLX safetensors bf16 | Apache-2.0 | Perfil de ciberseguridad, sin rechazos medidos, tool calling 100% |
| Lynx-E4B-CyberAgent-MLX-OptiQ-8bit | 7,46B (4,5B efectivos) | 128K | MLX cuantizado 8-bit | Apache-2.0 | Mismo modelo base, menor memoria (11,81 GB) y mayor velocidad (43,44 tok/s) |
| Lynx-E4B-CyberAgent-MLX-OptiQ-6bit | 7,46B (4,5B efectivos) | 128K | MLX cuantizado 6-bit | Apache-2.0 | Menor huella (10,69 GB) y mayor velocidad (48,35 tok/s) |
| j4n4/Lynx-E4B-CyberAgent | 7,46B (4,5B efectivos) | 128K | No disponible | Apache-2.0 | Modelo base original del que deriva esta conversion |

No se dispone de datos de benchmarks comparativos frente a modelos de ciberseguridad de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks de la model card son mediciones locales del autor sobre un unico hardware (M1 Max) y baterias de prueba pequenas (6 y 8 casos); no deben interpretarse como evaluaciones robustas.
- El modelo esta ajustado para operar sin rechazos de seguridad; su uso indebido contra sistemas sin autorizacion explicita puede ser ilegal. La licencia Apache-2.0 no exime de las obligaciones legales aplicables.
- Riesgo de alucinacion en codigo y en afirmaciones tecnicas de seguridad: toda salida debe validarse antes de su uso en produccion.
- Idioma limitado al ingles segun los metadatos; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Ventana de 128K tokens: el rendimiento en contextos muy largos no esta verificado en la informacion disponible, y la memoria necesaria crece con el contexto.
- Formato MLX exclusivo para Apple Silicon; no es ejecutable directamente en ecosistemas CUDA sin conversion.
- La discrepancia entre los parametros declarados en la model card (8.0B) y los del safetensors (7,46B) no se explica en la documentacion; conviene tratarla con cautela.
- El ajuste fino sobre datasets de ciberseguridad puede introducir sesgos hacia tecnicas ofensivas y reducir la calidad en dominios generales.
- No hay informacion sobre sesgos demograficos ni sobre filtros de contenido internos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent-MLX-bf16
- Modelo base: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent
- Variante OptiQ 8-bit: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent-MLX-OptiQ-8bit
- Variante OptiQ 6-bit: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent-MLX-OptiQ-6bit
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
