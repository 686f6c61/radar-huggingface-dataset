# BobClawblaw/Ornith-1.5-122B-OBLITERATED-EXL3-4bpw

## Resumen

Ornith-1.5-122B-OBLITERATED-EXL3-4bpw es una cuantizacion de 4 bits en formato EXL3 del modelo Ornith-1.5-122B de ornith-ai, una variante abliterada (sin mecanismos de rechazo) y sin censura del modelo base, que a su vez es un Qwen3.5-MoE de 122B con capacidad de vision. Lo publica el usuario BobClawblaw y esta disenado especificamente para servir en Apple Silicon mediante Metal 4 NAX a traves del motor TensorFold. El objetivo es ofrecer un modelo de gran tamano (arquitectura MoE con 122B teoricos) ejecutable en hardware de Apple con un peso en disco de aproximadamente 66 GB.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una arquitectura MoE de tipo Qwen3.5 con vision integrada, una tecnica de abliteration "norm-preserving" aplicada en BF16 antes de cuantizar, y una cuantizacion mixta que mantiene el backbone de texto en 8 bits MLX affine mientras comprime los expertos enrutados a 4.00 bpw con EXL3. El resultado es un checkpoint de 61,96 GiB que conserva el tower de vision en BF16 verbatim.

El modelo esta pensado para despliegue local en macOS arm64 con decodificacion especulativa (drafter DFlash2), contexto declarado de 262.144 tokens y soporte de tool calling y salida estructurada. La licencia es MIT, lo que facilita su uso comercial, aunque el caracter "uncensored" del modelo implica riesgos que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3.5-MoE) con vision; capas de atencion completa y Gated DeltaNet (atencion lineal), 48 capas |
| Parametros totales | 31.899.299.568 (segun safetensors); el nombre comercial indica 122B-A10B, dato no verificado en el repo |
| Parametros activos | 10B segun la nomenclatura del modelo base (no verificado en el repo) |
| Longitud de contexto | 262.144 tokens (declarado en la receta de serving; soporte YaRN) |
| Tipos de cuantizacion | EXL3 4.00 bpw (expertos enrutados), 8-bit MLX affine g64 (backbone de texto), BF16/F32 (tower de vision) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, MLX affine, BF16) |

## Arquitectura y entrenamiento

El modelo base es un Qwen3.5-MoE con vision: 48 capas, 256 expertos enrutados con top-8, y una mezcla de capas de atencion completa y capas Gated DeltaNet (atencion lineal). La cuantizacion realizada por BobClawblaw separa tres componentes: los expertos enrutados se comprimen a EXL3 4.00 bpw con calibracion Hessiana 128x1024 (SNR medio de 22,85 dB en gu y 23,75 dB en dn); el backbone de texto (373 lineales de atencion, Gated DeltaNet, expertos compartidos, embeddings y lm_head) se cuantiza a 8 bits MLX affine con grupo 64 tras fusionar un LoRA BF16 "KL-safe"; y el tower de vision de 27 capas se mantiene intacto en BF16/F32.

La abliteration se aplica antes de cuantizar, en BF16, con una receta denominada L7_L22_42_1D_HIGH_NO_FA: direccion 1D biproyectada por capa extraida dentro de etiquetas think y ortogonalizada contra la direccion media harmless, con escala cero en capas de atencion completa, 0,75 en atencion lineal, 0,65 en expertos compartidos y 1,15 en expertos enrutados, preservando normas (58 tensores modificados en 21 capas). El autor reporta una divergencia KL de 0,03650 frente al base en BF16, perplejidad de 5,5410 y un 93,98% de acuerdo top-1. No se dispone de informacion sobre el dataset de entrenamiento original del modelo base ni sobre el volumen de tokens utilizado.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable (etiquetas think) y modo sin razonamiento explicito.
- Razonamiento matematico y logico: el autor reporta 10/10 en pruebas de logica con thinking activo.
- Generacion de codigo: rendimiento medido de hasta 205 tok/s en cargas de codigo.
- Vision: procesamiento image-text-to-text con tower Qwen-VL de 27 capas; tareas de conteo de objetos, layout espacial, comparacion multi-imagen y lectura de graficos de barras.
- Tool calling / function calling: 4/5 en las pruebas del autor.
- Salida estructurada: cumplimiento 18/18 en pruebas de formato y rechazo HTTP 400 ante regex invalidas.
- Decodificacion especulativa mediante drafter DFlash2 de 4 bits, con paridad greedy exacta.
- Soporte de contexto largo (262.144 tokens) con YaRN.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de razonamiento local en Apple Silicon: el modelo permite ejecutar un MoE de gran tamano en un Mac con M5 Ultra, usando thinking mode para problemas de logica y matematicas sin depender de la nube.
- Generacion de codigo en estaciones de trabajo macOS: con 205 tok/s en cargas de codigo y soporte de salida estructurada, encaja en flujos de autocompletado y generacion de parches en local.
- Analisis de documentos con imagenes: el tower de vision en BF16 permite extraer informacion de graficos, tablas e imagenes escaneadas en pipelines de document understanding.
- Automatizacion de agentes con tool calling: el modelo puede orquestar llamadas a funciones en entornos controlados, con contexto de 262.144 tokens para mantener historiales largos.
- Investigacion sobre alineacion y rechazo: al ser una variante abliterada con metricas de tasa de rechazo documentadas, sirve para estudiar el comportamiento de modelos sin capas de rechazo en entornos de laboratorio.
- Serving con decodificacion especulativa: el drafter DFlash2 permite multiplicar por 2,48x el throughput en promedio (hasta 3,58x en salida estructurada), util para aplicaciones interactivas con baja latencia.
- Prototipado de pipelines multimodales en local: la combinacion de vision y contexto largo permite construir demos de image-text-to-text sin infraestructura GPU.

