# Bask2021/pointer-slot-decoding-0.3b-mcp-mlx-4bit

## Resumen

Pointer-Slot Decoding (PSD) 0.3B MCP MLX 4-bit es un paquete de ejecución en formato MLX (4 bits, Apple Silicon) que acompaña al modelo base `Bask2021/pointer-slot-decoding-0.3b-mcp`, derivado de `taobao-mnn/MNN-Pocket-0.3B` (302,831 millones de parámetros únicos ligados, 0,303B). Lo publica el usuario `Bask2021` dentro del proyecto `yes999zc/pointer-slot-decoding`, y su propósito es servir de prototipo de referencia para decodificación con punteros sobre catálogos de herramientas MCP (Model Context Protocol) en entornos edge sin PyTorch.

Técnicamente combina tres ideas: sondeo de estados ocultos, puntuación bilineal de punteros y decodificación gramatical forzada por prefijo dentro de una única caché KV. El resultado es un router estructurado que solo puede emitir referencias a entradas del catálogo suministrado, de modo que la alucinación fuera de catálogo es cero por construcción. El paquete incluye el backbone cuantizado a 4 bits y dos cabezas externas en FP32 sin cuantizar.

Su relevancia es acotada: no es un modelo conversacional generalista, sino una entrega de ingeniería reproducible para ejecutar selección de herramientas y argumentos por *pointer-slot* en Macs con Apple Silicon. El propio autor advierte que el entrenamiento se hizo solo con 2.400 consultas sintéticas en inglés y que el rendimiento en datos fuera de distribución es muy bajo, por lo que requiere ajuste fino por dominio antes de cualquier uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer tipo Qwen3 (según tags del repo) con decodificación por *pointer-slot* y puntuación bilineal; cabezas duales externas en FP32 |
| Parametros totales | 302.831M ligados en el modelo base (0,303B); las cabezas duales añaden 509.984 parámetros |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit empaquetado MLX (`bits=4`, `group_size=64`, `mode="affine"`, 4,502 bits por peso efectivos); cabezas duales en FP32 sin cuantizar |
| Idiomas soportados | `en`, `zh` (según metadatos); el autor indica que el entrenamiento es solo en inglés |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); `model.safetensors` (162,60 MiB) y `dual_heads.safetensors` (1,95 MiB) |

## Arquitectura y entrenamiento

El backbone es un transformer de 0,303B parámetros con embeddings ligados, exportado a MLX en tensores `uint32` empaquetados (197 tensores empaquetados más 507 tensores BF16 de normalización, escala y sesgo). Sobre él se ejecuta Pointer-Slot Decoding: el modelo sondea estados ocultos, un módulo bilineal puntúa entradas del catálogo y la decodificación gramatical se fuerza por prefijo compartiendo la caché KV. Las cabezas duales de 509.984 parámetros se mantienen en FP32 y se acompañan de una calibración W4A16 (`heads_meta.json`) ajustada sobre validación.

El entrenamiento se realizó sobre 2.400 consultas sintéticas en inglés con plantilla, argumentos planos y sin corpus conversacionales abiertos ni datos en chino. No hay información disponible sobre número de tokens totales, composición del dataset ni uso de RLHF o DPO. La cuantización empleada es un PTQ (*post-training quantization*) a nivel de suelo, de modo que la precisión sigue a la del modelo base; el paquete MLX 4-bit es 3,55 veces menor que la versión BF16 de 578 MiB.

## Capacidades

- Selección estructurada de herramientas sobre un catálogo MCP de hasta K=32 entradas.
- Ejecución de una herramienta individual y de dos herramientas en paralelo (según el demo incluido).
- Abstención con coste de 0 tokens ("counterfactual abstain") cuando la consulta no encaja en el catálogo.
- Generación de argumentos con formato plano para la entrada seleccionada.
- Garantía estructural de 0,00% de alucinación fuera de catálogo, porque los punteros solo indexan el catálogo provisto.
- Ejecución offline en Apple Silicon con Metal, sin PyTorch ni instalación del repositorio.
- Capacidad multilingüe limitada: los metadatos declaran `en` y `zh`, pero el entrenamiento es exclusivamente en inglés, sin datos en chino.
- No se informa de soporte de agentes multi-paso general, razonamiento abierto ni visión.

## Casos de uso

- **Router de herramientas en servidores MCP locales en macOS**: ejecutar un catálogo fijo de hasta 32 herramientas en un Mac con Apple Silicon para decidir qué acción invocar y con qué argumentos, sin dependencias de PyTorch ni nube; es adecuado por la restricción estructural de punteros a catálogo.
- **Asistente de operaciones con catálogo cerrado**: por ejemplo, seleccionar invocaciones de tipo `gcs -> presign url` con bucket y key extraídos de la petición, aprovechando la generación de argumentos con formato fijo.
- **Abstención segura en pipelines automatizados**: descartar peticiones que no correspondan a ninguna herramienta del catálogo con coste de 0 tokens, útil como filtro previo antes de un modelo mayor.
- **Despliegue edge de bajo consumo en Mac M1-M4**: el paquete de 162,60 MiB y las cabezas de 1,95 MiB permiten ejecutar inferencia offline en portátiles, con el runner `demo_mlx_4bit.py`.
- **Evaluación reproducible de decodificación por punteros**: usar el paquete como referencia para comparar `AR+GBNF` frente a `PSD` en el mismo hardware, con las mediciones del informe técnico v1.3.1.
- **Prototipado de selección de herramientas para dominios propios**: partir de este router y aplicar ajuste fino por dominio con la biblioteca `MLXPSDPredictor`, ya que el autor indica que el ajuste específico es obligatorio para aplicaciones reales.
- **Ejecución en paralelo de dos acciones**: el demo cubre la invocación simultánea de dos herramientas, aplicable a peticiones que requieren lecturas independientes sobre el mismo catálogo.

