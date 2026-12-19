# darwinagent/WIA-4B

## Resumen

WIA-4B es un modelo de lenguaje de 4.962 millones de parámetros entrenado como *world model* de texto por el proyecto World Intelligence Agent (WIA). Su tarea no es conversar, sino predecir la siguiente observación que produce una acción en entornos digitales heterogéneos: Android, MCP, sistemas operativos de escritorio, búsqueda, SWE, terminal y web. Está pensado para evaluación de world models, generación de datos sintéticos de agentes y *lookahead* de acciones en tiempo de inferencia.

El modelo parte de un backbone Qwen3.5 de 4B y se entrena con el pipeline WIA: preentrenamiento continuado (WIA-CPT), ajuste supervisado solo sobre observaciones (WIA-SFT) y RL de world model basado en GSPO (WIA-WM). La variante publicada es la "No Cot", es decir, sin cadena de pensamiento explícita.

Su relevancia radica en que, pese a su tamaño reducido, logra resultados competitivos en WIA-Bench frente a modelos propietarios y de mayor escala en dominios como Terminal y SWE, y supera ampliamente a su backbone Qwen3.5-4B en la mayoría de las siete tareas evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5 4B, tipo qwen3_5_text) |
| Parametros totales | 4.962.050.048 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

WIA-4B es un transformer de 4B inicializado desde Qwen3.5-4B y especializado mediante el pipeline WIA en tres fases: preentrenamiento continuado (WIA-CPT) sobre datos de interacción con entornos digitales, ajuste supervisado con pérdida únicamente sobre observaciones (WIA-SFT) y aprendizaje por refuerzo de world model con GSPO (WIA-WM). La variante publicada es la "No Cot", sin cadena de pensamiento.

El objetivo de entrenamiento es predecir la observación siguiente dada una acción, en siete dominios: Android, MCP, OS, Search, SWE, Terminal y Web. La evaluación del informe técnico se realiza con un juez DeepSeek-V4-Pro sobre escala 0-100, usando media ponderada por muestras (Avg) y media macro sobre los siete dominios (MAvg). No se han publicado el número de tokens de entrenamiento, la composición exacta del dataset ni detalles de RLHF/DPO en la información disponible.

## Capacidades

- Predicción de la siguiente observación producida por una acción en entornos digitales (world model de texto).
- Cobertura de siete dominios: Android, MCP, OS de escritorio, Search, SWE, Terminal y Web.
- Modo "No Cot" (sin cadena de pensamiento explícita).
- Generación de texto orientada a trayectorias de agente, no a conversación general.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: orientado a *lookahead* de acciones y entrenamiento sintético de agentes.
- Capacidades multilingües: limitadas a inglés (`en`).
- Capacidades especiales (visión, audio): no disponible.

## Casos de uso

- Evaluación de world models: usar WIA-4B como referencia para medir la capacidad de predecir transiciones en entornos digitales mediante WIA-Bench, comparando sus puntuaciones con las de modelos propietarios y open source.
- Generación de datos sintéticos para entrenamiento de agentes: simular observaciones plausibles tras acciones en Android, Terminal o Web para ampliar datasets de trayectorias sin ejecutar el entorno real.
- Test-time action lookahead: en un bucle de agente, generar la observación prevista para varias acciones candidatas y priorizar la más prometedora antes de ejecutarla, reduciendo pasos fallidos.
- Automatización de tareas de terminal y SWE: el modelo obtiene 55.87 en Terminal OOD y 60.06 en SWE OOD, lo que lo hace útil para anticipar la salida de comandos y parches en pipelines de CI/CD.
- Navegación web y búsqueda: con 49.27 en Web OOD y 36.84 en Search OOD, puede emplearse para predecir resultados de interacciones web antes de lanzar peticiones reales.
- Interacción con herramientas MCP: con 44.10 en MCP OOD, sirve para anticipar respuestas de servidores MCP y planificar llamadas encadenadas.
- Investigación en agentes digitales: base para experimentos de planificación y RL donde se necesita un modelo de transición ligero (4B) que quepa en una GPU consumer.

## Benchmarks y rendimiento

Resultados de WIA-Bench OOD (escala 0-100, juez DeepSeek-V4-Pro; Avg ponderada, MAvg macro sobre siete dominios):

