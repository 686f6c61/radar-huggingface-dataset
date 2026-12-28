# goodmai/basalt-ts-v2-solver

## Resumen

goodmai/basalt-ts-v2-solver es un modelo de tipo world-model y solver de proposito general desarrollado por el usuario goodmai dentro del ecosistema Basalt. Se entrenó con una currícula de 12 checkpoints (`ckpt-01` a `ckpt-12`) con replay anti-olvido en proporción 70/30 sobre tres dominios de resolución de problemas: cubo de Rubik de 2x2 a 5x5, Draughts100 (damas 10x10 según reglas FMJD) y ajedrez rápido 8x8 junto con Chess960 (posiciones Scharnagl 0..959).

El modelo emplea una arquitectura denominada TS-LAJEPA-MoE v2, una variante de mezcla de expertos orientada a planificación y búsqueda en espacio latente, con especialización por familia de juego (el model card reporta un MoE Family Specialization Gap de 0,3981). Los pesos ocupan 9.869.368 parámetros y el repositorio pesa 0,8 GB en formato safetensors.

Su relevancia radica en que unifica tres familias de problemas de búsqueda combinatoria en un único solver con currícula multi-etapa, y en que se distribuye con soporte para Apple Silicon mediante el runtime Basalt (Swift 6.4 / MLX), con endpoints compatibles con OpenAI, Anthropic y MCP. Es un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, y con tasas de resolución todavía bajas (25,0 % en el checkpoint final).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TS-LAJEPA-MoE v2 (mezcla de expertos con búsqueda en espacio latente) |
| Parametros totales | 9.869.368 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería basalt, PyTorch) |

## Arquitectura y entrenamiento

La arquitectura declarada es TS-LAJEPA-MoE v2, una mezcla de expertos con componentes de planificación y búsqueda en espacio latente. El model card menciona métricas específicas de este diseño: Search Policy Gain KL (0,9099), Latent Tree Drift Ratio (0,1825), MoE Family Specialization Gap (0,3981), Depth-Difficulty Correlation (-0,0362) y Dead Branch Prune Yield (0,4410), lo que indica que el modelo incorpora un árbol de búsqueda latente con poda de ramas muertas y una política de búsqueda entrenada. No se detalla el número de expertos, el mecanismo de enrutamiento ni la dimensionalidad de las capas.

El entrenamiento se realizó en Google Colab sobre una GPU Tesla T4, con una currícula de 12 checkpoints y una estrategia de replay anti-olvido en proporción 70/30. Los dominios de entrenamiento son Rubik 2x2 a 5x5, Draughts100 (tablero 10x10, reglas FMJD) y ajedrez rápido 8x8 más Chess960 (índices Scharnagl 0 a 959). No se especifica el número de tokens, el volumen de episodios ni si hubo fases de RLHF o DPO; el pipeline parece ser de aprendizaje por refuerzo o búsqueda auto-supervisada dado el vocabulario de métricas (solve rate, verifier distance, policy gain).

## Capacidades

- Resolución de cubos de Rubik de 2x2 a 5x5 mediante planificación multi-paso.
- Juego de damas 10x10 bajo reglas FMJD (Draughts100).
- Ajedrez rápido 8x8 y ajedrez aleatorio de Fischer (Chess960, posiciones Scharnagl 0..959).
- Verificación de estados: el modelo reporta Verifier Distance MAE de 1,3384 y Verifier Value Brier de 0,0075, lo que implica un módulo verificador interno de distancia al objetivo y de valor.
- Política de búsqueda con poda de ramas muertas (Dead Branch Prune Yield de 0,4410).
- Recuperación tras cambio de subobjetivo (Subgoal Shift Recovery Rate de 0,5490).
- Enrutamiento por familia de juego (MoE Family Specialization Gap de 0,3981).
- Servido local mediante Basalt con API compatible con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP (`basalt serve --mcp`).
- No se declaran capacidades de generación de texto general, visión, audio, tool calling ni multilingüismo.

## Casos de uso

