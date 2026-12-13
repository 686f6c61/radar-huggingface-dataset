# BobClawblaw/DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-2.5bpw-dense6bpw-mul1

## Resumen

DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-2.5bpw-dense6bpw-mul1 es una cuantización EXL3 de tercera generación del modelo MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored, conocido como "Abyss 1", un fine-tune sin censura del modelo DeepSeek V4.1 Flash. El autor, BobClawblaw, ha aplicado una cuantización mixta basada en Hessianas completas en cascada para comprimir los 97.500 millones de parámetros del modelo original hasta un tamaño manejable en hardware Apple Silicon de gama alta.

La relevancia de esta ficha radica en su enfoque de despliegue: está dimensionada específicamente para ejecutarse con una ventana de contexto de 1.048.576 tokens en Macs con 256 GB de memoria unificada, utilizando el runtime TensorFold con soporte Metal 4 NAX. Emplea una estrategia de cuantización diferenciada por componente (2,5 bits por peso para los expertos MoE enrutados, 6,0 bpw para las proyecciones densas y 8,0 bpw para el LM head), lo que permite preservar la calidad en las partes críticas mientras se reduce drásticamente el peso de los expertos.

El modelo conserva componentes nativos como las capas de borrador DSpark (mtp.0..2), la torre de visión y las tablas Engram externas, lo que habilita capacidades multimodales y de decodificación especulativa. Con licencia MIT y un footprint activo de aproximadamente 197,5 GiB, se posiciona como una opción para investigadores que necesitan un modelo de razonamiento de gran contexto en estaciones de trabajo Apple, no en clústeres de GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos enrutados (384 expertos, top-6), capas de borrador DSpark (mtp.0..2), torre de visión y tablas Engram externas |
| Parámetros totales | 97.543.214.034 (≈97,5 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantización | EXL3 mixta: 2,5 bpw (expertos MoE enrutados), 6,0 bpw (proyecciones densas, shared_experts, engram.wkv), 8,0 bpw (lm_head) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3), tablas Engram en formato .bin empaquetado |
| Tamaño en disco | 188,3 GB (repo); 175,3 GiB footprint de pesos |
| Footprint activo | ≈197,5 GiB (167,3 GiB pesos + 5,4 GiB repack NAX + 15,8 GiB buffers KV + 8,0 GiB drafter DSpark) |
| Modelo base | MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored |
| Runtime de despliegue | TensorFold `dsv41_metal` (Metal 4 NAX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con 384 expertos enrutados y activación top-6, complementado por expertos compartidos (shared_experts) y proyecciones de atención densas. El modelo incorpora tres capas de borrador DSpark (mtp.0, mtp.1, mtp.2) en FP8/FP4 que actúan como cabezas de decodificación especulativa, y una torre de visión nativa que habilita entrada multimodal. Las tablas Engram externas, empaquetadas en `engram-l1-r0of1.bin` y `engram-l14-r0of1.bin`, se referencian mediante la variable de entorno `TF_DSV41_ENGRAM_DIR` y aportan memoria de conocimiento adicional fuera de los pesos principales.

El proceso de cuantización emplea Hessianas completas en cascada calibradas sobre 256 muestras mixtas de prosa, código, matemáticas y razonamiento. La estrategia `mul1` asigna precisiones diferenciadas: los expertos MoE enrutados se comprimen a 2,5 bpw (halves=5, mul1_5), las proyecciones densas a 6,0 bpw (halves=12, mul1_12) y el LM head a 8,0 bpw (halves=16, mul1_16). Se preservan sin modificar los componentes nativos críticos: las capas DSpark, la torre de visión y el mapa de tokens Engram. El modelo base es un fine-tune sin censura del DeepSeek V4.1 Flash, por lo que hereda el entrenamiento original de DeepSeek más el ajuste de MoonMath-ai; no se dispone de detalles sobre el número de tokens de entrenamiento ni la composición del dataset del fine-tune.

## Capacidades

- Generación de texto en prosa, código, JSON y razonamiento de cadena de pensamiento (thinking mode), con modo thinking activable y verificado sin fugas en las pruebas del autor.
- Razonamiento lógico verificable: las pruebas `logic-off` y `logic-thinking` superan 10/10 en el harness de calificación.
- Capacidades agénticas: soporte de tool calling y function calling, con módulos agentic-hermes que pasan 4/4 módulos sin lecturas repetidas.
- Capacidades de visión: la torre de visión nativa se conserva, con pruebas `vision` que pasan 6/6 a 37,2 tok/s.
- Generación de código ensamblador y código especializado: prueba `asm` pasa 4/4 a 92,3 tok/s.
- Decodificación especulativa mediante las capas DSpark, con aceleración medida de 2,00× (90,2 tok/s con drafter frente a 45,0 tok/s sin él).
- Contexto largo de hasta 1M tokens con caché de prefijo (99,8% de acierto en pruebas multi-turno).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo sin censura heredado del fine-tune base, orientado a usos sin restricciones de contenido.

## Casos de uso

- Análisis de repositorios completos de código: con 1M tokens de contexto, el modelo puede ingerir un proyecto entero (múltiples ficheros, tests y documentación) y responder preguntas de arquitectura o generar parches coherentes sin fragmentar el contexto.
- Agentes autónomos de larga duración: el soporte de tool calling y la caché de prefijo del 99,8% permiten mantener sesiones agénticas multi-paso con historial extenso, reduciendo el coste de reprocesar el contexto en cada turno.
- Asistencia de razonamiento matemático y lógico: el modo thinking verificado sin fugas lo hace adecuado para tutoría o resolución de problemas paso a paso donde se requiere trazabilidad del razonamiento.
- Procesamiento de documentos extensos con visión: la torre de visión conservada permite extraer información de capturas, diagramas o páginas escaneadas combinadas con texto largo en un mismo contexto.
- Generación de código de bajo nivel: la prueba de ensamblador a 92,3 tok/s sugiere utilidad en tareas de ingeniería inversa, análisis de binarios o generación de código ensamblador para plataformas específicas.
- Investigación en seguridad y análisis de contenido sin restricciones: al ser un modelo sin censura, se emplea en entornos de investigación donde se necesita generar o analizar contenido que los modelos alineados rechazarían, siempre bajo supervisión.
- Despliegue en estaciones de trabajo Apple: investigadores con Macs de 256 GB pueden ejecutar un modelo de 97,5B con contexto de 1M de forma local, sin depender de clústeres de GPU, gracias al runtime TensorFold y Metal 4 NAX.
- Evaluación de cuantizaciones: sirve como referencia para estudiar el impacto de la cuantización mixta EXL3 en la calidad (ΔPPL +1,804%, KL 0,0934) frente al modelo nativo FP8/FP4.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| ΔPPL (FP64, 64K tokens vs nativo FP8+FP4) | +1,804% (7,414 vs 7,281) |
| KL divergence | 0,0934 (código: 0,0574) |
| Top-1 accuracy | 88,65% (código: 94,68%) |
| Top-5 accuracy | 99,18% |
| TTFT hello | 240 ms en frío / 57 ms hello / 4 ms en caliente (6/6 cacheado) / 186 ms thinking |
| logic-off | PASS 10/10 |
| logic-thinking | PASS 10/10 (0 fugas) |
| agentic-hermes | PASS 4/4 módulos, 0 lecturas repetidas, 88,7% caché de prefijo, 19,9 s |
| vision | PASS 6/6 (37,2 tok/s) |
| asm | PASS 4/4 (92,3 tok/s) |
| chain | PASS 4/4 |
| tools | PASS 1/1 |
| turns (caché de prefijo) | 99,8% de acierto (74 ms TTFT en caliente) |
| Prefill | 1.656 tok/s (4K) / 1.935 (8K) / 2.078 (16K) / 2.135 (32K) |
| Decodificación especulativa | 90,2 tok/s con drafter vs 45,0 tok/s sin él (2,00×) |
| bench_dsv41 (c=1) | 70,0 prosa / 110,5 código / 147,6 JSON / 78,6 code-thinking |
| bench_dsv41 (c=4) | 117,1 tok/s |
| bench_dsv41 (c=8) | 178,7 tok/s |

Todos los datos proceden de la model card del autor, medidos en Apple M5 Ultra con NAX v3, DSpark activado y contexto de 1M. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: ≈197,5 GiB activos (167,3 GiB pesos + 5,4 GiB repack NAX + 15,8 GiB buffers KV para 4 slots de 1M + 8,0 GiB drafter DSpark), con unos 58 GiB de margen en un Mac de 256 GB.
- Hardware objetivo: Apple Silicon de 256 GB de memoria unificada, específicamente validado en Apple M5 Ultra con Metal 4 NAX.
- No cabe en GPU de consumo convencional (RTX 4090 con 24 GB, RTX 5090 con 32 GB) ni en A100 de 80 GB; el footprint supera ampliamente la VRAM de cualquier GPU única.
- Opciones de despliegue: runtime propietario TensorFold `dsv41-metal-serve` (comando `tensorfold-dsv41 serve`), con variables de entorno `TF_EXPERIMENTAL=deepseek`, `TF_DSV41_ENGRAM_DIR`, `TF_DSV41_ASSETS`, `TF_EXL3_FAST=1`, `TF_DSV41_CSA2_SGMM=1`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: TTFT de 57 ms en caliente (4 ms con caché), prefill de 1.656 a 2.135 tok/s según longitud, decodificación de 70,0 tok/s en prosa y 178,7 tok/s con paralelismo 8.
- Almacenamiento: 188,3 GB de repo; se recomienda almacenamiento NVMe rápido por el tamaño de los pesos y las tablas Engram.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-2.5bpw (este) | 97,5B | 1M | EXL3 mixta 2,5/6,0/8,0 bpw | MIT | Apple Silicon 256 GB |
| MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored (base) | 97,5B | no disponible | FP8/FP4 nativo | no disponible | GPU con VRAM suficiente |
| DeepSeek V4.1 Flash (original) | no disponible | no disponible | nativo | no disponible | GPU |

La comparación con alternativas de la misma categoría (modelos MoE de ~100B con contexto largo) no está disponible en la información proporcionada, ya que no se han facilitado datos de modelos comparables como Qwen, Llama o Mixtral en el mismo rango. La principal diferencia frente al modelo base es la compresión a 2,5 bpw en expertos, que reduce el footprint para hacer viable el despliegue en Apple Silicon a costa de un ΔPPL de +1,804%.

## Limitaciones y advertencias

- El modelo base es un fine-tune sin censura ("uncensored"), por lo que puede generar contenido que los modelos alineados rechazarían; requiere supervisión y políticas de uso en producción.
- La cuantización introduce una degradación medible: ΔPPL de +1,804% y KL de 0,0934 frente al nativo FP8/FP4, con Top-1 del 88,65% (94,68% en código), lo que implica pérdida de precisión en la distribución de tokens.
- El despliegue está atado al runtime TensorFold `dsv41_metal` y a Metal 4 NAX; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- Requiere hardware Apple Silicon de 256 GB; no es desplegable en GPU de consumo ni en servidores x86 convencionales sin una alternativa de runtime no documentada.
- Dependencia de tablas Engram externas (`TF_DSV41_ENGRAM_DIR`) que deben descargarse y empaquetarse por separado; sin ellas el modelo no funciona correctamente.
- Los benchmarks publicados son del propio autor y miden cualificación funcional y throughput en un único hardware (M5 Ultra), no rendimiento en tareas académicas estándar; no hay MMLU, HumanEval ni GSM8K disponibles.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Licencia MIT declarada, pero el modelo base y los componentes heredados (DeepSeek V4.1 Flash) pueden tener restricciones adicionales no reflejadas en la model card; conviene verificar la licencia del modelo base antes de uso comercial.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-2.5bpw-dense6bpw-mul1
- Modelo base: https://huggingface.co/MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored
- TensorFold PR #7717 (soporte Metal 4 NAX): https://github.com/ashhart/TensorFold/pull/7717
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
