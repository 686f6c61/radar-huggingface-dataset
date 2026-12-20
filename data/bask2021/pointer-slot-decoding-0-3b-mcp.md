# Bask2021/pointer-slot-decoding-0.3b-mcp

## Resumen

Pointer-Slot Decoding (PSD) 0.3B MCP es un checkpoint de 0,3B parámetros publicado por Bask2021 que implementa una técnica de decodificación estructurada orientada a la ejecución de herramientas (tool calling) en el protocolo MCP (Model Context Protocol). Está construido sobre el modelo base `taobao-mnn/MNN-Pocket-0.3B` (arquitectura Qwen3, 361,6M parámetros, licencia Apache-2.0) y añade cabezas externas en FP32 de tan solo 2,04 MB que permiten tomar decisiones de pointer y de cascada sobre un único backbone causal y una única caché KV.

La propuesta técnica central es doble: por un lado, evita la expansión del vocabulario y las máscaras de atención 2D personalizadas reutilizando tokens de control del tokenizer con escape determinista; por otro, incorpora una salida temprana de cero tokens que termina en la etapa 1 cuando el modelo decide abstenerse o escalar, reduciendo la latencia de abstención frente a la ejecución completa. El checkpoint se entrenó y evaluó sobre el benchmark `bfcl_mcp` de 32 servidores MCP no vistos, con N_test=600.