- Entrenamiento de agentes de planificación combinatoria: el modelo sirve como banco de pruebas para políticas de búsqueda en espacio latente, con métricas de poda de ramas y drift del árbol latente que permiten evaluar la calidad de la planificación.
- Investigación en currículas anti-olvido: la combinación de 12 checkpoints con replay 70/30 sobre tres dominios distintos permite estudiar transferencia entre tareas y olvido catastrófico en modelos pequeños.
- Resolución asistida de cubos de Rubik en aplicaciones educativas o de demostración: el modelo puede generar secuencias de movimientos para cubos de 2x2 a 5x5, aunque con una tasa de resolución del 25 %.
- Análisis de motores de damas 10x10: útil como componente de verificación de estados y de estimación de distancia al objetivo en experimentos con reglas FMJD.
- Evaluación de Chess960: el soporte de las 960 posiciones Scharnagl permite probar políticas de ajedrez en variantes sin aperturas memorizadas.
- Integración en pipelines locales de Apple Silicon: mediante `basalt serve --rest` se puede exponer el solver en un endpoint local compatible con OpenAI para prototipos en Mac con MLX.
- Estudio de especialización de expertos: la métrica de gap entre familias (0,3981) permite analizar cómo se reparten los expertos entre Rubik, damas y ajedrez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El model card sí reporta métricas propias del checkpoint final (`ckpt-12`):

| Metrica | Valor |
|---|---|
| Solve Rate | 25,0 % |
| Solve Speed | 626,52 ms/ep (0,40 sol/s) |
| Route Optimality Ratio | 0,9750 |
| Verifier Distance MAE | 1,3384 |
| Verifier Value Brier | 0,0075 |
| Search Policy Gain KL | 0,9099 |
| Latent Tree Drift Ratio | 0,1825 |
| MoE Family Specialization Gap | 0,3981 |
| Subgoal Shift Recovery Rate | 0,5490 |
| Depth-Difficulty Correlation | -0,0362 |
| Dead Branch Prune Yield | 0,4410 |

No se proporcionan resultados comparativos frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el model card. Con 9.869.368 parámetros en safetensors y un repositorio de 0,8 GB, la huella en memoria es reducida, pero no se confirma el desglose entre pesos y estados del árbol latente.
- GPU de entrenamiento declarada: Tesla T4 (Google Colab), lo que indica que el entrenamiento cabe en una GPU de 16 GB.
- GPU recomendadas para inferencia: no disponible; el model card apunta a Apple Silicon (MLX) como plataforma principal.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de parámetros, pero no hay confirmación explícita de requisitos mínimos.
- Opciones de despliegue: Basalt v0.23.0 con `basalt serve --model goodmai/basalt-ts-v2-solver --rest` y `basalt serve --mcp`; también hay un launcher de un clic.
- Latencia y throughput: 626,52 ms por episodio y 0,40 soluciones por segundo según el checkpoint final; no se detalla el hardware de esa medición.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. El model card no cita alternativas de la misma categoría (solvers de Rubik, damas o ajedrez con arquitectura MoE), por lo que la comparativa se considera no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/basalt-ts-v2-solver | 9.869.368 | no disponible | Solve Rate 25,0 % (métrica propia) | Apache 2.0 | Hugging Face, 0 descargas |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tasa de resolución baja: 25,0 % en el checkpoint final, lo que limita su uso en producción como solver autónomo.
- Correlación profundidad-dificultad prácticamente nula (-0,0362), lo que sugiere que el modelo no escala su esfuerzo con la dificultad del problema.
- El drift del árbol latente (0,1825) indica que la planificación puede desviarse de forma apreciable en episodios largos.
- La recuperación tras cambio de subobjetivo es solo del 54,90 %, con casi la mitad de los cambios sin recuperación.
- No se declaran idiomas soportados ni capacidades de lenguaje natural; no debe esperarse generación de texto conversacional.
- Metadatos muy limitados: sin pipeline declarado, sin contexto, sin tipos de cuantización y sin parámetros activos.
- Repositorio sin tracción (0 descargas, 0 likes) y librería `basalt` de nicho, lo que reduce el soporte comunitario y la documentación disponible.
- Licencia Apache 2.0 permite uso comercial, pero el model card advierte de que cada repositorio de modelo del ecosistema Basalt puede tener su propia licencia de pesos; conviene verificar la del repositorio concreto antes de desplegar.
- El entrenamiento se realizó en una única T4, por lo que el volumen de datos y la generalización fuera de los tres dominios declarados no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/basalt-ts-v2-solver
- Basalt v0.23.0 (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index (`llms.txt`): https://bas-alt.vercel.app/llms.txt
- ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
- 1-Click Launcher: https://goodmai-run-with-basalt.static.hf.space/
