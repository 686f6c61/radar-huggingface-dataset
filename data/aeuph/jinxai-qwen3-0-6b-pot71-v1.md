# AEUPH/jinxai-qwen3-0.6b-pot71-v1

## Resumen

El modelo `AEUPH/jinxai-qwen3-0.6b-pot71-v1` es un *checkpoint* cuantizado del modelo base `Qwen/Qwen3-0.6B`, publicado con el esquema de cuantización propietario jInXAI EISEN-NC7 en su variante PoT 7+1 (power-of-two, 7 bits + 1 escape de precisión). Lo publica el usuario AEUPH bajo licencia Apache-2.0, heredada del modelo base. El problema que ataca es la compresión de un LLM pequeño a baja precisión manteniendo pesos de salida (outliers) sin perder fidelidad: codifica cada fila de las capas lineales con 3 bits de media usando un libro de códigos de tipo `{0, ±s, ±2s, ±4s}` y un exponente int8 por fila, con un 2 % de valores escapados en FP16 sin redondear.

Con 0,6 B de parámetros y un tamaño de repositorio de 0,8 GB (frente a 1,4 GB del original en bruto), reduce el almacenamiento 1,87x y publica un ensamblador Python propio (`pot71_loader.py`). No requiere un runtime de cuantización estándar (llama.cpp, GPTQ, AWQ): se carga el tensor empaquetado con `unpack_pot71`. Es relevante porque propone una alternativa al estándar GGUF/AWQ para despliegues de bajo consumo en CPU, GPU de gama baja o entornos MCP; no obstante, es un experimento con un solo checkpoint publicado y métricas limitadas.