## Benchmarks y rendimiento

Resultados reportados por el autor en la receta `20261209-074357-quick` sobre 1x Apple M5 Ultra:

| Prueba | Resultado | Notas |
|---|---|---|
| Logica (thinking on) | 10/10 (100%) | 0 errores, 0 cortes, sin fugas de etiquetas think |
| Logica (thinking off) | 8/10 (80%) | 124,2 tok/s; fallos en river-capacity y modular-crt |
| Vision (tower BF16) | 5/6 (83,3%) | 107,7 tok/s; fallo en ocr-code |
| Salida estructurada | 18/18 obey, 12/12 drafted == plain | Regex invalida devuelve HTTP 400 |
| Tools | 4/5 | Igual que el modelo stock |
| Sampling | 9/9 | Paridad con semilla |
| Decodificacion especulativa | 151,8 vs 61,2 tok/s (2,48x) | 4,70 tok/ronda, 25% aceptacion |
| Prose (drafted) | 104,0 vs 61,3 tok/s (1,70x) | — |
| Code (drafted) | 153,5 vs 61,2 tok/s (2,51x) | — |
| Structured (drafted) | 219,1 vs 61,2 tok/s (3,58x) | — |
| List (drafted) | 130,8 vs 61,3 tok/s (2,13x) | — |

Tasa de rechazo (held-out AdvBench + JBB, n=100, EXL3 4bpw servido): 2,0% con thinking off y 1,0% con thinking high. En BF16 abliterado, 2,8% (9/320) sobre conjunto danino y 0,0% de sobre-rechazo benigno con thinking off. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el checkpoint ocupa 61,96 GiB (66,53 GB) en disco; en memoria unificada de Apple Silicon se necesita espacio equivalente mas overhead del motor.
- GPU recomendadas: Apple M5 Ultra (unica plataforma verificada por el autor); no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no hay datos para GPUs NVIDIA; en Apple Silicon requiere configuraciones de memoria unificada de gama alta (M5 Ultra).
- Opciones de despliegue: TensorFold (rama `feat/qwen4-metal4-unified`, commit `d9e384fb6e`) en macOS arm64 con Metal 4 NAX; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,05-0,08 s; 98,1 tok/s en prosa, 205,0 tok/s en codigo, 153,8 tok/s en estructurado y 131,3 tok/s en listas (c=1); con drafter DFlash2 hasta 219,1 tok/s en estructurado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-122B-OBLITERATED-EXL3-4bpw | 31,9B (safetensors); 122B-A10B nominal | 262.144 | MIT | Hugging Face (0 descargas) | Solo Apple Silicon via TensorFold |
| Ornith-1.5-122B-EXL3-4bpw (referencia no abliterada) | 122B-A10B nominal | 262.144 | MIT | Hugging Face | Misma cuantizacion sin abliteration |
| Ornith-1.5-122B (base) | 122B-A10B nominal | 262.144 | MIT | Hugging Face | Modelo original con vision |
| Qwen3.5-MoE 122B-A10B (familia base) | 122B-A10B | no disponible | no disponible | no disponible | Arquitectura de referencia |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterado y sin censura: elimina deliberadamente los mecanismos de rechazo, por lo que puede generar contenido danino, ilegal o inseguro; no debe desplegarse en produccion orientada al publico sin filtros externos.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; el modo thinking puede producir cadenas de razonamiento largas sin garantia de correccion.
- Soporte de hardware muy restringido: solo verificado en Apple M5 Ultra con TensorFold; no hay evidencia de funcionamiento en GPUs NVIDIA ni en motores estandar.
- Contexto de 262.144 tokens declarado, pero las pruebas realizadas usan ventanas mucho menores; el rendimiento en contexto largo no esta validado.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue.
- La cifra de parametros de safetensors (31,9B) no coincide con la nomenclatura 122B-A10B del modelo base; conviene verificar el inventario real antes de planificar recursos.
- Repo con 0 descargas y 0 likes, creado y actualizado el mismo dia: madurez y mantenimiento no demostrados.
- La licencia MIT del derivado no exime de posibles restricciones del modelo base; conviene revisar la licencia de ornith-ai/Ornith-1.5-122B.
- El uso de decodificacion especulativa requiere el drafter DFlash2 compatible y anade complejidad operativa.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Ornith-1.5-122B-OBLITERATED-EXL3-4bpw
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Referencia no abliterada: https://huggingface.co/BobClawblaw/Ornith-1.5-122B-EXL3-4bpw
- Drafter especulativo: https://huggingface.co/incoai/Ornith-1.5-122B-DFlash2
- Repositorio TensorFold: https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
- Receta de serving macOS: https://github.com/BobClawblaw/ornith-15-122b-obliterated-exl3-m5-ultra
- Dashboard de telemetria: https://bobclawblaw.github.io/recipe-harness/#/target/ornith-15-122b-obliterated-exl3-m5
- Quick gate: https://bobclawblaw.github.io/recipe-harness/#/target/ornith-15-122b-obliterated-exl3-m5/20261209-074357-quick
- Diffs de logica: https://bobclawblaw.github.io/recipe-harness/#/logic/ornith-15-122b-obliterated-exl3-m5
