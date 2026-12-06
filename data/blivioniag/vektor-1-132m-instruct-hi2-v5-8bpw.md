# BlivionIaG/Vektor-1-132M-Instruct-HI2-v5-8bpw

## Resumen

Vektor-1-132M-Instruct-HI2-v5-8bpw es una exportación cuantizada del modelo conversacional Vektor-1-132M-Instruct, desarrollado por BlivionIaG. Se trata de un modelo de lenguaje de tipo transformer, entrenado desde cero con aproximadamente 132 millones de parámetros y una ventana de contexto de 32k tokens mediante YaRN, orientado a chat y tool calling. Esta versión concreta aplica el formato de cuantización propietario HI2 v5.0 a 8 bits por peso (8 bpw), calibrado específicamente para GPUs AMD con arquitectura RDNA2 (gfx1030).

La relevancia de esta ficha radica en que el modelo combina un tamaño reducido (apto para hardware de consumo) con capacidades de conversación multi-turno y function calling, además de una cuantización que reduce el artefacto de pesos de 529,9 MB en FP32 a 184,6 MB sin degradación significativa del rendimiento. Según los datos del autor, la retención en benchmarks de razonamiento de sentido común y la fidelidad de logits se mantienen muy cercanas a la referencia FP32.

El modelo base fue entrenado con 2,72 mil millones de tokens acumulados en 114,39 horas sobre una única GPU AMD Vega 56, un dato que ilustra su orientación a entornos de recursos limitados. La licencia Apache 2.0 facilita su uso comercial y su integración en pipelines de investigación y producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Vektor, `chipsterl`) |
| Parámetros totales | 132.471.389 (modelo base); 71.340.329 tensores cuantizados en el artefacto safetensors |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32k tokens (YaRN) |
| Tipos de cuantización | HI2 v5.0, 8 bpw (`plain8`, int8 con signo, `R_GROUP = 64`, 8,0448 bpw efectivos incluyendo metadatos en 48 matrices) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 184,6 MB; `config.json` con `quant_method: "hi2"`) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer decoder-only con atención multi-cabeza, embeddings atados (`wte` de 65536 × 768 en F16) y una ventana de contexto extendida a 32k tokens mediante YaRN. El entrenamiento acumuló 2,72 mil millones de tokens en 114,39 horas sobre una GPU AMD Vega 56, lo que sugiere un proceso de preentrenamiento de escala reducida pero cuidadosamente optimizado para hardware de consumo. La composición del dataset incluye corpus educativos y de código como FineWeb-Edu, FineWeb10B-GPT2, SmolLM-corpus, FineMath, OpenCoder FineWeb Code, The Stack Smol (XL y XS), Magicoder-Evol-Instruct, así como datos de function calling (Hermes Function Calling v1, Glaive Function Calling v2) y matemáticas (MetaMathQA).

