# ImLinze/Clotho-4B

## Resumen

Clotho-4B es un modelo multimodal de 4.000 millones de parametros desarrollado por ImLinze, afinado a partir de Qwen/Qwen3.5-4B (Apache-2.0), disenado como maquina de estados narrativa para tres dominios: novelas de formato largo, paginas de manga y streams de video de anime en tiempo real. Su propuesta principal es sustituir la salida JSON de doble pasada por un DSL compacto y biyectivo de una sola pasada (`E/A/V/D/R/T/L/S`) precedido de una linea de anclaje de perspectiva, lo que reduce el numero de tokens y elimina pasadas duplicadas del codificador visual.

El modelo se distribuye con pesos BF16 completos en safetensors para PyTorch/HuggingFace (~8,8 GB) y con una ruta nativa para Apple Silicon en MLX 4-bit (~2,9 GB) mas un drafter especulativo MTP afinado de 84 MB, con un pico de memoria unificada de 3,9-4,94 GB en un Apple M4 de 16 GB. Incluye ademas un paquete de cabezas auxiliares de 30 MB (`clotho_heads.safetensors`) con deteccion de bocadillos y paneles de manga, auditoria de entidades y disparo por vectores de movimiento H.264 para saltar planos estaticos.

Su relevancia radica en el enfoque de entrenamiento con GRPO de recompensa verificable (RLVR) sobre restricciones deterministas de codigo (grounding de `unit_id`, polaridad de agencia, rechazo de relaciones cruzadas, anti-alucinacion de indices), y en una distribucion unica con doble runtime que permite inferencia local sin dependencia de PyTorch en hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone hibrido Gated DeltaNet + atencion completa (Qwen3.5) con codificador visual ViT de 297 tensores intactos |
| Parametros totales | ~4B (recuento sin verificar en el repo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (PyTorch) y 4-bit MLX a 5.347 bpw; drafter MTP en 4-bit |
| Idiomas soportados | zh, en, ja, fr, de, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 en raiz, MLX 4-bit en `mlx-4bit/`, MTP en `mlx-mtp-4bit/`, cabezas en `clotho_heads.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un backbone hibrido que combina capas Gated DeltaNet con capas de atencion completa, y conserva intactos los 297 tensores del codificador visual ViT durante la fusion de LoRA, lo que segun la model card evita deriva visual. Sobre esa base se anaden 15 tensores nativos de Multi-Token Prediction (MTP) con `block_size=3`, afinados para la distribucion del DSL narrativo y cuantizados a 4-bit (84 MB) para actuar como drafter especulativo. El paquete auxiliar de 30 MB incorpora una cabeza M3 PixelFPN para deteccion de bocadillos y paneles de manga (11,9 ms por pagina, Recall@0.5 = 94,3%, F1@0.5 = 0,795), un router determinista de auditoria de entidades M4-Text (98,97% de precision en evaluacion de 7 idiomas) y disparo por vectores de movimiento H.264 para omitir planos estaticos sin uso de GPU.

El entrenamiento utiliza GRPO con recompensas verificables por codigo (RLVR) en lugar de recompensas aprendidas: se penaliza el grounding incorrecto de `unit_id` y entidades, se rechazan relaciones cruzadas entre tipos `org`/`loc`, se exige consistencia en la polaridad de agencia activa/pasiva, se bloquean indices `@Cxx` inexistentes y se fuerza salida en chino puro en las tareas multimodales de manga y anime. El DSL compacto reporta un round-trip sin perdidas del 100,0% sobre 4.332 registros multilingues, con 3,2 veces menos tokens que JSON y una reduccion de latencia por chunk de 2,78 veces. No se especifican en la informacion disponible el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Comprension narrativa de novelas en formato largo en 7 idiomas (zh, en, ja, fr, de, es, ru), con extraccion de entidades, eventos, dialogos, relaciones, transiciones y bucles abiertos.
- Procesamiento de paginas de manga (EN/JP/ZH) con deteccion de paneles y bocadillos y salida estructurada en chino.
- Analisis de streams de video de anime en tiempo real sobre flujos H.264, con omision de planos estaticos mediante vectores de movimiento.
- Generacion de salida estructurada en un DSL compacto biyectivo de una sola pasada, con anclaje de perspectiva y agencia en la primera linea.
- Gestion de ciclo de vida de tramas abiertas con estados `open`, `advance` y `resolve`.
- Razonamiento multimodal imagen-texto mediante pipeline `image-text-to-text`.
- Decodificacion especulativa nativa con drafter MTP afinado (block_size=3).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Indexado de novelas largas: el modelo procesa la obra por chunks y emite registros DSL con entidades, eventos y relaciones, permitiendo construir un grafo narrativo persistente sin pasar por JSON intermedio y con un 3,2 veces menos de tokens por bloque.
- Seguimiento de tramas y continuidad editorial: el ciclo de vida `open`/`advance`/`resolve` permite a un sistema editorial detectar hilos argumentales sin cerrar o resueltos de forma inconsistente a lo largo de cientos de capitulos.
- Digitalizacion y catalogacion de manga: la cabeza M3 PixelFPN localiza paneles y bocadillos a 11,9 ms por pagina y el modelo genera eventos y dialogos estructurados en chino, apto para pipelines de escaneo masivo.
- Resumen y subtitulado de anime en tiempo real: el disparo por vectores de movimiento H.264 omite planos estaticos sin coste de GPU y reduce el numero de inferencias sobre frames redundantes.
- Asistente de lectura local en portatil Apple Silicon: con MLX 4-bit y el drafter MTP, el modelo corre en un M4 de 16 GB con menos de 5 GB de memoria unificada a 49-60 tok/s, util para aplicaciones de escritorio sin conexion.
- Auditoria de coherencia de entidades en traduccion: el router M4-Text verifica en menos de 0,1 ms la correspondencia de identificadores entre bloques y detecta derivas de idioma en salidas multimodales.
- Investigacion en RLVR: el modelo sirve como caso de estudio reproducible de GRPO con recompensas verificables por codigo sobre tareas de extraccion estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una imagen de tarjeta de benchmark (`clotho_benchmark_card.png`) cuyos valores numericos no aparecen en el texto proporcionado. Los unicos datos de rendimiento explicitos son: 49-60 tok/s en Apple M4 con memoria unificada por debajo de 5 GB, 11,9 ms por pagina en la deteccion M3 PixelFPN, Recall@0.5 = 94,3% y F1@0.5 = 0,795 en deteccion de bocadillos y paneles, 98,97% de precision en el router de auditoria de entidades, 100,0% de round-trip sin perdidas del DSL sobre 4.332 registros y una reduccion de latencia de 2,78 veces frente al esquema JSON de doble pasada.

## Requisitos de hardware

- VRAM estimada en BF16: el repositorio ocupa 12,5 GB y los pesos BF16 declarados son ~8,8 GB, por lo que la inferencia en BF16 requiere del orden de 10-12 GB de memoria de GPU sumando activaciones y cache.
- Ruta Apple Silicon: `mlx-4bit/model.safetensors` (~2,9 GB) mas `mlx-mtp-4bit/model.safetensors` (~84 MB) y `clotho_heads.safetensors` (~30 MB), con pico de 3,9-4,94 GB de memoria unificada en un M4 de 16 GB.
- GPUs recomendadas: no disponible en la informacion proporcionada. La model card solo documenta explicitamente Apple M4 (16 GB) y la carga generica con `device_map="auto"` para CUDA/Linux/MPS.
- Cabe en GPU de consumo: si, en configuracion MLX 4-bit sobre Apple Silicon de 16 GB; para BF16 en GPU dedicada no hay datos confirmados.
- Opciones de despliegue: `transformers` (>=4.51) con `AutoModelForImageTextToText` y `AutoProcessor` sobre PyTorch; `mlx` (>=0.24) y `mlx-vlm` (>=0.8.4) para Apple Silicon. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 49-60 tok/s en Apple M4 con decodificacion especulativa MTP; 11,9 ms por pagina en deteccion de manga; menos de 0,1 ms en el router de auditoria de entidades.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clotho-4B | ~4B | no disponible | Maquina de estados narrativa multimodal con DSL y MTP | Apache 2.0 | Hugging Face, repo unico con runtime PyTorch y MLX |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | LLM multimodal generalista | Apache 2.0 | Hugging Face |
| ModaLeap/Canto-0.6B | no disponible | no disponible | Distribucion de repo unico con runtime MLX; citado en la model card como referencia de layout | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y formato de distribucion.

## Limitaciones y advertencias

- La informacion sobre la longitud de contexto no esta disponible, lo que impide dimensionar el procesamiento de novelas de formato largo sin chunking.
- El recuento de parametros (~4B) figura como no verificado en el repositorio; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de el.
- El modelo esta especializado en el dominio narrativo (novela, manga, anime) y su DSL propietario; no hay evidencia de rendimiento en tareas generales de codigo, matematicas o razonamiento abierto.
- La evaluacion de sesgos no esta documentada en la informacion disponible; al tratarse de un ajuste sobre Qwen3.5-4B hereda los sesgos del modelo base, no cuantificados aqui.
- Riesgo de alucinacion: la model card reporta 0 identificadores alucinados en la evaluacion de GRPO sobre indices `@Cxx`, pero no se aportan datos independientes fuera de ese conjunto de evaluacion.
- El idioma de salida de las tareas multimodales de manga y anime se fuerza a chino puro; un uso en castellano requeriria validacion adicional.
- La ruta optimizada de inferencia (MLX 4-bit + MTP) es exclusiva de Apple Silicon; en CUDA/Linux solo se documenta la carga BF16 con `transformers`.
- La licencia Apache 2.0 permite uso comercial, pero las cabezas auxiliares y el drafter MTP se distribuyen en el mismo repositorio sin documentacion de licencia separada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ImLinze/Clotho-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Referencia de layout citada: https://huggingface.co/ModaLeap/Canto-0.6B
