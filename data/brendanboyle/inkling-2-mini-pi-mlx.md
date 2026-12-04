# brendanboyle/Inkling-2-Mini-Pi-MLX

## Resumen

Inkling 2 Mini Pi MLX es un adaptador LoRA en formato MLX para el modelo base Inkling 2 Mini, portado de forma independiente por brendanboyle a partir del adaptador original de Harness Hub (Inkling-2-Mini-pi-adapted). El adaptador está afinado para generación de texto y llamadas a herramientas con un esfuerzo de razonamiento alto, y se distribuye en dos variantes: una para MLX-LM (53,5 MB) y otra para oMLX (108,2 MB). Ambas preservan los 192 factores LoRA en float32 sobre 96 proyecciones del modelo base.

El modelo no es un modelo completo, sino un adaptador que se aplica en tiempo de inferencia sobre los checkpoints cuantizados de Inkling 2 Mini publicados por mlx-community (Inkling-2-Mini-4bit e Inkling-2-Mini-oQ3e-mtp). Su relevancia radica en que permite reproducir el comportamiento del adaptador Pi de Harness Hub en Apple Silicon sin depender de la pila PEFT original, con verificación bit a bit de los factores convertidos.

La licencia es Apache 2.0 y el repositorio ocupa 0,2 GB. No se dispone de información sobre el número de parámetros del modelo base, la longitud de contexto nativa ni los idiomas soportados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base Inkling 2 Mini; formato MLX |
| Parametros totales | no disponible (adaptador: 53,5 MB MLX-LM / 108,2 MB oMLX) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (configurada en el ejemplo de proveedor Pi del README) |
| Tipos de cuantizacion | El adaptador se aplica sobre bases cuantizadas 4-bit (Inkling-2-Mini-4bit) y oQ3e (Inkling-2-Mini-oQ3e-mtp) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX-LM: adapter_config.json + adapters.safetensors; oMLX: adapter_config.json + adapters.safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 96 que cubre 96 proyecciones del modelo base, con 192 factores almacenados en float32. La conversión a MLX transpone cada factor LoRA al layout de MLX y serializa el resultado; la conversión a oMLX empaqueta los factores Q, K y V de ventana deslizante en una proyección de entrada de rango 96 y rellena con ceros las proyecciones de atención completa para las salidas fuera del LoRA original. En ambos casos se verifica que los factores coinciden bit a bit con el origen y que las dos variantes producen salidas idénticas en float64 sobre tres filas de prueba por proyección.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de datos ni si hubo RLHF o DPO en el adaptador original. El adaptador está pensado para usarse con esfuerzo de razonamiento alto y temperatura 0, y el README menciona que el parser de herramientas proviene de MLX-LM PR #2115 y el cargador de modelo de MLX-LM PR #2086, lo que indica que la integración depende de revisiones concretas de MLX-LM.

## Capacidades

- Generación de texto con razonamiento de alto esfuerzo (modo thinking configurable mediante `reasoning_effort: high`).
- Llamadas a herramientas (tool calls) y function calling, con parser de herramientas integrado en MLX-LM.
- Ejecución de tareas verificables sobre ficheros: el README reporta tres tareas de file-tools con Pi completadas correctamente.
- Integración con el harness Pi mediante API compatible con OpenAI (`openai-completions`).
- Compatibilidad con servidores MLX-LM (`mlx_lm.server`) y oMLX (versiones 0.8.2 y 0.8.4 validadas).
- Soporte de streaming de uso (`supportsUsageInStreaming`).
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente de código local en Apple Silicon: el adaptador se carga sobre Inkling-2-Mini-4bit con `mlx_lm.server` y se expone como endpoint compatible con OpenAI, permitiendo usarlo desde editores o CLIs sin salir del equipo.
- Automatización de tareas sobre ficheros: las tres tareas verificables del README (file-tools) demuestran que el adaptador puede ejecutar operaciones concretas sobre el sistema de ficheros en un harness tipo Pi.
- Agentes multi-paso con tool calling: el parser de herramientas de MLX-LM PR #2115 y el modo de razonamiento alto permiten encadenar llamadas a funciones en pipelines de agentes.
- Despliegue en oMLX para equipos con Apple Silicon: la variante oMLX se integra como adaptador LoRA en la configuración avanzada del modelo base oQ3e, útil para entornos que ya usan oMLX como servidor local.
- Reproducción de experimentos de Harness Hub: al preservar los 192 factores bit a bit, sirve para replicar resultados del adaptador Pi original sin depender de PEFT.
- Evaluación comparativa de adaptadores: el repositorio incluye `evaluate_pi.py` y comparaciones entre brazos con y sin adaptador, útil para medir la contribución del LoRA en tareas concretas.
- Prototipado de asistentes con razonamiento explícito: el modo de esfuerzo alto y temperatura 0 facilita pruebas deterministas en local.

## Benchmarks y rendimiento

