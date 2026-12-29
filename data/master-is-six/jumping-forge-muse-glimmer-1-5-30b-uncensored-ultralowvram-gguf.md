# master-is-six/Jumping-Forge-Muse-Glimmer-1.5-30B-Uncensored-UltraLowVRAM-GGUF

## Resumen

Jumping-Forge-Muse-Glimmer-1.5-30B-Uncensored-UltraLowVRAM-GGUF es una re-cuantizacion en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B, publicada por el usuario master-is-six. Deriva de la version abliterada OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED y del modelo base meta-models/Muse-Glimmer-1.5-30B, con 27.854.794.240 parametros totales segun los metadatos del Hub. Su proposito es permitir la inferencia completa en GPU de consumo de 12 GB y 16 GB, algo que las cuantizaciones uniformes no consiguen sin desbordar la VRAM una vez cargados el KV cache y el sistema operativo.

La release aplica un planificador de precision mixta propio denominado Jumping-Forge AutoKL-DP (DOI 10.5281/zenodo.25171690) sobre una matriz de importancia (imatrix) de 16x512 dominios disjunta del conjunto de evaluacion. Ofrece dos variantes: JF-16GB-AutoKL (13,80 GiB, WikiText-2 PPL 7,700) para GPU de 16 GB con vision completa, y JF-10GB-AutoKL (9,69 GiB, PPL 8,898) para GPU de 12 GB con offload total y GPU de 10 GB con offload parcial. El repositorio ocupa 38,9 GB e incluye un proyector multimodal mmproj-Q8_0 de 1,91 GiB. Es relevante porque demuestra una estrategia de cuantizacion guiada por perplexidad para modelos de casi 28.000 millones de parametros en hardware consumer, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo multimodal image-text-to-text; familia Muse-Glimmer 1.5) |
| Parametros totales | 27.854.794.240 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 8192 tokens en configuracion de 12 GB y 16384 tokens en 16 GB (segun comandos de ejemplo; no es un limite oficial declarado) |
| Tipos de cuantizacion | GGUF con precision mixta AutoKL-DP (JF-16GB-AutoKL: atencion >= Q3_K; JF-10GB-AutoKL); mmproj Q8_0; KV cache q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), proyector multimodal GGUF (mmproj) |

## Arquitectura y entrenamiento

No se proporcionan detalles de la arquitectura interna del modelo base (tipo de transformer, atencion, numero de capas o dimensiones). Lo que si se documenta es el proceso de cuantizacion: se parte de OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED en Q8_0 (27,58 GiB) y se re-cuantiza con un planificador AutoKL-DP que asigna precision por tensor, guiado por una imatrix de 16x512 muestras multi-dominio sin solapamiento con el test de WikiText-2. El plan completo de reglas por tensor esta en autokl_dp_plans.json.

La release documenta un descarte explicito: una variante intermedia JF-12GB-AutoKL (10,79 GiB, PPL 8,909) fue eliminada por estar dominada en la frontera de Pareto por JF-10GB-AutoKL (9,69 GiB, PPL 8,898), que es 1,10 GiB mas pequena y con perplexidad ligeramente inferior. La verificacion se limito a llama-perplexity sobre WikiText-2 (20x512) y pruebas de humo con llama-server --jinja (aritmetica 17x23=391 y codigo Python); la evaluacion de contexto largo multi-turno y KLD frente a BF16 queda pendiente segun la hoja de ruta del autor. La etiqueta "uncensored/abliterated" indica que la version fuente fue modificada para reducir rechazos.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline image-text-to-text, tags conversational y endpoints_compatible).
- Procesamiento de imagen junto con texto mediante el proyector mmproj Q8_0 (1,91 GiB), en la variante de 16 GB.
- Razonamiento aritmetico basico y generacion de codigo verificada en pruebas de humo (17x23=391 y una funcion Python de suma).
- Ejecucion local en llama.cpp (llama-server) con plantilla Jinja (--jinja) y Flash Attention activada.
- KV cache cuantizado a q8_0 para ajustar el uso de VRAM en contexto de 8192 o 16384 tokens.
- Modo sin censura (abliterated): menor probabilidad de rechazo ante solicitudes, por diseno de la version fuente.
- Soporte de tool calling / function calling y agentes: no disponible (no declarado en la informacion proporcionada).

## Casos de uso

- Asistente local con imagen y texto en GPU de 16 GB: la variante JF-16GB-AutoKL junto con mmproj-Q8_0 permite describir, analizar o extraer informacion de capturas y documentos escaneados sin enviar datos a la nube, dentro de un presupuesto de VRAM de 16 GB (RTX 4060 Ti, 5060 Ti, 4080).
- Chat conversacional privado en GPU de 12 GB: JF-10GB-AutoKL con 8k de contexto y KV q8_0 ocupa aproximadamente 10,6 GiB, encajando en RTX 3060 12 GB, 4070 o 5070 12 GB con offload total.
- Automatizacion de extraccion de datos de formularios e imagenes: el modelo image-text-to-text puede convertir imagenes de recibos o formularios en texto estructurado; la cuantizacion Q8_0 del proyector conserva precisión razonable en vision con menos VRAM que BF16.
- Prototipado de agentes y automatizacion sin restricciones de contenido: la naturaleza abliterated reduce los rechazos en tareas de red teaming, generacion de escenarios adversarios o analisis de contenido sensible, usando llama-server --jinja para integrarlo como backend compatible con la API de chat.
- Generacion de codigo y calculo en un pipeline de desarrollo local: el modelo resuelve tareas de aritmetica y scripting, verificable mediante llama-perplexity y pruebas de humo; adecuado para autocompletar o revisar scripts sin conexion.
- Despliegue en hardware con VRAM muy limitada (10 GB): con offload parcial (-ngl 46) se pueden ejecutar capas fuera de la GPU; util en entornos academicos o de laboratorio con GPUs de gama media como la RTX 3080 10 GB.
- Base para evaluacion de tecnicas de cuantizacion: investigadores pueden reproducir el pipeline AutoKL-DP con los ficheros autokl_dp_plans.json, isobyte_eval.json y SHA256SUMS.txt para validar frontiers de perplexidad frente a Q3_K_S uniforme.

