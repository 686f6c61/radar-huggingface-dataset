# Bask2021/pointer-slot-decoding-0.3b-mcp-mlx-4bit

## Resumen

Pointer-Slot Decoding (PSD) 0.3B MCP MLX 4-bit es un paquete de referencia publicado por el usuario Bask2021 que empaqueta el checkpoint `Bask2021/pointer-slot-decoding-0.3b-mcp` en formato MLX de 4 bits para Apple Silicon. Se construye sobre la arquitectura Qwen3 del modelo `taobao-mnn/MNN-Pocket-0.3B` (Apache-2.0) y demuestra la metodología Pointer-Slot Decoding, un esquema de decodificación estructurada que combina un backbone causal estándar con una cabeza externa de punteros y cascada de 2,04 MB en FP32 para enrutado en Stage-1 y salida temprana con 0 tokens generados.

El modelo está orientado a ejecución en el borde (edge AI) sobre chips Apple M1 a M4, con un peso total del núcleo de 169,15 MiB y sin dependencia de PyTorch en inferencia. Su caso de uso principal es el tool calling y la ejecución estructurada sobre catálogos MCP (Model Context Protocol) con K=32 herramientas, incluyendo capacidades de abstención contrafactual y ejecución paralela de dos herramientas.

Es relevante ahora porque propone una alternativa ligera y offline a los flujos de function calling basados en LLM de gran tamaño, mostrando latencias de extremo a extremo por debajo de 100 ms en modo warm KV sobre Apple M2 Ultra y una huella de memoria inferior a 500 MiB en RSS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen3 con cabeza externa de punteros y cascada (Pointer-Slot Decoding) |
| Parametros totales | Backbone 0.3B (etiqueta del modelo); cabeza externa dual FP32 de 509.984 parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit packed MLX (bits=4, group_size=64, mode="affine", 4,502 bits por peso efectivos); cabezas externas en FP32 sin cuantizar |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX): `model.safetensors` 4-bit packed y `dual_heads.safetensors` FP32 |

## Arquitectura y entrenamiento

El modelo mantiene un backbone causal 1D estándar basado en Qwen3 (heredado de `taobao-mnn/MNN-Pocket-0.3B`) y añade una cabeza externa de punteros y cascada en FP32 de 2,04 MB (`dual_heads.safetensors`, 509.984 parametros) que se monta durante la inferencia para realizar el enrutado en Stage-1 y permitir una salida temprana con 0 tokens generados cuando la consulta debe abstenerse o escalarse. La metodología PSD se presenta como agnóstica al dominio: la misma arquitectura de KV único puede adaptarse a espacios discretos de acciones como APIs de herramientas/MCP, controles GUI de escritorio, dispositivos de domótica o habilidades robóticas simplemente sustituyendo o reentrenando la cabeza de punteros.

El paquete es una cuantización PTQ (post-training quantization) a 4 bits del checkpoint original `psd_w4a16 (PTQ-floor)` con calibración W4A16 ajustada en validación y una política de selección registrada en `heads_meta.json`. El backbone cuantizado contiene 197 tensores `uint32` empaquetados (incluido `embed_tokens` con pesos atados) y 507 tensores BF16 de normalización, escala y sesgo, lo que reduce el tamaño del backbone de 578 MiB en BF16 a 162,60 MiB (factor 3,55×). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en ingles y chino.
- Tool calling y function calling estructurado sobre catálogos MCP con K=32 herramientas.
- Ejecución de una sola herramienta y ejecución paralela de dos herramientas en una misma consulta.
- Abstención contrafactual con salida temprana de 0 tokens cuando la consulta no corresponde a ninguna herramienta del catálogo.
- Escalado (escalate) controlado hacia etapas superiores cuando la confianza del enrutado es insuficiente.
- Decodificación estructurada mediante Pointer-Slot Decoding, con punteros a slots de acción en lugar de generación libre de texto.
- Inferencia offline en Apple Silicon con MLX, sin PyTorch en tiempo de ejecución.
- No se documentan capacidades de visión, audio, razonamiento matemático avanzado ni modo de pensamiento (etiquetas think).

## Casos de uso

- Automatización de operaciones cloud: el modelo puede recibir consultas como "invoke gcs -> presign url [bucket=..., key=...]" y enrutar directamente a la herramienta MCP correspondiente con los argumentos rellenos en los slots, gracias al catálogo K=32 y a la cabeza de punteros que evita generar texto libre.
- Asistentes de escritorio offline en Mac: al ejecutarse en MLX sobre Apple Silicon con 169 MiB de pesos y sin PyTorch, es adecuado para integrarse en aplicaciones nativas que necesitan invocar acciones del sistema o controles GUI sin conexión a red.
- Enrutado de agentes multi-herramienta: la capacidad de ejecución paralela de dos herramientas permite resolver consultas que requieren combinar dos llamadas MCP en una sola pasada, con latencia E2E p50 de 176,89 ms en modo warm KV sobre M2 Ultra.
- Filtrado y abstención en pipelines de atención al cliente: la salida temprana con 0 tokens (39,29 ms p50 en modo warm KV) permite descartar consultas fuera de dominio antes de invocar un LLM mayor, reduciendo coste y latencia.
- Domótica y control de dispositivos: la metodología PSD es agnóstica al dominio y permite sustituir la cabeza de punteros para adaptar el mismo backbone a un catálogo de dispositivos del hogar con acciones discretas.
- Prototipado de habilidades robóticas: la cabeza externa de 2,04 MB puede reentrenarse para mapear consultas a un espacio discreto de skills robóticas, manteniendo el backbone Qwen3 0.3B congelado y cuantizado en 4 bits.
- Evaluación de metodologías de decodificación estructurada: el paquete incluye un runner standalone (`demo_mlx_4bit.py`) y resultados de benchmark verificados, lo que facilita reproducir experimentos de PSD frente a generación libre.

