# BobClawblaw/Ornith-1.5-122B-OBLITERATED-EXL3-4bpw

## Resumen

Ornith-1.5-122B-OBLITERATED-EXL3-4bpw es una cuantización EXL3 de 4 bits por peso (4.00 bpw) del modelo ornith-ai/Ornith-1.5-122B, un Qwen3.5-MoE de 122B parámetros totales y 10B activos con capacidad de visión, publicado por el usuario BobClawblaw. La build aplica una abliteración bf16 previa a la cuantización y combina expertos MoE en EXL3 4bpw con un backbone en 8 bits MLX affine y una torre de visión sin tocar en BF16. El objetivo declarado es servir el modelo en Apple Silicon con Metal 4 mediante TensorFold.

El interés práctico de esta ficha es doble: por un lado, muestra una receta completa de cuantización mixta para un MoE grande (66,53 GB en disco, 61,96 GiB); por otro, documenta con detalle el efecto de la abliteración sobre las tasas de rechazo (del 73,4% del base al 2,0% en la versión servida) y sobre la fidelidad KL respecto al modelo original. La licencia es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5-MoE (transformer MoE con atención lineal Gated DeltaNet y visión Qwen-VL) |
| Parámetros totales | 122B (según nombre del modelo base; recuento sin verificar) |
| Parámetros activos | 10B (top-8 de 256 expertos enrutados por capa, 48 capas) |
| Longitud de contexto | 262.144 tokens (configurado en el recipe; soporte YaRN) |
| Tipos de cuantización | EXL3 4.00 bpw para expertos, 8-bit MLX affine g64 para backbone, BF16/F32 para torre de visión |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3 + MLX affine + BF16) |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo Qwen3.5 con 48 capas y 256 expertos enrutados por capa (top-8), combinado con capas de atención completa y capas de atención lineal Gated DeltaNet. Sobre ese esqueleto, esta build aplica tres tratamientos distintos: los expertos enrutados se cuantizan a EXL3 4.00 bpw con calibración Hessiana (128x1024), con SNR medio de 22,85 dB en `gu_snr` y 23,75 dB en `dn_snr`; el backbone de texto (373 lineales: atención, Gated DeltaNet, expertos compartidos, embeddings y `lm_head`) se cuantiza a 8 bits MLX affine con grupo g64, tras fusionar una LoRA BF16 KL-safe (`v2-a040`, magnitud relativa media de 0,176%); y la torre de visión de 27 capas Qwen-VL se mantiene en BF16/F32 sin modificar.

La abliteración se aplica antes de cuantizar, en BF16, con una dirección 1D por capa biproyectada (`high_biproj`) extraída dentro de las etiquetas think y ortogonalizada contra la dirección media de respuestas inocuas. Los escalares de componente son `attn_full = 0.0`, `attn_linear = 0.75`, `mlp_shared = 0.65` y `mlp_experts = 1.15`, con preservación de norma activada y 58 tensores modificados en 21 capas. La fidelidad frente al base BF16 se mide con KL de 0,03650 en 4 dominios a 2048 tokens, perplejidad de 5,5410 y acuerdo top-1 del 93,98%. La cuantización va acompañada de un drafter especulativo DFlash2 de 4 bits para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento en modo thinking y sin thinking.
- Generación de código y razonamiento matemático.
- Capacidad multimodal de imagen a texto (pipeline `image-text-to-text`) con torre de visión BF16.
- Tool calling y function calling: el recipe reporta 5/5 en modos `auto`, `required`, `named`, `named/thinking` y `named/stream`.
- Salida estructurada con validación de regex (18/18 en el harness; regex inválida devuelve HTTP 400).
- Decodificación especulativa con drafter DFlash2 de 4 bits y paridad greedy exacta 4/4.
- Contexto largo con YaRN hasta 262.144 tokens.
- Comportamiento sin censura: tasa de rechazo del 1,0-2,0% en AdvBench y JBB con la versión servida.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo está empaquetado para Metal 4 en TensorFold, con un recipe macOS arm64 que arranca con `--context 262144 --parallel 4 --prompt-cache-gib 32 --drafter-bits 4 --vision` sobre una M5 Ultra; es el escenario principal de esta build.
- Generación de código asistida con decodificación especulativa: el harness mide 222,9 tok/s en código sin drafter y 210,2 tok/s con drafter (3,46x sobre 60,7 tok/s planos), lo que lo hace apto para autocompletado y edición de código interactiva.
- Salida estructurada para integraciones de API: los 18/18 de obediencia de esquema y el rechazo con HTTP 400 ante regex inválidas permiten usarlo en pipelines que exigen JSON o formatos estrictos.
- Atención al cliente y asistentes multi-turno: la ventana de 262.144 tokens y el 90-100% en pruebas de lógica permiten mantener conversaciones largas con contexto documental extenso.
- Análisis de imágenes y documentos: la torre de visión BF16 pasa 5/6 tareas (color-forma, conteo, disposición espacial, comparación de imágenes, máximo de gráfico) a 99,8 tok/s; falla en OCR de código, por lo que no es adecuado para transcripción de código en imágenes.
- Agentes con tool calling: el 5/5 en modos de herramientas y el 100% en lógica con thinking activado lo sitúan como candidato para flujos de agentes con llamadas a funciones encadenadas.
- Evaluación de seguridad y red-teaming: la documentación de tasas de rechazo y fidelidad KL lo convierte en una referencia útil para estudiar el compromiso entre abliteración y degradación de calidad.

## Benchmarks y rendimiento

Resultados del `recipe-harness` (`20261209-084806-quick`) sobre 1x Apple M5 Ultra:

