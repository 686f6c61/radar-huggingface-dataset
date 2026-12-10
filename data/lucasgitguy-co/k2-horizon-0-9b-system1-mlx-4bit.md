# Lucasgitguy-co/K2-Horizon-0.9B-System1-MLX-4bit

## Resumen

K2-Horizon-0.9B-System1-MLX-4bit es la compilación cuantizada a 4 bits en formato MLX del modelo K2-Horizon-0.9B-System1, un ajuste fino de tipo "System 1" (sin bloque de razonamiento previo) sobre el modelo base IFM/K2-Horizon-0.9B. Lo publica el usuario Lucasgitguy-co bajo licencia Apache-2.0. El modelo responde de forma directa en lugar de generar primero un bloque largo de pensamiento, lo que reduce la latencia en casos donde no se requiere razonamiento extendido.

La arquitectura es de tipo Llama (transformer denso), con 1.078.285.824 parámetros totales (aproximadamente 0,9B activos, al no ser un modelo MoE). El contexto original es de 8K tokens, extendido mediante YaRN RoPE con factor ×16. La cuantización a 4 bits reduce el peso del repositorio a unos 0,6 GB, lo que permite su ejecución en hardware Apple Silicon con memoria unificada modesta.

Su relevancia actual radica en que ofrece una alternativa ligera y de baja latencia para inferencia local en Mac, con la posibilidad de activar el modo de razonamiento completo mediante el parámetro `reasoning_effort="high"` en la plantilla de chat. La model card reporta una divergencia KL media de 0,1586 frente al modelo BF16, con un 82,5% de coincidencia en el token más probable, lo que indica una degradación medible pero contenida respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Llama |
| Parametros totales | 1.078.285.824 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8K original, extendido con YaRN RoPE ×16 |
| Tipos de cuantizacion | 4 bits (MLX); el modelo base dispone de variantes 8 bits, GGUF y OpenVINO |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer densa con forma Llama, implementada en la librería mlx-lm bajo el tipo de modelo `llama`. El contexto se amplía desde los 8K tokens originales mediante YaRN RoPE con factor ×16. Al ser un ajuste fino "System 1", el modelo responde de forma inmediata sin generar un bloque de pensamiento previo, aunque la plantilla de chat permite conmutar a razonamiento completo con `reasoning_effort="high"`, que activa las etiquetas think.

La cuantización a 4 bits se ha validado comparando la divergencia KL frente al modelo BF16 (commit `ad93c2b`) sobre el texto de retención `calibration/heldout.txt`, con 32 fragmentos de 512 tokens y puntuando la segunda mitad de cada uno (8.160 tokens). El repositorio incluye directorios `calibration/` y `training/` con el conjunto de calibración, los resultados y las instrucciones de ajuste fino, además de la herramienta lvw-calibrate. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset del ajuste System 1.

## Capacidades

- Generación de texto conversacional con respuestas directas (modo System 1, sin bloque de pensamiento).
- Conmutación a razonamiento extendido mediante `reasoning_effort="high"` en la plantilla de chat.
- Resolución de operaciones aritméticas simples (la model card cita el ejemplo "What is 17*23?").
- Generación de código y texto técnico (capacidad heredada del modelo base, no verificada explícitamente en la información disponible).
- Soporte de plantilla de chat con roles (user/assistant) mediante `apply_chat_template`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX 4-bit y los 0,6 GB del repositorio permiten ejecutar el modelo en un M4 con 16 GB de memoria unificada, con un rendimiento medido de 133,4 tok/s en generación greedy de 128 tokens.
- Asistentes conversacionales de baja latencia: el modo System 1 evita el bloque de pensamiento previo, lo que reduce el tiempo hasta el primer token útil en diálogos multi-turno donde no se requiere razonamiento profundo.
- Prototipado rápido de aplicaciones de chat: la integración con `mlx_lm.generate` y `mlx_lm.load` permite levantar un pipeline de generación en pocas líneas de Python.
- Tareas de cálculo y respuesta directa: consultas aritméticas o de conocimiento general que se benefician de una respuesta inmediata sin cadena de razonamiento.
- Evaluación de cuantizaciones: el repositorio incluye el conjunto de calibración y los scripts de medición de divergencia KL, útil para comparar el impacto de distintas cuantizaciones (4 bits, 8 bits, GGUF, OpenVINO) sobre el mismo modelo base.
- Base para ajuste fino: el directorio `training/` documenta cómo reentrenar o adaptar el modelo, lo que permite especializarlo en dominios concretos partiendo de una base ligera.
- Despliegue en entornos con recursos limitados: al caber en memoria de un portátil, sirve para demos, pruebas de concepto y aplicaciones de escritorio sin dependencia de la nube.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad de cuantización frente al modelo BF16 sobre el texto de retención, medidas el 2026-12-08 en un Apple M4 con 16 GB (MLX en GPU, OpenVINO en CPU):

