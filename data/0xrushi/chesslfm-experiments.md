# 0xrushi/chesslfm-experiments

## Resumen

`0xrushi/chesslfm-experiments` es un repositorio de investigación que agrupa cinco checkpoints de un modelo de lenguaje especializado en ajedrez, junto con los resúmenes de evaluación de los experimentos realizados. No se trata de un modelo único, sino de una colección que incluye la referencia upstream (ChessLFM, publicada por mlabonne) y cuatro variantes experimentales entrenadas por 0xrushi a partir de esos pesos. El modelo subyacente es LiquidAI/LFM2.5-230M-Base, un transformer de 230 millones de parámetros, ajustado para jugar al ajedrez mediante un tokenizador específico de 80 tokens y búsqueda en profundidad tres.

El interés del repositorio es fundamentalmente metodológico: documenta intentos de mejora (branch-ranking, self-play refresh, action-value fine-tune) sobre un baseline ya publicado, con resultados que en la mayoría de casos no superan la referencia. La comparación se hace frente a Stockfish configurado a Elo 2000, con puntuaciones de 12 a 17,5 sobre 32 partidas según la condición. El autor advierte explícitamente que las diferencias entre bloques de aperturas no constituyen una comparación controlada.

Es relevante ahora porque demuestra el techo práctico de los modelos pequeños (230M) en dominios estructurados como el ajedrez, y porque hace públicos los pesos y las evaluaciones para reproducibilidad. No obstante, los pesos por sí solos no forman un motor de ajedrez completo: requieren el código del proyecto para el prompt específico, el enmascaramiento de movimientos legales y la búsqueda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM2.5, modelo base LiquidAI) |
| Parametros totales | 230M (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible (el modelo está especializado en notación de ajedrez) |
| Licencia | LFM Open License v1.0 (con umbral de uso comercial) |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-230M-Base, un transformer decoder-only de 230 millones de parámetros. Sobre esa base, mlabonne entrenó el checkpoint ChessLFM (publicado como mlabonne/LFM2.5-230M-Chess) para jugar al ajedrez, y 0xrushi parte de esos pesos como punto de inicio directo para sus cuatro experimentos. El autor aclara que los checkpoints experimentales no se entrenaron desde inicialización aleatoria ni directamente desde los pesos de LiquidAI, sino desde el checkpoint ChessLFM ya publicado.

Los experimentos documentados incluyen: branch-ranking (tratamiento y control emparejado), self-play refresh (ronda 1) y action-value fine-tune con búsqueda estándar. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es el uso de un tokenizador específico de ajedrez (80 tokens de prompt) junto con enmascaramiento de movimientos legales y búsqueda en profundidad tres, que son componentes del pipeline de inferencia más que del entrenamiento. Los estados de recuperación de entrenamiento, ficheros de optimizador, datasets crudos y diarios de partidas no se incluyen en el repositorio.

## Capacidades

- Generación de movimientos de ajedrez en notación específica mediante un tokenizador dedicado de 80 tokens.
- Juego de partidas completas con enmascaramiento de movimientos legales y búsqueda en profundidad tres (requiere el código del proyecto).
- Evaluación comparativa frente a Stockfish a Elo 2000.
- Reproducción de experimentos de fine-tuning sobre un baseline de ajedrez.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso general, matemáticas, código ni visión.
- Capacidades multilingües: no disponibles; el modelo está especializado en un dominio simbólico concreto.
- No dispone de modo thinking ni de etiquetas think documentadas.

## Casos de uso

- Investigación en modelos pequeños para dominios estructurados: permite estudiar cómo un transformer de 230M se comporta en un juego de información perfecta con reglas formales, usando los checkpoints y las evaluaciones publicadas como referencia reproducible.
- Reproducción de experimentos de fine-tuning: los cuatro checkpoints experimentales y sus resultados permiten replicar las condiciones de branch-ranking, self-play refresh y action-value fine-tune para validar o refutar las conclusiones del autor.
- Benchmark de técnicas de búsqueda: el pipeline de profundidad tres con enmascaramiento legal sirve para medir la contribución de la búsqueda frente a la del modelo en un dominio con espacio de acciones acotado.
- Estudio de calibración de Elo en modelos pequeños: la comparación descriptiva frente a Stockfish 2000 y los intervalos bootstrap publicados son útiles para analizar la incertidumbre en evaluaciones con pocas partidas.
- Docencia y divulgación: el repositorio ilustra de forma concreta el linaje base → ChessLFM → experimentos y los límites de las mejoras incrementales en modelos de 230M.
- Desarrollo de agentes de ajedrez experimentales: integrando los pesos con el código ChessLFM se puede construir un motor de bajo coste computacional para pruebas internas, siempre que se respete la licencia LFM v1.0.

## Benchmarks y rendimiento

Los resultados publicados son partidas frente a Stockfish configurado a Elo 2000, no benchmarks estándar de NLP. Se presentan a continuación tal como los reporta el autor.

| Checkpoint | Puntuación | V/D/L | Bloque de aperturas | Elo descriptivo |
|---|---:|---|---|---:|
| Released ChessLFM baseline | 17,5/32 | 12/11/9 | Tardío (16–31) | ~2033 |
| Branch-ranking treatment | 15,5/32 | 12/7/13 | Tardío (16–31) | ~1989 |
| Matched branch-ranking control | 13/32 | 5/16/11 | Tardío (16–31) | ~1934 |
| Self-play refresh, ronda 1 | 12/32 | 9/6/17 | Inicial (0–15) | ~1911 |
| Action-value fine-tune, búsqueda estándar | 12/32 | 10/4/18 | Inicial (0–15) | ~1911 |

El propio autor señala que el intervalo bootstrap emparejado para branch-ranking treatment frente a control fue [−4,0; +9,5] puntos, lo que incluye la ausencia de ventaja. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 230M en precisión completa (fp32) ocupa aproximadamente 0,9 GB de pesos; en fp16 unos 0,46 GB; en cuantización de 8 bits unos 0,23 GB y en 4 bits unos 0,12 GB, a lo que hay que sumar la caché KV y el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior puede ejecutar el modelo con holgura. Para lotes grandes o evaluación masiva, A100 o H100 aportan mayor throughput pero no son necesarias.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para inferencia de una sola partida.
- Opciones de despliegue: Transformers (con `AutoModelForCausalLM` y `subfolder`), y previsiblemente llama.cpp u Ollama si se convierten los pesos a GGUF, aunque no se documenta dicha conversión en la información disponible.
- Latencia y throughput estimados: no disponibles. La latencia real depende del pipeline de búsqueda en profundidad tres y del enmascaramiento de movimientos legales, que no forman parte de los pesos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| 0xrushi/chesslfm-experiments | 230M | no disponible | ~1911–2033 Elo descriptivo vs Stockfish 2000 | LFM v1.0 | Hugging Face |
| mlabonne/LFM2.5-230M-Chess (ChessLFM) | 230M | no disponible | Baseline de referencia, 17,5/32 vs Stockfish 2000 | LFM v1.0 | Hugging Face |
| LiquidAI/LFM2.5-230M-Base | 230M | no disponible | Modelo base generalista, sin entrenamiento específico de ajedrez | LFM v1.0 | Hugging Face |

Los tres modelos comparten arquitectura y tamaño; la diferencia está en el ajuste específico de ajedrez. No se dispone de comparación con otros modelos de ajedrez de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Los pesos por sí solos no constituyen un motor de ajedrez: requieren el código del proyecto para el prompt de 80 tokens, el enmascaramiento de movimientos legales y la búsqueda en profundidad tres.
- Las evaluaciones se basan en 8–32 partidas por condición, con incertidumbre sustancial; el Elo descriptivo no debe interpretarse como una medida precisa.
- Los bloques de aperturas difieren entre condiciones (inicial 0–15 frente a tardío 16–31), por lo que la ordenación por puntuación no es una comparación controlada entre modelos.
- El intervalo bootstrap de branch-ranking treatment frente a control incluye el cero, es decir, no se demuestra ventaja del tratamiento.
- No se documentan sesgos conocidos, pero al ser un modelo de dominio específico el riesgo de alucinación se manifiesta como movimientos ilegales si se usa sin enmascaramiento.
- La licencia LFM Open License v1.0 incluye un umbral de uso comercial; es necesario revisar sus términos antes de un despliegue productivo.
- El repositorio no incluye estados de entrenamiento, optimizadores, datasets crudos ni diarios de partidas, lo que limita la reproducibilidad completa.
- No hay información sobre idiomas soportados ni sobre capacidades generales de texto; no debe emplearse como modelo de propósito general.

## Enlaces

- Hugging Face: https://huggingface.co/0xrushi/chesslfm-experiments
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M-Base
- Checkpoint ChessLFM upstream: https://huggingface.co/mlabonne/LFM2.5-230M-Chess
- Repositorio del proyecto: https://github.com/0xrushi/ChessLFM
- Informe de experimentos: https://github.com/0xrushi/ChessLFM/blob/main/EXPERIMENT_REPORT_2026-10-01.md
- Artículo ChessLFM: https://maximelabonne.substack.com/p/chesslfm-2000-elo-in-230m-params
