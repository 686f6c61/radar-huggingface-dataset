# divinetribe/AesCode-32B-MLX-bf16

## Resumen

AesCode-32B-MLX-bf16 es la conversion a formato MLX en precision completa (bfloat16) del modelo multimodal microsoft/AesCode-32B, un finetune de Qwen3-VL-32B-Instruct orientado a la generacion de artefactos visuales en HTML y CSS a partir de una imagen de referencia y un prompt. Lo publica el usuario divinetribe en Hugging Face y su proposito es permitir la ejecucion local en Apple Silicon sin PyTorch ni servicios en la nube.

El modelo resuelve una tarea concreta: ver una captura de pantalla (por ejemplo, una landing de producto, un poster o un dashboard) y escribir el codigo HTML/CSS que la reproduce, con enfasis en calidad estetica. Cuenta con aproximadamente 33.360 millones de parametros y conserva intacta la torre de vision del modelo original, algo que la model card destaca porque muchas conversiones MLX de modelos vision-lenguaje pierden esa parte.

Su relevancia actual radica en que permite usar un modelo de 32B con capacidad de vision en un Mac con chip de la serie M, de forma privada y sin telemetria, integrandolo en herramientas locales de asistencia de codigo como Claude Code Local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal con torre de vision) |
| Parametros totales | 33.357.390.064 (aprox. 33,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 sin cuantizar; la familia ofrece variantes 8-bit y 4-bit por separado |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX, libreria mlx |

## Arquitectura y entrenamiento

El modelo es un finetune de Qwen/Qwen3-VL-32B-Instruct, de la familia qwen3_vl, con la clase `Qwen3VLForConditionalGeneration`. Mantiene la torre de vision completa: los 351 tensores `vision_tower.*` estan presentes, junto con `vision_config` y las configuraciones de procesador. Esta version concreta no altera el comportamiento del modelo: son los mismos pesos bf16 del modelo base, reestructurados como shards MLX para cargarse con mlx-vlm en Mac con chip de la serie M.

El entrenamiento original corresponde al equipo de Microsoft que crea AesCode. El articulo asociado es "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos figuran solo como "no disponible" en la informacion proporcionada. Se menciona una evaluacion sobre 300 muestras de estilo infografia puntuadas por cumplimiento de reglas y calidad visual, pero no se concreta el metodo de entrenamiento con recompensas.

## Capacidades

- Generacion de codigo HTML y CSS que reproduce capturas de pantalla o imagenes de producto.
- Comprension de imagenes y texto (pipeline image-text-to-text): lectura de capturas reales, deteccion de elementos de interfaz, marcas, texto y precios.
- Auditoria de paginas: la model card muestra un ejemplo de analisis SEO, marketing y accesibilidad con generacion de textos alternativos (alt-text) para imagenes.
- Generacion de artefactos visuales: slides, posters, dashboards y paginas de producto.
- Razonamiento multimodal de un solo paso a partir de prompt mas imagen de referencia.
- Idiomas: solo ingles segun los metadatos.
- Soporte de tool calling, agentes y razonamiento multietapa: no disponible en la informacion proporcionada.
- Vision: si, con torre de vision integrada y probada antes de la subida.

## Casos de uso

- Recreacion de interfaces existentes: recibir una captura de una pantalla y devolver un archivo HTML autocontenido con CSS en linea, utiles para prototipado rapido y migraciones de maquetas a codigo.
- Generacion de paginas de producto a partir de imagenes: convertir fotos de catálogo y capturas de fichas existentes en paginas HTML listas para revision, con textos alternativos para cada imagen.
- Auditoria SEO y accesibilidad automatizada: la propia model card documenta una prueba sobre una pagina real en la que el modelo identifica titulos, breadcrumbs, puntuaciones, precios y botones, y propone mejoras de metadatos y schema.
- Asistencia de codigo local en Mac: integrado en Claude Code Local, sirve para generar y editar componentes HTML desde el escritorio, sin enviar capturas ni codigo a la nube.
- Creacion de prototipos de dashboards y slides: a partir de una referencia visual se genera la maqueta en HTML/CSS, con el estilo imitado.
- Flujos offline con requisitos de privacidad: al ejecutarse con mlx-vlm en Apple Silicon no requiere API keys ni telemetria, apto para entornos donde no se pueden subir imagenes de producto o interfaces internas.
- Analisis de paginas de la competencia: extraer de capturas elementos visuales y estructurales y generar un informe de cambios propuestos en codigo.

## Benchmarks y rendimiento

Los datos proceden del articulo y la model card de AesCode, sobre una evaluacion interna de 300 muestras de estilo infografia puntuadas por cumplimiento de reglas y calidad visual. No hay tabla publica independiente que liste este modelo.

| Modelo (con imagen de referencia salvo indicacion) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85,89 | 77,44 |
| Claude Opus 4.8 (sin referencia) | 76,78 | no disponible |
| GPT-5.5 (sin referencia) | 76,31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61,10 | no disponible |

Segun la model card, AesCode-32B mejora la calidad visual en 22,4 puntos respecto al Qwen3-VL de la misma escala. No se proporcionan resultados de MMLU, HumanEval o GSM8K para este modelo; para evaluaciones generales del backbone habria que consultar las cifras oficiales de Qwen3-VL-32B-Instruct.

## Requisitos de hardware

- VRAM equivalente: el repo ocupa unos 66,7 GB y la model card indica aproximadamente 62 GB en disco para bf16.
- Memoria unificada en Apple Silicon: se necesita un Mac con al menos unos 96 GB para cargar bf16 con holgura. Las variantes de la familia (8-bit, mitad de tamano, y 4-bit, un cuarto) permiten ejecutarlo en maquinas mas pequenas, por ejemplo en torno a 48 GB para 8-bit y en torno a 32-40 GB para 4-bit.
- GPU recomendadas: en Apple Silicon, Mac Studio o MacBook Pro con chips M-series de memoria alta. No esta orientado a GPU NVIDIA o AMD, ya que la libreria es mlx; para esos entornos habria que usar los pesos originales de microsoft/AesCode-32B con un runtime compatible (vLLM, TGI o llama.cpp para GGUF), dato no confirmado en la informacion disponible.
- Opciones de despliegue: `mlx-vlm` es el runtime documentado, con ejemplo de linea de comandos `python -m mlx_vlm.generate --model divinetribe/AesCode-32B-MLX-bf16 --image screenshot.png --prompt ... --max-tokens 1200`. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI para esta conversion concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (benchmark AesCode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-MLX-bf16 | 33,4B | no disponible | 85,89 overall / 77,44 visual | Apache 2.0 | Hugging Face, formato MLX |
| microsoft/AesCode-32B | 33,4B | no disponible | 85,89 / 77,44 | Apache 2.0 | Hugging Face, pesos originales |
| Qwen3-VL-32B-Instruct (base) | 32B | no disponible | 61,10 overall con referencia | no disponible en esta ficha | Hugging Face |
| Claude Opus 4.8 | no disponible | no disponible | 76,78 overall sin referencia | propietaria | API |
| GPT-5.5 | no disponible | no disponible | 76,31 overall sin referencia | propietaria | API |

La comparacion con los modelos propietarios no es estrictamente homogenea: ellos se evaluan sin imagen de referencia. La comparativa mas directa es con el propio AesCode-32B original (identico en comportamiento) y con Qwen3-VL-32B-Instruct como base.

## Limitaciones y advertencias

- Es un convertido, no un modelo nuevo: hereda todas las limitaciones de microsoft/AesCode-32B y de su backbone Qwen3-VL.
- Especializacion estrecha: esta optimizado para generar HTML/CSS a partir de imagenes; no se documentan capacidades generales de chat, tool calling o agentes.
- Idioma: los metadatos declaran solo ingles, sin garantia de calidad en castellano.
- Riesgo de alucinacion: al leer capturas, puede describir elementos, marcas o textos que no estan en la imagen; conviene revisar las salidas antes de usarlas en produccion.
- Sesgos: no se documentan sesgos concretos; como modelo entrenado sobre datos web y de sintesis visual puede arrastrar sesgos de representacion en imagenes y textos generados.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia. Las variantes "abliterated" mencionadas en la model card son modelos distintos y no comparten esta ficha.
- Tamano: bf16 exige un equipo de alta memoria; en Macs de memoria media hay que usar las variantes 8-bit o 4-bit, con la correspondiente perdida de calidad.
- No hay leaderboard independiente publicado para AesCode; los numeros proceden de los autores del modelo y de la evaluacion citada.
- La model card no detalla datos de entrenamiento, contexto maximo ni comportamento multilingue, por lo que no pueden verificarse con la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Articulo: https://arxiv.org/abs/2610.18860
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- Linea abliterated: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Cliente local para Claude Code: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
