# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp

## Resumen
Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp es un modelo de lenguaje multimodal (texto e imagen) de arquitectura MoE publicado por CreeJee. Se trata de un merge cuantizado en formato MLX pensado para ejecutarse en Apple Silicon (macOS) mediante el runtime oMLX y la librería Splash. Parte de la familia Qwen4-35B-A3B, con 35.000 millones de parámetros totales y 3.000 millones activos por token, y añade correcciones multilingües específicas mediante LoRA combinados sobre el tronco y la cabeza de salida.

El modelo surge de una receta híbrida: el esqueleto cuantizado `mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp` (6 bits en expertos MoE, 8 bits en el tronco) recibe los pesos de razonamiento de `ukisai/Swift-Qwen4-35B-A3B` en BF16 y se le fusionan dos LoRA multilingües de autoría comunitaria (`Baguvics` y `LPFchan`). El resultado ocupa unos 45,4 GiB en disco y unos 28,7 GiB residentes con descarga a SSD activada, lo que permite inferencia local en equipos Apple con 64 GB de memoria unificada.

Es relevante porque demuestra una práctica creciente en el ecosistema abierto: modelos derivados y ajustados por la comunidad para corregir fugas idiomáticas (en este caso, problemas de idioma coreano y de tokens de reemplazo) y optimizados para hardware doméstico mediante cuantización selectiva y fusión sin doble cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con DeltaNet (atención lineal gated), hyper-connections, shared expert, sparse indexer, N-gram PLE y MTP (multi-token prediction) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6e (6 bits en expertos MoE y PLE, group_size=32) y 8 bits en tronco, shared expert, embeddings y MTP draft (group_size=64, affine, escalas en bfloat16) |
| Idiomas soportados | no disponibles (incluye correcciones explícitas para coreano y multilingüismo) |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (10 shards, ~45,4 GiB; 2381 tensores BF16, 876 U32, 3 I64) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de la familia Qwen4-35B-A3B: mezcla de expertos (MoE) con 190 proyecciones de tronco que combinan atención lineal DeltaNet (`linear_attn.{in_proj_qkv,in_proj_z,out_proj,in_proj_a,in_proj_b}`) y atención clásica (`self_attn.{q,k,v,o}_proj`), además de un expert compartido, hyper-connections, un índice disperso (sparse indexer), embeddings N-gram PLE y una cabeza de borrador MTP para decodificación especulativa. El build es híbrido: el esqueleto oQ6e-mtp aporta los expertos en 6 bits y el tronco en 8 bits, mientras que los 191 tensores de razonamiento (190 módulos de tronco y la `lm_head`) se trasplantan en BF16 sin cuantizar.