## Benchmarks y rendimiento

Los datos publicados en la información disponible son mediciones de huella de memoria y de ancho de banda en Apple M2 Ultra (800 GB/s), no benchmarks académicos comparables con MMLU o HumanEval.

| Medición | Resultado | Notas |
|---|---|---|
| Tamaño del backbone 4-bit MLX | 162,60 MiB (170,50 MB) | 197 tensores `uint32` empaquetados + 507 tensores BF16; 4,502 bpw; 3,55x menor que 578 MiB BF16 |
| Cabezas duales FP32 | 1,95 MiB (2,04 MB) | 509.984 parámetros, sin cuantizar |
| Punto de equilibrio de tokens ahorrados (4-bit) | ~5-6 tokens | Comparativa `AR+GBNF` frente a `PSD` en el mismo hardware |
| Benchmark sintético MCP N=600 | Solo verificación de paridad de cuantización | Auditoría posterior confirma atajos de catálogo; no citar como SOTA |
| BFCL v3 live fuera de distribución (n=2.190) | Cobertura de ejecución 0,6%; AUROC 0,32-0,54 | Sin entrenamiento previo en ese conjunto |

No se han publicado resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory: el paquete ocupa 0,2 GB de repo, con 162,60 MiB de backbone 4-bit y 1,95 MiB de cabezas; el consumo adicional de ejecución no está detallado.
- GPU: requiere Apple Silicon (M1, M2, M3 o M4) con Metal; las mediciones se hicieron en un M2 Ultra con 800 GB/s de ancho de banda.
- No se informa de compatibilidad con GPUs NVIDIA (A100, H100, RTX 4090) en esta información.
- Despliegue: el paquete usa MLX y `mlx-lm`; el autor advierte que runners genéricos como `mlx_lm.generate`, Ollama o LM Studio no montan `dual_heads.safetensors`, por lo que hay que usar `demo_mlx_4bit.py` o `MLXPSDPredictor`. No se lista soporte de vLLM, llama.cpp ni TGI.
- Software: Python 3.11 o superior, `mlx`, `mlx-lm`, `safetensors` y `numpy`; no requiere PyTorch.
- Latencia y throughput: no disponibles más allá del punto de equilibrio de ~5-6 tokens ahorrados a 4 bits en M2 Ultra.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bask2021/pointer-slot-decoding-0.3b-mcp-mlx-4bit | 302.831M base + 509.984 en cabezas | no disponible | Cobertura 0,6% en BFCL v3 live OOD; 0% alucinación fuera de catálogo por construcción | apache-2.0 | Hugging Face, MLX 4-bit |
| Bask2021/pointer-slot-decoding-0.3b-mcp | 302.831M base | no disponible | Precisión de referencia antes de la cuantización MLX | apache-2.0 (según paquete derivado) | Hugging Face |
| taobao-mnn/MNN-Pocket-0.3B | 302.831M ligados | no disponible | Modelo base del que deriva; sin datos de benchmarks en esta información | no disponible en esta información | Hugging Face |
| Alternativas generalistas de ~0,3B para tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes del mismo linaje; no se dispone de datos de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- No es un router conversacional zero-shot: se entrenó con 2.400 consultas sintéticas en inglés, con argumentos planos y sin datos en chino; el ajuste fino por dominio es obligatorio para uso real.
- En BFCL v3 live fuera de distribución (n=2.190), la cobertura de ejecución cae al 0,6% y el AUROC queda entre 0,32 y 0,54.
- El propio autor aclara que el paquete es una entrega de ingeniería y un prototipo de referencia, no una reclamación de estado del arte académico.
- El benchmark sintético MCP de N=600 presenta atajos de catálogo detectados en auditoría posterior; no debe citarse como rendimiento representativo.
- La garantía de 0% de alucinación fuera de catálogo no cubre la seguridad de la acción: hay que aplicar controles deterministas externos de acciones destructivas, rutas y permisos.
- Los runners genéricos (`mlx_lm.generate`, Ollama, LM Studio) no cargan las cabezas duales; sin el runner específico el modelo no funciona como PSD.
- La cuantización 4-bit W4A16 es PTQ con calibración sobre validación; puede degradar la precisión respecto al modelo base, aunque el informe la reporta como paridad para la tarea MCP.
- La licencia Apache 2.0 permite uso comercial con atribución y aviso de cambios, pero no se detallan restricciones adicionales sobre el modelo base en esta información.
- La longitud de contexto y el número de tokens de entrenamiento no están disponibles, lo que impide evaluar el comportamiento en conversaciones largas.

## Enlaces

- Hugging Face: https://huggingface.co/Bask2021/pointer-slot-decoding-0.3b-mcp-mlx-4bit
- Modelo base (variante sin cuantización MLX): https://huggingface.co/Bask2021/pointer-slot-decoding-0.3b-mcp
- Modelo base original: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
- Repositorio del proyecto: https://github.com/yes999zc/pointer-slot-decoding
- Release v1.3.1 y postmortem: https://github.com/yes999zc/pointer-slot-decoding/releases/tag/v1.3.1
- Informe técnico (inglés): https://github.com/yes999zc/pointer-slot-decoding/releases/download/v1.3.1/tech_report_en.pdf
- Informe técnico (chino): https://github.com/yes999zc/pointer-slot-decoding/releases/download/v1.3.1/tech_report_zh.pdf
