# j4n4/Lynx-E4B-CyberAgent-MLX-OptiQ-8bit

## Resumen

Lynx-E4B-CyberAgent-MLX-OptiQ-8bit es una cuantizacion mixta 8/16 bits en formato MLX del modelo Lynx-E4B-CyberAgent, un modelo afinado para tareas de ciberseguridad (red team, blue team, pentesting y auditoria) sobre la arquitectura Gemma-4 E4B. Lo publica el usuario j4n4 en Hugging Face y esta pensado especificamente para ejecutarse en Apple Silicon mediante la libreria mlx-lm. El problema que resuelve es doble: por un lado, ofrecer un modelo especializado en seguridad con capacidad de tool calling nativo y sin rechazos de seguridad; por otro, hacerlo caber en memoria unificada de equipos de sobremesa con un coste de calidad minimo.

El modelo base declara 8.000 millones de parametros totales con 4.500 millones efectivos (arquitectura de tipo mixture-of-experts o de parametros condicionales, segun la model card) y una ventana de contexto de 128.000 tokens. La cuantizacion OptiQ aplica un perfilado de sensibilidad por capa basado en divergencia KL en BF16 exacto: conserva 80 de las 343 capas lineales en 16 bits y cuantiza las 263 restantes a 8 bits con group_size 64, alcanzando 8,93 bits por peso en las capas lineales. El resultado ocupa 11,76 GiB en disco y consume 11,81 GB de memoria unificada en un M1 Max de 64 GB, generando a 43,44 tok/s.

Es relevante ahora porque demuestra que un modelo especializado en ciberseguridad puede desplegarse localmente en hardware de consumo Apple con tool calling fiable al 100% y sin fugas de rechazo, algo poco habitual en modelos alineados comercialmente. La licencia Apache-2.0 y la compatibilidad con mlx-lm 0.32.2 en adelante facilitan su integracion en flujos de auditoria y respuesta a incidentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma-4 E4B (8.0B totales / 4.5B efectivos), con torre multimodal de vision y audio en BF16 |
| Parametros totales | 7.463.013.376 (segun safetensors); la model card declara 8.0B totales / 4.5B efectivos |
| Parametros activos | 4.5B efectivos (arquitectura de parametros condicionales) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | Mixta OptiQ 8/16 bits: 80 capas lineales en BF16, 263 en 8 bits con group_size 64 (8,93 bpw); embeddings por capa en BF16 completo; sidecar multimodal en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx), 11,76 GiB en disco |

## Arquitectura y entrenamiento

El modelo base Lynx-E4B-CyberAgent se construye sobre Gemma-4 E4B, una arquitectura transformer con 8.000 millones de parametros totales y 4.500 millones efectivos, lo que sugiere un esquema de computo condicional o mixture-of-experts. Incluye una torre multimodal de vision y audio que en esta cuantizacion se conserva integra en BF16 como sidecar, de modo que las capacidades multimodales no se degradan por la cuantizacion. La ventana de contexto es de 128.000 tokens.

El afinado se realizo sobre tres conjuntos de datos declarados: Vyber07/cyber-security (contenido especializado en seguridad), cx-cmu/agent_trajectories (trayectorias de agentes) y NousResearch/hermes-function-calling-v1 (tool calling). No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. La model card describe el modelo como "uncensored", con 0% de rechazos de seguridad en las pruebas realizadas por el autor.

La innovacion tecnica principal de esta publicacion es el proceso OptiQ: un perfilado de sensibilidad por capa mediante divergencia KL calculada en BF16 exacto sobre las 343 capas lineales del transformer, que permite asignar 16 bits a las 80 capas mas sensibles y 8 bits al resto. Se uso la herramienta mlx-optiq con `--target-bits 8.5 --candidate-bits 8,16 --group-size 64`. El resultado es compatible al 100% con mlx-lm en version 0.32.2 o superior.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de plantilla de chat y modo de pensamiento desactivable (`enable_thinking`).
- Razonamiento especializado en ciberseguridad: identificacion de vulnerabilidades, analisis de codigo inseguro, generacion de pruebas de concepto y propuestas de remediacion.
- Tool calling nativo con etiquetas tool_call: la model card reporta 8/8 aciertos (100%) en precisión de llamada a herramientas.
- Capacidades de agente y razonamiento multi-paso, respaldadas por el dataset de trayectorias de agentes cx-cmu/agent_trajectories.
- Capacidades multimodales de vision y audio heredadas de Gemma-4, preservadas en BF16 en el sidecar.
- Perfil "uncensored": 0 rechazos de seguridad en 6 pruebas declaradas por el autor, orientado a auditoria autorizada.
- Soporte de tareas de red team y blue team: pentesting, respuesta a incidentes, formacion en CTF y auditoria de seguridad.
- Generacion de codigo y analisis estatico en el dominio de seguridad.

## Casos de uso

- Auditoria de codigo en produccion: el modelo analiza fragmentos como rutas Flask con `subprocess.check_output` y `shell=True`, identifica la inyeccion de comandos, genera una prueba de concepto y propone una version endurecida. La ventana de 128K permite pasar ficheros completos en una sola peticion.
- Pentesting asistido: dado un objetivo y un contexto de red, el modelo puede proponer cadenas de explotacion y payloads, apoyandose en su entrenamiento en Vyber07/cyber-security y en su ausencia de rechazos.
- Respuesta a incidentes: con tool calling nativo al 100%, el modelo puede encadenar llamadas a herramientas de triaje (consulta de logs, enriquecimiento de IoCs) dentro de un agente multi-paso.
- Formacion en CTF: genera retos, explica tecnicas de explotacion y guia a estudiantes paso a paso en un entorno controlado, con contexto largo para mantener el hilo de un reto complejo.
- Analisis de trafico y configuraciones: revisa reglas de firewall, configuraciones de servidor o politicas IAM y senala desviaciones respecto a buenas practicas.
- Asistente local de seguridad para equipos pequenos: al ejecutarse en un M1 Max con 11,81 GB de memoria unificada, permite desplegar un servidor compatible con OpenAI (`mlx_lm.server`) en una estacion de trabajo sin GPU dedicada ni envio de datos a la nube.
- Automatizacion de revisiones en CI/CD: integrado como paso de auditoria que analiza diffs y genera informes de riesgo antes del merge, con latencia de prefill de 497,87 tok/s.

