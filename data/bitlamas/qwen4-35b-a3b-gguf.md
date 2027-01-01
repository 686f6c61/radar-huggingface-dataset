# bitlamas/Qwen4-35B-A3B-GGUF

## Resumen
Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) dispersa desarrollado por Qwen, que procesa texto e imágenes con una ventana de contexto nativa de 1.048.576 tokens. Con 35.000 millones de parámetros en el cuerpo del modelo, activa solo 8 de 256 expertos enrutados más un experto compartido por token, lo que reduce el coste computacional de inferencia frente a un modelo denso equivalente.

Esta ficha corresponde a la cuantización GGUF publicada por bitlamas, construida con llama.cpp (release b13017) sobre un AMD Strix Halo (Ryzen AI MAX+ 395, Radeon 8060S) con 128 GB de LPDDR5X y Windows 11. El objetivo declarado es mantener el rendimiento del modelo original sin sacrificar la ventana de 1M de contexto en hardware integrado, algo relevante para desarrolladores que quieren ejecutar modelos MoE grandes en local.

La relevancia práctica radica en la combinación de tres factores: contexto de 1M tokens, entrada imagen-texto y licencia Apache 2.0, con formatos GGUF optimizados para llama.cpp y despliegue en GPU consumer y APU. Además, el modelo soporta tool calling y trabajo agéntico con archivos y herramientas, según las pruebas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp, transformer MoE dispersa, 40 capas, atención completa en cada cuarta capa |
| Parametros totales | 35B en el cuerpo (56.376.690.560 parámetros en pesos completos según metadatos del Hub); tablas auxiliares: capa MTP de 0,86B y tabla PLE de 20,5B valores |
| Parametros activos | 8 de 256 expertos enrutados + 1 experto compartido por token |
| Longitud de contexto | 1.048.576 tokens nativos (25,0 KiB/token de caché KV en f16; 25 GiB a 1M) |
| Tipos de cuantizacion | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL e IQ4_NL/Q4 (tres cuants menores; tabla de KLD en README). Proyector multimodal: mmproj-Qwen4-35B-A3B-Q8_0.gguf |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, release b13017; mediciones con b13323 y parche propio) |

## Arquitectura y entrenamiento
El modelo base es Qwen/Qwen4-35B-A3B, una arquitectura MoE dispersa denominada qwen4exp con 40 capas y atención completa en cada cuarta capa. Según la model card de la cuantización, incluye una capa de predicción multi-token (MTP) de 0,86B parámetros y una tabla de embeddings por capa (PLE) de 20,5B valores que llama.cpp mantiene en RAM del host. La entrada multimodal se gestiona mediante un único proyector (`mmproj-Qwen4-35B-A3B-Q8_0.gguf`), lo que permite procesar texto e imágenes con un solo fichero adicional.

La cuantización la realizó bitlamas a partir del GGUF BF16 de bartowski, con una importance matrix propia y una receta de tipos de tensor: los tensores no pertenecientes a expertos se mantienen en Q8_0 o superior, y se injerta la capa MTP de unsloth. Los cuants cuentan con metadatos de muestreo (`general.sampling.*`: temperatura 1,0, top-p 0,95, top-k 20). El autor indica que las mediciones se hicieron con llama.cpp b13323 y un parche que hace que los productos matriciales por lotes acumulen en FP32 y desactiva la ruta de matrices cooperativas int8. No se dispone de datos detallados sobre el corpus de entrenamiento original, número de tokens ni si hubo RLHF/DPO.

