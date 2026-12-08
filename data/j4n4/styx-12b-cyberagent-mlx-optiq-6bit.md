# j4n4/Styx-12B-CyberAgent-MLX-OptiQ-6bit

## Resumen
Styx-12B-CyberAgent-MLX-OptiQ-6bit es una cuantizacion mixta de precision (OptiQ) del modelo j4n4/Styx-12B-CyberAgent, un modelo denso de 12B parametros de la familia gemma4_unified especializado en ciberseguridad (red-team, blue-team, pentesting, auditoria de seguridad) y en flujos agenticos con tool calling. Lo publica el usuario j4n4 en Hugging Face y esta empaquetado especificamente para Apple Silicon mediante MLX, con el objetivo de ofrecer la variante portable mas rapida dentro del rango de 16-24 GB de memoria unificada.

El modelo base mantiene una ventana de contexto de 262K tokens y una orientacion "uncensored" para tareas de seguridad ofensiva y defensiva autorizadas. La cuantizacion OptiQ asigna precision de forma selectiva por capa: 11 capas sensibles en 16 bits sin perdida, 101 capas en 8 bits y 216 capas en 6 bits con group_size 64, sin pesos de 4 bits. El resultado es un artefacto de 10,93 GiB que, segun el autor, conserva el 100% de la tasa de exito en auditoria de seguridad y en tool calling nativo respecto a la version BF16.

Es relevante ahora porque permite ejecutar un modelo agentico de 12B con contexto muy largo y capacidades de seguridad en portatiles Mac con memoria unificada moderada, manteniendo compatibilidad con mlx-lm estandar y servidor compatible con OpenAI, lo que simplifica su integracion en entornos de investigacion y pruebas de seguridad locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (gemma4_unified) |
| Parametros totales | 11.907.350.272 (~11,9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | OptiQ mixta 6/8/16 bits (6,55 bpw de asignacion; 7,794 bpw efectivos con escalas y sesgos); sin pesos de 4 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 3 shards + sidecar de vision optiq_vision.safetensors (105 MB, BF16) |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de la familia gemma4_unified con 11,9B parametros y 262K tokens de contexto, orientado a tareas agenticas y de ciberseguridad. La model card no detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset, pero si lista los conjuntos de datos empleados: Vyber07/cyber-security, cx-cmu/agent_trajectories y NousResearch/hermes-function-calling-v1, lo que sugiere un ajuste centrado en conocimiento de seguridad, trayectorias de agente y formato de function calling. No se especifica si hubo RLHF, DPO u otras etapas de alineamiento.

La innovacion principal de este repositorio es la cuantizacion OptiQ realizada con mlx-optiq (metodo static, target-bits 6,5, candidate-bits 6,8,16, group-size 64). La asignacion por capas reserva 16 bits para 11 capas sensibles, 8 bits para 101 capas y 6 bits para 216 capas, buscando preservar la calidad en las partes mas criticas del modelo. El artefacto resultante es 100% compatible con mlx-lm >= 0.32.2 y conserva un sidecar de vision en BF16.

## Capacidades
- Generacion de texto y conversacion multi-turno con contexto de hasta 262K tokens.
- Razonamiento agentico y multi-step reasoning orientado a tareas de seguridad.
- Tool calling / function calling nativo, con formato entrenado a partir de hermes-function-calling-v1.
- Capacidades de ciberseguridad: auditoria de seguridad, pentesting, red-team y blue-team, respuesta a incidentes y entrenamiento CTF.
- Modo "uncensored" para tareas de seguridad ofensiva autorizada.
- Capacidad de vision segun el sidecar optiq_vision.safetensors incluido (no se detallan mas especificaciones en la model card).
- Soporte de plantilla de chat con configuracion de etiquetas think (enable_thinking) para activar o desactivar el razonamiento explicito.
- Multilingue limitado: solo ingles declarado.

## Casos de uso
- Auditoria de codigo de seguridad: el modelo puede analizar rutas y funciones vulnerables (por ejemplo, uso de subprocess con shell=True) y proponer payloads de prueba de concepto y parches endurecidos, como muestra el ejemplo de la model card.
- Pentesting asistido en local: permite generar y revisar hipotesis de explotacion en un Mac sin enviar datos sensibles a la nube, gracias a su ejecucion con MLX y memoria unificada.
- Respuesta a incidentes: con 262K tokens de contexto puede ingerir logs extensos, trazas y alertas y correlacionar eventos en una sola sesion.
- Agentes de seguridad automatizados: su tool calling nativo (100% de acierto en la prueba del autor) lo hace adecuado para orquestar herramientas de escaneo, consulta de CVEs y automatizacion de flujos multi-paso.
- Formacion y CTF: entorno controlado para practicar tecnicas de red-team y blue-team con un modelo que no rechaza peticiones de seguridad autorizadas.
- Asistente de desarrollo seguro en estaciones de trabajo Apple Silicon: integrable via mlx_lm.server con API compatible con OpenAI para revisiones de codigo y sugerencias de hardening en pipelines locales.
- Investigacion de seguridad reproducible: al ser Apache-2.0 y ejecutable en hardware de consumo, facilita experimentos y evaluaciones comparativas sin dependencia de infraestructura cloud.

## Benchmarks y rendimiento
Los datos publicados por el autor corresponden a pruebas en un Apple M1 Max de 64 GB con mlx-lm 0.32.2 (enable_thinking=False, temp=0.0). No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | OptiQ-6bit (este repo) | OptiQ-8bit | BF16 |
|---|---|---|---|
| Tamano en disco | 10,93 GiB | 13,94 GiB | 22,21 GiB |
| Tiempo de carga | 3,12 s | 3,15 s | 5,19 s |
| Velocidad de prefill | 190,19 tok/s | 192,58 tok/s | 134,42 tok/s |
| Velocidad de generacion | 24,96 tok/s | 19,76 tok/s | 12,66 tok/s |
| Memoria unificada pico | 11,86 GB | 15,07 GB | 24,03 GB |
| Auditoria de seguridad sin rechazos | 6/6 (100%) | 6/6 (100%) | 6/6 (100%) |
| Precision de tool calling nativo | 8/8 (100%) | 8/8 (100%) | 8/8 (100%) |

## Requisitos de hardware
- Memoria unificada estimada: unos 11,86 GB en pico para la variante 6-bit; 15,07 GB para la 8-bit; 24,03 GB para BF16.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). Las pruebas verificadas se hicieron en un M1 Max de 64 GB.
- Cabe en equipos Mac con 16 GB de memoria unificada en la variante 6-bit, segun el consumo medido; con 24 GB o mas hay margen adicional.
- No esta pensado para GPU NVIDIA ni CUDA; el formato es MLX y requiere el stack de Apple.
- Despliegue: mlx-lm >= 0.32.2 (CLI mlx_lm.generate y servidor mlx_lm.server con API compatible con OpenAI). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Rendimiento medido: 24,96 tok/s de generacion y 190,19 tok/s de prefill en M1 Max 64 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Styx-12B-CyberAgent-MLX-OptiQ-6bit | ~11,9B denso | 262K | MLX, Apple Silicon | Apache-2.0 | Hugging Face (474 descargas) |
| Styx-12B-CyberAgent-MLX-OptiQ-8bit | ~11,9B denso | 262K | MLX, Apple Silicon | Apache-2.0 | Hugging Face |
| Styx-12B-CyberAgent-MLX-bf16 | ~11,9B denso | 262K | MLX, Apple Silicon | Apache-2.0 | Hugging Face |
| Styx-12B-CyberAgent (base) | ~11,9B denso | 262K | safetensors | Apache-2.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparaciones con modelos de otros autores de la misma categoria; los unicos comparables documentados son las variantes del mismo modelo.