Su relevancia radica en que demuestra que un modelo de 0,3B puede alcanzar un 74,67% de exactitud end-to-end en selección y ejecución de herramientas MCP con un 0,00% de alucinación fuera de catálogo, lo que lo hace interesante para despliegues en el borde (edge AI) donde el coste de inferencia y la latencia importan. No obstante, requiere runners personalizados porque los motores genéricos compatibles con OpenAI no montan las cabezas pointer de la etapa 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3) con cabezas externas FP32 de pointer multi-etiqueta y compuerta de cascada |
| Parametros totales | 361,6M (backbone) + 509.984 parámetros en cabezas externas FP32 (2,04 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, W4A16 (PTQ y QAT, cuantización afín de grupo 64) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (backbone en bfloat16; cabezas en float32) |

## Arquitectura y entrenamiento

El modelo se apoya en un backbone causal estándar (Qwen3, 361,6M parámetros) sobre el que se acoplan dos cabezas externas en FP32: una cabeza pointer bilineal multi-etiqueta con unit-RMSNorm (1,837 MB) y un MLP de compuerta de cascada con margen de frontera `Δ_bnd` (0,203 MB). La decodificación pointer-slot permite seleccionar herramientas y argumentos mediante pointers sobre el catálogo en lugar de generar tokens libres, lo que elimina la expansión de vocabulario y las máscaras de atención 2D personalizadas. La compuerta de cascada decide en la etapa 1 si el modelo debe abstenerse o escalar, produciendo una salida temprana con cero tokens decodificados.

El entrenamiento se realizó en tres etapas: Stage-3A a Stage-3B con LoRA fusionado y anclaje KL (`lambda_kl=0.50`), y Stage-3C con QAT W4A16 mediante Self-OPD. Los datos provienen del benchmark `bfcl_mcp` de 32 servidores MCP no vistos, con N_train=2400, N_valid=480 y N_test=600, y se aplicó una auditoría de fuga (`leakage_audit=True`). La calibración se ajustó únicamente sobre validación mediante temperature scaling.

## Capacidades

- Generación de texto y ejecución estructurada de llamadas a herramientas en el protocolo MCP.
- Selección de herramienta (Tool-ID) y extracción de argumentos mediante pointer-slot decoding.
- Llamadas a herramientas en paralelo (parallel tool calling).
- Abstención explícita y escalado ante consultas fuera de catálogo, con salida temprana de cero tokens.
- Modo de ejecución con cuantización W4A16 (PTQ y QAT) para despliegue en el borde.
- Soporte multilingüe limitado a inglés y chino.
- Razonamiento multi-paso dentro del flujo de ejecución estructurada (cascada de etapas).
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Enrutado de herramientas en asistentes MCP: el modelo selecciona la herramienta correcta entre un catálogo de 32 servidores MCP no vistos con un 82,17% de exactitud en Tool-ID, integrándose en un orquestador que despacha la llamada.
- Ejecución de llamadas en paralelo: con un 73,20% de exactitud en parallel exact, es adecuado para agentes que necesitan invocar varias herramientas en una sola turno, como consultas combinadas a APIs de datos y calendario.
- Filtrado y abstención en el borde: la salida temprana de cero tokens en abstención (51,47 ms p50 en L4 frente a 801,46 ms en ejecución) permite descartar consultas fuera de catálogo antes de invocar el modelo grande, ahorrando coste en dispositivos con recursos limitados.
- Despliegue en dispositivos edge: el checkpoint W4A16 QAT ocupa unos 578 MB en bfloat16 y está pensado para CUDA, Apple MPS o CPU, lo que facilita su integración en gateways locales de agentes.
- Puerta de seguridad frente a alucinación de herramientas: con un 0,00% de alucinación fuera de catálogo y un 0,00% de error en vecinos cercanos, sirve como capa de validación previa a la ejecución de acciones potencialmente peligrosas.
- Evaluación de técnicas de decodificación estructurada: el paquete incluye `results_summary.json` con métricas verificadas (N=600, K=32, 3 semillas) y `demo.py`, útil como referencia reproducible para investigadores que comparen pointer-slot decoding con gramática restringida (GBNF).
- Clasificación de intención con calibración: las métricas de calibración (Brier=0,1820, ECE=0,1401 en bf16) permiten usar las probabilidades de la compuerta de cascada para umbralizar decisiones en producción.

## Benchmarks y rendimiento

Evaluación sobre el checkpoint exacto liberado en NVIDIA L4 24GB, K=32 servidores MCP no vistos, N_test=600:

| Variante | Precisión / Backend | E2E Exact (%) | Tool-ID Exact (%) | Arg EM (%) | Parallel Exact (%) | Abstención (%) | Alucinación (%) | Error vecino cercano (%) | Cold Exec p50 (ms) | Cold Abstain p50 (ms) |
|---|---|---|---|---|---|---|---|---|---|---|
| `pointer_only` | bf16 | 25,67 | 82,50 | N/A | N/A | 100,00 | 0,00 | 0,00 | 62,33 | 62,17 |
| `psd_bf16` | bf16 | 74,67 | 82,17 | 75,38 | 73,20 | 100,00 | 0,00 | 0,00 | 801,46 | 51,47 |
| `psd_ptq_w4a16` | ptq_w4a16 (fake quant simulada) | 70,00 | 80,50 | 69,23 | 58,76 | 100,00 | 0,00 | 0,00 | 790,90 | 52,40 |
| `psd_qat_w4a16` | qat_w4a16 (fake quant simulada) | 70,00 | 80,50 | 69,23 | 58,76 | 100,00 | 0,00 | 0,00 | 820,05 | 52,46 |

Calibración (temperature scaling ajustado solo en validación): `psd_bf16` Brier=0,1820, ECE=0,1401, NLL=0,5684; `psd_qat_w4a16` Brier=0,2278, ECE=0,1899, NLL=0,7052.

## Requisitos de hardware

- VRAM estimada: el backbone en bfloat16 ocupa unos 578 MB; las cabezas FP32 añaden 2,04 MB. Con activaciones y caché KV, la inferencia cabe holgadamente en GPUs de 8 GB o menos.
- GPU recomendadas: NVIDIA L4 24GB (entorno de evaluación oficial), A100, H100; también funciona en Apple MPS y CPU según `demo.py`.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4070 o RTX 4090, dado el tamaño reducido del modelo.
- Opciones de despliegue: no es compatible out-of-the-box con Ollama, LM Studio, vLLM vanilla ni oMLX, porque estos runners no montan las cabezas pointer de la etapa 1. Es necesario usar `demo.py` incluido o la clase `PSDPredictor` del repositorio `yes999zc/pointer-slot-decoding`.
- Latencia: en L4, ejecución completa p50 de 801,46 ms (bf16) y abstención p50 de 51,47 ms (bf16), con una mejora de 15,6× en abstención fría frente a ejecución fría. El autor reporta entre 3,05× y 3,42× de mejora en abstención caliente frente a AR+GBNF en benchmarks de 0,3B a 4B.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pointer-Slot Decoding 0.3B MCP (este) | 361,6M + 2,04 MB cabezas | No disponible | Tool calling MCP con pointer-slot y salida temprana | Apache-2.0 | Hugging Face, ModelScope, GitHub |
| MNN-Pocket-0.3B (base) | 361,6M | No disponible | LLM causal Qwen3 generalista | Apache-2.0 | Hugging Face |
| Modelos con decodificación gramatical (AR+GBNF) | Variable (0,3B–4B en el paper) | Variable | Generación autoregresiva restringida por gramática | Variable | Según modelo |

El autor reporta que la abstención caliente de PSD es entre 3,05× y 3,42× más rápida que AR+GBNF en el rango 0,3B–4B, pero no se dispone de una comparativa directa de exactitud frente a otros modelos concretos en la información proporcionada.

## Limitaciones y advertencias

- Requiere runners personalizados: los motores genéricos compatibles con OpenAI (Ollama, LM Studio, vLLM vanilla, oMLX) no pueden montar las cabezas pointer de la etapa 1, lo que limita su integración directa en infraestructuras estándar.
- Idiomas limitados a inglés y chino; no hay soporte documentado para castellano ni otros idiomas.
- La evaluación se realizó únicamente sobre el benchmark `bfcl_mcp` de 32 servidores MCP no vistos; el rendimiento fuera de ese dominio no está verificado.
- La cuantización W4A16 reduce la exactitud end-to-end de 74,67% a 70,00% y la exactitud en llamadas paralelas de 73,20% a 58,76%, con un empeoramiento de la calibración (ECE de 0,1401 a 0,1899).
- Las métricas de cuantización se obtuvieron con cuantización simulada en bf16 (`simulated_bf16_fake_quant`), no con kernels W4A16 reales, por lo que el rendimiento en producción con cuantización real puede diferir.
- Riesgo de alucinación fuera de catálogo reportado como 0,00% en el benchmark, pero no hay garantía fuera de las condiciones evaluadas.
- El modelo es de tamaño reducido (0,3B), por lo que su capacidad de razonamiento general y de generación libre es limitada frente a modelos mayores.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `taobao-mnn/MNN-Pocket-0.3B`.

## Enlaces

- Hugging Face: https://huggingface.co/Bask2021/pointer-slot-decoding-0.3b-mcp
- Página del proyecto: https://yes999zc.github.io/pointer-slot-decoding/
- Repositorio GitHub: https://github.com/yes999zc/pointer-slot-decoding
- DOI Zenodo: https://doi.org/10.5281/zenodo.25436807
- Espejo en ModelScope: https://www.modelscope.ai/models/CONG_ZHANG/pointer-slot-decoding-0.3b-mcp
- Modelo base: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