## Benchmarks y rendimiento

Resultados medidos en Apple M2 Ultra con MLX puro y sin PyTorch (`torch_imported=false`):

| Metrica | Valor |
|---|---|
| Tamano backbone 4-bit MLX | 162,60 MiB (170,50 MB), 4,502 bpw, 3,55× menor que BF16 |
| Tamano cabezas duales FP32 | 1,95 MiB (2,04 MB), 509.984 parametros |
| Huella total del nucleo | 169,15 MiB (177,37 MB) |
| Tiempo de carga en GPU Metal | 380–441 ms |
| Peak RSS (demo standalone / eval N=600) | 402,9 MiB / 428,4 MiB |
| Peak memoria GPU Metal MLX (demo / eval N=600) | 415,7 MiB / 1.166,6 MiB |

Latencia por slice de trafico (catalogo MCP K=32, warm KV):

| Slice | Stage-1 p50 (ms) | Stage-2 p50 (ms) | E2E p50 (ms) | E2E p95 (ms) | Tokens generados medios |
|---|---|---|---|---|---|
| Abstain contrafactual (N=32) | 39,29 | 0,00 | 39,29 | 96,23 | 0,0 |
| Escalate (N=12) | 37,50 | 0,00 | 37,50 | 39,14 | 0,0 |
| Single-Tool Exec (N=24) | 36,86 | 45,28 | 79,80 | 118,22 | 10,75 |
| All Exec single + paralelo (N=32) | 37,31 | 61,20 | 101,88 | 320,26 | 20,88 |
| Parallel 2-Tool Exec (N=16) | 37,86 | 140,22 | 176,89 | 340,74 | 41,44 |
| All Exec cold prefill (N=32) | 87,09 | 58,24 | 157,40 | 436,57 | 22,69 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el nucleo completo ocupa 169,15 MiB en disco; en ejecucion el peak RSS medido es de 402,9 MiB en demo standalone y 428,4 MiB en evaluacion N=600, con pico de memoria GPU Metal de 415,7 MiB y 1.166,6 MiB respectivamente.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4) mediante el framework MLX; los benchmarks se midieron en Apple M2 Ultra.
- Cabe en cualquier Mac con chip Apple Silicon; no se documenta soporte para GPU NVIDIA, AMD ni CPU x86.
- Opciones de despliegue: runner standalone `demo_mlx_4bit.py` incluido en el repositorio, o la clase `MLXPSDPredictor` del repositorio `yes999zc/pointer-slot-decoding`. Los runners genericos como `mlx_lm.generate`, Ollama o LM Studio no montan `dual_heads.safetensors` y por tanto no ejecutan el flujo PSD completo.
- Latencia y throughput estimados: E2E p50 de 39,29 ms en abstención, 79,80 ms en ejecución de una herramienta y 176,89 ms en ejecución paralela de dos herramientas en modo warm KV; en cold prefill, 157,40 ms p50 para el conjunto de ejecución.
- Requisitos de software: Python 3.11 o superior, paquetes `mlx`, `mlx-lm`, `safetensors` y `numpy`; no requiere PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Pointer-Slot Decoding 0.3B MCP MLX 4-bit | 0.3B backbone + 509.984 params en cabezas | No disponible | MLX safetensors 4-bit | Apache-2.0 | Tool calling MCP con decodificacion por punteros |
| taobao-mnn/MNN-Pocket-0.3B | 0.3B | No disponible | No disponible | Apache-2.0 | Backbone Qwen3 base sobre el que se construye PSD |
| Bask2021/pointer-slot-decoding-0.3b-mcp | 0.3B | No disponible | No disponible | Apache-2.0 | Checkpoint original sin cuantizar en MLX 4-bit |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los runners genericos de LLM (`mlx_lm.generate`, Ollama, LM Studio) no cargan `dual_heads.safetensors`, por lo que no ejecutan el flujo PSD completo; es obligatorio usar `demo_mlx_4bit.py` o `MLXPSDPredictor`.
- El modelo esta restringido a Apple Silicon con MLX; no hay soporte documentado para CUDA, ROCm ni CPU.
- Solo soporta ingles y chino; no se documenta cobertura multilingue adicional.
- El alcance del recuento de parametros en Hugging Face figura como no verificado, por lo que el tamano "0.3B" debe tratarse como etiqueta del autor y no como dato confirmado.
- La cuantizacion 4-bit PTQ puede degradar la precision del enrutado en consultas ambiguas o con argumentos complejos; se recomienda validar la politica de seleccion de `heads_meta.json` en el dominio de despliegue.
- El catalogo MCP de demostracion tiene K=32 herramientas; ampliar K puede afectar a la latencia y a la precision del enrutado, aunque no se documentan mediciones para K mayores.
- Riesgo de alucinacion en generacion de texto libre: el modelo esta optimizado para decodificacion estructurada por punteros, no para generacion abierta de calidad.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base `taobao-mnn/MNN-Pocket-0.3B` tambien es Apache-2.0, por lo que no se identifican restricciones adicionales conocidas.
- No hay informacion sobre sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Bask2021/pointer-slot-decoding-0.3b-mcp-mlx-4bit
- Modelo base: https://huggingface.co/Bask2021/pointer-slot-decoding-0.3b-mcp
- Backbone original: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
- Repositorio de la metodologia PSD: https://github.com/yes999zc/pointer-slot-decoding
- Mirror en ModelScope: `CONG_ZHANG/pointer-slot-decoding-0.3b-mcp-mlx-4bit`