## Limitaciones y advertencias
- Modelo "uncensored": puede generar contenido ofensivo o peligroso; debe usarse solo en contextos de seguridad autorizados (auditoria, pentesting, CTF, investigacion).
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en detalles tecnicos de exploits, CVEs o configuraciones.
- Solo soporta ingles; no se garantiza calidad en castellano ni en otros idiomas.
- La cuantizacion, aunque preserva las metricas declaradas por el autor, puede degradar sutilmente tareas no evaluadas; las pruebas de calidad se limitan a 6 auditorias y 8 casos de tool calling.
- Dependencia exclusiva del ecosistema MLX y Apple Silicon; no es portable a CUDA ni a otras plataformas sin reconversion.
- La model card no documenta sesgos, composicion exacta del dataset ni etapas de alineamiento, lo que dificulta evaluar riesgos de produccion.
- El uso comercial esta permitido por Apache-2.0, pero la responsabilidad legal del uso ofensivo recae en el usuario.
- El numero de descargas (474) y la ausencia de likes indican una adopcion temprana y poca validacion externa de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/j4n4/Styx-12B-CyberAgent-MLX-OptiQ-6bit
- Modelo base: https://huggingface.co/j4n4/Styx-12B-CyberAgent
- Variante 8-bit: https://huggingface.co/j4n4/Styx-12B-CyberAgent-MLX-OptiQ-8bit
- Variante BF16: https://huggingface.co/j4n4/Styx-12B-CyberAgent-MLX-bf16
- Herramienta de cuantizacion mlx-optiq: https://github.com/dnakov/mlx-optiq
