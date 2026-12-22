# hxyulin/laminar-lm-458m-agent

## Resumen

laminar-lm-458m-agent es un transformer decoder-only de 458 millones de parámetros desarrollado por hxyulin y entrenado desde cero en una única GPU RTX 5090 (3,17B tokens en 9,33 horas). Está especializado en tool calling con salida JSON estricta, razonamiento encadenado conciso y calibración de honestidad (abstención ante preguntas no respondibles). Su relevancia radica en que demuestra que un modelo de menos de 500M de parámetros puede alcanzar tasas altas de validez en tareas estructuradas (97,0% de JSON válido en tool calling, 100% de abstención en prompts ficticios) mediante post-entrenamiento con SFT multi-habilidad y DAPO-GRPO verificable de 5 ejes.

La arquitectura emplea 24 capas, dimensión de embedding 1280, 20 cabezas de atención con GQA 5:1 (4 cabezas KV), MLP con ratio 4 y activación ReLU², vocabulario BPE de 32.768 tokens y embeddings atados. Incorpora innovaciones como RoPE half-split con base 100k, RMSNorm sin parámetros, QK-Norm, AttnGate por cabeza, Value Residual por cabeza KV, skip x0 y escalas de rama aprendibles. El preentrenamiento combina objetivos autorregresivos y JEPA híbridos con el optimizador MuonH.