El README reporta una comparación de humo (smoke test) con Pi sobre tres tareas verificables de ficheros, ejecutada en un M4 Max con esfuerzo alto y temperatura 0. No se proporcionan cifras agregadas de MMLU, HumanEval, GSM8K ni similares.

| Prueba | Entorno | Resultado |
|---|---|---|
| Tres tareas de file-tools con adaptador | oMLX 0.8.2, 56 proyecciones empaquetadas | 3/3 completadas |
| Tres tareas de file-tools con adaptador | oMLX 0.8.4, 56 proyecciones empaquetadas | 3/3 completadas |
| Tres tareas de file-tools sin adaptador | oMLX 0.8.4, base oQ3e | 3/3 completadas |
| Tres tareas de file-tools con adaptador | MLX-LM en M4 Max, high effort, temp 0 | 3/3 completadas |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/unified memory: el adaptador añade 53,5 MB (MLX-LM) o 108,2 MB (oMLX) sobre el modelo base; el consumo dominante es el del base cuantizado (4-bit u oQ3e), cuyo tamaño no se detalla en la información disponible.
- GPU recomendadas: Apple Silicon; el README cita pruebas en un M4 Max. No se mencionan GPU NVIDIA (A100, H100, RTX 4090) porque el formato MLX está orientado a Apple Silicon.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente para el base cuantizado; el README recomienda ejecutar una sola carga de modelo a la vez y comprobar `memory_pressure -Q` antes de arrancar.
- Opciones de despliegue: `mlx_lm.server` con `--adapter-path`, oMLX (versiones 0.8.2 y 0.8.4 validadas), y el harness Pi como cliente. Requiere Python 3.12, `uv` y revisiones concretas de MLX-LM (PR #2086 y PR #2115).
- Latencia y throughput: no disponible. El README usa presupuestos pequeños de smoke test (`--max-tokens 2048`, contexto 8192) sin reportar métricas de velocidad.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Pi-MLX (este) | LoRA MLX para Pi, high effort | Inkling-2-Mini-4bit / oQ3e-mtp | 8192 (config. ejemplo) | Apache 2.0 | Hugging Face, 0 descargas |
| Inkling-2-Mini-Codex-MLX | LoRA MLX para Codex, high effort | Inkling 2 Mini | no disponible | Apache 2.0 (presumible) | Hugging Face |
| Inkling-2-Mini-Hermes-MLX | LoRA MLX para Hermes Agent, high effort | Inkling 2 Mini | no disponible | Apache 2.0 (presumible) | Hugging Face |
| Inkling-2-Mini-Pi-Preview-MLX | LoRA MLX para Pi, sin razonamiento | Inkling 2 Mini | no disponible | Apache 2.0 (presumible) | Hugging Face |

Los tres adaptadores alternativos son ports del mismo autor sobre la misma familia base, por lo que la comparación relevante es de comportamiento (Pi con razonamiento alto, Pi sin razonamiento, Codex, Hermes) más que de arquitectura. No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar y cargar el modelo base cuantizado de mlx-community; sin él el adaptador no funciona.
- Dependencia de revisiones concretas de MLX-LM (PR #2086 y PR #2115); otras versiones pueden no cargar el adaptador o el parser de herramientas correctamente.
- El contexto de 8192 tokens y `max-tokens` 2048 son valores de ejemplo para smoke tests, no necesariamente los límites nativos del base.
- El README advierte de ejecutar una sola carga de modelo a la vez y vigilar la presión de memoria; cargar base y adaptador junto a otros servidores puede agotar la memoria unificada.
- En oMLX 0.8.4 el modelo base sin adaptador también superó las tres tareas, lo que sugiere que la mejora del adaptador en esas pruebas puede no ser concluyente.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe del adaptador.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar también la licencia del modelo base y del adaptador original de Harness Hub.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción ni validación comunitaria.
- El adaptador está pensado para Apple Silicon; no es portable directamente a CUDA sin reconversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/brendanboyle/Inkling-2-Mini-Pi-MLX
- Adaptador original de Harness Hub: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo base MLX 4-bit: https://huggingface.co/mlx-community/Inkling-2-Mini-4bit
- Modelo base MLX oQ3e MTP: https://huggingface.co/mlx-community/Inkling-2-Mini-oQ3e-mtp
- Port Codex: https://huggingface.co/brendanboyle/Inkling-2-Mini-Codex-MLX
- Port Hermes Agent: https://huggingface.co/brendanboyle/Inkling-2-Mini-Hermes-MLX
- Port Pi Preview: https://huggingface.co/brendanboyle/Inkling-2-Mini-Pi-Preview-MLX
- MLX-LM PR #2086 (cargador de modelo): https://github.com/ml-explore/mlx-lm/pull/2086
- MLX-LM PR #2115 (parser de herramientas): https://github.com/ml-explore/mlx-lm/pull/2115
- oMLX LoRA settings (PR #5449): https://github.com/jundot/omlx/pull/5449
- Documentación de uv: https://docs.astral.sh/uv/