Los datos de entrenamiento originales del modelo base no se detallan en la información disponible. Las correcciones añadidas provienen de dos LoRA: `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (rango 16, alpha 16) aplicado al tronco con escala 1.0, y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (v3.2, rango 37, alpha 37) aplicado a la `lm_head` con escala 0.80. Ambos se fusionan en float32 y se cuantizan una sola vez a 8 bits, evitando la doble cuantización. La fidelidad del merge se documenta con una similitud coseno media de 0,999946 en pesos del tronco y 0,998790 en filas activas de la `lm_head` (223.789 filas con norma de delta superior a 10⁻³).

## Capacidades
- Generación de texto conversacional y razonamiento con etiquetas think activadas en las pruebas del autor.
- Razonamiento matemático complejo (la model card muestra una prueba matemática en coreano de 1.691 tokens).
- Generación de código y uso de herramientas: tool calling con llamadas múltiples (el ejemplo documentado invoca `search_code` y `read_file`).
- Capacidad multimodal de entrada: pipeline `image-text-to-text` (imagen y texto).
- Soporte multilingüe corregido mediante fusión de LoRA, con énfasis en coreano.
- Decodificación especulativa mediante MTP (multi-token prediction) integrada en el esqueleto.
- Compatibilidad con el runtime oMLX sobre Apple Silicon con descarga de expertos a SSD.

## Casos de uso
- Asistente de razonamiento local en Apple Silicon: con 35B totales y 3B activos, el modelo puede ejecutar conversaciones de razonamiento en un Mac de 64 GB usando oMLX con `qwen4_ple_ssd_offload=true` y mantener un rendimiento de ~121-247 tok/s en pruebas verificadas.
- Agentes con tool calling: la capacidad documentada de invocar múltiples herramientas (`search_code`, `read_file`) permite integrarlo en flujos de automatización de búsqueda y lectura de código sobre repositorios locales.
- Corrección multilingüe en generación coreana: los LoRA de `Baguvics` y `LPFchan` están orientados a reducir fugas de idioma y tokens `\ufffd`; la model card informa de 0 caracteres problemáticos en las pruebas realizadas, lo que lo hace adecuado para pipelines de contenido en coreano.
- Análisis de documentos e imágenes: al tener pipeline `image-text-to-text`, puede usarse para descripción o extracción de información a partir de capturas o diagramas combinados con texto.
- Evaluación de modelos en investigación: sirve como referencia reproducible de merge con cuantización selectiva, con métricas de fidelidad publicadas (similitud coseno, ratios de proyección direccional) útiles para estudiar técnicas de fusión y cuantización.
- Despliegue edge/offline en escritorio: con ~28,7 GiB residentes y descarga a SSD, es viable en estaciones de trabajo macOS sin GPU dedicada a NVIDIA, reduciendo costes de inferencia local.

## Benchmarks y rendimiento
Resultados verificados por el autor en Apple M5 Max de 64 GB con oMLX 0.8.6rc1 y Splash 1.7.6:

| Prueba | Finalizacion | Tokens | Rendimiento | Han / `\ufffd` |
|---|---|---|---|---|
| Prueba matemática en coreano (seed=42, max_tokens=4096) | stop | 1.691 (think=1.647 chars) | 246,79 tok/s | 0 / 0 |
| Llamada multi-herramienta (búsqueda y lectura de código, seed=45) | tool_calls | 197 | 120,01 tok/s | 0 / 0 |
| Blog en coreano con Gated DeltaNet (seed=101, max_tokens=8192) | stop | 4.126 (content=4.958 chars) | 121,04 tok/s | 0 / 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM/memoria unificada: ~28,7 GiB residentes con descarga a SSD activada y ~45,4 GiB de almacenamiento en disco para los pesos.
- GPU recomendadas: Apple Silicon de gama alta (el autor prueba en M5 Max de 64 GB). No se indica soporte para GPU NVIDIA, ya que el formato es MLX.
- Cabe en equipos consumer Apple con 64 GB de memoria unificada; para modelos con 32 GB probablemente resulte ajustado, aunque no se documenta.
- Opciones de despliegue: runtime oMLX (versión 0.8.6rc1) con Splash 1.7.6 y DFlash2; el repo incluye `tokenizer-compat/` y `chat_template.jinja`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI al ser pesos MLX.
- Latencia y throughput medidos: entre 120 y 247 tok/s según la tarea, con ajustes de muestreo anti-bucle recomendados (`temperature=0.75, top_p=0.90, top_k=20, repetition_penalty=1.05, presence_penalty=0.7`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento / cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp | 35B (3B activos) | no disponible | ~246 tok/s en razonamiento; 6/8 bits | apache-2.0 | MLX safetensors |
| CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp | 35B (3B activos) | no disponible | 8/8 bits; ~57,8 GiB en disco, ~36,3 GiB residentes | apache-2.0 | MLX safetensors |
| mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp | 35B (3B activos) | no disponible | 6/8 bits; esqueleto base sin LoRA multilingües | apache-2.0 | MLX safetensors |
| ukisai/Swift-Qwen4-35B-A3B | 35B (3B activos) | no disponible | BF16 sin cuantizar; fuente de pesos de razonamiento | no disponible | safetensors |

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la información disponible; al ser un modelo derivado de Qwen4 con LoRA comunitarios, los sesgos del modelo original podrían persistir.
- Riesgo de alucinación: inherente a modelos de 35B MoE; el autor recomienda parámetros de muestreo anti-bucle, lo que indica sensibilidad a la repetición en modo thinking.
- Contexto máximo no documentado: no se especifica la longitud de ventana soportada, lo que impide garantizar escenarios de contexto largo.
- Idiomas soportados no listados: el repo declara mejoras para coreano, pero no detalla la cobertura del resto de idiomas; el uso en producción en castellano requeriría validación adicional.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es un merge de múltiples fuentes comunitarias cuyas licencias no se detallan individualmente en la información disponible.
- Solo MLX: no es desplegable directamente en vLLM, llama.cpp u otros runtimes estándar; requiere oMLX/Splash en Apple Silicon.
- Las pruebas de rendimiento se realizaron en un único equipo (M5 Max de 64 GB) y con ajustes concretos de runtime; el throughput no es extrapolable sin verificación.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Variante oQ8e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Portfolio unificado oMLX: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Modelo base MLX: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA de tronco: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA de cabeza: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Centros GGUF relacionados: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF y https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