| Modelo | Android | MCP | OS | Search | SWE | Terminal | Web | Avg | MAvg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| WIA-WM-4B | 27.19 | 44.10 | 48.40 | 36.84 | 60.06 | 55.87 | 49.27 | 46.34 | 45.96 |
| Qwen3.5-4B | 39.92 | 38.38 | 55.29 | 30.44 | 37.26 | 39.50 | 45.24 | 40.46 | 40.86 |
| Qwen3.5-9B | 43.00 | 41.37 | 58.19 | 30.99 | 44.05 | 43.81 | 47.42 | 43.76 | 44.12 |
| GPT-5.6-sol | 49.39 | 45.75 | 59.70 | 39.99 | 58.61 | 63.63 | 55.00 | 53.58 | 53.15 |
| Claude-Opus-4.8 | 48.98 | 53.97 | 63.02 | 39.10 | 58.15 | 57.93 | 55.26 | 53.40 | 53.77 |

Resultados de WIA-Bench ID:

| Modelo | Android | MCP | OS | Search | SWE | Terminal | Web | Avg | MAvg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| WIA-WM-4B | 27.12 | 65.26 | 30.76 | 82.59 | 57.52 | 75.76 | 63.24 | 59.17 | 57.46 |
| Qwen3.5-4B | 35.61 | 54.57 | 30.96 | 45.63 | 33.14 | 40.22 | 56.33 | 42.20 | 42.35 |
| Qwen3.5-9B | 36.80 | 55.09 | 31.81 | 38.29 | 37.16 | 38.97 | 60.23 | 42.39 | 42.62 |
| GPT-5.6-sol | 43.62 | 61.02 | 33.08 | 50.66 | 53.11 | 59.96 | 62.38 | 52.04 | 51.98 |
| Claude-Opus-4.8 | 41.59 | 59.08 | 33.00 | 63.50 | 56.46 | 65.91 | 66.21 | 55.76 | 55.11 |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 10 GB en precisión completa (fp16/bf16) para 4.962 millones de parámetros; aproximadamente 5-6 GB en cuantización de 8 bits y 3-4 GB en 4 bits (estimación basada en el tamaño de parámetros; no publicada por el autor).
- GPU recomendadas: A100, H100 o L40S para evaluación a gran escala; RTX 4090 o RTX 3090 suficientes para inferencia en fp16.
- Cabe en GPU consumer: sí, en tarjetas con 12 GB o más en fp16 y en tarjetas de 8 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según los tags del Hub; vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WIA-Bench OOD Avg | WIA-Bench ID Avg | Licencia |
|---|---|---:|---:|---:|---|
| WIA-4B (WIA-WM-4B) | 4.962 M | no disponible | 46.34 | 59.17 | no disponible |
| Qwen3.5-4B | 4B | no disponible | 40.46 | 42.20 | no disponible |
| Qwen3.5-9B | 9B | no disponible | 43.76 | 42.39 | no disponible |
| WIA-WM-9B | 9B | no disponible | 54.49 | 61.99 | no disponible |

Frente a su backbone Qwen3.5-4B, WIA-4B mejora +5.88 puntos en Avg OOD y +16.97 en Avg ID, con ganancias muy marcadas en Terminal (39.50 → 55.87 OOD) y SWE (37.26 → 60.06 OOD), aunque empeora en Android (39.92 → 27.19 OOD). Frente a WIA-WM-9B, el modelo de 4B queda por debajo en casi todos los dominios, salvo Android OOD (27.19 frente a 46.82) y SWE OOD (60.06 frente a 60.77).

## Limitaciones y advertencias

- No es un asistente conversacional general: la model card indica explícitamente que está destinado a world-model evaluation, entrenamiento sintético de agentes y lookahead de acciones.
- Rendimiento pobre en Android (27.19 OOD y 27.12 ID), muy por debajo de su backbone Qwen3.5-4B (39.92 OOD).
- Solo soporta inglés (`en`); no hay evidencia de capacidades multilingües.
- Licencia no disponible: no puede confirmarse el uso comercial sin consultar al autor.
- Longitud de contexto no disponible; no se recomienda para tareas que requieran ventanas largas sin verificación previa.
- Riesgo de alucinación en observaciones: el modelo predice salidas plausibles, no verificadas contra el entorno real; debe validarse antes de usarse en producción.
- Variante "No Cot": no dispone de cadena de pensamiento explícita, lo que puede limitar el razonamiento en tareas de planificación compleja.
- Datos de cuantización y despliegue no publicados; las estimaciones de VRAM son aproximadas.

## Enlaces

- Hugging Face: https://huggingface.co/darwinagent/WIA-4B
- Informe técnico WIA: referenciado en la model card, no se proporciona URL directa.
- Repositorio, blog o demo: no disponible.
