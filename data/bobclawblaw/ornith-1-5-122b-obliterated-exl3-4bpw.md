# BobClawblaw/Ornith-1.5-122B-OBLITERATED-EXL3-4bpw

## Resumen

Ornith-1.5-122B-OBLITERATED-EXL3-4bpw es una cuantizacion comunitaria del modelo ornith-ai/Ornith-1.5-122B, un transformer MoE de tipo Qwen3.5-MoE con 122B parametros totales y unos 10B activos (122B-A10B), con torre de vision. La publica BobClawblaw y combina dos intervenciones: una ablacion de rechazos (abliteration) aplicada en BF16 antes de cuantizar, y una cuantizacion mixta EXL3 4bpw sobre los expertos enrutados mas un backbone en MLX affine de 8 bits, con la torre de vision intacta en BF16.

El objetivo es servir el modelo en Apple Silicon con Metal 4 via TensorFold, maximizando el rendimiento por memoria (4.00 bpw en expertos) sin degradar en exceso la fidelidad respecto al modelo base. Incluye soporte de decodificacion especulativa mediante un drafter DFlash2 de 4 bits y ventana de contexto extendida con YaRN (hasta 262144 tokens en la receta publicada). Es relevante para quien quiera ejecutar localmente un MoE de 122B con vision en hardware Apple de gama alta y sin filtros de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-MoE (transformer MoE con Gated DeltaNet, atencion completa y torre de vision Qwen-VL) |
| Parametros totales | 122B (nombre del modelo; recuento no verificado) |
| Parametros activos | A10B (aproximadamente 10B, segun el nombre del modelo) |
| Longitud de contexto | 262144 tokens en la receta verificada (via YaRN) |
| Tipos de cuantizacion | EXL3 4.00 bpw (expertos enrutados), MLX affine 8-bit g64 (backbone), BF16 (torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, MLX affine 8-bit y BF16) |
| Tamano del repo | 73.8 GB (checkpoint 61.96 GiB / 66.53 GB) |
| Modelo base | ornith-ai/Ornith-1.5-122B |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen3.5 con 48 capas y 256 expertos enrutados por capa (top-8), combinando capas de atencion completa con capas Gated DeltaNet (atencion lineal) y expertos compartidos. Incluye una torre de vision de 27 capas (encoder Qwen-VL y merger) para tareas image-text-to-text. Esta variante no ha sido entrenada desde cero: es una derivacion del modelo base mediante abliteration y cuantizacion.

La abliteration se aplica en BF16 antes de cuantizar, con una direccion 1D por capa biproyectada (`high_biproj`, extraida dentro de etiquetas think y ortogonalizada contra la direccion media harmless), con `secondary_ratio = 0.0` y envolvente plana en capas L22-L42. Los escalares por componente son `attn_full = 0.0`, `attn_linear = 0.75`, `mlp_shared = 0.65`, `mlp_experts = 1.15` y `norm_preserve = true`, modificando 58 tensores en 21 capas. La fidelidad frente al BF16 original es KL de 0.03650 en 4 dominios a 2048 tokens, PPL de 5.5410 y acuerdo Top-1 del 93.98%. Posteriormente se aplica una LoRA BF16 KL-safe (`v2-a040`, discrepancia relativa media 0.176%) sobre 373 lineales del backbone antes de cuantizar a 8 bits, y los expertos se cuantizan con EXL3 4.00 bpw con calibracion Hessian (SNR medio de 22.85 dB en `gu` y 23.75 dB en `dn`). La torre de vision queda en BF16/F32 sin tocar.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo thinking activable y desactivable (las etiquetas think no se filtran en la evaluacion: 0 fugas en 10/10).
- Codigo y matematicas: la evaluacion de logica con thinking activo alcanza 10/10 y sin thinking 9/10.
- Vision image-text-to-text: descripcion de imagenes, conteo de objetos, comparacion multi-imagen, lectura de graficos; 5/6 en la bateria de vision (falla OCR de codigo).
- Tool calling / function calling: 5/5 en modos `auto`, `required`, `named`, `named/thinking` y `named/stream`.
- Salidas estructuradas: 18/18 en cumplimiento de esquema y 12/12 de paridad entre decodificacion normal y especulativa; regex invalida devuelve HTTP 400.
- Decodificacion especulativa con DFlash2 4-bit: paridad exacta en greedy 4/4 y aceleracion de 2.79x (169.5 vs 60.7 tok/s).
- Contexto largo via YaRN, con prompt cache configurable (32 GiB en la receta).
- Multilingue: no disponible (no se especifican idiomas).

