# botdevhq/Qwen4-35B-A3B-MLX-32GB

## Resumen

Qwen4-35B-A3B-MLX-32GB es una cuantización comunitaria en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario botdevhq. Está pensada específicamente para ejecutarse en Macs con Apple Silicon y 32 GB de memoria unificada, manteniendo en el mismo paquete el codificador de visión y la cabeza de predicción multi-token (MTP). La cuantización se realiza en pesos afines nativos de MLX con precisión mixta, directamente desde los pesos originales de Qwen y no a partir de otra cuantización comunitaria.

El modelo base es un transformer híbrido de mezcla de expertos (MoE) con 40 capas: 30 de atención lineal y 10 de atención con query agrupada, 256 expertos enrutados con 8 activos por token y una tabla de embeddings por capa de 4 bits mapeada desde disco. El paquete ocupa 31,0 GiB de descarga, de los cuales unos 19,0 GiB se cargan en memoria de GPU y 12,0 GiB permanecen en disco como tabla de búsqueda mapeada en solo lectura.

Su relevancia radica en que permite ejecutar un modelo MoE de gran tamaño con visión, tool calling y contexto largo en hardware de consumo Apple con 32 GB, algo que normalmente requiere GPUs dedicadas de gama alta. No es una publicación oficial de Qwen ni de Alibaba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas (30 de atención lineal, 10 de atención GQA), 256 expertos enrutados con 8 activos por token, más codificador de visión y cabeza MTP |
| Parametros totales | 35B (según el nombre del modelo base; recuento no verificado en esta ficha) |
| Parametros activos | 3B (según el nombre del modelo base; recuento no verificado en esta ficha) |
| Longitud de contexto | Hasta 65.536 tokens en la configuración de referencia (`--ctx-size 65536`) |
| Tipos de cuantizacion | 8 bits en pesos afines nativos de MLX con precisión mixta; tabla de embeddings por capa de 4 bits mapeada desde disco; cuantización KV de 8 bits |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | MLX (safetensors), librería `mlx` |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de mezcla de expertos. Combina 30 capas de atención lineal, orientadas a reducir el coste de contexto largo, con 10 capas de atención con query agrupada (GQA). El bloque MoE tiene 256 expertos enrutados y activa 8 por token, lo que da el perfil 35B-A3B. Además incorpora un codificador de visión para entrada imagen-texto y una cabeza de predicción multi-token (MTP) que permite decodificación especulativa sin un modelo borrador separado (`--mtp --no-drafter`).

Esta ficha no dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO. La cuantización de botdevhq se genera directamente desde los pesos oficiales de Qwen/Qwen4-35B-A3B en pesos afines nativos de MLX, con una tabla de embeddings por capa de 4 bits que se mantiene en disco y se mapea en solo lectura. El paquete conserva en la misma descarga el codificador de visión y la cabeza MTP.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y generación de código, con decodificación medida a 67,3 tok/s en tareas de código sobre M4 Pro.
- Entrada multimodal imagen-texto: codificador de visión incluido (suite de visión con 48/49 pruebas superadas en la configuración de referencia).
- Tool calling y function calling, con pruebas de llamadas a herramientas en contexto de 32K (4/4 superadas).
- Uso en agentes y razonamiento multi-paso, con prompts de agente de 13K tokens y caché de prefijo.
- Decodificación especulativa mediante predicción multi-token (MTP) integrada.
- Extracción estructurada de información (19/20 en la suite del autor).
- Contexto largo de hasta 65.536 tokens.
- Modo solo texto disponible con `--no-vision`.

## Casos de uso

- Asistente de código local en Mac: el modelo puede servir un endpoint compatible con OpenAI en `http://127.0.0.1:8080/v1` y conectarse a clientes como Claude Code, Cursor, Cline o pi, con 67,3 tok/s de decodificación en tareas de código y prefill de 4K a 756 tok/s.
- Revisión y generación de pull requests sobre repositorios reales: el autor reporta 7/8 PRs end-to-end superados en 8 repositorios, lo que lo hace adecuado para flujos de revisión asistida en local sin enviar código a la nube.
- Extracción estructurada de documentos: con 19/20 en la suite de extracción y una mediana de 2,29 s, sirve para convertir facturas, formularios o informes en JSON u otros esquemas.
- Análisis de capturas de pantalla y OCR: el codificador de visión permite procesar screenshots y texto en imagen, útil para automatización de interfaz o accesibilidad.
- Agentes con contexto largo: los 65.536 tokens de ventana y el prefill cacheado (0,16 s en prompt de 13K ya cacheado) permiten mantener conversaciones y flujos de agente con historial extenso.
- Atención al cliente multilingüe en inglés y chino: conversaciones multi-turno con tool calling para consultar sistemas internos, siempre que el caso de uso se limite a esos dos idiomas.
- Automatización de herramientas locales: el soporte de function calling y la API compatible con OpenAI facilitan integrarlo en pipelines que invocan utilidades del sistema o servicios internos.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en un Apple M4 Pro con techo de GPU de 24 GiB (límite de un Mac de 32 GB), con `mlx-serve v26.12.4-botdev.11`, `--ctx-size 65536 --max-concurrent 2 --kv-quant 8 --no-ple-gpu --mtp --no-drafter --max-resident-models 1` y `--gpu-ceiling-gib 24`:

| Prueba | Medido |
|---|---|
| Tamano de descarga | 31,0 GiB (19,0 GiB de pesos en GPU + 12,0 GiB de tabla mapeada desde disco) |
| Memoria de GPU fijada | 17,8 GiB bajo techo de 24,0 GiB (0 swapouts, 0 OOM) |
| Prefill en frío de 4K (código) | 756 tok/s (5,4 s) |
| Decodificación de 4K (código) | 67,3 tok/s |
| Prompt de agente de 13K en frío / cacheado | 18,9 s (689 tok/s) / 0,16 s cacheado |
| Comprobaciones de tool call en contexto de 32K | 4/4 PASS |
| Suite de visión (capturas, OCR, tool call) | 48/49 PASS |
| Suite de extracción estructurada | 19/20 (mediana 2,29 s) |
| PRs end-to-end en repositorios reales (8 repos) | 7/8 PASS (frente a 2/8 del valor por defecto anterior de 32 GB) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: 31,0 GiB de descarga; unos 19,0 GiB en memoria de GPU y 12,0 GiB en disco mapeados en solo lectura. Con caché KV activa se observan 19-20 GiB activos.
- Hardware objetivo: Mac con Apple Silicon y 32 GB de memoria unificada; medido en Apple M4 Pro con techo de GPU de 24 GiB.
- Cabe en GPU de consumo: sí, en Macs Apple Silicon de 32 GB. No está pensado para GPUs NVIDIA ni para CUDA.
- Sistema operativo: macOS 26.2 o superior.
- Despliegue: `mlx-serve` (botdevhq/mlx-serve v26.12.4-botdev.12 o superior) y el cliente `botdev-local` 0.2.6 o superior. Expone una API compatible con OpenAI en `http://127.0.0.1:8080/v1`.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 756 tok/s de prefill en 4K, 67,3 tok/s de decodificación en código, 0,16 s de prefill cacheado en 13K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-32GB (este) | 35B totales / 3B activos (según nombre) | 65.536 tokens (config. de referencia) | Apache 2.0 | Hugging Face, MLX para Apple Silicon | Cuantización comunitaria con visión y MTP incluidas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (según nombre) | No disponible | Apache 2.0 | Hugging Face | Pesos originales; requiere cuantización para 32 GB |
| Muse 1.5 (valor por defecto anterior de 32 GB) | No disponible | No disponible | No disponible | Distribuido por botdev | El autor reporta 2/8 PRs frente a 7/8 de este modelo |
| Qwen4-35B-A3B legacy 32gb-fast | No disponible | No disponible | No disponible | Distribuido por botdev | Reemplazado por esta versión según la model card |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes en la misma categoría.

## Limitaciones y advertencias

- Es una cuantización comunitaria no oficial; no está afiliada ni respaldada por Qwen ni por Alibaba.
- Solo soporta inglés y chino; no hay soporte declarado de español.
- El recuento de parámetros (35B totales, 3B activos) proviene del nombre del modelo y no está verificado en esta ficha.
- La cuantización de 8 bits con precisión mixta y la tabla de embeddings de 4 bits pueden degradar la calidad frente a los pesos originales; no se publican comparativas de perplejidad ni de benchmarks estándar.
- Riesgo de alucinación propio de los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Requiere macOS 26.2 o superior y Apple Silicon; no es portable a CUDA ni a otros formatos sin reconversión.
- La memoria de GPU fijada (17,8 GiB) deja poco margen en Macs de 32 GB; con contexto largo y concurrencia alta puede acercarse al límite.
- La tabla de 12,0 GiB mapeada desde disco puede aparecer en RSS en Macs más grandes; en 32 GB macOS la expulsa automáticamente.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución del modelo base.
- El rendimiento medido corresponde a un M4 Pro concreto; en otros chips Apple Silicon puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/botdevhq/Qwen4-35B-A3B-MLX-32GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de instalación y configuración: https://bot.dev/local
- Conexión de clientes: https://bot.dev/local#connect
- Repositorio mlx-serve: https://github.com/botdevhq/mlx-serve