| Variante | KLD media | Percentil 99 | Mismo token top | tok/s |
|---|---:|---:|---:|---:|
| MLX 8bit | 0,0020 | 0,012 | 98,1% | 84,9 |
| MLX 4bit (este repo) | 0,1586 | 1,142 | 82,5% | 133,4 |
| OpenVINO int8 (CPU) | 0,0049 | 0,027 | 96,0% | 20,8 |
| OpenVINO int4 (CPU) | 0,0929 | 0,726 | 86,1% | 17,4 |

Como referencia, la tabla GGUF del mismo modelo, medida sobre el mismo texto con llama.cpp, reporta Q4_K_M con KLD 0,0802 en modo plano y 0,0161 en modo dinámico. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 0,6 GB de pesos en 4 bits, más overhead de inferencia; cabe holgadamente en 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con memoria unificada; la medición de referencia se hizo en un M4 con 16 GB.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon; para GPU NVIDIA se requeriría convertir el formato MLX a otro compatible (GGUF, safetensors), ya que MLX está orientado a Apple.
- Opciones de despliegue: mlx-lm (nativo), y para el modelo base existen variantes GGUF (llama.cpp) y OpenVINO.
- Latencia y throughput: 133,4 tok/s en generación greedy de 128 tokens en M4 con 16 GB; la variante 8 bits rinde 84,9 tok/s en el mismo equipo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-0.9B-System1-MLX-4bit | 1,078B | 8K (YaRN ×16) | 4 bits MLX | Apache-2.0 | Hugging Face, MLX |
| K2-Horizon-0.9B-System1 (BF16) | 1,078B | 8K (YaRN ×16) | BF16 | Apache-2.0 | Hugging Face |
| K2-Horizon-0.9B-System1-GGUF | 1,078B | 8K (YaRN ×16) | Q4_K_M, dinámica | Apache-2.0 | Hugging Face, llama.cpp |
| IFM/K2-Horizon-0.9B (base) | 0,9B | 8K | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento cualitativo con modelos de otros autores del mismo tamaño.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce una divergencia medible: KLD media de 0,1586 y solo un 82,5% de coincidencia en el token más probable frente al BF16, con un percentil 99 de 1,142; puede producir variaciones de redacción y errores en tareas sensibles.
- El modelo es un ajuste "System 1" que responde sin razonamiento previo; para tareas que requieren cadena de pensamiento es necesario activar `reasoning_effort="high"`.
- No se especifican los idiomas soportados ni se han publicado evaluaciones multilingües.
- No se dispone de información sobre sesgos, alucinación o restricciones adicionales más allá de la licencia Apache-2.0, que permite uso comercial.
- El formato MLX limita el despliegue a hardware Apple Silicon; para otros entornos debe usarse el modelo base en GGUF o safetensors.
- El contexto efectivo depende de la extensión YaRN; no se documenta el rendimiento en la ventana extendida más allá de los 8K originales.
- El modelo tiene un volumen de descargas bajo (65) y ningún "like", lo que reduce la validación comunitaria disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-MLX-4bit
- Modelo base (System 1): https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1
- Modelo original: https://huggingface.co/IFM/K2-Horizon-0.9B
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-GGUF
- Script de medición KLD: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