La relevancia actual es sobre todo metodológica: demuestra una cuantización de 3,26 bpw con retención 1,0 de super-pesos fuera de la distribución, algo poco habitual en esquemas por fila. Como comparación de referencia, su PPL medido salta de 77,35 a 126,89 sobre un corpus fijo de 6 textos (2 837 bytes), con un 59,1 % de coincidencia top-1 frente a FP16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), 28 capas, GQA, RoPE; pesos cuantizados con codebook PoT 7+1 |
| Parámetros totales | 0,6 B (modelo base Qwen3-0.6B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens según Qwen3-0.6B (no verificado en este checkpoint) |
| Tipos de cuantización | PoT 7+1 (power-of-two per-row, 3,321 bpw, int8 exponent per row, 2 % de escapes FP16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.pot71.safetensors`; decodificación mediante `pot71_loader.py`; `telemetry.json` con shapes |

## Arquitectura y entrenamiento

Arquitectura: transformer decoder-only derivada de `Qwen/Qwen3-0.6B`, con 28 capas, atención con query/key/value projection y MLP SwiGLU; el autor no documenta cambios estructurales, solo de cuantización. El cuantizador transforma 196 capas lineales (las matrices `q/k/v/o_proj` y `up/gate/down_proj`) con el esquema PoT 7+1: cada fila se representa con un exponente entero de 8 bits `e` y un código simbólico en `{0, ±s, ±2s, ±4s}` con `s = 2^e`, más un 2 % de valores seleccionados por magnitud absoluta `|w|` que se guardan como FP16 sin redondear. Las 115 tensores de frontera (embeddings, normalizaciones, `lm_head` y biases) se conservan sin cuantizar. La media de similitud coseno entre pesos originales y reconstruidos es 0,978986.

No se indica número de tokens de preentrenamiento ni composición del dataset: el preentrenamiento hereda de Qwen3-0.6B (dato no disponible en la ficha aportada). El proceso de cuantización usa round-to-nearest zero-shot, sin fine-tuning posterior, y el autor indica que el conjunto de pesos desplegado puede diferir ligeramente del usado en el benchmark de PPL porque la selección de escapes se basó en `|w|` en vez de `|w|·activation_L2`.

## Capacidades

- Generación de texto y conversación multiturno en estilo instruct (hereda el pipeline `text-generation` y la plantilla de Qwen3; la model card no aplica chat template en sus evaluaciones).
- Razonamiento y matemáticas básicas dentro de los límites de un modelo de 0,6 B.
- Generación de código simple, limitada por el tamaño del modelo.
- Etiquetas `think` heredadas de Qwen3 (modo de razonamiento), aunque el checkpoint no documenta activación específica.
- Soporte atribuido por tags: `mcp` (Model Context Protocol), aunque la implementación concreta no está descrita en la ficha.
- Etiquetas `eisen-nc7`, `power-of-two`, `quantization` que describen el método, no nuevas capacidades.
- No hay capacidad de visión, audio ni multimodal documentada.

## Casos de uso

- Despliegue en dispositivos de baja memoria: el checkpoint pesa 0,8 GB y se puede ejecutar en CPU con `pot71_loader.py` o en una GPU de 4-8 GB tras descomprimir; útil para prototipos de asistentes conversacionales en portátiles.
- Evaluación de esquemas de cuantización: investigadores que quieran reproducir comparativas de PPL, similitud coseno y retención de super-pesos frente a int8, NF4 o GGUF Q4.
- Integración en un gateway MCP: los tags y los enlaces `mcp.dubwarz.live` apuntan a un ecosistema de agentes conectados por MCP; el modelo actúa como motor de texto pequeño en una arquitectura cliente-servidor.
- Pruebas de código y comandos: generar snippets, scripts de shell o completar configuraciones pequeñas con `temperature=0.2`, aprovechando el contexto de 32 K del base.
- Chat de soporte con contexto corto en un entorno de pruebas: conversación multiturno con prompts acotados, donde el coste de inferencia es mínimo.
- Evaluación de re-cuantización de *workloads*: comparar esta variante PoT 7+1 frente a un GGUF Q3/Q4 equivalente en una aplicación de generación de texto para elegir el formato de despliegue.
- Formación docentes y auditorías de licencia: al ser Apache-2.0 y de pequeño tamaño, sirve como ejemplo didáctico de cuantización no estándar sin depender de un runtime propietario.

## Benchmarks y rendimiento

Solo hay datos de perplexity sobre un corpus fijo de 6 textos (2 837 bytes, 423 tokens, FP16, sin chat template, RTN zero-shot) medidos en una NVIDIA A16:

| Régimen | bpw | PPL | BPB | Top-1 vs FP16 | Top-5 vs FP16 | KL vs FP16 |
|---|---:|---:|---:|---:|---:|---:|
| FP16 baseline | 16,00 | 77,35 | 1,669 | 100,0 % | 100,0 % | 0,000 |
| PoT71_2pctEsc_3.26b | 3,26 | 126,89 | 1,859 | 59,1 % | 85,3 % | 0,772 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,8 GB con pesos empaquetados; ~1,2-1,5 GB tras descomprimir en FP16 junto con activaciones y KV cache.
- GPU recomendadas: NVIDIA A16 fue la usada para medir PPL; cabe en cualquier GPU con >= 4 GB de VRAM (T4, L4, GTX 1650 4 GB, RTX 3050 6 GB, RTX 3060).
- Cabe en GPUs de consumo: sí, en casi cualquier GPU con 4-6 GB; también en CPU con llama.cpp tras reconvertir el checkpoint (no hay soporte nativo de PoT 7+1 en llama.cpp).
- Opciones de despliegue: carga directa con `pot71_loader.py` y PyTorch; para vLLM, TGI u Ollama haría falta rellenar a un formato estándar (no disponible).
- Latencia y throughput: no se han publicado medidas de tokens/s en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión de pesos | Licencia | Formato de pesos |
|---|---|---|---|---|---|
| AEUPH/jinxai-qwen3-0.6b-pot71-v1 | 0,6 B | 32 768 (heredado) | 3,26 bpw (PoT 7+1) | Apache-2.0 | safetensors + unpacker propio |
| Qwen/Qwen3-0.6B (base) | 0,6 B | 32 768 | 16 bpw (BF16/FP16) | Apache-2.0 | safetensors |
| Qwen/Qwen3-0.6B-GGUF (Q4_K_M) | 0,6 B | 32 768 | ~4,5 bpw | Apache-2.0 | GGUF |
| Qwen/Qwen3-0.6B-AWQ | 0,6 B | 32 768 | 4 bpw (AWQ) | Apache-2.0 | safetensors |

El checkpoint PoT 7+1 pesa menos que el GGUF Q4_K_M (~0,45 GB frente a ~0,4-0,5 GB, en el mismo orden) pero exige un cargador propio por no estar soportado por los runtimes estándar. La fidelidad medida (top-1 59,1 %) es menor que la esperable de Q4_K_M en este tamaño, aunque las cifras no son directamente comparables porque el protocolo y el corpus son distintos.

## Limitaciones y advertencias

- El cargador `pot71_loader.py` es imprescindible: sin él, los tensores `.pot71_packed` no se interpretan.
- El benchmark de PPL se realizó con un corpus de solo 423 tokens y un selector de escapes distinto del usado al empaquetar; el autor avisa de que los pesos desplegados pueden diferir ligeramente de los medidos.
- No se documenta validación en idiomas distintos del inglés, ni resultados en MMLU, HumanEval o GSM8K.
- El formato no tiene integración con vLLM, TGI, llama.cpp ni Ollama; usarlo en producción requiere un plan de re-empaquetado.
- La cuantización de 3,26 bpw con la selección por `|w|` puede degradar más de lo esperado en capas sensibles como `lm_head`, que aquí se mantiene en FP16 y aporta buena parte del ahorro restante.
- Modelo base de 0,6 B: alucinaciones frecuentes en hechos, matemáticas complejas y conocimiento externo; no apto como sustituto general de modelos de varios miles de millones.
- Licencia Apache-2.0 permite uso comercial, pero conviene conservar el aviso de licencia y la autoría del esquema PoT 7+1 al redistribuir.
- Fecha de creación del repositorio: 2026-12-26; sin descargas ni likes registrados, por lo que el ecosistema de verificación aún es mínimo.

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-qwen3-0.6b-pot71-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Space de agentes: https://huggingface.co/spaces/AEUPH/jinxai-nc5-ue-pro-agent-studio
- Benchmarks GPU: https://mcp.dubwarz.live/benchmarks
- Gateway MCP 2.0: https://mcp.dubwarz.live/MCP