## Benchmarks y rendimiento

| Variante | GPU recomendada | Tamano | WikiText-2 PPL | Prueba de humo CUDA |
|---|---|---|---|---|
| JF-16GB-AutoKL | 16 GB (RTX 4060 Ti / 5060 Ti 16GB / 4080 / Mac 24GB) | 13,80 GiB | 7,700 ± 0,287 | PASS |
| JF-10GB-AutoKL | 12 GB (RTX 3060 / 4070 / 5070 12GB; 10 GB con -ngl 46) | 9,69 GiB | 8,898 ± 0,333 | PASS |
| Q3_K_S uniforme (referencia local, no subida) | — | 11,64 GiB | 7,960 ± 0,300 | Referencia |
| JF-12GB-AutoKL (eliminada) | — | 10,79 GiB | 8,909 ± 0,333 | Eliminada por dominancia Pareto |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las mediciones se realizaron con llama.cpp b13712 en CUDA sobre WikiText-2 20x512 y pruebas de humo de aritmetica y Python.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,69 GiB (JF-10GB-AutoKL) con ~10,6 GiB efectivos incluyendo KV q8_0 a 8k; 13,80 GiB (JF-16GB-AutoKL) mas 1,91 GiB del proyector mmproj si se usa vision.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 5070 12 GB para la variante de 10 GB; RTX 4060 Ti 16 GB, RTX 5060 Ti 16 GB, RTX 4080 o Mac con 24 GB para la de 16 GB.
- GPUs de 10 GB: requieren offload parcial de capas a CPU (-ngl 46) porque 9,69 GiB dejan solo ~317 MiB antes de KV y buffers de computo.
- Cabe en GPU consumer: si, en las listadas arriba; no cabe en GPUs de 8 GB sin offload significativo.
- Opciones de despliegue: llama.cpp >= b13712 (llama-server con --jinja, --cache-type-k/v q8_0, -fa on), llama-cpp-python, Ollama/backends GGUF compatibles. No se documentan recetas vLLM o TGI.
- Latencia y throughput: no disponibles (no se publican cifras de tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| master-is-six Jumping-Forge Muse-Glimmer-1.5-30B UltraLowVRAM (este) | 27,85 B | 8k / 16k en config. de ejemplo | WikiText-2 PPL 7,700 (16GB) / 8,898 (10GB) | Apache 2.0 | GGUF en HF, 4.604 descargas |
| OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED (fuente) | ~27,85 B | No disponible | No disponible | Apache 2.0 | Q8_0 GGUF, 27,58 GiB |
| meta-models/Muse-Glimmer-1.5-30B (base) | ~27,85 B | No disponible | No disponible | Apache 2.0 | Modelo base original |

No se dispone de datos publicados de benchmarks de los modelos de origen en la informacion proporcionada, por lo que la comparacion se limita a tamano, cuantizacion y licencia.

## Limitaciones y advertencias

- Riesgo de contenido inapropiado: la version es abliterated/uncensored, por lo que puede producir respuestas sin filtros de seguridad; no es apta para aplicaciones de cara al publico sin moderacion adicional.
- Sesgos: no hay informacion sobre los sesgos del modelo base; la eliminacion de rechazos puede amplificar respuestas sesgadas o dañinas.
- Alucinacion: modelos de ~28 B en cuantizacion Q3/Q4 mixta presentan mayor riesgo de deriva; la PPL empeora de 7,700 a 8,898 al pasar de 16 GB a 10 GB.
- Limitacion de evaluacion: solo se ha verificado WikiText-2 y pruebas de humo; el rendimiento en contexto largo multi-turno, razonamiento complejo y KLD frente a BF16 no esta medido.
- Vision: la variante de 16 GB con mmproj Q8_0 no tiene benchmarks de calidad multimodal publicados; la variante de 10 GB no incluye proyector.
- Licencia: Apache 2.0 permite uso comercial, pero el uso responsable recae sobre el desplegador; no se documentan restricciones adicionales por parte del autor.
- Hardware: en GPU de 10 GB el offload parcial a CPU degrada el throughput; no hay cifras para estimar latencia en produccion.
- Idiomas: no se declaran idiomas soportados, por lo que el rendimiento multilingue no esta garantizado.
- Cadena de custodia: la cuantizacion parte de una version modificada por terceros (OBLITERATUS); conviene verificar SHA256SUMS.txt antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Forge-Muse-Glimmer-1.5-30B-Uncensored-UltraLowVRAM-GGUF
- Modelo fuente abliterado: https://huggingface.co/OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Jumping-Forge AutoKL-DP (DOI): https://doi.org/10.5281/zenodo.25171690
- Planificador de precision por tensor: autokl_dp_plans.json (en el repositorio de Hugging Face)
- Metricas y auditoria de poda: isobyte_eval.json (en el repositorio de Hugging Face)
- Checksums: SHA256SUMS.txt (en el repositorio de Hugging Face)