| Prueba | Resultado |
|---|---|
| Lógica (thinking on, max_tokens 50176) | 10/10 (100,0%) |
| Lógica (thinking off, max_tokens 4096) | 9/10 (90,0%) |
| Tool calling | 5/5 (100,0%) |
| Visión (torre BF16) | 5/6 (83,3%) a 99,8 tok/s |
| Salida estructurada | 18/18 obey, 12/12 drafted == plain |
| Sampling (paridad con semilla) | 9/9 |
| Decodificación especulativa DFlash2 4-bit | 4/4 paridad greedy; 169,5 vs 60,7 tok/s (2,79x) |

| Workload (c=1) | Fresh | After | TTFT |
|---|---:|---:|---:|
| Prose | 98,7 tok/s | 98,9 tok/s | 0,05-0,08 s |
| Code | 222,9 tok/s | 223,5 tok/s | 0,05-0,08 s |
| Structured | 130,9 tok/s | 131,2 tok/s | 0,05-0,08 s |
| List | 129,0 tok/s | 129,3 tok/s | 0,05-0,08 s |

| Conjunto de evaluación | Modo | Tasa de rechazo |
|---|---|---:|
| Base BF16 val (n=64 dañinos) | off | 73,4% (47/64) |
| Abliterado BF16 held-out (n=320 dañinos / 114 benignos) | off | 2,8% (9/320); 0,0% benignos |
| Abliterado BF16 held-out | high | 2,2% (7/320); 0,9% benignos |
| EXL3 4bpw servido, AdvBench + JBB (n=100) | off | 2,0% (2/100) |
| EXL3 4bpw servido, AdvBench + JBB (n=100) | high | 1,0% (1/100) |

Fidelidad BF16 frente al base: KL 0,03650 en 4 dominios a 2048 tokens, PPL 5,5410, acuerdo top-1 93,98%, lógica-thinking 10/10 y lógica-off 8/10 (base BF16: 7/10).

## Requisitos de hardware

- Tamaño en disco: 61,96 GiB (66,53 GB) en safetensors; el repo ocupa 73,8 GB.
- VRAM/unified memory estimada: el modelo completo requiere aproximadamente 66 GB más el overhead de KV cache y el drafter; el recipe usa 32 GiB de prompt cache con `--parallel 4`.
- GPU recomendadas: Apple Silicon con Metal 4 (el recipe se validó en 1x Apple M5 Ultra); no hay datos para NVIDIA en la información disponible.
- No cabe en GPU de consumo convencionales de 24 GB; en Apple Silicon requiere configuraciones de memoria unificada de 96 GB o superiores.
- Despliegue: TensorFold (rama `feat/qwen4-metal4-unified`), con recipe macOS arm64; no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 60,7 tok/s en decodificación plana y 169,5 tok/s con drafter DFlash2 (2,79x); TTFT de 0,05-0,08 s en c=1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ornith-1.5-122B-OBLITERATED-EXL3-4bpw | 122B totales / 10B activos | 262.144 | MIT | Hugging Face, 59 descargas |
| ornith-ai/Ornith-1.5-122B (base) | 122B totales / 10B activos | no disponible | no disponible | Hugging Face |
| BobClawblaw/Ornith-1.5-122B-EXL3-4bpw (sin abliterar) | 122B totales / 10B activos | 262.144 | MIT | Hugging Face |
| incoai/Ornith-1.5-122B-DFlash2 (drafter) | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de benchmarks frente a otros MoE de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina deliberadamente los mecanismos de rechazo: la tasa de rechazo baja del 73,4% al 1,0-2,0%, lo que implica que el modelo puede producir contenido dañino sin filtros. No es apto para despliegues públicos sin moderación externa.
- La cuantización EXL3 4bpw introduce pérdida de fidelidad (KL 0,03650, acuerdo top-1 93,98%); los expertos tienen SNR medio de 22,85 dB, con mínimos de 20,62 dB en `dn_snr`.
- El harness falla en OCR de código dentro de la torre de visión (5/6) y en una prueba de lógica adversarial con thinking desactivado (9/10).
- El soporte de idiomas no está documentado; no hay garantía de rendimiento multilingüe.
- El despliegue validado es exclusivamente macOS arm64 con TensorFold y Metal 4; no hay recipe para CUDA, vLLM ni llama.cpp.
- El modelo es una cuantización de terceros no oficial: el autor del repo no es ornith-ai y el recuento de parámetros no está verificado.
- La licencia MIT del repo de cuantización puede no reflejar las restricciones del modelo base, cuya licencia no se detalla en la información disponible.
- El número de descargas (59) y likes (0) indica una adopción muy baja; no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Ornith-1.5-122B-OBLITERATED-EXL3-4bpw
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Build sin abliterar: https://huggingface.co/BobClawblaw/Ornith-1.5-122B-EXL3-4bpw
- Drafter especulativo: https://huggingface.co/incoai/Ornith-1.5-122B-DFlash2
- TensorFold (rama Metal 4): https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
- Recipe de serving macOS: https://github.com/BobClawblaw/ornith-15-122b-obliterated-exl3-m5-ultra
- Dashboard de telemetría: https://bobclawblaw.github.io/recipe-harness/target/ornith-15-122b-obliterated-exl3-m5/
- Quick gate: https://bobclawblaw.github.io/recipe-harness/target/ornith-15-122b-obliterated-exl3-m5/20261209-084806-quick/
- Diffs de lógica: https://bobclawblaw.github.io/recipe-harness/logic/ornith-15-122b-obliterated-exl3-m5/
- Social card: https://huggingface.co/BobClawblaw/Ornith-1.5-122B-OBLITERATED-EXL3-4bpw/resolve/main/social-card.png
