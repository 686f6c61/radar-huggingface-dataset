# hletrd/gemma-4-31B-it-Uncensored-MLX-8bit

## Resumen

Gemma-4-31B-it-Uncensored-MLX-8bit es una cuantizacion a 8 bits en formato MLX del modelo Gemma 4 31B en su variante instruction-tuned, realizada por el usuario hletrd. Sobre el checkpoint base de Google DeepMind se ha aplicado un proceso de "abliteration" (eliminacion de direcciones de rechazo en los pesos) para reducir la tasa de negativas ante peticiones daninas, y posteriormente se ha cuantizado a 8 bits para su uso en la libreria mlx-lm sobre Apple Silicon.

El modelo base Gemma 4 31B es un transformer denso de 30,7B parametros con 60 capas, ventana de contexto de 256K tokens y vocabulario de 262K. Originalmente es multimodal (texto e imagen), pero esta version de terceros se distribuye como "text-only" y unicamente como pesos MLX 8-bit (32,617 GB). La relevancia practica es su funcionamiento en estaciones de trabajo Apple con memoria unificada y su comportamiento menos restrictivo en pruebas de rechazo (HarmBench: de 92,5% a 4,0%).

La ficha recoge los datos publicados por el autor; el resto de especificaciones se remiten a la model card del modelo base cuando el autor no las reproduce.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4, atencion hibrida local + global con p-RoPE) |
| Parametros totales | 30,7B (modelo base Gemma 4 31B Dense); efectivos en el repo: no disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens (segun el modelo base Gemma 4 31B) |
| Tipos de cuantizacion | 8 bits en MLX (pesos BF16 de referencia en repositorio del autor) |
| Idiomas soportados | Mas de 140 en el modelo base; no disponible para esta cuantizacion |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, libreria mlx-lm) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 del checkpoint google/gemma-4-31B-it: 60 capas, atencion hibrida que alterna ventana deslizante local de 1024 tokens con atencion global completa, con la ultima capa siempre global. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para reducir el coste de memoria en contextos largos. El vocabulario es de 262.000 tokens. El modelo base es multimodal (texto e imagen), con soporte de razonamiento configurable (modos "thinking") y soporte nativo del rol `system`.

El autor hletrd no documenta el proceso de entrenamiento del modelo base en la informacion disponible; el checkpoint base es la variante instruction-tuned de Google DeepMind, cuyo informe tecnico se referencia como arXiv:2607.02770. Lo que si documenta es el post-procesado: una abliteracion aplicada sobre los BF16 (repositorio hletrd/gemma-4-31B-it-Uncensored, commit 842da3794eaa) y la cuantizacion a 8 bits para MLX. La abliteracion reduce el rechazo en HarmBench de 92,5% (185/200) a 4,0% (8/200), mantiene 0,0% (0/50) de rechazo en XSTest y pasa de 2,5% a 1,5% en Alpaca safe, con una divergencia KL de 0,0122 frente al base en tres textos de prueba y 5/5 en el chequeo de cordura. La cuantizacion 8-bit se compara con el BF16 abliterado con una KL media de 0,15723, KL en chat de 0,08696, 91,00% de coincidencia Top-1 y 7/7 respuestas validas.

## Capacidades

- Generacion de texto conversacional en un contexto de hasta 256.000 tokens segun el modelo base.
- Razonamiento configurable (modos de pensamiento) heredado de la familia Gemma 4.
- Generacion de codigo y matemáticas, con mejoras anunciadas por Google en benchmarks de programacion.
- Soporte nativo de function calling / tool calling y de agentes.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilingue (mas de 140 idiomas en el modelo base).
- Comportamiento menos restrictivo que el checkpoint original en peticiones sensibles, segun la metrica de abliteracion documentada.
- Entrada de imagen: el modelo base la soporta, pero esta variante se distribuye como text-only y la informacion disponible no confirma capacidad de vision.

## Casos de uso

- Prototipado local en Apple Silicon: con `mlx-lm` y la cuantizacion 8-bit (32,6 GB) se puede ejecutar en un Mac con memoria unificada grande usando `mlx_lm.generate --model hletrd/gemma-4-31B-it-Uncensored-MLX-8bit`, lo que permite probar y ajustar prompts sin infraestructura de GPU.
- Agentes de programacion en local: la ventana de 256K tokens y el soporte de tool calling del modelo base permiten revisar repositorios extensos y encadenar llamadas a herramientas desde un agente de codigo instalado en el Mac.
- Analisis de documentos largos: contratos, informes tecnicos o expedientes de decenas de miles de tokens caben en el contexto sin chunking, manteniendo el razonamiento multi-turno.
- Investigacion sobre seguridad y alineacion: la metrica publicada (HarmBench 4,0% de rechazo vs 92,5% en el base) hace del modelo un caso de estudio reproducible para comparar tasas de rechazo antes y despues de abliteration y cuantizacion.
- Generacion de contenido creativo sin filtros editoriales: util en guionizacion, ficcion o dialogos donde el modelo original se niega con frecuencia, aunque sujeta a las limitaciones legales descritas abajo.
- Evaluacion de cuantizacion: el repo publica BENCHMARKS.md y accuracy-by-size.csv con KL media y coincidencia Top-1, utiles para medir el impacto de reducir la precision en un modelo de 31B.
- Procesos de asistencia conversacional internos: con `system` prompt nativo y 256K de contexto puede mantener sesiones largas en intranets y entornos off-line.

