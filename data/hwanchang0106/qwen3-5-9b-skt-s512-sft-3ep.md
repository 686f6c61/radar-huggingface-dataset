# HwanChang0106/Qwen3.5-9B-SKT-s512-SFT-3ep

## Resumen

Qwen3.5-9B-SKT-s512-SFT-3ep es un ajuste fino supervisado (SFT) de parámetros completos del modelo Qwen/Qwen3.5-9B, desarrollado por el usuario HwanChang0106. El modelo se entrena sobre trayectorias de agente que emplean "skills" (ficheros de instrucciones y scripts auxiliares específicos de tarea que el agente lee y ejecuta), concretamente sobre un subconjunto de 512 trayectorias denominado SKT, durante 3 épocas.

Se trata de un checkpoint de investigación dentro de una comparación controlada de datos de SFT para uso de skills: todos los modelos de la comparativa se entrenan con la misma receta y solo cambian los datos. El autor indica explícitamente que el modelo aún no ha sido evaluado. Mantiene el mismo layout, configuración, tokenizador y plantilla de chat que el modelo base; solo se entrenan los pesos del modelo de lenguaje, mientras que el codificador de visión y la cabeza MTP (predicción multi-token) se copian sin modificar del modelo base.

El modelo tiene 9.653.104.368 parámetros (aproximadamente 9,65 mil millones), procesa entradas image-text-to-text y está orientado a casos de uso de agentes con tool calling. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con cabeza MTP; familia Qwen3.5 |
| Parámetros totales | 9.653.104.368 (~9,65 mil millones) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantización | no disponible (el autor no publica variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal de la familia Qwen3.5 con codificador de visión y cabeza de predicción multi-token (MTP). El ajuste es de parámetros completos (full-parameter SFT) y solo afecta a los pesos del modelo de lenguaje: el codificador de visión y la cabeza MTP permanecen congelados tal como están en el modelo base. Se usó la plantilla de chat original, conservando el razonamiento de cada turno previo, y se entrenó únicamente sobre los tokens generados por el asistente (razonamiento, contenido, llamadas a herramientas y el token de fin de turno), promediando la pérdida sobre todos esos tokens en el lote global.

Los datos de entrenamiento son SKT, un conjunto no público de 2.487 trayectorias de agente exitosas recogidas con el arnés opencode (profesor: DeepSeek-V4-Pro), donde cada tarea requiere 1, 2 o 3 skills (k1/k2/k3 = 1.215/776/496). Para este checkpoint se usó un subconjunto estratificado de 512 trayectorias (muestreo por dominio y por número de skills, semilla 1234). La receta: 3 épocas (96 pasos de optimizador), lotes de 16 trayectorias empaquetadas sin padding, learning rate pico de 1e-5 con decaimiento coseno, warmup de 3 pasos, AdamW con β=(0,9; 0,999), ε=1e-8, weight decay 0, clipping de gradiente 1,0, precisión bf16 mixta con pesos maestros en fp32, longitud máxima de 262.144 tokens sin truncamiento y rebarajado de datos en cada época. El entrenamiento se hizo con Megatron-Bridge 0.7.1 / Megatron-Core 0.20.1 sobre 8 × H200 (TP2 · CP2 · DP2) con recomputación completa de activaciones, en 18 minutos. Estadísticas del conjunto: 7,8 M tokens por época, 0,91 M tokens de asistente entrenados por época, longitud p50 de 14,0k, p90 de 20,7k y máximo de 52,4k tokens. La pérdida media por época fue de 0,2701, 0,1486 y 0,0842 respectivamente.

## Capacidades

- Generación de texto y razonamiento multimodal: pipeline image-text-to-text, con entrada de imágenes y texto.
- Uso de skills: lectura y ejecución de ficheros de instrucciones y scripts auxiliares específicos de tarea, que es el objetivo central del ajuste.
- Tool calling / function calling: entrenado con el esquema de herramientas de opencode; compatible con `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder` en vLLM.
- Razonamiento multi-paso y comportamiento de agente: las trayectorias incluyen razonamiento por turno y llamadas encadenadas a herramientas.
- Modo de razonamiento: mantiene el razonamiento de cada turno previo, con parser `qwen3` en vLLM.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión: heredadas del codificador de visión del modelo base (no reentrenado).

## Casos de uso

- Agentes de ingeniería de software: el modelo puede leer ficheros de skills con instrucciones y scripts, ejecutarlos y encadenar llamadas a herramientas para resolver tareas de desarrollo; el 40,8 % del subconjunto de entrenamiento pertenece al dominio SoftwareEngineering, lo que lo hace adecuado para este escenario.
- Automatización de tareas de infraestructura y DevOps: con skills de Infrastructure (7,8 % del conjunto), puede orquestar comandos y scripts de despliegue dentro de un arnés tipo opencode.
- Análisis de datos y tooling de IA/ML: los dominios MLAITooling (10,0 %) y DataAnalytics (6,6 %) cubren tareas de ejecución de pipelines y análisis con herramientas auxiliares.
- Asistentes de ciberseguridad y finanzas: dominios presentes en el entrenamiento (Cybersecurity 6,0 %, Finance 4,7 %); útil para tareas guiadas por skills donde el agente debe consultar procedimientos y ejecutar scripts.
- Investigación sobre datos de SFT para agentes: al ser un checkpoint de una comparación controlada con receta fija y solo variación de datos, sirve para estudiar el efecto del uso de skills en el comportamiento del agente.
- Integración en pipelines de CI/CD con tool calling: el soporte de function calling y los parsers de vLLM permiten conectarlo a herramientas externas en flujos automatizados.
- Procesamiento de documentos con imagen y texto: gracias al pipeline image-text-to-text heredado del modelo base, puede atender tareas que combinen capturas, diagramas o documentos escaneados con instrucciones textuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el modelo aún no ha sido evaluado. Solo se reportan las pérdidas de entrenamiento por época (0,2701 / 0,1486 / 0,0842) y el tiempo de entrenamiento (18 minutos en 8 × H200).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para ~9,65 mil millones de parámetros en bf16 se requieren aproximadamente 19-20 GB de pesos, más caché KV y overhead del runtime.
- GPU recomendadas: el autor entrenó con 8 × H200; para inferencia se puede usar una GPU con suficiente memoria (por ejemplo, A100 40/80 GB, H100 o H200). No se publican requisitos oficiales de inferencia.
- GPU de consumo: no confirmado por el autor; con cuantización a 8 bits o 4 bits (no publicada) podría caber en GPUs de consumo de gama alta, pero no hay datos oficiales.
- Opciones de despliegue: transformers, vLLM y SGLang (el autor indica que el checkpoint carga igual que el modelo base). Comando de ejemplo en vLLM: `vllm serve <repo> --max-model-len 262144 --reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser qwen3_coder`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-SKT-s512-SFT-3ep | ~9,65 mil millones | 262.144 | SFT sobre skills/agente | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-9B (base) | ~9,65 mil millones | no disponible | Modelo base multimodal | Apache 2.0 | Hugging Face |
| Otros checkpoints de la comparativa del autor | no disponible | no disponible | Misma receta, datos distintos | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo porque el modelo no ha sido evaluado. Las alternativas de la misma categoría (otros SFT de agente sobre Qwen3.5-9B) no están identificadas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación sin evaluación: el autor declara que no ha sido evaluado; no hay benchmarks que respalden su calidad.
- Entrenado sobre un subconjunto pequeño (512 trayectorias, 3 épocas): riesgo de sobreajuste al estilo y esquema de opencode y de los datos SKT.
- Dependencia del arnés: el prompt de sistema y el esquema de herramientas se reconstruyeron para coincidir con opencode; fuera de ese entorno el comportamiento puede degradarse.
- Datos no públicos: SKT no se publica, lo que limita la reproducibilidad y el análisis de sesgos.
- Idiomas soportados no declarados: no hay garantía de rendimiento multilingüe más allá del modelo base.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se reportan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y el modelo no ha sido validado en producción.
- Solo se guardó el checkpoint final (época 3, paso 96); no hay checkpoints intermedios para comparar.
- El codificador de visión y la cabeza MTP no se entrenaron: las capacidades visuales son las del modelo base, no las del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HwanChang0106/Qwen3.5-9B-SKT-s512-SFT-3ep
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