## Capacidades
- Generación de texto y razonamiento con control explícito de esfuerzo mediante `reasoning_effort` en `chat_template_kwargs`: valores `xhigh`, `high` (por defecto), `low` u `off`; cualquier otro valor hace fallar la plantilla.
- Procesamiento de imagen-texto (pipeline image-text-to-text) con el proyector Q8_0.
- Ventana de contexto nativa de 1.048.576 tokens, con caché KV de 25,0 KiB por token en f16.
- Tool calling y function calling, con trabajo agéntico sobre archivos y herramientas, según las pruebas del autor.
- Capacidad de decodificación especulativa con `ngram-mod` (parámetros `--spec-ngram-mod-n-min 16 --spec-ngram-mod-n-max 128 --spec-ngram-mod-n-match 48`) y capa MTP para `draft-mtp` de llama.cpp (probada con test de 128 tokens en los cinco cuants menores, sin medir velocidad).
- Soporte para despliegue con múltiples slots (por ejemplo, cuatro slots de 262k con `-np 4 --kv-unified --cache-ram 0`).
- Idiomas soportados: no disponible.

## Casos de uso
- Asistente de código en local con contexto largo: el modelo puede recibir repositorios extensos o trazas de ejecución completas gracias a la ventana de 1M tokens, integrándose en editores o CLIs que consuman llama-server con tool calling.
- Agentes autónomos sobre archivos: según el autor, el modelo es competente en tareas agénticas con herramientas y archivos; encaja en pipelines multi-paso que leen, editan y validan ficheros mediante function calling.
- Análisis de documentos extensos con imágenes: al aceptar entrada image-text-to-text, puede procesar manuales, informes con gráficos o capturas junto a texto largo en una sola pasada.
- Automatización de atención técnica multi-turno: con 1M de contexto y 25 GiB de caché KV a f16, puede sostener conversaciones muy largas o múltiples sesiones (cuatro slots de 262k) sin truncar historial.
- Generación y revisión de código en CI/CD: la combinación de tool calling y contexto largo permite lanzar revisiones sobre diffs y ficheros relacionados, con cuants Q4_K_XL o Q5_K_XL para entornos con VRAM limitada.
- Experimentación en hardware integrado (APU Strix Halo): el autor publica recetas para Windows 11 con asignación dinámica o partición fija de 96 GB, útiles para prototipos sin GPU dedicada.
- Investigación sobre MoE cuantizados: los datos de KLD frente a BF16 en wikitext-2 y transcripciones agénticas, comparados con los GGUF de unsloth y ggml-org, sirven como referencia para evaluar recetas de cuantización.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

Sí constan métricas de calidad y rendimiento específicas de la cuantización:

| Medicion | Dato | Entorno |
|---|---|---|
| KLD frente a BF16 | Q6_K_XL mide por debajo de unsloth UD-Q6_K_XL; desde Q5_K_XL, unsloth empata o mide por debajo | wikitext-2 y transcripciones agénticas |
| Prefill Q8_0 64k tokens | 986–990 tok/s en arranque limpio; 689–721 tok/s tras 5,6 días encendido | llama.cpp b13323, Strix Halo |
| Decode Q8_0 tras prompt de 600 tokens | 39,7–40,0 tok/s en arranque limpio | llama.cpp b13323 |
| Llenado de 1.044.527 tokens | 426 tok/s de media | llama.cpp b13323 |
| Prefill/Decode con hyper-connection F16 en Q8_0 | 0,916 prefill / 0,920 decode respecto a Q8_0 completo | llama.cpp b13323 |
| Modo memoria 96 GB fija vs dinámica | Prefill 0,993× / decode 1,040× (un arranque por modo) | llama.cpp b13323 |

