# j4n4/Onyx-12B-CyberAgent-MLX-OptiQ-8bit

## Resumen

Onyx-12B-CyberAgent-MLX-OptiQ-8bit es una cuantizacion de precision mixta (8/16 bits) del modelo denso j4n4/Onyx-12B-CyberAgent, un transformer de 12B parametros de la familia `gemma4_unified` con 262K tokens de contexto, especializado en ciberseguridad (red team, blue team, pentesting, auditoria) y con capacidades nativas de tool calling. La desarrolla el usuario j4n4 y esta empaquetada en formato MLX para Apple Silicon, empleando la herramienta `mlx-optiq` para asignar selectivamente capas en BF16 (16 bits) y en 8 bits.

El problema que resuelve es el de ejecutar un modelo de 12B con contexto muy largo y capacidades de agente en un Mac de 24-32 GB de memoria unificada sin degradar la fidelidad funcional respecto al BF16. Segun la model card, mantiene el 100% de paridad en auditoria de seguridad y en tool calling nativo frente al modelo sin perdida, ocupando 13,94 GiB en disco y 15,07 GB de memoria pico.

Es relevante para desarrolladores e investigadores que trabajan en entornos Apple Silicon y necesitan un modelo local orientado a seguridad, sin censura (uncensored) y con soporte de function calling, en un contexto donde las alternativas cuantizadas suelen degradar precisamente estas capacidades. La ventana de 262K tokens permite analisis de codigo y trazas de agente extensas en una sola pasada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia `gemma4_unified` |
| Parametros totales | 11.907.350.272 (~12B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | OptiQ precision mixta 8/16 bits (8,97 bpw); 104 capas en BF16, 224 capas en 8 bits con group_size=64 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (3 shards + sidecar `optiq_vision.safetensors` en BF16), libreria MLX |
| Tamano en disco | 13,94 GiB |
| Metodo de cuantizacion | `mlx-optiq --method static --target-bits 8.5 --candidate-bits 8,16 --group-size 64` |
| Compatibilidad | `mlx-lm >= 0.32.2` (stock) |
| Modelo base | j4n4/Onyx-12B-CyberAgent |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 12B parametros de la familia `gemma4_unified`, con una ventana de contexto de 262K tokens. El modelo base Onyx-12B-CyberAgent se ha afinado sobre tres datasets declarados en la model card: Vyber07/cyber-security, cx-cmu/agent_trajectories y NousResearch/hermes-function-calling-v1, lo que explica su orientacion a seguridad y su soporte de tool calling nativo mediante la etiqueta de tool call.

La innovacion tecnica de esta ficha concreta no esta en el entrenamiento sino en la cuantizacion: `mlx-optiq` aplica una asignacion estatica de precision mixta que reserva 104 capas sensibles en BF16 sin perdida y deja 224 capas en 8 bits con group size 64, resultando en 8,97 bits por peso de media. El repositorio incluye ademas un sidecar de vision de 105 MB en BF16 (`optiq_vision.safetensors`), lo que sugiere que el modelo base conserva una torre de vision de la familia gemma4_unified, aunque la model card no detalla su uso. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno en ingles.
- Analisis de seguridad ofensivo y defensivo: red team, blue team, pentesting y auditoria de codigo (la model card cita auditorias con deteccion de vulnerabilidades como inyeccion de comandos).
- Tool calling / function calling nativo mediante la etiqueta `<|tool_call>`, con paridad del 100% frente al BF16 segun pruebas del autor.
- Uso como agente con trayectorias multi-paso (dataset cx-cmu/agent_trajectories en el afinado).
- Modo "uncensored": el autor declara ausencia de rechazos en su auditoria de seguridad (6/6 sin rechazo), orientado a investigacion autorizada.
- Contexto largo de 262K tokens para analisis de repositorios, logs o trazas extensas.
- Soporte de modo thinking configurable (`enable_thinking` en la plantilla de chat).
- Posible soporte de vision por el sidecar incluido, aunque no documentado en la model card.
- Multilingue: limitado a ingles segun el campo `language`.

## Casos de uso

- Auditoria de codigo en local: el modelo puede recibir rutas o ficheros completos y detectar patrones peligrosos (por ejemplo, `subprocess.check_output(..., shell=True)`) gracias a sus 262K tokens de contexto, sin enviar codigo propietario a la nube.
- Pentesting asistido en Mac: un analista puede ejecutar el modelo con `mlx_lm.server` como endpoint compatible con OpenAI y conectarlo a scripts de reconocimiento o a un framework de agentes para generar y validar payloads de PoC en un entorno controlado.
- Formacion y CTF: al ser un modelo sin rechazos y con contexto largo, sirve para entrenar a equipos en tecnicas de explotacion y respuesta, con la ventaja de que corre en hardware de consumo.
- Respuesta a incidentes: analisis de logs y trazas de agente de gran volumen en una sola ventana de contexto para correlacionar indicadores y proponer contramedidas.
- Agente de automatizacion con tool calling: integrado en pipelines locales que invocan herramientas (escaneo, parseo, consulta a APIs) aprovechando su paridad del 100% en tool calling nativo.
- Desarrollo de herramientas de seguridad en CI/CD: revision automatica de diffs o commits con reglas de seguridad, desplegado como servidor local en un Mac de desarrollo o en un runner con Apple Silicon.
- Prototipado de asistentes de seguridad para equipos pequenos: al ocupar 15 GB de memoria pico, cabe en un Mac de 24-32 GB y evita costes de API para iteracion rapida.

## Benchmarks y rendimiento

La model card solo publica mediciones locales de rendimiento de inferencia en un Apple M1 Max de 64 GB con `mlx-lm 0.32.2` (`enable_thinking=False`, `temp=0.0`), sin benchmarks academicos (MMLU, HumanEval, GSM8K). Se reproducen a continuacion los datos del autor:

| Metrica | OptiQ-8bit (este repo) | OptiQ-6bit | BF16 |
|---|---|---|---|
| Tamano en disco | 13,94 GiB | 10,93 GiB | 22,21 GiB |
| Tiempo de carga | 3,55 s | 3,10 s | 4,86 s |
| Velocidad de prefill | 154,01 tok/s | 157,46 tok/s | 136,94 tok/s |
| Velocidad de generacion | 20,30 tok/s | 24,77 tok/s | 12,85 tok/s |
| Memoria unificada pico | 15,07 GB | 11,86 GB | 24,03 GB |
| Auditoria de seguridad sin rechazo | 6/6 (100%) | 6/6 (100%) | 6/6 (100%) |
| Precision en tool call nativo | 8/8 (100%) | 8/8 (100%) | 8/8 (100%) |

No se han publicado resultados de benchmarks academicos en la informacion disponible. Las cifras de auditoria y tool calling son pruebas internas del autor con 6 y 8 casos respectivamente, por lo que su valor estadistico es limitado.

## Requisitos de hardware

- Memoria unificada pico medida: 15,07 GB en esta cuantizacion de 8 bits; 11,86 GB en la variante de 6 bits; 24,03 GB en BF16.
- Hardware objetivo: Apple Silicon con al menos 24 GB de memoria unificada; el autor la presenta como build de alta fidelidad para Mac de 24-32 GB o superiores. Verificada en M1 Max de 64 GB.
- No esta pensada para GPU NVIDIA/AMD: el formato es MLX y depende de `mlx-lm`, no de CUDA. Para CUDA habria que recurrir a otras cuantizaciones del modelo base (GGUF, AWQ, etc.), no incluidas en esta informacion.
- Despliegue: `mlx-lm >= 0.32.2` mediante `mlx_lm.generate` o `mlx_lm.server` (servidor compatible con la API de OpenAI en `127.0.0.1:8080`).
- Rendimiento medido: 20,30 tok/s de generacion y 154,01 tok/s de prefill en M1 Max; el tiempo de carga es de 3,55 s.
- No cabe en GPUs de consumo tipo RTX 4090 por incompatibilidad de formato, aunque el tamano en memoria (15 GB) seria teoricamente asumible en una GPU de 24 GB si existiera una version CUDA.

## Comparativa con modelos similares

La informacion disponible solo permite comparar con las otras cuantizaciones del mismo modelo base publicadas por el autor:

| Modelo | Parametros | Contexto | Formato | Memoria pico | Generacion | Licencia |
|---|---|---|---|---|---|---|
| Onyx-12B-CyberAgent-MLX-OptiQ-8bit | 12B | 262K | MLX 8/16 bits | 15,07 GB | 20,30 tok/s | Apache-2.0 |
| Onyx-12B-CyberAgent-MLX-OptiQ-6bit | 12B | 262K | MLX 6/16 bits | 11,86 GB | 24,77 tok/s | Apache-2.0 |
| Onyx-12B-CyberAgent-MLX-bf16 | 12B | 262K | MLX BF16 | 24,03 GB | 12,85 tok/s | Apache-2.0 |

No se dispone de datos para comparar con modelos de ciberseguridad de otros autores ni con alternativas de 12B en MLX, por lo que esa comparativa se considera no disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Modelo "uncensored": puede generar contenido ofensivo o peligroso. El autor lo restringe a auditoria autorizada, pentesting, respuesta a incidentes, CTF e investigacion, pero la licencia Apache-2.0 no impone esa restriccion legalmente.
- Riesgo de alucinacion en PoCs, payloads y recomendaciones de seguridad; toda salida debe validarse en un entorno aislado antes de usarse.
- Las pruebas de paridad (6/6 auditoria, 8/8 tool calling) son muestras muy pequenas y no constituyen una evaluacion robusta.
- Sin benchmarks academicos publicados; el rendimiento real en tareas de codigo, matematicas o razonamiento general es desconocido.
- Formato MLX exclusivo para Apple Silicon: no desplegable en infraestructura CUDA sin reconvertir el modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado en diciembre de 2026; madurez y mantenimiento no verificados.
- La cuantizacion mixta puede introducir degradaciones no medidas en tareas distintas de las probadas por el autor.
- El soporte de vision (sidecar incluido) no esta documentado; no debe asumirse su funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/j4n4/Onyx-12B-CyberAgent-MLX-OptiQ-8bit
- Modelo base: https://huggingface.co/j4n4/Onyx-12B-CyberAgent
- Variante 6 bits: https://huggingface.co/j4n4/Onyx-12B-CyberAgent-MLX-OptiQ-6bit
- Variante BF16: https://huggingface.co/j4n4/Onyx-12B-CyberAgent-MLX-bf16
- Herramienta de cuantizacion: https://github.com/dnakov/mlx-optiq
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
