# Kawlyn/mellum2.1-12b-a2.5b-thinking-mxfp4-mtp-loom

## Resumen

Mellum2.1-12B-A2.5B-Thinking-MTP-MXFP4_MOE es un paquete de despliegue para AMD Loom (`hrx-loom v0.3.0`) que empaqueta el modelo JetBrains Mellum2.1-12B-A2.5B-Thinking en formato GGUF cuantizado a MXFP4, con decodificación especulativa por Multi-Token Prediction (MTP). Lo publica el usuario Kawlyn y no contiene pesos propios: el GGUF (7,27 GB) se descarga del repositorio base de JetBrains fijado a la revisión `42f68c5f53975b7b88bd6dca61161ae88dc3c149`.

El modelo es un Mixture-of-Experts de 64 expertos (8 activos) orientado a código y razonamiento, con modo de pensamiento conmutable (`thinking=toggle`, activado por defecto). Incorpora atención de ventana deslizante 3:1 (SWA), escalado de contexto mediante YaRN y MTP con profundidad `d=3`. El paquete está ajustado específicamente para la AMD Radeon RX 9070 XT (`gfx1201`, RDNA4, 16 GB de VRAM) con el preset `chat-16gb` (`ctx=65536`, `rows=4`, `prefill=1024`, `depth=3`).

