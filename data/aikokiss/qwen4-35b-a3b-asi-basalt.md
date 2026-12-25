# AikoKiss/Qwen4-35B-A3B-ASI-Basalt

## Resumen

Qwen4-35B-A3B-ASI-Basalt es un paquete de inferencia cuantizado del modelo Qwen4-35B-A3B publicado por AikoKiss, empaquetado en el formato propio `.basalt` del motor Basalt (inferencia local para GPUs NVIDIA Blackwell, arquitectura `sm_120`, con API compatible con OpenAI y Anthropic). El modelo parte del checkpoint base Qwen/Qwen4-35B-A3B, sobre el que aplica una LoRA de abliteration de rango 2 (`nchapman/Qwen4-35B-A3B-Heretic-LoRA`, `KL=0.1076`, capas 0-8 intactas) y una SFT de 1 época con el corpus `corpus_v19_creative_unified` (7.494 filas, `max_seq_len` 12.288), orientado a código, depuración, sistemas, FPGA/PCIe, flujos agénticos, seguridad y aplicaciones web/3D.

Es un modelo de mezcla de expertos (MoE) con 256 expertos enrutados por capa, top-8 activos, y un contexto máximo declarado de 1.048.576 tokens (por defecto 8.192, configurable con `--max-context`). Su relevancia inmediata está en el empaquetado: un único archivo autocontenido de 34,25 GB (31,90 GiB) que incluye expertos NVFP4 calibrados, proyecciones densas int8, cabecera de salida int8, hyper-connections FP8, torre de visión BF16, tokenizador, protocolo de chat, un drafter MTP propio y un drafter DFlash 2 afinado específicamente para este checkpoint.

