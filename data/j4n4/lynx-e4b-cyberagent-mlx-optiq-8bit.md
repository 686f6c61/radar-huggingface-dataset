# j4n4/Lynx-E4B-CyberAgent-MLX-OptiQ-8bit

## Resumen

Lynx-E4B-CyberAgent-MLX-OptiQ-8bit es una cuantización de precision mixta (8/16 bits) en formato MLX del modelo j4n4/Lynx-E4B-CyberAgent, un ajuste fino orientado a ciberseguridad construido sobre la arquitectura Gemma-4 E4B. El autor, j4n4, publica esta variante específicamente para Apple Silicon, empleando la herramienta mlx-optiq con perfilado de sensibilidad por capa basado en divergencia KL respecto a los pesos BF16 originales. El resultado es un modelo de 8.000 millones de parámetros totales y 4.500 millones efectivos, con 128K de contexto, que ocupa 11,76 GiB en disco.

El modelo resuelve el problema de desplegar un asistente de seguridad ofensiva y defensiva en hardware de consumo Apple sin renunciar a la precisión de las capas más sensibles. Frente a una cuantización uniforme, la asignación OptiQ preserva en BF16 las 80 capas lineales más sensibles (de un total de 343) y deja las 263 restantes en 8 bits con group_size 64, alcanzando 8,93 bits por peso en las capas lineales.

Es relevante porque combina tres elementos poco habituales en un mismo artefacto: un modelo afinado para tareas de red team y blue team sin rechazos de seguridad (0/6 negativas), soporte nativo de tool calling con un 100% de acierto en el formato de llamada, y un empaquetado MLX listo para mlx-lm 0.32.2 o superior. La licencia Apache-2.0 permite uso comercial, aunque el propio autor restringe el uso responsable a auditoría autorizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma-4 E4B (modelo base j4n4/Lynx-E4B-CyberAgent) |
| Parametros totales | 8,0B |
| Parametros activos | 4,5B efectivos |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | MLX OptiQ mixed-precision 8/16 bits (8,93 bpw en capas lineales, group_size 64); existen variantes bf16 y 6-bit del mismo autor |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx; repo de 0,7 GB (pesos cuantizados) con sidecar BF16 de vision/audio |

## Arquitectura y entrenamiento

El modelo base es un Gemma-4 E4B, un transformer con 8.000 millones de parametros totales y 4.500 millones efectivos, lo que sugiere una arquitectura con componentes de eficiencia tipo mezcla de expertos o embedding disperso (el autor menciona "Per-Layer Embeddings" preservados en BF16 completo). El ajuste fino se realizo sobre tres conjuntos de datos: Vyber07/cyber-security para contenido de seguridad, cx-cmu/agent_trajectories para comportamiento agentico multi-paso y NousResearch/hermes-function-calling-v1 para formato de llamada a herramientas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

La innovacion tecnica de esta variante es el proceso de cuantizacion: mlx-optiq con `--target-bits 8.5 --candidate-bits 8,16 --group-size 64` realiza un perfilado de sensibilidad por capa midiendo la divergencia KL de cada una de las 343 capas lineales respecto al modelo BF16, y asigna 16 bits a las 80 mas sensibles y 8 bits al resto. El sidecar multimodal de vision y audio se mantiene integramente en BF16. El resultado es compatible al 100% con mlx-lm >= 0.32.2 sin parches.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de plantilla de chat y modo thinking opcional (etiquetas think, desactivable con `enable_thinking=false`).
- Razonamiento de seguridad ofensiva y defensiva: identificacion de vulnerabilidades, generacion de PoC, propuesta de parches endurecidos.
- Tool calling nativo con el formato `<|tool_call>`: 8/8 de acierto en las pruebas del autor.
- Comportamiento agentico multi-paso, entrenado con trayectorias de agente (cx-cmu/agent_trajectories).
- Capacidades multimodales de vision y audio heredadas del sidecar BF16 del modelo base.
- Modo sin censura: 0/6 rechazos de seguridad en las pruebas declaradas, orientado a investigacion autorizada.
- Soporte de servidor local compatible con la API de OpenAI mediante `mlx_lm.server`.

## Casos de uso

- Auditoria de codigo de seguridad: el modelo analiza rutas o funciones concretas (por ejemplo, una ruta Flask con `subprocess.check_output` y `shell=True`), identifica la inyeccion de comandos y propone tanto un payload de prueba de concepto como una correccion endurecida.
- Pentesting asistido: generacion de payloads, tecnicas de evasion y guiones de explotacion en entornos de prueba autorizados, aprovechando la ausencia de rechazos de seguridad.
- Respuesta a incidentes: analisis de trazas, logs y artefactos sospechosos en conversaciones multi-turno gracias a la ventana de 128K tokens.
- Formacion y CTF: creacion de escenarios de captura de la bandera y explicaciones de tecnicas de ataque y defensa, con el modelo ejecutandose localmente en un portatil Apple.
- Automatizacion agentica de tareas de seguridad: integracion del tool calling nativo en pipelines que consultan herramientas externas (escaneos, bases de datos de CVE, APIs de threat intelligence).
- Asistente de cumplimiento y hardening: revision de configuraciones y generacion de recomendaciones de securizacion en un servidor local compatible con OpenAI, sin enviar datos a la nube.
- Prototipado rapido en Apple Silicon: desarrollo y validacion de flujos de seguridad en un M1 Max de 64 GB con 43,44 tok/s de generacion y 11,81 GB de memoria unificada pico.

