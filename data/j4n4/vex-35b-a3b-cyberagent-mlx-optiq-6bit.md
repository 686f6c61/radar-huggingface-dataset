# j4n4/Vex-35B-A3B-CyberAgent-MLX-OptiQ-6bit

## Resumen

Vex-35B-A3B-CyberAgent-MLX-OptiQ-6bit es una cuantización mixta de precisión (6/8/16 bits) del modelo j4n4/Vex-35B-A3B-CyberAgent, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 34.660.608.768 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, especializado en tareas de ciberseguridad (red team, blue team, pentesting y auditoría de seguridad). Lo publica el usuario j4n4 en Hugging Face bajo licencia Apache-2.0 y está empaquetado específicamente para Apple Silicon mediante la librería MLX.

La conversión se ha realizado con la herramienta mlx-optiq en modo estático, con un objetivo de 6,5 bits por peso y un reparto por capas que asigna 291 capas sensibles a BF16 (16 bits sin pérdida), 38 capas a 8 bits y 182 capas de expertos enrutados a 6 bits con group_size=64. El resultado es una precisión efectiva de 7,163 bits por peso y un peso en disco de 29,60 GB, pensado para Macs con 48 GB o 64 GB de memoria unificada.

El modelo es relevante porque ofrece un perfil de agente de ciberseguridad con soporte de tool calling y razonamiento multi-paso que cabe en hardware de consumo de Apple, con una velocidad de generación declarada de entre 52 y 53 tokens por segundo en un M1 Max de 64 GB y sin pérdida de calidad medible frente a la variante OptiQ de 8 bits en las pruebas de seguridad y de uso de herramientas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (tag qwen3_5_moe, familia Agents-A1) |
| Parametros totales | 34.660.608.768 (35,1B nominales) |
| Parametros activos | ~3B por token (MoE, 3B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX OptiQ mixta: 16 bits (BF16) en 291 capas sensibles, 8 bits en 38 capas, 6 bits con group_size=64 en 182 capas de expertos; precisión efectiva 7,163 bits/peso; sin pesos de 4 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (6 shards MLX + optiq_vision.safetensors de 852 MB en BF16 como sidecar) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos (MoE) de la familia Qwen3.5 (etiqueta qwen3_5_moe) y del linaje Agents-A1, con 34,66 mil millones de parámetros totales de los que solo unos 3 mil millones se activan por token. Esta dispersión es la que permite que una cuantización de 6 bits rinda a más de 50 tokens por segundo en un chip de Apple. La cuantización OptiQ no es uniforme: el conversor mlx-optiq asigna BF16 a 291 capas consideradas sensibles (probablemente atención, embeddings y normas), 8 bits a 38 capas y 6 bits a los 182 expertos enrutados, con un group_size de 64. El resultado declarado es de 7,163 bits por peso efectivos y 29,60 GB en disco. La model card indica compatibilidad total con mlx-lm en versión 0.32.2 o superior.

Respecto al entrenamiento del modelo base, la información disponible solo lista los conjuntos de datos utilizados: Vyber07/cyber-security, cx-cmu/agent_trajectories y NousResearch/hermes-function-calling-v1. Estos apuntan a un ajuste fino orientado a conocimiento de seguridad, trayectorias de agente y function calling. No se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO. El autor etiqueta el modelo como "uncensored", lo que sugiere que se ha reducido o eliminado el alineamiento de rechazo típico de los modelos instructivos estándar para permitir respuestas en escenarios de seguridad ofensiva. La model card menciona además un sidecar de visión en BF16 (optiq_vision.safetensors), lo que indica que el modelo base incorpora capacidades multimodales, aunque no se detalla su funcionamiento.

## Capacidades

- Generación de texto conversacional en inglés con modo de razonamiento configurable mediante etiquetas think (desactivable con enable_thinking=False).
- Razonamiento multi-paso y planificación de tareas de agente (trayectorias de agente incluidas en el entrenamiento).
- Tool calling y function calling nativo, con formato de etiquetas tool_call; el autor reporta una precisión de 7 sobre 8 en su prueba de tool calling.
- Capacidades de ciberseguridad: auditoría de código, análisis de vulnerabilidades, generación de pruebas de concepto, hardening y respuesta a incidentes.
- Perfiles de red team y blue team, pentesting, competiciones CTF y educación en seguridad.
- Capacidad multimodal de visión, según el sidecar optiq_vision.safetensors incluido.
- Integración con servidores compatibles con OpenAI (mlx_lm.server) para usarse con MCP, OpenCode o Cline.
- Modo "uncensored": responde sin rechazos en escenarios de seguridad ofensiva, según la prueba de auditoría de seguridad sin rechazos (6 de 6).

## Casos de uso

- Auditoría de código en local: el modelo puede revisar endpoints, scripts y configuraciones en busca de vulnerabilidades (por ejemplo, inyección de comandos en llamadas a subprocess) y proponer tanto una prueba de concepto como una corrección endurecida, tal como se muestra en el ejemplo de la model card.
- Asistente de pentesting en Mac: con 52-53 tokens por segundo en un M1 Max de 64 GB, se puede usar como copiloto interactivo durante pruebas de penetración autorizadas, generando payloads, analizando respuestas y sugiriendo el siguiente paso.
- Agente autónomo de seguridad conectado por API: el servidor local compatible con OpenAI permite enchufarlo a frameworks de agentes (MCP, OpenCode, Cline) para tareas de reconocimiento, análisis de trayectorias y ejecución de herramientas.
- Respuesta a incidentes: con contexto conversacional multi-turno, puede ayudar a triar alertas, resumir artefactos y proponer contramedidas en un flujo de trabajo de blue team.
- Formación y CTF: al estar en modo uncensored y entrenado con datos de seguridad, sirve como entorno de práctica para explicar técnicas ofensivas y defensivas en contextos educativos controlados.
- Automatización de revisiones de seguridad en CI/CD: mediante tool calling, puede integrarse en pipelines que invoquen análisis estáticos o escaneos y pidan al modelo la interpretación y priorización de hallazgos.
- Investigación de vulnerabilidades: permite generar hipótesis de fallos, variantes de exploits y análisis de impacto sin depender de servicios en la nube, manteniendo los datos sensibles en la máquina local.

## Benchmarks y rendimiento

Los únicos datos publicados son las mediciones locales del autor en un Apple M1 Max de 64 GB con mlx-lm 0.32.2, enable_thinking=False y temperatura 0,0.

| Metrica | Vex-35B-A3B OptiQ-6bit | Vex-35B-A3B OptiQ-8bit | Nyx-27B OptiQ-8bit (denso, referencia) |
|---|---|---|---|
| Tamano en disco | 29,60 GB | 37,51 GB | 31,58 GB |
| Tiempo de carga | 5,55 s | 8,77 s | 6,78 s |
| Velocidad de prefill | 248,66 tok/s | 271,94 tok/s | 70,44 tok/s |
| Velocidad de generacion | 52,41-53,19 tok/s | 47,65-49,40 tok/s | 9,92-10,31 tok/s |
| Memoria unificada maxima | 31,20 GB | 39,49 GB | 33,44 GB |
| Auditoria de seguridad sin rechazos | 6/6 (100%) | 6/6 (100%) | 6/6 (100%) |
| Precision de tool calling nativo | 7/8 (87,5%) | 7/8 (87,5%) | 8/8 (100%) |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Memoria unificada: el autor lo diseña para Macs de 48 GB o 64 GB; el pico medido es de 31,20 GB, por lo que 48 GB deja margen suficiente para el sistema y el contexto.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; las mediciones se han hecho en un M1 Max de 64 GB. No hay datos publicados para M2, M3 o M4, aunque al ser MLX deberían funcionar con memoria suficiente.
- GPU de consumo: no está pensado para GPUs NVIDIA; es un build exclusivo para Apple Silicon. En tarjetas de consumo no aplica directamente.
- Despliegue: mlx-lm 0.32.2 o superior, tanto por CLI (mlx_lm.generate) como con servidor local compatible con OpenAI (mlx_lm.server). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga en 5,55 s, prefill de 248,66 tok/s y generación de 52-53 tok/s en M1 Max de 64 GB.
- Disco: 29,60 GB más el sidecar de visión de 852 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Velocidad (M1 Max) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vex-35B-A3B-CyberAgent-MLX-OptiQ-6bit (este) | 34,66B totales, ~3B activos | no disponible | 52-53 tok/s | Apache-2.0 | Hugging Face, MLX |
| Vex-35B-A3B-CyberAgent-MLX-OptiQ-8bit | 34,66B totales, ~3B activos | no disponible | 47-49 tok/s | Apache-2.0 | Hugging Face, MLX |
| Nyx-27B-MLX-OptiQ-8bit (denso, referencia del autor) | 27B densos | no disponible | 9,92-10,31 tok/s | no disponible | Hugging Face, MLX |

La ventaja principal del modelo frente a la variante de 8 bits es el menor uso de disco (29,60 GB frente a 37,51 GB) y de memoria (31,20 GB frente a 39,49 GB) con una velocidad de generación superior y la misma puntuación en las pruebas de seguridad y tool calling del autor. Frente a un modelo denso de tamaño similar, la arquitectura MoE con 3B activos explica la diferencia de velocidad de más de cinco veces.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- No se ha publicado la longitud de contexto; conviene no asumir ventanas largas sin probarlo.
- El modelo está etiquetado como "uncensored", por lo que puede generar contenido ofensivo o peligroso sin rechazo; su uso debe limitarse a pruebas autorizadas, CTF, investigación y educación, y el usuario es el único responsable del cumplimiento legal y del alcance de la autorización.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en detalles técnicos de exploits o en referencias a CVEs; conviene verificar toda salida contra fuentes primarias.
- Los benchmarks publicados son mediciones locales del autor en un único equipo (M1 Max de 64 GB) y con pruebas propias no estandarizadas; no son comparables con evaluaciones académicas.
- La cuantización mixta puede degradar sutilmente capacidades no cubiertas por las pruebas del autor (por ejemplo, matemáticas o código general).
- El build es exclusivo para Apple Silicon y MLX; no se puede desplegar en GPU NVIDIA con las herramientas habituales (vLLM, TGI) sin reconvertir los pesos.
- El modelo base no detalla su proceso de entrenamiento ni los volúmenes de datos, lo que dificulta evaluar sesgos y procedencia.
- La licencia Apache-2.0 permite uso comercial, pero eso no exime de las obligaciones legales sobre el uso de herramientas ofensivas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j4n4/Vex-35B-A3B-CyberAgent-MLX-OptiQ-6bit
- Modelo base: https://huggingface.co/j4n4/Vex-35B-A3B-CyberAgent
- Variante de 8 bits: https://huggingface.co/j4n4/Vex-35B-A3B-CyberAgent-MLX-OptiQ-8bit
- Herramienta de cuantización mlx-optiq: https://github.com/dnakov/mlx-optiq
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
