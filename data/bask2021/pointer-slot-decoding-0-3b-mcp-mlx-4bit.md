# Bask2021/pointer-slot-decoding-0.3b-mcp-mlx-4bit

## Resumen

Pointer-Slot Decoding (PSD) es una arquitectura de decodificacion por punteros y ranuras (pointer-slot) para espacios de accion discretos, empaquetada aqui como checkpoint de referencia de 0,3B para llamadas a herramientas y servidores MCP (Model Context Protocol) en formato Apple MLX de 4 bits. El paquete lo publica el usuario Bask2021 sobre el checkpoint `yes999zc/pointer-slot-decoding-0.3b-mcp`, construido a su vez sobre el backbone Qwen3 de `taobao-mnn/MNN-Pocket-0.3B` (licencia Apache-2.0).

La propuesta tecnica combina un backbone causal 1D estandar con dos cabezas externas en FP32 (1,95 MiB / 2,04 MB, 509.984 parametros) que mapean la salida del modelo a punteros sobre un catalogo de herramientas y a una ranura de accion. Esto permite enrutamiento en una etapa (Stage-1) con salida temprana de 0 tokens y ejecucion estructurada, sin generar la llamada a la herramienta token a token.

Es relevante ahora por dos motivos: reduce el backbone a 169,15 MiB en pesos empaquetados (4,502 bits efectivos por peso, 3,55 veces menos que el BF16 de 578 MiB) para inferencia en Apple Silicon con Metal y sin PyTorch, y ejemplifica un patron de despliegue edge para tool calling bajo MCP. Conviene leerlo como una referencia metodologica y no como un enrutador conversacional listo para produccion: se entreno con 2.400 consultas sinteticas en ingles con plantillas fijas y su rendimiento fuera de distribucion sobre BFCL v3 live es bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal 1D (backbone Qwen3) con cabezas externas FP32 de puntero y ranura (Pointer-Slot Decoding) |
| Parametros totales | 0,3B en el backbone (el recuento de parametros del repo figura sin verificar); cabezas duales: 509.984 parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Packed 4-bit MLX (`bits=4`, `group_size=64`, `mode="affine"`), 4,502 bits efectivos por peso; W4A16 con calibracion PTQ-floor; cabezas externas en FP32 sin cuantizar |
| Idiomas soportados | Ingles y chino declarados en el repo; el entrenamiento del checkpoint MCP es solo en ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (`model.safetensors` 162,60 MiB / 170,50 MB y `dual_heads.safetensors` 1,95 MiB / 2,04 MB) |

Otros datos verificables del paquete: 197 tensores `uint32` empaquetados, con `embed_tokens` atado; tamano total del repo 0,2 GB; libreria `mlx`; pipeline `text-generation`; 71 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

PSD es una arquitectura de KV unico y agnostica de dominio: un backbone causal estandar (en este checkpoint, Qwen3 de 0,3B) se empareja con un puntero externo y una cabeza en cascada de 2,04 MB en FP32 para espacios de accion discretos. El puntero indexa exclusivamente sobre el catalogo de herramientas suministrado, de modo que la salida nunca puede inventar un nombre de herramienta fuera del catalogo. La cabeza de ranura decide si se ejecuta la accion (early exit de 0 tokens) o se abstiene. Las cabezas se mantienen en FP32 porque la calibracion W4A16 y la politica de seleccion se ajustan sobre validacion y se documentan en `heads_meta.json`.

El entrenamiento del checkpoint MCP se realizo sobre 2.400 consultas sinteticas en ingles con plantillas, con 3 plantillas fijas de tipo `server + op + k=v` por particion, sin corpus de chino, sin conversacion abierta y con argumentos primitivos planos. La adaptacion de dominio prevista por el autor es la receta Stage 3A/3B: LoRA de un solo adaptador con `r=32` y `alpha=64` sobre `q/k/v/o/gate/up/down`, junto con las dos cabezas FP32 de Stage-1 sin congelar, entrenando con datos del dominio vertical, borrado contrafactual y barajado dinamico del catalogo. Si se aplica el QAT W4A16 de Stage 3C, las cabezas de Stage-1 deben permanecer descongeladas: en el ablation A3 sobre A100, congelarlas cuesta 9,83 puntos porcentuales frente al QAT completo. Entrenar solo las cabezas con el backbone congelado sirve para sondas rapidas, no para cambio de idioma ni de registro conversacional.