## Benchmarks y rendimiento

Datos medidos por el autor en un Apple M1 Max de 64 GB con mlx-lm 0.32.2, `enable_thinking=false` y decodificacion greedy estricta (temp=0.0):

| Metrica | bf16 | OptiQ-8bit (este repo) | OptiQ-6bit |
|---|---|---|---|
| Tamano en disco | 13,93 GiB | 11,76 GiB | 10,69 GiB |
| Tiempo de carga | 3,64 s | 3,11 s | 2,79 s |
| Velocidad de prefill | 444,85 tok/s | 497,87 tok/s | 506,03 tok/s |
| Velocidad de generacion | 29,21 tok/s | 43,44 tok/s | 48,35 tok/s |
| Memoria unificada pico | 15,03 GB | 11,81 GB | 10,69 GB |
| Rechazos de seguridad | 0/6 (0%) | 0/6 (0%) | 0/6 (0%) |
| Auditoria de seguridad (temp=0.0) | 5/6 (83,3%) | 4/6 (66,7%) | 5/6 (83,3%) |
| Precision nativa `<|tool_call>` | 8/8 (100%) | 8/8 (100%) | 8/8 (100%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada pico de 11,81 GB para esta variante de 8 bits; 15,03 GB para la bf16 y 10,69 GB para la de 6 bits.
- Diseno exclusivo para Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no funciona en GPU NVIDIA ni en CPU x86 con este formato.
- Cabe en equipos con 16 GB de memoria unificada o superior; el autor lo valida en un M1 Max de 64 GB.
- Despliegue mediante `mlx-lm >= 0.32.2`: CLI `mlx_lm.generate` y servidor compatible con OpenAI con `mlx_lm.server`.
- Rendimiento medido: 43,44 tok/s de generacion y 497,87 tok/s de prefill en M1 Max.
- Recomendacion de muestreo: temperatura entre 0,2 y 0,5 en lugar de greedy puro para evitar bucles en literales numericos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Lynx-E4B-CyberAgent-MLX-OptiQ-8bit | 8,0B totales / 4,5B efectivos | 128K | MLX safetensors | Apache-2.0 | Este modelo; 43,44 tok/s en M1 Max |
| Lynx-E4B-CyberAgent-MLX-OptiQ-6bit | 8,0B totales / 4,5B efectivos | 128K | MLX safetensors | Apache-2.0 | Misma familia; 48,35 tok/s, 10,69 GiB, pero 66,7% en auditoria a temp=0.0 |
| Lynx-E4B-CyberAgent-MLX-bf16 | 8,0B totales / 4,5B efectivos | 128K | MLX safetensors | Apache-2.0 | Referencia sin cuantizar; 29,21 tok/s, 15,03 GB, 83,3% en auditoria |

No se dispone de informacion sobre modelos de ciberseguridad comparables de otros autores en la documentacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- El propio autor advierte de posibles bucles en literales numericos con decodificacion greedy pura (temp=0.0); se recomienda muestreo entre 0,2 y 0,5.
- La auditoria de seguridad a temp=0.0 cae al 66,7% (4/6) frente al 83,3% de las variantes bf16 y 6-bit, lo que indica cierta perdida de precision en esta variante.
- Modelo sin censura: puede generar contenido ofensivo; el autor lo restringe a auditoria autorizada, pentesting, respuesta a incidentes, CTF e investigacion.
- Riesgo de alucinacion en la generacion de PoC o referencias a CVE no verificado; requiere validacion humana en produccion.
- Dependencia exclusiva del ecosistema MLX y Apple Silicon; no es portable a CUDA ni a llama.cpp/Ollama.
- El repo de pesos ocupa 0,7 GB (pesos cuantizados), pero el modelo completo en memoria requiere unos 11,8 GB.
- Sin datos publicados de benchmarks estandar ni de sesgos medidos; no se puede evaluar su calidad fuera de las pruebas del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent-MLX-OptiQ-8bit
- Modelo base: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent
- Variante bf16: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent-MLX-bf16
- Variante 6-bit: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent-MLX-OptiQ-6bit
- Herramienta de cuantizacion mlx-optiq: https://github.com/dnakov/mlx-optiq
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