## Requisitos de hardware
- VRAM/GPU: a 1M de contexto, Q8_0 ocupa 66,2 GiB de memoria GPU tras llenado completo (65,4 GiB en modo de partición fija de 96 GB). La tabla de PLE se lee desde disco con `-lzm on` y shard 2 de cada cuant la contiene.
- APU objetivo: AMD Strix Halo (Ryzen AI MAX+ 395, Radeon 8060S) con 128 GB LPDDR5X y Windows 11, con asignación dinámica (máximo 123 GB; el proceso recibe un heap de dispositivo de 82,56 GiB y los cargadados empiezan a fallar por encima de ~79,9 GiB en warm-up) o partición fija de 96 GB.
- Linux con GTT: sin la división de Windows, pero la GPU solo recibe aproximadamente la mitad de la RAM hasta elevar `ttm.pages_limit` en el kernel.
- Cabeza en consumer GPU: no disponible; el autor no publica medidas para GPUs dedicadas como RTX 4090.
- Opciones de despliegue: llama.cpp (llama-server con `-hf`, flags `-lm none -lzm on`, `-fa on`, `-ctk f16 -ctv f16`, `--jinja`, `--spec-type ngram-mod`); pertenece a endpoints compatibles según tags del Hub. vLLM, Ollama y TGI no aparecen en la información disponible.
- Latencia/throughput: prefill de 64k tokens 689–990 tok/s según tiempo encendido; decode 39,7–40,0 tok/s tras prompt de 600 tokens; llenado de 1M a 426 tok/s de media (CPU/APU Strix Halo). Con `-ub 1024`, el buffer de cómputo en host ocupa 567 MiB; `-ub 2048` reserva 3,2 GiB. Para 512k, `-c 524288 -ub 2048`; para cuatro slots de 262k, `-c 1048576 -ub 1024 -np 4 --kv-unified --cache-ram 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento cuantizado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bitlamas/Qwen4-35B-A3B-GGUF | 35B MoE en cuerpo (56,4B en pesos completos según metadatos) | 1.048.576 tokens | KLD: Q6_K_XL por debajo de unsloth UD-Q6_K_XL; desde Q5_K_XL unsloth empata o supera | apache-2.0 | Hugging Face, llama.cpp, Windows/Strix Halo |
| GGUF de unsloth (mencionado como UD-Q6_K_XL) | mismo modelo base | no disponible | mejor o igual que esta cuantización desde Q5_K_XL hacia abajo | apache-2.0 | Hugging Face (referenciado en README) |
| GGUF de ggml-org | mismo modelo base | no disponible | comparado en el mismo test de KLD | apache-2.0 | Hugging Face (referenciado en README) |
| Qwen/Qwen4-35B-A3B (BF16 original) | 35B MoE en cuerpo | 1.048.576 tokens nativos | referencia de logits para los KLD | apache-2.0 | Hugging Face |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; no se documentan análisis de sesgo en la información proporcionada.
- Riesgo de alucinación: no se publican evaluaciones de fidelidad o alucinación; el autor advierte de que las cifras de calidad de la cuantización son KLD frente a BF16, no evaluaciones de tarea.
- Restricción de `reasoning_effort`: solo acepta `xhigh`, `high`, `low` u `off`; cualquier otro valor detiene la plantilla con error.
- Limitaciones de hardware: en Windows, la asignación dinámica empieza a fallar al cargar en warm-up por encima de ~79,9 GiB con el escritorio compartiendo memoria; en Linux con GTT, la GPU solo ve aproximadamente la mitad de la RAM hasta ajustar `ttm.pages_limit`. Las medidas son en Windows 11; el autor no ha probado Linux ni Mac.
- Velocidad dependiente del tiempo encendido: el prefill absoluto en Strix Halo deriva con las horas desde el arranque (de 986–990 a 689–721 tok/s en 5,6 días); el autor publica ratios frente a Q8_0 por esta razón.
- Cache KV costosa: 25,0 KiB por token en f16 implica 25 GiB a 1M de contexto, lo que condiciona la memoria total junto a los pesos.
- Decodificación especulativa MTP: probada solo con un test de 128 tokens en los cinco cuants menores; no se midió velocidad ni tasa de aceptación, y `ngram-mod` es el modo usado en todas las pruebas publicadas.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar los términos del modelo base Qwen/Qwen4-35B-A3B y de los GGUF de terceros reutilizados (BF16 de bartowski, capa MTP de unsloth).
- La cuantización está orientada a Strix Halo y Windows; para otras plataformas no hay validación del autor.

## Enlaces
- Hugging Face de esta cuantización: https://huggingface.co/bitlamas/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del arnés de tareas reales (gatto): https://github.com/bitlamas/gatto