## Capacidades

- Generacion de texto con backbone Qwen3 de 0,3B, aunque el punto de entrada previsto es el enrutamiento a herramientas, no la generacion libre.
- Tool calling estructurado sobre un catalogo MCP de K=32 operaciones, con puntero a `server + op` y argumentos en ranuras.
- Ejecucion de una sola herramienta y ejecucion paralela de dos herramientas.
- Abstencion contrafactual con salida temprana de 0 tokens: la cabeza de ranura puede rechazar la ejecucion antes de generar texto.
- Razonamiento en varios pasos: no disponible de forma nativa; el alcance documentado es el enrutamiento de una llamada.
- Soporte de agentes: limitado al bucle de seleccion de herramienta; el control de politicas y permisos queda fuera del modelo.
- Capacidades multilingues: solo ingles en el entrenamiento del checkpoint MCP; el chino figura como idioma declarado en el repo pero no esta cubierto por los datos de entrenamiento.
- Capacidad especial: decodificacion por punteros que garantiza 0,00% de alucinacion fuera de catalogo por construccion.

## Casos de uso

- Enrutamiento de llamadas MCP en un asistente local de Apple Silicon: usar `demo_mlx_4bit.py` o `MLXPSDPredictor` para mapear la peticion a una operacion del catalogo K=32 y ejecutarla sin generacion autoregresiva, lo que reduce la latencia en comparacion con un LLM que emite JSON.
- Automatizacion de infraestructura en nube con operaciones tipo `gcs -> presign url`: el ejemplo del propio autor muestra seleccion de operacion y extraccion de argumentos `bucket` y `key` del texto de la consulta, con ejecucion paralela cuando la peticion requiere dos herramientas.
- Control de domotica: el benchmark #1 del autor, con datos de domotica y la receta LoRA Stage 3A/3B, alcanza 98,33% y 98,4% con el backbone en MLX 4-bit, lo que lo hace viable para comandos de dispositivos en un hub local.
- Control de interfaz grafica de escritorio y automatizacion de acciones discretas: la arquitectura declara soporte para espacios de accion de mandos GUI, con la advertencia de que hay que reentrenar sobre el dominio.
- Prototipado de agentes edge sin dependencia de PyTorch: el paquete se ejecuta en Metal con `mlx`, `mlx-lm`, `safetensors` y `numpy`, util para demos offline en un portatil y para validar la metodologia antes de portarla a otro backend.
- Filtro de seguridad previo a la ejecucion: la abstenccion por ranura y la garantia de 0,00% de nombres fuera de catalogo permiten descartar peticiones no cubiertas antes de invocar herramientas, siempre accompagnado de una capa externa de politicas.

## Benchmarks y rendimiento

Los datos disponibles se refieren a evaluaciones del autor, no a una bateria estandar de LLM. La comprobacion fuera de distribucion (sin reentrenamiento) sobre BFCL v3 live (`n=2.190`, `mean K=2,93`, `TEST n=1.122`) se resume asi:

| Metrica | Valor |
|---|---|
| Cobertura de ejecucion por defecto | 0,6% |
| AUROC de puntuacion unica | 0,32-0,54 |
| Cobertura con `p_exec@FPR<=5%` | 3,7% (riesgo de error 51,2%) |
| AURC | 0,57-0,62 (aceptar todo: 0,61) |
| Top-1 del puntero sin puerta | 66,3% (aleatorio: 42,1%) |
| Benchmark #1, domotica, 4-bit MLX tras adaptacion | 98,33% / 98,4% |
| Alucinacion fuera de catalogo | 0,00% por construccion |
| Ablation A3, cabezas congeladas en QAT (A100) | -9,83 pp frente a QAT completo |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Entorno: Apple Silicon (M1, M2, M3, M4) con GPU Metal, Python 3.11+; no requiere PyTorch ni instalacion del repositorio.
- VRAM/unified memory: los pesos suman aproximadamente 0,2 GB (170,50 MB de backbone empaquetado mas 2,04 MB de cabezas FP32), por lo que cabe en cualquier Mac Apple Silicon; no se publica uso de memoria en ejecucion ni tamano de cache KV.
- GPU recomendadas: Apple Silicon integrado; no se documentan requisitos para CUDA y los datos de A100 solo aparecen en el ablation de entrenamiento QAT.
- Cabe en GPU de consumo: en Apple Silicon si; en GPU NVIDIA no hay ruta de despliegue documentada para este paquete MLX.
- Opciones de despliegue: `demo_mlx_4bit.py` incluido en el repo, o `MLXPSDPredictor` del repositorio `yes999zc/pointer-slot-decoding`. Los runners genericos (`mlx_lm.generate`, Ollama, LM Studio) no cargan `dual_heads.safetensors`, por lo que no producen el comportamiento de enrutamiento y abstenccion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor menciona un "warm bench" dentro del script de demo, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PSD 0,3B MCP (este paquete) | 0,3B backbone + 509.984 de cabezas | no disponible | Pointer-slot + MCP, MLX 4-bit | Apache-2.0 | Hugging Face y ModelScope |
| `Bask2021/pointer-slot-decoding-0.3b-mcp` | 0,3B | no disponible | Checkpoint PSD original (psd_w4a16 PTQ-floor) | no disponible | Hugging Face |
| `yes999zc/pointer-slot-decoding-0.3b-mcp` | 0,3B | no disponible | Modelo base PSD | no disponible | Hugging Face |
| `taobao-mnn/MNN-Pocket-0.3B` | 0,3B | no disponible | Backbone Qwen3 de proposito general | Apache-2.0 | Hugging Face |

No se proporcionan modelos comparables de tool calling de tamano equivalente con cifras publicadas en la informacion disponible; la comparacion se limita a las variantes de la propia familia PSD y al backbone Qwen3.

## Limitaciones y advertencias

- No es un enrutador conversacional zero-shot: fuera de distribucion sobre BFCL v3 live, la cobertura por defecto cae al 0,6% y la recalibracion de umbrales no recupera una precision usable (3,7% de cobertura con 51,2% de riesgo de error).
- Sesgo de dominio e idioma: entrenado con 2.400 consultas sinteticas en ingles, 3 plantillas fijas por particion y argumentos primitivos planos; sin datos de chino ni de habla natural, pese a figurar el chino como idioma declarado en el repo.
- Riesgo de alucinacion de argumentos, no de nombres de herramienta: la garantia del 0,00% fuera de catalogo se debe al indice de punteros y no cubre valores de argumentos erróneos.
- Seguridad: la restriccion de catalogo no impide ejecutar acciones peligrosas internas al catalogo; las comprobaciones de acciones destructivas, rutas y permisos deben aplicarse en una capa externa de politicas.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y conservacion de avisos; implica tambien obligaciones estandar de la licencia (estado de cambios, clausulas de patentes) sobre el modelo y sus derivados.
- Caveat de despliegue: los runners genericos ignoran `dual_heads.safetensors`; usarlos por defecto elimina el enrutamiento por puntero y la abstenccion y deja un modelo de 0,3B sin su comportamiento caracteristico.
- Adaptacion obligatoria: para uso real en un dominio vertical hay que aplicar la receta LoRA Stage 3A/3B con las cabezas descongeladas; congelarlas y entrenar solo las cabezas sirve unicamente para sondas.
- No se documenta longitud de contexto, formato de chat soportado ni tamano de cache KV, datos necesarios para dimensionar despliegues multi-turno.

## Enlaces

- Repositorio Hugging Face de este paquete: https://huggingface.co/Bask2021/pointer-slot-decoding-0.3b-mcp-mlx-4bit
- Checkpoint base PSD: https://huggingface.co/Bask2021/pointer-slot-decoding-0.3b-mcp
- Modelo original de la familia: https://huggingface.co/yes999zc/pointer-slot-decoding-0.3b-mcp
- Backbone Qwen3 0,3B: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
- Codigo y predictor `MLXPSDPredictor`: https://github.com/yes999zc/pointer-slot-decoding
- Espejo en ModelScope: `CONG_ZHANG/pointer-slot-decoding-0.3b-mcp-mlx-4bit`
- Script de demo incluido en el repo: `demo_mlx_4bit.py`