## Casos de uso

- Asistente local en Apple Silicon: servir el modelo con TensorFold en un M5 Ultra permite un MoE de 122B con vision y contexto de 262144 tokens sin salir del equipo, usando 4 bpw en expertos para caber en memoria unificada.
- Atencion al cliente automatizada: la ventana de 262144 tokens y el soporte de tool calling permiten conversaciones multi-turno con historial extenso y consultas a sistemas externos via function calling.
- Generacion de codigo en pipelines: el modo thinking y la paridad exacta de la decodificacion especulativa en greedy (4/4) facilitan integraciones reproducibles en CI/CD con salidas estructuradas verificadas (18/18).
- Analisis de documentos e imagenes: la torre de vision BF16 sin cuantizar permite tareas de descripcion, conteo y comparacion de imagenes (5/6 en la bateria) junto a texto largo en el mismo contexto.
- Agentes multi-paso: el tool calling completo (5/5) y el razonamiento con thinking activo (10/10 en logica) lo hacen adecuado para bucles de agente con llamadas a herramientas.
- Evaluacion de seguridad y red-teaming: la abliteration reduce la tasa de rechazo al 1-2% en AdvBench y JBB (n=100), lo que lo hace util para estudiar comportamiento sin filtros, con las advertencias legales y eticas correspondientes.
- Servicio de alto rendimiento con decodificacion especulativa: el drafter DFlash2 4-bit da 2.79x en throughput (169.5 tok/s), util para generacion de prosa o codigo en produccion local.

## Benchmarks y rendimiento

Resultados publicados en la model card (receta `20261209-084806-quick`, 1x Apple M5 Ultra, contexto 262144, paralelo 4, drafter 4 bits, vision activada):

| Prueba | Resultado | Notas |
|---|---|---|
| Logica (thinking on) | 10/10 (100.0%) | 0 errores, 0 cortes, 0 fugas de etiquetas think |
| Logica (thinking off) | 9/10 (90.0%) | Falla `adversarial-pigeonhole`; base 8/10 |
| Tools | 5/5 (100.0%) | `auto`, `required`, `named`, `named/thinking`, `named/stream` |
| Vision (torre BF16) | 5/6 (83.3%) a 99.8 tok/s | Falla `ocr-code` |
| Salida estructurada | 18/18 obey, 12/12 drafted==plain | Regex invalida devuelve HTTP 400 |
| Sampling | 9/9 | Paridad con semilla, repetido y sin drafter |
| Decodificacion especulativa | 4/4 paridad greedy; 169.5 vs 60.7 tok/s (2.79x) | 5.20 tok/ronda, 28% aceptacion |
| Prosa (drafted vs plain) | 105.0 vs 60.8 tok/s (1.73x) | SHA `e308dd6a49e3` |
| Tasa de rechazo (EXL3 servido, n=100) | 2.0% (off) / 1.0% (high) | AdvBench 2/50 y 0/50; JBB 0/50 y 1/50 |
| Fidelidad BF16 vs base | KL 0.03650, PPL 5.5410, Top-1 93.98% | 4 dominios, 2048 tokens |

## Requisitos de hardware

