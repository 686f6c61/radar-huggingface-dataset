# divinetribe/AesCode-32B-abliterated-MLX-8bit

## Resumen

AesCode-32B-abliterated-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo microsoft/AesCode-32B, un ajuste fino de Qwen3-VL-32B-Instruct orientado a la generación de codigo estetico: recibe una captura de pantalla y produce el HTML y CSS necesarios para recrearla (presentaciones, posters, dashboards, paginas de producto). El autor de esta build es divinetribe, que publica una familia de tres tamanos (bf16, 8 bits y 4 bits) para Apple Silicon.

La build aplica "abliteration" mediante ablacion direccional de rechazo (Arditi et al. 2024) sobre la torre de lenguaje, usando la direccion extraida de la capa 44 de 64; la torre de vision queda intacta. Solo la torre de lenguaje se cuantiza a 8 bits, mientras que los 351 tensores `vision_tower.*` se conservan en bfloat16, de modo que la ruta de imagen mantiene su calidad.

El modelo tiene 33.357.390.064 parametros (unos 33.360 millones) y un repositorio de 36 GB, lo que lo hace viable en equipos Mac de gama alta con memoria unificada suficiente. Es relevante para desarrolladores que quieran ejecutar generacion de codigo visual de forma local, privada y sin telemetria en hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal, vision + lenguaje) |
| Parametros totales | 33.357.390.064 (unos 33,36 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en torre de lenguaje; bf16 en torre de vision (familia con bf16, 8 bits y 4 bits) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base es AesCode-32B, un ajuste fino de Qwen/Qwen3-VL-32B-Instruct con la clase `Qwen3VLForConditionalGeneration`, por lo que hereda una arquitectura transformer multimodal con torre de vision y torre de lenguaje. El ajuste fino esta especializado en generacion de codigo estetico: dado un par imagen-texto, produce HTML y CSS que reproducen el diseno de la captura. El paper asociado, "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), describe el entrenamiento con recompensas multimodales desacopladas; no se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

Esta build concreta aplica ablacion direccional de rechazo (Arditi et al. 2024) sobre la torre de lenguaje, con direccion extraida de la capa 44 de 64, y cuantiza unicamente esa torre a 8 bits. La torre de vision permanece en bfloat16, incluyendo los 351 tensores `vision_tower.*`, y se conservan los configs de vision y del procesador. No se mencionan innovaciones adicionales como decodificacion especulativa o attention linear en la informacion disponible.

## Capacidades

- Generacion de codigo HTML y CSS a partir de capturas de pantalla para recrear disenos visuales.
- Comprension de imagenes (image-text-to-text) mediante la torre de vision en bf16.
- Generacion de texto y razonamiento general heredados de Qwen3-VL-32B-Instruct.
- Generacion de codigo y auditorias tecnicas: en la prueba del autor, el modelo realizo una auditoria SEO, de marketing y de accesibilidad de una pagina real y genero textos alternativos de imagen.
- Capacidad multimodal conversacional (pipeline image-text-to-text).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas al ingles segun la model card.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Recreacion de disenos a partir de capturas: el modelo recibe una imagen de una interfaz o poster y devuelve un unico archivo HTML con CSS en linea, util para prototipado rapido de front-end.
- Auditoria SEO y de accesibilidad de paginas web: dado un screenshot de una pagina en produccion, el modelo identifica encabezados, elementos clave y propone textos alternativos de imagen, como se documento en la prueba del autor sobre ineedhemp.com.
- Generacion de paginas de producto y dashboards: a partir de una referencia visual, produce el marcado y los estilos para replicar tarjetas de producto, botones de compra y valoraciones.
- Prototipado de presentaciones y posters: convierte una imagen de diseno en codigo HTML/CSS reutilizable para equipos de marketing.
- Desarrollo local y privado en Mac: al ejecutarse con mlx-vlm en Apple Silicon sin API keys ni telemetria, encaja en flujos donde el codigo y las capturas no pueden salir del equipo.
- Integracion en herramientas de desarrollo tipo Claude Code Local: el autor indica que puede ejecutarse dentro de Claude Code en un Mac local, lo que permite asistencia de codigo visual offline.
- Automatizacion de conversion de mockups a codigo: en pipelines de diseno a desarrollo, el modelo puede transformar mockups en HTML inicial para revision humana.

## Benchmarks y rendimiento

Los datos disponibles provienen del paper y la model card del modelo base (300 muestras de estilo infografico, puntuadas por seguimiento de reglas y calidad visual). Son cifras del modelo original, no de esta cuantizacion.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85,89 | 77,44 |
| Claude Opus 4.8 (sin referencia) | 76,78 | no disponible |
| GPT-5.5 (sin referencia) | 76,31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61,10 | no disponible |

No se han publicado resultados de benchmarks especificos de esta build cuantizada a 8 bits en la informacion disponible; el autor solo reporta que supero la misma prueba cualitativa de vision que la version de precision completa.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa unos 36 GB; se requiere memoria unificada suficiente para cargar el modelo y el contexto (orientativamente 40 GB o mas en Apple Silicon).
- GPU recomendadas: Apple Silicon de la serie M con memoria unificada amplia (M2 Max, M2 Ultra, M3 Max, M3 Ultra o superiores); no esta pensado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Mac con memoria unificada suficiente; no aplica a GPU discretas de consumo al ser formato MLX.
- Opciones de despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-abliterated-MLX-8bit | 33,36 mil millones | no disponible | no disponible (build cuantizada) | apache-2.0 | Hugging Face, formato MLX |
| microsoft/AesCode-32B | no disponible | no disponible | 85,89 overall en benchmark del autor | apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct | no disponible | no disponible | 61,10 overall con referencia en el benchmark de AesCode | no disponible | Hugging Face |
| divinetribe/AesCode-32B-abliterated-MLX-bf16 | no disponible | no disponible | precision completa | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo del modelo; puede producir contenido sin las salvaguardas habituales y el usuario es responsable del uso.
- La cuantizacion a 8 bits reduce precision y no anade conocimiento; no garantiza que la salida sea correcta.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en auditorias y generacion de codigo.
- Idiomas soportados: solo ingles segun la model card; el rendimiento en castellano no esta garantizado.
- Limitaciones de contexto: no se especifica la longitud de contexto en la informacion disponible.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero deben respetarse las condiciones de los modelos base (Qwen3-VL y AesCode) y las implicaciones de la abliteracion.
- Dependencia de hardware Apple Silicon y de la libreria mlx-vlm; no es portable a otros ecosistemas sin conversion.
- Los benchmarks citados corresponden al modelo base original, no a esta build cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Version bf16: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Version 4 bits: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Paper AesCode: https://arxiv.org/abs/2610.18860
- Paper de abliteracion: https://arxiv.org/abs/2406.11717
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
