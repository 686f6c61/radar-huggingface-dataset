# beomyeong/puyo2ai

## Resumen

puyo2ai es un conjunto de políticas de aprendizaje por refuerzo (RL) para el juego Puyo Puyo 2 (reglas Tsu de 5 colores), desarrollado por el usuario beomyeong como proyecto de investigación no oficial y sin afiliación con SEGA. El modelo resuelve el problema de decidir la colocación de cada pieza (tsumo) en un tablero de Puyo Puyo mediante una red neuronal actor-crítico entrenada con PPO y evaluación del tablero con lookahead de 1 paso.

El checkpoint publicado, `puyo2ai-v1-6ch-310k-10m.safetensors`, emplea una arquitectura CNN + MLP con 310.242 parámetros en FP32 (aproximadamente 1,2 MiB), una entrada de 6 canales (5 colores más ojama) con 7 características y observación de NEXT1 y NEXT2. Se entrenó con 15 millones de pasos de preentrenamiento seguidos de 10 millones de pasos de ajuste fino, y alcanza una tasa de cadenas de 5 o más del 58,0 % con una cadena máxima de 8 en evaluación determinista de 100 episodios.

Es relevante como ejemplo compacto y reproducible de RL aplicado a un entorno de juego con estado estructurado, y por su despliegue ligero: cabe en cualquier GPU consumer e incluso en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN + MLP actor-crítico (ResNet-style) |
| Parametros totales | 310.242 (FP32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; observa tablero, 7 características y NEXT1+NEXT2) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | no aplica (modelo de RL para Puyo Puyo 2) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La red es un actor-crítico con codificador de tablero consistente en una CNN de 6 capas estilo ResNet (`Conv 3×3`, dos `ResBlock` y `Conv 1×1`, con `conv_channels=48`) seguida de una capa `Linear(1248 → 128)`. En paralelo, un MLP de características/tsumo (`Linear(27 → 64 → 64)`) procesa las 7 características y la información de NEXT1 y NEXT2. Ambas ramas se fusionan mediante `Linear(192 → 128)` y alimentan dos cabezas: el actor (`128 → 1` por acción candidata) y el crítico (`256 → 128 → 1`). En total, 13 capas entrenables y 310.242 parámetros.

El entrenamiento se realizó con PPO en PyTorch, con evaluación del tablero mediante lookahead de 1 paso. El checkpoint publicado corresponde a 10 millones de pasos de ajuste fino partiendo de un preentrenamiento de 15 millones de pasos. La evaluación se hizo en 100 episodios con selección determinista (argmax), reglas Tsu de 5 colores y caída aleatoria de ojama (`p=0.125`, entre 1 y 6 ojamas en turnos sin cadena). No se detalla la composición del dataset ni si hubo otras técnicas de regularización o currículo.

## Capacidades

- Selección de acciones (colocación de piezas) en Puyo Puyo 2 bajo reglas Tsu de 5 colores.
- Evaluación de tablero con lookahead de 1 paso para elegir entre acciones candidatas.
- Planificación de cadenas: alcanza una tasa del 58,0 % de cadenas de 5 o más y una cadena máxima de 8 en la evaluación publicada.
- Manejo de ojama aleatoria durante el entrenamiento y la evaluación (`p=0.125`, 1–6 ojamas en turnos sin cadena).
- Observación de las dos piezas siguientes (NEXT1 y NEXT2) además del estado del tablero.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes conversacionales, visión general ni capacidades multilingües.

## Casos de uso

- Investigación en RL para juegos de tablero: el modelo sirve como línea base reproducible para comparar algoritmos (PPO frente a otros) en un entorno de estado estructurado con reglas deterministas y ruido controlado (ojama aleatoria).
- Entrenamiento de agentes de Puyo Puyo 2: puede usarse como política inicial o como oponente en entornos de simulación para generar datos de juego y evaluar heurísticas.
- Desarrollo de bots de Puyo Puyo 2 en modo offline o de investigación: con 310.242 parámetros y ~1,2 MiB en FP32, la inferencia es viable en CPU y en cualquier GPU consumer, lo que facilita integrarlo en simuladores propios.
- Análisis de estrategias de cadena: la tasa del 58,0 % de cadenas de 5+ y la cadena máxima de 8 permiten estudiar qué configuraciones de tablero favorecen cadenas largas bajo reglas Tsu.
- Evaluación comparativa de políticas: el checkpoint y la metodología de evaluación (100 episodios deterministas, 5 colores, ojama `p=0.125`) sirven como protocolo para medir mejoras de nuevas políticas.
- Docencia y divulgación de RL: por su tamaño reducido y su arquitectura CNN + MLP clara, es un ejemplo didáctico de actor-crítico con PPO y lookahead de 1 paso.
- Integración en pipelines de simulación: la carga mediante `safetensors` con metadatos JSON de configuración permite desplegar la política en scripts de evaluación por lotes sin dependencias pesadas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tasa de cadenas de 5 o más (5-Chain+ Rate) | 58,0 % |
| Cadena máxima (Max Chain) | 8 |
| Protocolo de evaluación | 100 episodios, argmax determinista, reglas Tsu de 5 colores, ojama aleatoria `p=0.125` (1–6 ojamas en turnos sin cadena) |
| Pasos de entrenamiento | 10M de ajuste fino (desde 15M de preentrenamiento) |

No se han publicado resultados de benchmarks adicionales (por ejemplo, frente a otros agentes o en competiciones) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MiB para los pesos en FP32 (~1,2 MiB); con buffers de activación, el consumo es mínimo y cabe en CPU.
- GPU recomendadas: cualquier GPU consumer (RTX 4090, RTX 3060, etc.) es sobrada; también funciona en CPU.
- Cabe en GPU consumer: sí, en todas, y también en CPU.
- Opciones de despliegue: carga directa con `safetensors` en PyTorch (`load_file` y `safe_open` para leer los metadatos `config`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: en la información proporcionada no se incluyen modelos comparables de RL para Puyo Puyo 2 ni referencias a políticas alternativas con las que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Proyecto no oficial y no comercial: el autor declara que no está afiliado ni respaldado por SEGA. Aunque la licencia es Apache 2.0, el uso comercial puede verse afectado por los derechos de propiedad intelectual del juego original.
- Ámbito restringido: solo cubre Puyo Puyo 2 con reglas Tsu de 5 colores; no es transferible a otras variantes, a Puyo Puyo moderno ni a otros juegos.
- Evaluación limitada: los resultados (58,0 % de cadenas de 5+ y cadena máxima de 8) provienen de 100 episodios deterministas con un protocolo concreto; no hay benchmarks frente a jugadores humanos ni a otros agentes.
- Sin datos de sesgos ni alucinación: al no ser un modelo de lenguaje, no aplican sesgos lingüísticos, pero tampoco hay análisis de robustez frente a distribuciones de tablero no vistas.
- Dependencia de la configuración: la carga requiere leer los metadatos `config` del safetensors; un uso incorrecto de la configuración de entrada (6 canales, 7 características, NEXT1+NEXT2) produciría resultados inválidos.
- Sin soporte documentado de cuantización ni de despliegue en motores de inferencia estándar; el uso previsto es PyTorch.
- Licencia Apache 2.0 en el repositorio, pero el aviso de "non-commercial research project" del autor introduce una caveat adicional para producción comercial.

## Enlaces

- Hugging Face: https://huggingface.co/beomyeong/puyo2ai
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