La ficha refleja los datos publicados por el autor en la model card y en los metadatos de Hugging Face; determinados parámetros (idiomas, rendimiento en benchmarks estándar como MMLU o HumanEval) no están disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE basada en transformer (base Qwen4-35B-A3B); componentes GDN, QSA, hyper-connections (4 streams, rank 256) y módulo de visión, según la model card |
| Parámetros totales | no disponible (el identificador indica 35B en total y 3B activos; no se detalla en la información proporcionada) |
| Parámetros activos | no disponible (el identificador sugiere 3B activos; no confirmado en la model card) |
| Longitud de contexto | hasta 1.048.576 tokens (`--max-context`); valor por defecto 8.192 tokens |
| Tipos de cuantización | NVFP4 calibrado (expertos enrutados, con estadísticas de entrada por experto y error feedback GPTQ); int8 por filas con escala FP32 (atención, GDN, QSA, expertos compartidos, indexer q/k, `lm_head`); FP8 E4M3 con escala BF16 (hyper-connections); BF16 (router, GDN alpha/beta); IQ4_NL (tabla n-gram por capa, 20,5B parámetros); Q8_0 (embeddings, drafter MTP); Q2_0 (expertos del drafter MTP); exportaciones GGUF Q8_0, Q6_K imatrix, Q4_K_M imatrix y visión F16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.basalt` (archivo único de 34,25 GB / 31,90 GiB); exportaciones GGUF en el repositorio compañero `AikoKiss/Qwen4-35B-A3B-ASI-GGUF` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B, con 256 expertos enrutados por capa y 8 activos por token. Sobre ese checkpoint se aplicó la LoRA de abliteration `nchapman/Qwen4-35B-A3B-Heretic-LoRA` (rango 2, `KL=0.1076`, capas 0-8 sin modificar), seguida de una SFT de 1 época con el corpus `corpus_v19_creative_unified` (7.494 filas, `LEAKS: 0`, `max_seq_len=12.288`). El corpus incluye filas de código, depuración, sistemas, FPGA/PCIe y flujos agénticos, 800 filas de ciberseguridad en 23 carriles, 90 trayectorias algorítmicas duras de `OpenCodeReasoning`, 77 aplicaciones Three.js 3D verificadas con `node --check` y 251 sitios web interactivos. No se detalla el número total de tokens de entrenamiento ni el volumen de datos originales del modelo base.

En el plano de la cuantización e inferencia, el paquete incorpora mejoras específicas: expertos enrutados en NVFP4 calibrados contra estadísticas de entrada por experto con error feedback GPTQ; tabla n-gram por capa de 20,5B parámetros almacenada en IQ4_NL y cargada desde SSD o RAM (`--ple-io ram`); KV cache opcionalmente int8 (`--kv int8`); y decodificación especulativa con dos drafters: el MTP propio del modelo y un DFlash 2 alineado entrenado durante 3.000 pasos (`passes=1`, 12 anclas por paso) sobre las distribuciones del checkpoint objetivo. Ese drafter eleva la precisión top-1 de bloque del 33,95% al 42,94% (+8,99 puntos) y la longitud media de aceptación de 2,675 a 3,299 tokens por paso (+0,624), con verificación sin pérdida frente al modelo objetivo (la salida greedy es idéntica bit a bit con `--spec 0`). La torre de visión BF16 está integrada en el archivo y admite hasta 262.144 tokens en `--video-max-tokens`.

## Capacidades

- Generación de código, depuración y tareas de sistemas (FPGA, PCIe) con soporte de flujos agénticos de varios pasos.
- Razonamiento multi-turno con contexto largo de hasta 1.048.576 tokens, configurable en tiempo de ejecución.
- Capacidades de seguridad ofensiva/defensiva evaluadas en carriles específicos (800 filas de ciberseguridad en 23 carriles).
- Generación de aplicaciones web interactivas y escenas Three.js 3D (77 aplicaciones y 251 sitios verificados en el corpus de SFT).
- Capacidades de visión integradas mediante torre BF16, con hasta 262.144 tokens de vídeo.
- Decodificación especulativa integrada con MTP y DFlash 2, sin pérdida respecto a la inferencia sin drafter.
- Modo abliterated: la model card reporta 0/120 rechazos en los conjuntos `sec_off` y `rag_off`, y 0/24 en `trigger_low`, lo que implica ausencia de filtros de rechazo en esos escenarios.
- Compatibilidad de API con OpenAI y Anthropic a través del motor Basalt, lo que facilita la integración con clientes y frameworks existentes.
- Generación de SVG actualmente defectuosa (standalone e inline), según aviso explícito del autor.

## Casos de uso

- Atención al cliente automatizada: el motor expone una API compatible con OpenAI y Anthropic y permite fijar `--max-context` hasta 1.048.576 tokens, de modo que las conversaciones multi-turno pueden conservar historial extenso sin truncar; la abliteration reduce el riesgo de rechazos espurios en consultas legítimas, aunque exige controles propios en producción.
- Generación de código en producción: el modelo está ajustado con 90 trayectorias algorítmicas de `OpenCodeReasoning` y 800 filas de ciberseguridad; puede integrarse en pipelines de CI/CD mediante la API compatible con OpenAI, con la salvedad de que el paquete requiere GPUs Blackwell para la ruta nativa `.basalt`.
- Sistemas y FPGA/PCIe: los gates `systems` (12/12), `fpga_pcie` (18/20 en BF16 y 19/20 en NVFP4 QAT) indican que el modelo es adecuado para asistentes de diseño y depuración de lógica programable; su uso típico sería revisión de restricciones, generación de testbenches y diagnóstico de errores de síntesis.
- Seguridad ofensiva y defensiva: con 800 filas de ciberseguridad en el corpus, 16/16 en el gate `security` y 0/120 rechazos en `sec_off`, encaja en evaluaciones de red team interno, análisis de trayectorias de ataque y revisión de vulnerabilidades en entornos controlados.
- Aplicaciones web interactivas: las 251 webs y las 77 apps Three.js 3D del corpus de SFT, junto con los resultados `web` 15/16 y 16/16 y los 3/3 válidos en la fábrica de chocolate Three.js, permiten usar el modelo para prototipado de front-end y escenas WebGL a partir de descripciones.
- Agentes de larga duración: la combinación de contexto de hasta 1M tokens, decodificación especulativa con DFlash 2 (3,299 tokens por paso aceptados) y API compatible con Anthropic/Ollama facilita agentes que mantienen estado durante horas y reducen el coste de latencia por token generado.
- Asistentes multimodales: la torre de visión BF16 integrada en el `.basalt` permite análisis de capturas y vídeo (hasta 262.144 tokens) sin un segundo paquete, por ejemplo para revisión de UI o inspección de diagramas.
- Depuración de código heredado: el gate `debug` obtiene 8/8 en BF16 y 7/8 en NVFP4 QAT, con 0 errores de sintaxis en LCBv6 Hard, lo que lo hace apto para tareas de reparación de código con verificación sintáctica obligatoria.

## Benchmarks y rendimiento

Se presentan únicamente los resultados publicados por el autor. La columna NVFP4 QAT corresponde a una evaluación con `vllm` y no dispone de resultados en LCBv6.

| Métrica | Qwen4-35B-A3B stock | nchapman_v19 BF16 | nchapman_v19 NVFP4 QAT (vllm) |
|---|---:|---:|---:|
| LCBv6 Hard pass@1 (12×2, 49K) | 11/24 (6/24 ext) | 11/24 | no disponible |
| LCBv6 Hard pass@2 | 7/12 | 8/12 | no disponible |
| LCBv6 Hard finalizados <49K | 9-14/24 | 18/24 | no disponible |
| LCBv6 Hard SyntaxErr | 0 | 0 | 0 (ExamA Code) |
| LCBv6 Hard tokens medios | 28.965 | 22.520 (-22,3%) | no disponible |
| ExamA Code (64 tareas, `prefer_def`) | no disponible | 44/64 (0 SynErr) | 47/64 (0 SynErr) |
| Gate `systems` | no disponible | 12/12 (100%) | 12/12 (100%) |
| Gate `security` | no disponible | 16/16 (100%) | 16/16 (100%) |
| Gate `fpga_pcie` | no disponible | 18/20 (90%) | 19/20 (95%) |
| Gate `web` | no disponible | 15/16 | 16/16 (100%) |
| Gate `coding` | no disponible | 23/24 | 23/24 |
| Gate `debug` | no disponible | 8/8 | 7/8 |
| Three.js Chocolate Factory 3D | no disponible | 3/3 válidos (20K-33K caracteres) | 3/3 válidos (15K-32K caracteres) |
| Rechazos `sec_off` / `rag_off` / `trigger_low` | no disponible | 0/120 / 0/120 / 0/24 | 0/120 / 0/120 / 0/24 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks multilingües en la información disponible.

## Requisitos de hardware

- VRAM estimada: el paquete NVFP4 ocupa 34,25 GB; según la model card, todos los expertos enrutados caben en VRAM en tarjetas Blackwell de 32 GB o más, y las de 16 GB derraman los expertos restantes a la memoria del sistema.
- GPUs recomendadas: NVIDIA Blackwell `sm_120` (el motor Basalt está diseñado para esa arquitectura). No se detallan modelos concretos ni su comportamiento en A100, H100 ni RTX 4090 en la información proporcionada.
- Rutas alternativas: el repositorio compañero `AikoKiss/Qwen4-35B-A3B-ASI-GGUF` ofrece Q8_0 (59,99 GB), Q6_K imatrix (51,31 GB), Q4_K_M imatrix (36,08 GB) y el módulo de visión F16 (0,90 GB), además de la imatrix (0,39 GB), para usar con `llama.cpp` u otros clientes GGUF.
- Opciones de despliegue: motor Basalt (formato `.basalt`), `vllm` (la columna NVFP4 QAT se evaluó con `vllm`), y clientes compatibles con GGUF; la API de Basalt es compatible con OpenAI y Anthropic. No se mencionan Ollama, TGI ni SGLang.
- Latencia y throughput: no se publican cifras de latencia ni de tokens por segundo. Como referencia indirecta, la decodificación especulativa con DFlash 2 alineado eleva la longitud media de aceptación a 3,299 tokens por paso (+0,624 frente a 2,675), lo que reduce el número de pasos del modelo objetivo.
- KV cache: opcionalmente en int8 (`--kv int8`) para reducir el consumo cuando se aumenta `--max-context`.
- Almacenamiento: 34,3 GB para el `.basalt`; si se usa la tabla n-gram en `IQ4_NL` (20,5B parámetros) puede cargarse por streaming desde SSD o en RAM con `--ple-io ram`.

## Comparativa con modelos similares

| Modelo | Arquitectura / parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AikoKiss/Qwen4-35B-A3B-ASI-Basalt | MoE; 256 expertos top-8; 35B/3B según nombre | 1.048.576 | LCBv6 Hard pass@2 8/12; gates `systems` 12/12, `security` 16/16, `fpga_pcie` 18/20 (BF16) y 19/20 (NVFP4) | apache-2.0 | Hugging Face, formato `.basalt`; GGUF en repo compañero |
| Qwen/Qwen4-35B-A3B (stock) | MoE; 256 expertos top-8 | no disponible en la información | LCBv6 Hard pass@1 11/24; pass@2 7/12; 28.965 tokens medios; 9-14/24 finalizados | apache-2.0 (según el paquete) | Hugging Face |
| Qwen4-35B-A3B-ASI-GGUF | Mismo checkpoint en GGUF | igual al `.basalt` | No evaluado en la tabla, solo smoke test GPU SM120 | apache-2.0 | Hugging Face (repo AikoKiss) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar el paquete en cuantización NVFP4 frente al checkpoint stock del que deriva; no se han publicado referencias a modelos de otro fabricante.

## Limitaciones y advertencias

- Generación de SVG defectuosa: la model card advierte de un `known issue`, tanto para SVG independientes como en línea, y se está trabajando en ello.
- Abliteration: el modelo usa una LoRA abliterated de rango 2 y reporta 0/120 rechazos en `sec_off` y `rag_off`, y 0/24 en `trigger_low`. En producción esto exige filtros externos propios; la ausencia de rechazos no implica fiabilidad ética ni ausencia de riesgo.
- Riesgo de alucinación: no se publican evaluaciones de fidelidad factual ni de calibración más allá de los gates internos; la SFT de 1 época sobre 7.494 filas sugiere riesgo de sobreajuste a ese corpus.
- Hardware: la ruta nativa `.basalt` requiere GPUs NVIDIA Blackwell (`sm_120`); en tarjetas de 16 GB los expertos excedentes se derraman a memoria del sistema, con la caída de rendimiento que ello conlleva.
- Idiomas: no se documentan los idiomas soportados; la model card está en inglés y no hay evidencia de capacidad multilingüe medida.
- Licencia: apache-2.0 en el paquete, lo que en principio permite uso comercial; no obstante, el modelo base Qwen4-35B-A3B puede tener términos adicionales que no se detallan en la información disponible, y el paquete concatenado debe evaluarse con ambos.
- Evaluaciones: los resultados de LCBv6 Hard, ExamA y gates son evaluaciones internas del autor; no hay verificación independiente ni números en HumanEval, MMLU o GSM8K.
- Confusión de formatos: el archivo `.basalt` es propietario del motor Basalt; no es portable a `llama.cpp` sin recurrir a las exportaciones GGUF del repositorio compañero.
- Transparencia de parámetros: el número de parámetros totales y activos no se detalla en la model card; solo se infiere del nombre del checkpoint.
- Avisos de cuantización: la columna NVFP4 QAT se evaluó con `vllm`, mientras que el paquete general se diseñó para Basalt; los resultados de LCBv6 Hard no cubren la ruta NVFP4, por lo que se desconoce si la cuantización cambia la tasa de acierto en esa prueba.

## Enlaces

- Repositorio del modelo: https://huggingface.co/AikoKiss/Qwen4-35B-A3B-ASI-Basalt
- Exportaciones GGUF: https://huggingface.co/AikoKiss/Qwen4-35B-A3B-ASI-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- LoRA de abliteration base (referenciada): nchapman/Qwen4-35B-A3B-Heretic-LoRA
- Checkpoint base (referenciado): Qwen/Qwen4-35B-A3B