Su relevancia radica en que ofrece una ruta de inferencia nativa para GPU AMD de consumo con aceleración por MTP y kernels MXFP4, algo poco habitual frente al ecosistema centrado en CUDA. Según las mediciones del autor, en la RX 9070 XT logra 207,1 tok/s de decodificación en tareas de código frente a 139,2 tok/s de `llama.cpp` ROCm `b12973` sin MTP, con arranque en frío de 2,47 s.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (64 expertos, 8 activos) con atención de ventana deslizante 3:1 (SWA), YaRN y Multi-Token Prediction (MTP, `d=3`) |
| Parámetros totales | 12B (según el nombre del modelo) |
| Parámetros activos | 2,5B (según el nombre del modelo) |
| Longitud de contexto | 65.536 tokens en el preset `chat-16gb` |
| Tipos de cuantización | MXFP4 (pesos cuantizados en MXFP4; GGUF de 7,27 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Mellum2.1-12B-A2.5B-Thinking-MTP-MXFP4_MOE.gguf`, 7,27 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts con 64 expertos y 8 activos por token, lo que da un modelo de 12B de parámetros totales con unos 2,5B activos por paso de cómputo. Sobre esa base se añaden tres mecanismos: atención de ventana deslizante en proporción 3:1 (tres capas de ventana por cada capa de atención global, según la nomenclatura habitual de SWA 3:1), extensión de contexto global con YaRN y NextN Multi-Token Prediction con profundidad `d=3` para decodificación especulativa, que se traduce en mayor throughput de generación.

El paquete incluye kernels nativos para MXFP4/MXFP4 en la capa MoE, MTP y SWA, verificados con 90/90 pruebas de kernels en GPU (57/59 kernels lanzados cubiertos). La cuantización MXFP4 reduce el tamaño del archivo a 7,27 GB. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en la información proporcionada. Los datos de entrenamiento del modelo original corresponden a la ficha de JetBrains, no a este paquete de despliegue.

## Capacidades

- Generación de texto orientada a código y razonamiento (etiquetas `coding` y `reasoning` en el repositorio).
- Modo de pensamiento conmutable mediante plantilla de chat: activado por defecto; se desactiva pasando `"chat_template_kwargs": {"enable_thinking": false}` para respuestas directas.
- Decodificación especulativa MTP (`d=3`) que acelera la generación de forma nativa en el runtime Loom.
- Tool calling estilo Hermes, verificado de extremo a extremo en Lemonade Server.
- Contexto largo de hasta 65.536 tokens con el escalado YaRN configurado en el preset.
- Inferencia nativa sobre GPU AMD RDNA4 (RX 9070 XT, `gfx1201`) mediante `loom-serve` y Lemonade Server.
- No se han documentado capacidades de visión, audio ni soporte multilingüe en la información disponible.

## Casos de uso

- Asistente de programación integrado en el IDE: con 2,5B parámetros activos y ~207 tok/s de decodificación en código sobre una RX 9070 XT, el modelo permite completado y explicación de código en tiempo real sin depender de API en la nube.
- Revisión de código en pipelines de CI/CD: el tool calling Hermes validado en Lemonade Server permite conectar el modelo a herramientas de compilación, pruebas o análisis estático y encadenar varios pasos de diagnóstico.
- Razonamiento con modo de pensamiento activado para depuración compleja: la plantilla de chat permite activar el razonamiento extendido en tareas difíciles y desactivarlo para consultas simples, ajustando coste y latencia por petición.
- Análisis de repositorios completos: el contexto de 65.536 tokens permite cargar varios ficheros fuente junto con documentación y analizarlos en una sola pasada con el prefill de 9.000–11.600 tok/s medido.
- Agentes autónomos con múltiples pasos: el MTP acelera la generación de llamadas a herramientas consecutivas, y el servidor `loom-serve` expone una API local en `127.0.0.1:8080` fácil de integrar en un bucle de agente.
- Despliegue local en estación de trabajo con GPU AMD: usuarios con una RX 9070 XT pueden ejecutar un MoE de 12B a 16 bits de cuantización efectiva en 16 GB de VRAM (7,27 GB de pesos), con arranque en frío de 2,47 s, evitando GPUs NVIDIA.
- Evaluación comparativa de runtimes: el repositorio incluye el preset y las configuraciones para reproducir la comparativa de Loom frente a `llama.cpp` ROCm en varias cargas (short, essay, code, 1k_pp, 2k_dec, 8k_pp, 8k_dec).

## Benchmarks y rendimiento

Mediciones del autor en AMD Radeon RX 9070 XT (`gfx1201`, 16 GB VRAM), preset `chat-16gb` (`ctx=65536`, `rows=4`, `prefill=1024`, `depth=3`), con Loom MTP `d=3` frente a `llama.cpp` ROCm `b12973` sin MTP y con el modo thinking desactivado. Arranque en frío: 2,47 s frente a 3,70 s (1,50× más rápido).

| Caso | TTFT Loom (ms) | TTFT llama.cpp (ms) | Decode Loom (tok/s) | Decode llama.cpp (tok/s) | Prefill Loom (tok/s) | Prefill llama.cpp (tok/s) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `short` | 49,0 | 47,6 | 92,5 | 82,3 | 530,7 | 546,4 |
| `essay` | 25,3 | 49,9 | 185,3 | 125,8 | 1343,7 | 681,7 |
| `code` | 24,1 | 45,6 | 207,1 | 139,2 | 1661,5 | 877,1 |
| `1k_pp` | 114,4 | 182,1 | 165,7 | 134,1 | 8975,8 | 5638,8 |
| `2k_dec` | 203,7 | 365,1 | 154,1 | 134,6 | 10019,5 | 5589,6 |
| `8k_pp` | 787,5 | 1104,9 | 191,8 | 127,7 | 10193,5 | 7265,0 |
| `8k_dec` | 694,8 | 1118,5 | 174,8 | 129,5 | 11571,3 | 7187,9 |

Resumen del autor: 207,1 tok/s en decodificación de código (+48,8 %) y 185,3 tok/s en redacción (+47,3 %); prefill de 9.000 a 11.600 tok/s (1,40×–1,79×). En el caso `short`, Loom es ligeramente peor en TTFT (49,0 frente a 47,6 ms) y en prefill (530,7 frente a 546,4 tok/s). 90/90 pruebas de kernels GPU superadas.

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el preset `chat-16gb` está pensado para 16 GB y el lanzamiento reserva `--memory_bytes=15000000000` (15 GB).
- Pesos: GGUF MXFP4 de 7,27 GB.
- GPU objetivo: AMD Radeon RX 9070 XT (`gfx1201`, RDNA4), 16 GB de VRAM. Es la única GPU con mediciones publicadas.
- No hay datos sobre otras GPU AMD, NVIDIA ni ejecución en CPU.
- Despliegue: `loom-serve` (binario standalone de hrx-loom v0.3.0) o Lemonade Server mediante `lemonade pull Kawlyn/mellum2.1-12b-a2.5b-thinking-mxfp4-mtp-loom`. No se documenta compatibilidad con vLLM, TGI, Ollama ni `llama.cpp` para este paquete concreto; `llama.cpp` ROCm solo aparece como referencia de comparación.
- Configuración recomendada: `--device='amdgpu://?completion_spin_ns=4294967295'`, `--state_slab_bytes=4mib`, `--weight_slab_bytes=64mib`, `--workers=8`, escucha en `127.0.0.1:8080`.
- Throughput medido: decodificación de 92,5 a 207,1 tok/s según el caso; prefill de 530,7 a 11.571,3 tok/s; TTFT de 24,1 a 787,5 ms. Latencia por token equivalente: aproximadamente 4,8 a 10,8 ms por token en decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Mellum2.1-12B-A2.5B-Thinking MTP-MXFP4 en Loom) | 12B totales / 2,5B activos | 65.536 tokens | 207,1 tok/s decode en código sobre RX 9070 XT | Apache 2.0 | Paquete en Hugging Face; pesos en JetBrains |
| JetBrains/Mellum2.1-12B-A2.5B-Thinking-GGUF (base) | 12B totales / 2,5B activos | No disponible | No disponible en la información proporcionada | Apache 2.0 | GGUF en Hugging Face |
| `llama.cpp` ROCm `b12973` con el mismo GGUF (sin MTP) | 12B totales / 2,5B activos | 65.536 tokens (preset equivalente) | 139,2 tok/s decode en código, 3,70 s de carga en frío | Apache 2.0 | Ejecutable local |

No se dispone de datos de otros modelos de la misma categoría (MoE de ~2,5B activos orientados a código) en la información proporcionada.

## Limitaciones y advertencias

- El paquete no incluye pesos: si el repositorio base de JetBrains o la revisión fijada dejan de estar accesibles, el despliegue falla.
- Está ajustado y medido únicamente para la AMD RX 9070 XT (`gfx1201`); el rendimiento en otras GPU AMD o NVIDIA no está verificado y las referencias a `gfx1201`/RDNA4 sugieren kernels específicos de arquitectura.
- Los benchmarks publicados son del autor del paquete y comparan contra `llama.cpp` ROCm sin MTP con el modo thinking desactivado; no hay evaluación independiente ni resultados de calidad (MMLU, HumanEval, GSM8K).
- En el caso `short` Loom es ligeramente más lento que `llama.cpp` en TTFT y prefill, por lo que la ventaja no es universal.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas de error en la información disponible.
- El modo de pensamiento está activado por defecto, lo que incrementa el número de tokens generados y la latencia si no se desactiva explícitamente.
- No hay información sobre idiomas soportados, sesgos conocidos ni datos de entrenamiento en la información disponible.
- Licencia Apache 2.0 en el paquete y en el modelo base según las etiquetas, pero no se detallan términos adicionales del runtime hrx-loom v0.3.0.
- El modelo tiene 25 descargas y 0 likes: ecosistema muy pequeño, sin validación de la comunidad.
- La reserva de memoria de 15 GB en una GPU de 16 GB deja muy poco margen; otras aplicaciones gráficas o del sistema pueden provocar errores de memoria.
- La cuantización MXFP4 penaliza la precisión frente a formatos de mayor ancho de bits; no se han publicado mediciones de degradación.

## Enlaces

- Hugging Face (paquete Loom): https://huggingface.co/Kawlyn/mellum2.1-12b-a2.5b-thinking-mxfp4-mtp-loom
- Modelo base (GGUF de JetBrains): https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking-GGUF
- Repositorio del autor con scripts e informes: https://github.com/kawlyn/rx9070xt-loom-models