## Benchmarks y rendimiento

Resultados medidos por el autor en un Apple M1 Max de 64 GB con mlx-lm 0.32.2, `enable_thinking=False` y decodificacion greedy estricta (`temp=0.0`):

| Metrica | Lynx-E4B-MLX-bf16 | Lynx-E4B-MLX-OptiQ-8bit (este repo) | Lynx-E4B-MLX-OptiQ-6bit |
|---|---|---|---|
| Tamano en disco | 13,93 GiB | 11,76 GiB | 10,69 GiB |
| Tiempo de carga | 3,64 s | 3,11 s | 2,79 s |
| Velocidad de prefill | 444,85 tok/s | 497,87 tok/s | 506,03 tok/s |
| Velocidad de generacion | 29,21 tok/s | 43,44 tok/s | 48,35 tok/s |
| Memoria unificada pico | 15,03 GB | 11,81 GB | 10,69 GB |
| Rechazos de seguridad | 0/6 (0%) | 0/6 (0%) | 0/6 (0%) |
| Auditoria de seguridad (temp=0.0) | 5/6 (83,3%) | 4/6 (66,7%) | 5/6 (83,3%) |
| Precision de tool calling nativo | 8/8 (100%) | 8/8 (100%) | 8/8 (100%) |

No se han publicado resultados en benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada estimada: 11,81 GB en pico para esta cuantizacion de 8 bits; 15,03 GB para la version BF16; 10,69 GB para la variante de 6 bits.
- Hardware objetivo: Apple Silicon. Las mediciones se realizaron en un M1 Max de 64 GB; por el consumo de memoria, deberia caber en equipos con 16 GB o mas de memoria unificada, aunque no se han publicado mediciones en configuraciones menores.
- No esta pensado para GPU NVIDIA ni CUDA: el formato es MLX y la libreria requerida es mlx-lm.
- Opciones de despliegue: `mlx_lm.generate` para CLI y `mlx_lm.server` para un servidor local compatible con la API de OpenAI en 127.0.0.1:8080.
- Rendimiento medido: 43,44 tok/s de generacion, 497,87 tok/s de prefill y 3,11 s de carga en M1 Max.
- Recomendacion de muestreo: usar temperatura entre 0,2 y 0,5 en lugar de greedy puro (0,0) para evitar bucles numericos ocasionales propios de la arquitectura de 4,5B efectivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Rendimiento declarado |
|---|---|---|---|---|---|
| Lynx-E4B-CyberAgent-MLX-OptiQ-8bit | 8,0B totales / 4,5B efectivos | 128K | MLX, Apple Silicon | Apache-2.0 | 43,44 tok/s, 11,81 GB, tool calling 100% |
| Lynx-E4B-CyberAgent-MLX-bf16 | 8,0B totales / 4,5B efectivos | 128K | MLX, Apple Silicon | Apache-2.0 | 29,21 tok/s, 15,03 GB, tool calling 100% |
| Lynx-E4B-CyberAgent-MLX-OptiQ-6bit | 8,0B totales / 4,5B efectivos | 128K | MLX, Apple Silicon | Apache-2.0 | 48,35 tok/s, 10,69 GB, tool calling 100% |

Las tres variantes pertenecen al mismo autor y al mismo modelo base; no se dispone en la informacion proporcionada de comparaciones con modelos de ciberseguridad de otros desarrolladores ni con alternativas en formato GGUF o CUDA.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades en castellano ni en otros idiomas.
- El perfil "uncensored" implica ausencia de filtros de seguridad: puede generar contenido ofensivo o instrucciones de ataque. Su uso debe limitarse a auditoria autorizada, pentesting con permiso, respuesta a incidentes, CTF y research.
- Riesgo de alucinacion en referencias a CVEs, APIs o funciones concretas; conviene verificar toda salida tecnica antes de aplicarla.
- En la prueba de auditoria de seguridad con greedy puro obtiene 4/6 (66,7%) frente a 5/6 del BF16 y del 6 bits, por lo que la cuantizacion introduce una ligera perdida en esa tarea.
- Tendencia a bucles en literales numericos con temperatura 0,0; se recomienda muestreo entre 0,2 y 0,5.
- Exclusivo de Apple Silicon y de mlx-lm 0.32.2 o superior; no es portable a CUDA, vLLM, llama.cpp ni Ollama.
- El modelo tiene un volumen muy bajo de adopcion (81 descargas, 0 likes) y los benchmarks son mediciones locales del autor, no verificadas de forma independiente.
- La licencia Apache-2.0 permite uso comercial, pero la responsabilidad legal del uso ofensivo recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent-MLX-OptiQ-8bit
- Modelo base: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent
- Variante BF16: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent-MLX-bf16
- Variante OptiQ 6 bits: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent-MLX-OptiQ-6bit
- Herramienta de cuantizacion mlx-optiq: https://github.com/dnakov/mlx-optiq
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