- Tamano del checkpoint: 61.96 GiB / 66.53 GB (expertos EXL3 4 bpw 54.30 GiB, backbone 8-bit 6.78 GiB, vision BF16 860.8 MiB). El repo ocupa 73.8 GB.
- Hardware de referencia: 1x Apple M5 Ultra con macOS arm64. No se especifican requisitos para GPU NVIDIA.
- No cabe en GPU de consumo tipo RTX 4090 (24 GB) ni en Apple Silicon de gama media; requiere memoria unificada de gama alta (M5 Ultra o similar) o multiples GPU con suficiente VRAM.
- Despliegue: TensorFold (`feat/qwen4-metal4-unified`, commit `f9f208ef1892`) en Apple Silicon con Metal 4 NAX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 60.7 tok/s en decodificacion plana y 169.5 tok/s con drafter DFlash2 4-bit (2.79x); 99.8 tok/s en vision; prompt cache de 32 GiB y paralelismo 4 en la receta.
- Decodificacion especulativa requiere el drafter `incoai/Ornith-1.5-122B-DFlash2` en 4 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-122B-OBLITERATED-EXL3-4bpw | 122B (A10B) | 262144 (YaRN) | EXL3 4bpw + MLX 8-bit + BF16 | MIT | Hugging Face, repo de 73.8 GB |
| BobClawblaw/Ornith-1.5-122B-EXL3-4bpw | 122B (A10B) | no disponible | EXL3 4bpw | MIT (derivada) | Hugging Face (version sin abliteration) |
| ornith-ai/Ornith-1.5-122B | 122B (A10B) | no disponible | BF16 | no disponible | Hugging Face (modelo base) |
| incoai/Ornith-1.5-122B-DFlash2 | no disponible (drafter) | no disponible | 4 bits | no disponible | Hugging Face (solo decodificacion especulativa) |

## Limitaciones y advertencias

- La abliteration elimina deliberadamente los rechazos: la tasa de rechazo es del 1-2% en AdvBench y JBB, lo que implica riesgo de generar contenido danino o ilegal. El uso comercial o publico exige controles de seguridad externos.
- La cuantizacion 4bpw en expertos y 8-bit en backbone introduce perdida de fidelidad (KL 0.03650, Top-1 93.98%); no es equivalente al modelo base en BF16.
- La evaluacion de vision falla en OCR de codigo (`ocr-code`), por lo que no es fiable para lectura de texto tecnico en imagenes.
- La evaluacion de logica sin thinking falla `adversarial-pigeonhole`; el modo thinking activo consume mas tokens (`max_tokens=50176` en la prueba).
- El despliegue documentado es exclusivo de Apple Silicon con TensorFold; no hay soporte verificado en vLLM, llama.cpp, Ollama ni TGI, lo que limita su uso en infraestructura NVIDIA.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos o VRAM a partir del nombre.
- No se especifican idiomas soportados; el rendimiento multilingue no esta evaluado.
- La licencia MIT se hereda del modelo base, pero el autor no documenta restricciones adicionales; conviene verificar la licencia del modelo base ornith-ai/Ornith-1.5-122B antes de uso comercial.
- El modelo tiene muy poca traccion (75 descargas, 0 likes) y la evaluacion se limita a una unica receta de hardware; no hay validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Ornith-1.5-122B-OBLITERATED-EXL3-4bpw
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Version sin abliteration: https://huggingface.co/BobClawblaw/Ornith-1.5-122B-EXL3-4bpw
- Drafter especulativo: https://huggingface.co/incoai/Ornith-1.5-122B-DFlash2
- TensorFold: https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
- Receta de serving: https://github.com/BobClawblaw/ornith-15-122b-obliterated-exl3-m5-ultra
- Mirror de recetas: https://recipes.c21r.com/recipe/ornith-15-122b-obliterated-exl3-m5-ultra/
- Dashboard de telemetria: https://bobclawblaw.github.io/recipe-harness/target/ornith-15-122b-obliterated-exl3-m5/
- Quick gate: https://bobclawblaw.github.io/recipe-harness/target/ornith-15-122b-obliterated-exl3-m5/20261209-084806-quick/
- Diffs de logica: https://bobclawblaw.github.io/recipe-harness/logic/ornith-15-122b-obliterated-exl3-m5/