La innovación técnica principal de esta exportación es el formato de cuantización HI2 v5.0, que aplica una rotación FWHT-256 en la entrada (qkv, attn_out, fc, proj) y una rotación selectiva FWHT-128 en la salida (attn_out, proj). La calibración se realizó con 65.536 tokens del conjunto `vektor-sft` mediante GPTQ con Hessiano en FP64, `act_order`, dos pasadas de refinamiento y un pulido final `col_scale`. Los tensores no cuantizados (normas, sesgos, `canon_*`, `attn_gate.w`, `residual_scalars`) se mantienen en F32, y el embedding atado en F16. El autor reporta una paridad de ida y vuelta exacta (diferencia máxima 0.0) tras recargar el modelo.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, con plantilla de chat propia (`<|system|>`, `<|user|>`, `<|assistant|>`, `<|end|>`).
- Tool calling y function calling estructurado, con etiquetas específicas `<|tool_call|>` y `<|tool_result|>`.
- Razonamiento de sentido común y respuesta a preguntas de conocimiento general a escala reducida.
- Generación de código, respaldada por datos de entrenamiento de OpenCoder, The Stack y Magicoder.
- Razonamiento matemático básico, con entrenamiento sobre MetaMathQA.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno dentro de la ventana de 32k tokens.
- No dispone de capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- **Asistentes conversacionales ligeros en local**: el modelo puede gestionar diálogos multi-turno en inglés dentro de su ventana de 32k tokens, adecuado para prototipos de chatbots que deben ejecutarse en GPUs de consumo sin depender de la nube.
- **Agentes con tool calling en pipelines de automatización**: gracias a su soporte de function calling con etiquetas dedicadas y una tasa de JSON válido del 97 % según el autor, puede integrarse en flujos que invocan APIs externas, consultas a bases de datos o herramientas de sistema.
- **Generación de código en entornos con recursos limitados**: su entrenamiento sobre corpus de código permite autocompletar fragmentos y generar funciones simples en editores o scripts de CI/CD donde no es viable desplegar modelos de mayor tamaño.
- **Enrutamiento y clasificación de intenciones**: el modelo puede usarse como clasificador de consultas o generador de respuestas cortas en sistemas de atención al cliente, aprovechando su bajo coste de inferencia y su capacidad de seguir instrucciones.
- **Investigación en cuantización**: esta exportación sirve como referencia para estudiar el impacto de la cuantización HI2 v5.0 a 8 bpw en modelos pequeños, comparando fidelidad de logits y retención de benchmarks frente al maestro FP32.
- **Despliegue en GPUs AMD RDNA2**: la calibración específica para `gfx1030` lo convierte en una opción para entornos con GPUs AMD (por ejemplo, RX 6000 series) donde otras cuantizaciones no están optimizadas.
- **Prototipado educativo y demos**: su tamaño reducido y licencia Apache 2.0 permiten usarlo en talleres, notebooks y demostraciones de tool calling sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados) y comparación con la referencia FP32 del modelo base:

| Benchmark | Split (N) | FP32 referencia | HI2 v5.0 (8 bpw) |
|---|---|---|---|
| ARC-Easy (`acc` / `acc_norm`) | test (2.376) | 43,06 % / 41,25 % | 43,14 % / 41,20 % |
| ARC-Challenge (`acc` / `acc_norm`) | test (1.172) | 21,42 % / 24,23 % | 21,33 % / 23,89 % |
| PIQA (`acc` / `acc_norm`) | validation (1.838) | 60,12 % / 60,61 % | 60,28 % / 60,55 % |
| WinoGrande (`acc`) | xl/validation (1.267) | 50,67 % | 50,43 % |
| SciQ (`acc` / `acc_norm`) | test (1.000) | 68,80 % / 67,50 % | 68,70 % / 67,30 % |
| LAMBADA OpenAI (`acc` / `ppl`) | test (5.153) | 30,91 % (137,92) | 30,84 % (137,79) |

Fidelidad de logits frente al maestro FP32 (2.048 tokens retenidos):

| Modo de ejecución | Max diff | Mean diff | KL divergence | Top-1 match |
|---|---|---|---|---|
| A16 (pesos dequantizados FP16/FP32) | 0,6303 | 0,04276 | 4,04e-04 | 98,88 % |
| A8 pertok (activaciones INT8 simétricas por token, `sdot4`) | 1,2420 | 0,06451 | 9,48e-04 | 98,58 % |

Tool calling retenido (100 turnos con herramienta + 50 sin herramienta, greedy):

| Métrica | FP32 referencia | HI2 v5.0 (8 bpw) |
|---|---|---|
| Tasa de JSON válido en tool call | 98,0 % | 97,0 % |
| Precisión del nombre de herramienta | 98,0 % | 97,0 % |
| Coincidencia exacta de llamada (nombre + args canónicos) | 94,0 % | 93,0 % |
| Tasa de falsos positivos sin herramienta | 0,0 % | 0,0 % |

## Requisitos de hardware

