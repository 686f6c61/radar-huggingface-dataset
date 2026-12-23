# BobClawblaw/Qwen4-35B-A3B-FITQ2-3bpw-iOS

## Resumen

Qwen4-35B-A3B-FITQ2-3bpw-iOS es un checkpoint multimodal cuantizado de Qwen4-35B-A3B (modelo MoE de Qwen) repackado por BobClawblaw para ejecución 100 % offline en dispositivos Apple Silicon móviles (iPhone 17 Pro / Pro Max con 12 GB de RAM e iPad Pro M5 con 16 GB). El pack utiliza el formato de cuantización FITQ 2.0 en precisión mixta a ~3,0 bits por peso (bpw), con pesos densos y cabeza de salida en `fq6`, expertos enrutados en `fq2..fq4` y torre de visión Qwen-VL de 27 capas en BF16.

El modelo resuelve el problema de desplegar un MoE multimodal de ~25,3 mil millones de parámetros en memoria unificada de móvil mediante streaming de pesos desde disco (`pread()` sin VA), caché LRU de expertos en GPU y cuantización agresiva de la tabla Per-Layer Embedding (PLE) a FP8 E4M3 escalado. Es relevante porque demuestra inferencia multimodal local con tool calling, salidas estructuradas y modo de razonamiento en un iPhone o iPad sin conexión, con velocidades de decodificación en torno a 50 tok/s en M5 Ultra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4 MoE + torre de visión Qwen-VL de 27 bloques) |
| Parametros totales | 25.250.962.471 (~25,3 B según metadatos del Hub) |
| Parametros activos | ~3 B (denominación A3B; no se detalla el desglose exacto en la información disponible) |
| Longitud de contexto | No disponible de forma explícita; se han validado prefills de hasta 35,0K tokens |
| Tipos de cuantizacion | FITQ 2.0 precisión mixta: `fq6` (densos/cabeza), `fq2..fq4` (expertos, 3,00 bpw), FP8 E4M3 escalado (PLE), BF16 (embeddings y visión) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (24 archivos en 11 shards, 34,38 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal con 40 capas y 256 expertos por capa (40L x 256E), con expertos enrutados cuantizados en precisión mixta `fq2..fq4` a 3,00 bpw. Los pesos densos, `lm_head`, normas y routers se mantienen en `fq6` o BF16/F32 para preservar precisión en las proyecciones críticas. La tabla Per-Layer Embedding (PLE, 128 tensores) se ha cuantizado a FP8 E4M3 escalado (amax = 2,296875, escala = 5,12695312e-03) y se accede por `pread()` sin asignación de espacio virtual. Se eliminaron 31 tensores MTP no utilizados. La torre de visión Qwen-VL (27 bloques, BF16) se conserva íntegra y se ejecuta con streaming por bloques sobre Metal ViT con 3D M-RoPE.

No se dispone en la información proporcionada de datos sobre el entrenamiento original del modelo base Qwen/Qwen4-35B-A3B (número de tokens, composición del dataset, RLHF/DPO). El repack incluye innovaciones de despliegue: caché LRU de expertos en GPU (0,9–2,3+ GiB), `mmap` de 32 MiB con `bufferNoCopy`, `pread()` paralelo vía GCD y tamaño automático ajustado al límite de Jetsam de iOS/iPadOS.

## Capacidades

- Generación de texto y razonamiento en modo thinking on/off (etiquetas think), con 0 fugas verificadas en las trazas de evaluación.
- Capacidad multimodal de imagen a texto (pipeline `image-text-to-text`) con torre de visión integrada.
- Soporte de tool calling / function calling (5/5 casos verificados).
- Salidas estructuradas mediante XGrammar (18/18 esquemas y regex verificados).
- Bucles agénticos multi-paso (prueba agentic-hermes PASS con 7 respuestas y 4/4 módulos leídos).
- Razonamiento matemático (GSM8K 98,0 %) y conocimiento general (MMLU 89,5 %).
- Muestreo determinista con semilla (9/9 repeticiones bit a bit idénticas).
- Multilingüe limitado a inglés y chino.
- Ejecución 100 % offline en iPhone e iPad con Apple Silicon y Metal 4.

## Casos de uso

- Asistente personal offline en iPhone/iPad: el modelo gestiona conversaciones multi-turno con caché de prompt (TTFT de 0,138 s con 5.633/5.649 tokens cacheados) sin conexión a red, gracias al streaming de pesos desde disco y la caché LRU de expertos.
- Análisis de imágenes en dispositivo: la torre de visión Qwen-VL en BF16 permite describir, clasificar o extraer información de fotos tomadas con el móvil (6/6 verificados en la comprobación de visión) sin enviar datos a la nube.
- Automatización de herramientas y agentes locales: el soporte de tool calling (5/5) y bucles agénticos (agentic-hermes PASS) permite orquestar acciones en apps del dispositivo mediante function calling.
- Generación de JSON y salidas estructuradas: XGrammar (18/18) habilita extracción de datos, formularios y respuestas con esquema fijo en aplicaciones móviles.
- Resolución de problemas matemáticos y lógicos: GSM8K 98,0 % y 10/10 en lógica con y sin thinking permiten usarlo como tutor o calculadora razonada en el dispositivo.
- Asistente de código en movilidad: el bucle agéntico de codificación (7 respuestas, 4/4 módulos leídos, 91,0 % de caché caliente) permite revisar y editar fragmentos de código en iPad.
- Procesamiento de documentos largos: el prefill de contexto largo (214,1 tok/s a 4,4K y 92,2 tok/s a 35,0K) permite resumir o consultar documentos extensos localmente.

## Benchmarks y rendimiento

Evaluación `recipe-harness` en TensorFold 4aabbc13d3 sobre Apple M5 Ultra:

| Prueba | Resultado | Notas |
|---|---|---|
| Lógica 10 preguntas (thinking off) | 10/10 (100,0 %) | 47,2 tok/s, 0 truncados |
| Lógica 10 preguntas (thinking on) | 10/10 (100,0 %) | 51,8 tok/s, 0 fugas |
| GSM8K (thinking off) | 49/50 (98,0 %) | 58,4 tok/s |
| MMLU (thinking off, 57 materias x 1) | 51/57 (89,5 %) | 48,0 tok/s |
| Visión integrada | 6/6 (100,0 %) | 29,4 tok/s |
| Salidas estructuradas (XGrammar) | 18/18 (100 %) | 18 esquemas/regex |
| Tool calling | 5/5 (100 %) | — |
| Muestreo con semilla | 9/9 (100 %) | Repeticiones bit a bit |
| Agentic Hermes | PASS | 7 respuestas, 4/4 módulos, pico 23.670 tok |
| Decodificación (Ruler) | 50,2–52,7 tok/s | TTFT 0,19–0,34 s |
| Prefill contexto largo | 214,1 tok/s (4,4K); 92,2 tok/s (35,0K) | — |

Paridad de streaming con caché LRU de 2 GiB: 33,43 tok/s decodificación y 172,51 tok/s prefill, 32/32 tokens bit a bit idénticos frente al modo residente completo (53,31 tok/s decodificación / 255,58 tok/s prefill).

## Requisitos de hardware

- VRAM/RAM: el pack completo ocupa 34,38 GiB en disco; en GPU residen 1,34 GiB (densos + cabeza) más la caché LRU de expertos autoajustada (0,9–2,3+ GiB). Diseñado para iPhone 17 Pro / Pro Max (12 GB) e iPad Pro M5 (16 GB).
- GPU recomendadas: Apple M5 Ultra para evaluación; Apple Silicon móvil (A-series/M-series con Metal 4) para despliegue.
- No cabe en GPU consumer de escritorio con 24 GB en modo residente completo; el streaming de pesos desde disco permite ejecutarlo con memoria unificada reducida.
- Opciones de despliegue: `cantkow/tensorfold-qwen4-ios` v0.4.0 y `cantkow/TensorFold` (rama `feat/qwen4-ios-fitq2`), con descarga integrada desde la pestaña Models de la app.
- Latencia y throughput: 50,2–52,7 tok/s decodificación en M5 Ultra; TTFT de 0,14–0,34 s; prefill de 214,1 tok/s a 4,4K y 92,2 tok/s a 35,0K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ2-3bpw-iOS (este) | ~25,3 B totales / ~3 B activos | No disponible (validado hasta 35K) | GSM8K 98,0 %, MMLU 89,5 % | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS | No disponible | No disponible | No disponible | No disponible | Hugging Face (31,66 GiB, Metal 4 NAX) |
| Qwen4-35B-A3B-Abliterated-v1-EXL3-2bpw-iOS | No disponible | No disponible | No disponible | No disponible | Hugging Face (29,79 GiB, pack más pequeño) |
| Qwen4-35B-A3B-FITQ2-3bpw-mixed (base del repack) | ~25,3 B | No disponible | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se declara soporte de español.
- Riesgo de alucinación inherente a modelos de ~3 B activos, aunque no se han publicado tasas específicas.
- La cuantización a 3,00 bpw en expertos y FP8 en PLE puede degradar tareas sensibles a precisión; los benchmarks se han medido en M5 Ultra, no en iPhone/iPad.
- El tamaño del pack (34,38 GiB) excede la RAM de los dispositivos objetivo; requiere streaming desde disco y gestión de caché LRU, con posible impacto en latencia y en el límite de Jetsam de iOS.
- Dependencia de la app y librería `tensorfold-qwen4-ios` y de Metal 4; no hay soporte documentado para vLLM, llama.cpp u Ollama.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las dependencias de despliegue deben verificarse por separado.
- Sin datos publicados del entrenamiento original ni de sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-FITQ2-3bpw-iOS
- Modelo base del repack: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-FITQ2-3bpw-mixed
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- App iOS/iPadOS: https://github.com/cantkow/tensorfold-qwen4-ios
- Mirror de la receta: https://recipes.c21r.com/recipe/tensorfold-qwen4-ios/
- TensorFold (rama feat/qwen4-ios-fitq2): https://github.com/cantkow/TensorFold/tree/feat/qwen4-ios-fitq2
- Dossier de evaluación: https://recipes.c21r.com/target/qwen4-35b-fitq2-3bpw-ios-m5/20261222-200440-quick/
- Trazas de lógica: https://recipes.c21r.com/logic/qwen4-35b-fitq2-3bpw-ios-m5/
- Pack hermano EXL3 2,5 bpw: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS
- Pack hermano EXL3 2 bpw: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-Abliterated-v1-EXL3-2bpw-iOS
