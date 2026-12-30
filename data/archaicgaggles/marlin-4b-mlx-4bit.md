# archaicgaggles/Marlin-4B-MLX-4bit

## Resumen

Marlin-4B-MLX-4bit es una cuantización en 4 bits del modelo Marlin-4B de Simeron Technologies (Konstantinos y Gregory Sarantinos), convertida a formato MLX para su ejecución en Apple Silicon. Marlin-4B es a su vez un fine-tune de Qwen/Qwen3.5-4B entrenado para razonar de forma breve antes de responder, con una arquitectura Qwen3.5 de aproximadamente 4.000 millones de parámetros. Esta versión no modifica los pesos ni la arquitectura subyacente: solo cambia el formato y la precisión para reducir el espacio en disco a 2,2 GB.

La relevancia de esta conversión es práctica: permite ejecutar localmente en ordenadores con chip Apple (probado por el autor en un M4 Pro de 24 GB con oMLX 0.8.8) un modelo con modo de razonamiento acotado, que emplea entre 50 y 130 tokens de "etiquetas think" por consulta en las pruebas informales realizadas, frente a los hasta 17.000 tokens que gastaba el Qwen3.5-4B base en la misma prueba. El repositorio publica en Hugging Face con 0 descargas y 0 likes en el momento de su creación (30 de diciembre de 2026), y está orientado a generación de texto conversacional en inglés.

Se trata de un proyecto de terceros: el modelo original y los benchmarks corresponden a SimeronAI y Qwen, mientras que este repositorio es una conversión de formato con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer, `model_type: qwen3_5`, derivada de Qwen/Qwen3.5-4B) |
| Parametros totales | no disponible (el ID indica ~4B; el recuento de parámetros del repo no está verificado) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits affine (group size 64); ~4,5 bits por peso efectivos por capas de mayor precisión |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

Marlin-4B-MLX-4bit hereda la arquitectura Qwen3.5 del modelo base Qwen/Qwen3.5-4B, con `model_type` ajustado de `qwen3_5_text` a `qwen3_5` para que la cargara mlx-lm (el loader de Qwen3.5). Según la model card, los pesos y la arquitectura originales permanecen inalterados; la conversión se hizo con `mlx_lm.convert` (mlx-lm 0.32.3.dev) a partir del `model.safetensors` en BF16 de SimeronAI/Marlin-4B, aplicando cuantización affine de 4 bits con group size 64. El autor indica que mlx-lm mantiene unas pocas capas pequeñas a mayor precisión, lo que da un promedio de ~4,5 bits por peso.

El modelo base Marlin-4B es un fine-tune de Qwen3.5-4B entrenado por Simeron Technologies para "pensar brevemente antes de responder". La model card no detalla el dataset de entrenamiento, el número de tokens, ni si se empleó RLHF o DPO; remite a la model card original, al paper (arXiv 2612.39723) y al repositorio GitHub de SimeronAI. El tokenizador, la plantilla de chat y la licencia se copian sin cambios desde el modelo original.

## Capacidades

- Generación de texto conversacional y razonamiento en modo "thinking" con presupuesto de tokens reducido (512 tokens recomendados).
- Generación de código: en las pruebas informales del autor resolvió correctamente funciones de Python (Fibonacci iterativo, palíndromos con manejo de mayúsculas y puntuación) y scripts con la biblioteca estándar (agregados mensuales desde CSV).
- Seguimiento de instrucciones con system prompt específico y decodificación determinista (temperatura 0).
- Capacidad multilingüe: limitada al inglés según los metadatos del repositorio.
- Compatible con el servidor oMLX, que permite pasar `"thinking_budget": 512` en la petición o configurarlo en los ajustes del modelo.
- No consta soporte de tool calling, function calling, agentes multi-paso ni visión en la información disponible.

## Casos de uso

- Asistencia de programación local en Mac: el modelo puede generar funciones y scripts de Python mediante `mlx_lm.generate` u oMLX, con una latencia de ~14 segundos totales para cuatro prompts en un M4 Pro de 24 GB, lo que lo hace adecuado para consultas interactivas sin depender de la nube.
- Tareas de scripting y automatización en macOS: peticiones como scripts de una línea para Bash o procesamiento de CSV con la biblioteca estándar; en estas pruebas el modelo acertó 3 de 4 prompts, aunque falló con `find -printf` de GNU (incompatible con macOS), por lo que conviene revisar el código generado.
- Razonamiento acotado en entornos con límite de memoria: con 2,2 GB en disco y cuantización de 4 bits, es viable ejecutarlo en portátiles Apple de gama media sin GPU dedicada, acotando el gasto de tokens de pensamiento con el presupuesto de 512.
- Generación determinista reproducible: al recomendar temperatura 0, encaja en pipelines donde se requiere poca variabilidad en la salida, como la generación de fragmentos de código para tests o plantillas.
- Evaluación experimental de cuantizaciones MLX: sirve como referencia para comparar el efecto de la cuantización de 4 bits frente al BF16 original en tareas de código.
- Desarrollo de prototipos y demos en dispositivos Apple Silicon: la instalación es directa con `mlx_lm` u oMLX, sin infraestructura GPU, lo que facilita demos locales.
- Análisis de datos sencillos con la biblioteca estándar: el caso del CSV mensual funcionó con los ajustes recomendados (temperatura 0), aunque con los valores por defecto de oMLX (temperatura 1.0) el script fallaba por reutilizar el nombre `reader`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una prueba informal (no un benchmark) de cuatro prompts de código ejecutados en un M4 Pro (24 GB) con oMLX 0.8.8:

| Prueba | Ajustes recomendados | Valores por defecto de oMLX (temp 1.0) |
|---|---|---|
| Fibonacci iterativo en Python | Correcto | Correcto |
| Script Bash: 5 archivos más grandes, macOS | Fallo (usó `find -printf` de GNU) | Fallo (mismo error y no recursivo) |
| Palíndromo ignorando mayúsculas y puntuación | Correcto | Correcto |
| Totales mensuales desde CSV, biblioteca estándar | Correcto | Fallo (reutilizó el nombre `reader`) |
| Tiempo total | ~14 s | ~15 s |

Con los ajustes recomendados el modelo consumió entre 50 y 130 tokens de pensamiento por prompt y generó a unos 68 tokens/s. El Qwen3.5-4B base (mlx-community 4-bit) obtuvo el mismo 3 de 4, pero tardó ~290 s en total, con hasta 17.000 tokens de pensamiento en el prompt de Bash.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 2,2 GB en disco; en un M4 Pro de 24 GB el autor obtuvo ~68 tokens/s. No se publica una estimación oficial de memoria en inferencia.
- GPU recomendadas: Apple Silicon (probado en M4 Pro de 24 GB); no se mencionan GPU NVIDIA.
- Compatibilidad con GPU de consumo: sí, en equipos Apple Silicon con memoria unificada; no hay datos para GPU de consumo convencionales.
- Opciones de despliegue: `mlx_lm.generate` (mlx-lm) y oMLX; no se documentan vLLM, llama.cpp, Ollama ni TGI para esta conversión MLX.
- Latencia y throughput: ~14 s totales para cuatro prompts con los ajustes recomendados, ~68 tokens/s de generación y 50–130 tokens de pensamiento por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| archaicgaggles/Marlin-4B-MLX-4bit | ~4B (no verificado) | no disponible | safetensors MLX 4-bit | Apache 2.0 | Hugging Face (0 descargas, 0 likes) | Cuantización de 4 bits para Apple Silicon; ~14 s en cuatro prompts |
| Qwen/Qwen3.5-4B | ~4B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face | Base sin fine-tune; sin modo de pensamiento breve |
| Qwen3.5-4B (mlx-community, 4-bit) | ~4B | no disponible | MLX 4-bit | Apache 2.0 | Hugging Face | Mismo 3 de 4 en las pruebas del autor, pero ~290 s por el pensamiento extenso (hasta 17.000 tokens) |
| SimeronAI/Marlin-4B | ~4B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face | Modelo original en BF16; el repositorio analizado solo cambia el formato |

## Limitaciones y advertencias

- Idioma: los metadatos solo declaran inglés (`en`); el rendimiento en castellano no está documentado.
- Riesgo de alucinación y errores de código: en el script para macOS generó `find -printf` de GNU, que no existe en macOS; conviene ejecutar y validar las salidas.
- Dependencia de los ajustes: la model card advierte que sin el system prompt recomendado, temperatura 0 y presupuesto de pensamiento, el modelo es "notablemente menos fiable" (con temperatura 1.0 falló en el script de CSV).
- Recuento de parámetros no verificado: el tamaño de pesos no debe inferirse del ID; la información de VRAM es estimada a partir del tamaño del repositorio (2,2 GB) y de la prueba en M4 Pro.
- Licencia Apache 2.0: uso comercial permitido, pero se heredan las condiciones del modelo original Marlin-4B y de Qwen3.5-4B; conviene consultar las tarjetas y el fichero `LICENSE` del repositorio.
- Proyecto de terceros con poca tracción: 0 descargas y 0 likes en el momento de su publicación (30 de diciembre de 2026), por lo que no existe validación de la comunidad.
- No constan capacidades de tool calling, agentes, visión ni audio; no asumirlas en producción.
- La prueba de código es informal (cuatro prompts) y no constituye una evaluación exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/archaicgaggles/Marlin-4B-MLX-4bit
- Modelo base Marlin-4B: https://huggingface.co/SimeronAI/Marlin-4B
- Modelo Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper: https://arxiv.org/abs/2612.39723
- Repositorio GitHub del modelo original: https://github.com/simeronAI/marlin
- oMLX: https://github.com/jundot/omlx