- **VRAM estimada para inferencia**: el artefacto de pesos ocupa 184,6 MB; con activaciones y caché KV para 32k tokens, la huella se mantiene por debajo de 1 GB en la mayoría de configuraciones.
- **GPU recomendadas**: el formato está calibrado para AMD RDNA2 (`gfx1030`, por ejemplo RX 6800/6900); también puede ejecutarse en GPUs NVIDIA (A100, H100, RTX 4090) mediante el runtime `chipsterl`/`hi2`, aunque sin las optimizaciones `sdot4` específicas de RDNA2.
- **GPU de consumo**: cabe holgadamente en cualquier GPU consumer moderna (RTX 3060 en adelante, RX 6600 en adelante) e incluso en iGPUs con suficiente memoria compartida.
- **Opciones de despliegue**: requiere las librerías del autor, `chipsterl` (`scripts/reference_model.py`) y `hi2` (`hi2.format_v5`); no hay soporte nativo documentado en vLLM, llama.cpp, Ollama ni TGI para el formato HI2 v5.0.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Vektor-1-132M-Instruct-HI2-v5-8bpw | 132M | 32k (YaRN) | Apache 2.0 | safetensors HI2 v5.0, runtime propio |
| SmolLM-135M-Instruct | 135M | 2k–8k (según variante) | Apache 2.0 | safetensors, GGUF, amplio soporte |
| Qwen2.5-0.5B-Instruct | 494M | 32k | Apache 2.0 | safetensors, GGUF, vLLM, Ollama |
| TinyLlama-1.1B-Chat | 1,1B | 2k | Apache 2.0 | safetensors, GGUF, amplio soporte |

El modelo se posiciona en la categoría de modelos pequeños (por debajo de 200M de parámetros) con contexto largo y tool calling. Frente a SmolLM-135M, ofrece una ventana de contexto notablemente mayor (32k frente a 2k–8k) y etiquetas dedicadas de tool calling, pero carece del ecosistema de despliegue y del soporte multilingüe de aquel. Frente a Qwen2.5-0.5B, es más pequeño y ligero, aunque con menor rendimiento absoluto esperado. No se dispone de benchmarks comparativos directos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- **Idioma**: solo soporta inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- **Rendimiento absoluto limitado**: con 132M de parámetros, los resultados en ARC-Challenge (21,33 %) y WinoGrande (50,43 %) están cerca del azar en tareas de razonamiento complejo; no es adecuado para tareas que requieran razonamiento profundo.
- **Riesgo de alucinación**: alto en preguntas de conocimiento factual, dado el tamaño reducido y la composición del corpus de entrenamiento.
- **Formato propietario**: la cuantización HI2 v5.0 requiere las librerías `chipsterl` e `hi2` del autor; no es compatible con runtimes estándar como llama.cpp, vLLM u Ollama, lo que limita su portabilidad.
- **Calibración específica para RDNA2**: las optimizaciones `sdot4` están pensadas para `gfx1030`; en otras arquitecturas el rendimiento puede degradarse o requerir el modo A16.
- **Benchmarks no verificados**: todos los resultados del model-index están marcados como `verified: false`; deben tratarse como declaraciones del autor.
- **Licencia**: Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las licencias de los datasets de entrenamiento subyacentes (algunos corpus de código pueden tener restricciones adicionales).
- **Madurez**: el repositorio tiene 0 descargas y 0 likes en el momento de la ficha, y fue creado en diciembre de 2026; se trata de un artefacto reciente y sin validación comunitaria.

## Enlaces

- [Hugging Face: BlivionIaG/Vektor-1-132M-Instruct-HI2-v5-8bpw](https://huggingface.co/BlivionIaG/Vektor-1-132M-Instruct-HI2-v5-8bpw)
- [Modelo base: BlivionIaG/Vektor-1-132M-Instruct](https://huggingface.co/BlivionIaG/Vektor-1-132M-Instruct)
- [Repositorio chipsterl](https://github.com/BlivionIaG/chipsterl)
- [Repositorio hi2](https://github.com/BlivionIaG/hi2)