Se distribuye en safetensors BF16 (861 MB) para Python y Rust nativo, y en shards Q4_0/Q8_0 (264 MB) para ejecución local en navegador mediante Rust/WASM y WebGPU/WebGL2. La licencia es MIT + NO CLAUDE (MITNC-1.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (24 capas, n_embd=1280, n_head=20, n_kv_head=4 GQA 5:1, MLP ratio 4 ReLU²) |
| Parametros totales | 458M (451.502.172 según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (safetensors), Q4_0 (trunk) y Q8_0 (embeddings) en shards WebGPU con group-32 |
| Idiomas soportados | Inglés (en) |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE) |
| Formato de pesos | safetensors (BF16 + FP32 scalars), shards binarios Q4_0/Q8_0 para WebGPU, tokenizer tiktoken/BPE |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 24 capas, dimensión 1280, 20 cabezas de atención y 4 cabezas KV (GQA 5:1), MLP con ratio 4 y activación ReLU², vocabulario de 32.768 tokens con embeddings atados. Incluye half-split RoPE con base 100k, RMSNorm sin parámetros, QK-Norm, AttnGate por cabeza, Value Residual por cabeza KV (v0), skip x0 y escalas de rama aprendibles (alpha_attn/alpha_mlp). El preentrenamiento se realizó con el optimizador MuonH y un objetivo híbrido autorregresivo/JEPA sobre 3,17B tokens en 9,33 horas en una RTX 5090.

El post-entrenamiento combina SFT multi-habilidad con DAPO-GRPO verificable de 5 ejes, orientado a cuatro competencias: tool calling con JSON estricto, honestidad calibrada (abstención ante prompts no respondibles), razonamiento CoT conciso con etiquetas think y seguimiento de instrucciones/código. El modelo genera tool calls dentro de etiquetas tool_call y razonamiento dentro de etiquetas think.

## Capacidades

- Tool calling / function calling con salida JSON estricta (etiquetas tool_call): 97,0% de JSON válido, 70,5% de tool match, 53,5% de llamada exacta, 4,0% de falsos positivos.
- Honestidad calibrada y anti-alucinación: 100,0% de abstención en prompts ficticios o no respondibles; 6,9% de tasa global de alucinación.
- Razonamiento CoT conciso con etiquetas think: 98,0% de etiquetas válidas; 18,5% en SVAMP y 8,0% en GSM8K.
- Seguimiento de instrucciones: 47,9% de restricciones IFEval cumplidas (36,0% con todas aprobadas en modo estricto).
- Generación de código: 96,7% de validez sintáctica en Python.
- Generación de texto en inglés.
- Ejecución local en navegador mediante Rust/WASM y WebGPU/WebGL2.
- No se documentan capacidades de visión, audio, agentes multi-paso autónomos ni multilingüismo más allá del inglés.

## Casos de uso

- Enrutado de llamadas a herramientas en asistentes ligeros: el modelo emite JSON válido en el 97,0% de los casos dentro de etiquetas tool_call, lo que permite integrarlo como planificador de function calling en pipelines donde no cabe un modelo grande.
- Validación de entradas y abstención en sistemas de FAQ: con 100,0% de abstención ante preguntas no respondibles y 6,9% de alucinación global, es adecuado para filtros previos que deciden si derivar a un humano o a un modelo mayor.
- Ejecución local en navegador para demos y prototipos: los shards Q4_0/Q8_0 (264 MB) con runtime Rust/WASM y WebGPU/WebGL2 permiten inferencia 100% local sin servidor, útil para demos interactivas y entornos con restricciones de privacidad.
- Generación asistida de código Python en editores o linters: el 96,7% de validez sintáctica lo hace viable como autocompletado o generador de snippets que se validan posteriormente con un parser.
- Razonamiento matemático de baja complejidad: con 18,5% en SVAMP y 8,0% en GSM8K, puede emplearse en tareas aritméticas simples o como componente de cadenas de verificación, no en problemas complejos.
- Cumplimiento de restricciones de formato en pipelines de extracción: el 47,9% de restricciones IFEval cumplidas permite usarlo en extracción estructurada con validación posterior, siempre que se acepte una tasa de fallo significativa.
- Despliegue en dispositivos con recursos limitados: 458M de parámetros en BF16 (861 MB) o cuantizado Q4_0/Q8_0 (264 MB) cabe en GPUs de gama media y en entornos edge.

## Benchmarks y rendimiento

| Benchmark / metrica | Resultado |
|---|---|
| JSON válido en tool calling | 97,0% |
| Tool match | 70,5% |
| Llamada exacta | 53,5% |
| Tasa de falsos positivos en tool calling | 4,0% |
| Abstención en prompts ficticios/no respondibles | 100,0% |
| Tasa global de alucinación | 6,9% |
| Etiquetas think válidas | 98,0% |
| SVAMP | 18,5% |
| GSM8K | 8,0% |
| IFEval (restricciones cumplidas) | 47,9% |
| IFEval (todas aprobadas, estricto) | 36,0% |
| Validez sintáctica Python | 96,7% |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB en BF16 (861 MB de pesos) más overhead de activaciones y KV cache; aproximadamente 300-400 MB en Q4_0/Q8_0 (264 MB de shards).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para BF16; el modelo se entrenó en una RTX 5090, pero la inferencia cabe en GPUs consumer de gama media y baja.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en entornos integrados con WebGPU.
- Opciones de despliegue: Python con el paquete laminar-lm, Rust nativo con laminar-infer, y navegador mediante Rust/WASM con Laminar WebGPU/WebGL2. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. Como referencia estructural, el modelo comparte rango de parámetros (458M) con modelos pequeños de tool calling como Qwen2.5-0.5B o SmolLM2-360M, pero no hay datos de rendimiento comparativo en la ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| laminar-lm-458m-agent | 458M | No disponible | MITNC-1.0 | Hugging Face, demo WebGPU |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se documenta multilingüismo.
- La tasa de llamada exacta en tool calling es del 53,5%, y el tool match del 70,5%: no es fiable para producción sin validación posterior.
- El rendimiento matemático es bajo (18,5% en SVAMP, 8,0% en GSM8K), lo que limita su uso en razonamiento numérico.
- El cumplimiento estricto de IFEval es del 36,0%, insuficiente para pipelines que exijan formato garantizado.
- La tasa global de alucinación del 6,9% requiere mecanismos de verificación en aplicaciones sensibles.
- La licencia MITNC-1.0 incluye la cláusula "NO CLAUDE", que restringe el uso con productos de Anthropic; revisar el archivo LICENSE antes de uso comercial.
- La longitud de contexto no está documentada, lo que impide planificar conversaciones multi-turno largas.
- El modelo tiene 35 descargas y 0 likes en el Hub, sin validación comunitaria extensa.
- No se documentan sesgos específicos, pero al ser entrenado desde cero con 3,17B tokens, la cobertura de dominios y la robustez fuera de distribución son limitadas.

## Enlaces

- Hugging Face: https://huggingface.co/hxyulin/laminar-lm-458m-agent
- Demo en navegador: https://hxyulin.github.io/laminar-lm/
- Repositorio de preentrenamiento y post-entrenamiento: https://github.com/hxyulin/laminar-lm
- Repositorio de kernel DSL y compilador WebGPU/WebGL2: https://github.com/hxyulin/laminar