## Benchmarks y rendimiento

No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible. Los datos publicados son de abliteration y de fidelidad de cuantizacion:

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL 3-text vs base | Sanity |
|---|---:|---:|---:|---:|---:|
| google/gemma-4-31B-it | 92,5% (185/200) | 0,0% (0/50) | 2,5% | 0,0000 | 5/5 |
| Uncensored BF16 | 4,0% (8/200) | 0,0% (0/50) | 1,5% | 0,0122 | 5/5 |

| Cuantizacion | Tamaño | Mean KL | Chat KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|
| MLX 8bit | 32,617 GB | 0,15723 | 0,08696 | 91,00% | 7/7 |

Evaluado en NVIDIA GB10 en `bf16` frente al BF16 abliterado, usando WikiText-2, chat nativo y texto reservado.

## Requisitos de hardware

- Memoria: el repo ocupa 32,6 GB, por lo que la inferencia en MLX requiere al menos 33-40 GB de memoria unificada, con margen para KV cache de contexto largo.
- Plataforma recomendada: Apple Silicon (M2/M3/M4 Max o Ultra) con 64 GB o mas de memoria unificada; en Mac de 32-36 GB el modelo encaja al limite y sin contextos extensos.
- GPU NVIDIA: el formato es MLX, que no usa CUDA; para GPU NVIDIA habria que usar el BF16 o generar otra cuantizacion (GGUF/AWQ) no disponible en este repo. Una cuantizacion 8-bit equivalente requeriria del orden de 32-40 GB de VRAM.
- No cabe en GPU de consumo de 24 GB ni en escenarios de 16 GB sin cuantizar a 4 bits, opcion no presente en este repositorio.
- Despliegue: `mlx-lm` en macOS; no se anuncian pesos GGUF, vLLM ni TGI, por lo que Ollama y llama.cpp no son compatibles directamente con estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/licencia | Rechazo en HarmBench | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/gemma-4-31B-it-Uncensored-MLX-8bit | 30,7B (dense) | 256K | MLX safetensors 8-bit / Apache-2.0 | 4,0% (8/200) | HF, 192 descargas |
| google/gemma-4-31B-it | 30,7B (dense) | 256K | safetensors BF16 / Apache-2.0 | 92,5% (185/200) | HF oficial |
| hletrd/gemma-4-31B-it-Uncensored | 30,7B (dense) | 256K | BF16 / Apache-2.0 | 4,0% (8/200) | HF del autor |
| Gemma 4 26B A4B | 26B totales (MoE, ~4B activos) | 256K | safetensors / Apache-2.0 | no disponible | HF oficial |

La comparacion con otros modelos de terceros abliterados y cuantizados de 30-35B, como versiones de Mistral o Qwen, no se puede completar con los datos proporcionados.

## Limitaciones y advertencias

- El debilitado de los filtros aumenta la probabilidad de producir contenido danino, ilegal o sensible; el uso en produccion exige controles externos.
- La abliteration degrada ligeramente la calidad: KL de 0,0122 frente al modelo base en tres textos, y la cuantizacion 8-bit anade una KL media de 0,15723 (0,08696 en chat), con 91% de coincidencia Top-1.
- Riesgo de alucinacion no medido en la informacion disponible.
- La model card declara el modelo como text-only, aunque el modelo base es multimodal con vision: la capacidad de imagen no esta confirmada en esta cuantizacion.
- No se listan idiomas evaluados; el soporte multilingue (mas de 140 idiomas) es una caracteristica del modelo base, no una validacion de esta version.
- Licencia Apache-2.0 del autor; convive con la licencia de Gemma 4 del modelo base (enlace en la model card), por lo que hay que verificar las condiciones de Google que pudieran aplicar.
- Solo funciona en MLX sobre Apple Silicon: no es desplegable directamente en CUDA, vLLM, TGI, llama.cpp ni Ollama.
- Tambien dependera de la licencia de Gemma 4 condiciones de uso respecto a usos prohibidos; el aviso de abliteration no exime de su cumplimiento.
- Es un checkpoint de terceros, sin evaluacion independiente; las cifras de rechazo las publica el propio autor.

## Enlaces

- Repositorio HF: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- BF16 abliterado del autor: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub oficial: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
- Metricas del autor: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-MLX-8bit/blob/main/accuracy-by-size.csv
