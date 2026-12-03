# jesdga/Qwen3.6-35B-A3B-Basalt

## Resumen

Qwen3.6-35B-A3B-Basalt es un artefacto de pesos cuantizados y reempaquetados del modelo Qwen/Qwen3.6-35B-A3B de Qwen, preparado por el desarrollador jesdga para su motor de inferencia local Basalt. No es un fine-tune ni un modelo nuevo: es el checkpoint oficial en BF16 (revision `345d467b`) convertido a un unico fichero autocontenido de 22,6 GB (21,1 GiB) que incluye pesos, tokenizador, plantilla de chat, torre de vision y el drafter MTP propio del modelo. Su relevancia es practica: permite ejecutar un MoE de 35B parametros totales en una sola tarjeta NVIDIA Blackwell (sm_120) con todos los pesos residentes en VRAM.

El modelo base es un transformer con arquitectura MoE (256 expertos enrutados por capa, top-8) e hibridacion con capas GDN (Gated DeltaNet, atencion lineal), segun los datos del artefacto. La ventana de contexto alcanza 262.144 tokens mediante `--max-context`, con 8.192 por defecto, y el motor admite cache KV en int8 o nvfp4 para reducir su huella.

La cuantizacion empleada es mixta: expertos enrutados en NVFP4, matrices de atencion/GDN/experto compartido en Q8_0, router y embeddings en BF16, y cabeza de salida en F8_E4M3 con escala FP32 por fila. El autor reporta una divergencia respecto al BF16 en vLLM de KLD 0,0119 ± 0,0004 y una coincidencia top-1 del 96,82 ± 0,10% sobre 417 conversaciones, lo que sitúa la perdida de calidad en un rango bajo para una cuantizacion de 4 bits en los expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas GDN (atencion lineal) y torre de vision; 256 expertos enrutados por capa, top-8 |
| Parametros totales | 35B (derivados del nombre del modelo base; no confirmado en la informacion disponible) |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun nomenclatura del modelo base) |
| Longitud de contexto | Hasta 262.144 tokens (`--max-context`); 8.192 por defecto |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q8_0 (atencion, GDN, experto compartido), BF16 (router, gate, embeddings), F8_E4M3 con escala FP32 por fila (cabeza de salida) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos); motor Basalt bajo licencia MIT |
| Formato de pesos | `.basalt` (fichero unico autocontenido, 22,6 GB / 21,1 GiB) |
| SHA-256 del fichero | `57fca1e920fce077e917c5a9d3b9e9f7052a2d94c627d67a8c26ef6472bbd536` |
| Version minima del motor | Basalt 0.6.1 o superior |
| Hardware objetivo | NVIDIA Blackwell (sm_120); una sola tarjeta, modos multi-GPU rechazados para este modelo |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B combina capas de atencion con capas GDN (Gated DeltaNet), una forma de atencion lineal que reduce el coste computacional en contextos largos, y una capa MoE con 256 expertos enrutados y seleccion top-8 por token. El artefacto incluye ademas una torre de vision y un drafter MTP (Multi-Token Prediction) que es una capa propia del modelo original, no un modelo auxiliar externo.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni las etapas de alineacion (RLHF, DPO) del modelo base en la informacion proporcionada. El proceso aplicado por jesdga es exclusivamente de cuantizacion y reempaquetado: los expertos se redondearon de BF16 a NVFP4 en GPU, las matrices de atencion y GDN se almacenaron en Q8_0, y la cabeza de salida se guardo en F8_E4M3 con escala por fila. La innovacion tecnica destacable es la decodificacion especulativa mediante el drafter MTP, activada por defecto, cuyos tokens son verificados por el modelo principal, de modo que la salida es la del modelo y no la del drafter.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional, con modo "thinking" desactivable (la evaluacion de calidad se realizo con thinking off).
- Generacion de codigo y salida estructurada; el autor reporta una tasa de aceptacion del drafter del 98,3% en decodificacion de salida estructurada.
- Capacidades de vision gracias a la torre de vision incluida en el fichero.
- Soporte multilingue, segun la suite de calidad del autor que incluye conversaciones multilingues (idiomas concretos no disponibles).
- Tool calling / function calling, evaluado en la suite de calidad del motor.
- Razonamiento multi-paso y contextos largos de hasta 262.144 tokens.
- Decodificacion especulativa integrada mediante drafter MTP propio.
- API compatible con OpenAI y Anthropic a traves del motor Basalt.

## Casos de uso

- Asistente conversacional local con contexto largo: el modelo puede mantener conversaciones multi-turno sobre documentos extensos gracias a su ventana de hasta 262.144 tokens, con cache KV en int8 o nvfp4 para contener el consumo de VRAM en una sola tarjeta Blackwell.
- Generacion de codigo en pipelines de desarrollo: la alta aceptacion del drafter en salida estructurada (98,3%) y el soporte de tool calling lo hacen adecuado para autocompletado y generacion de parches con formato fijo, servido via API compatible con OpenAI.
- Analisis de documentos con vision: la torre de vision incluida permite procesar imagenes y paginas escaneadas junto con texto en el mismo fichero, sin dependencias adicionales.
- Agentes con razonamiento multi-paso: el soporte de function calling y la ventana de contexto permiten encadenar llamadas a herramientas y mantener el estado intermedio dentro del contexto.
- Despliegue en estacion de trabajo con GPU consumer de gama alta: con 21,1 GiB de pesos en NVFP4 cabe en una RTX 5090, lo que habilita prototipado e inferencia local sin infraestructura de centro de datos.
- Evaluacion de precision de cuantizaciones: el autor publica la suite de calidad y el dataset de referencia, lo que permite reproducir la comparacion NVFP4 frente a BF16 en vLLM para validar la perdida de calidad antes de adoptar el artefacto en produccion.
- Sustitucion de BF16 en vLLM por un motor especializado: para equipos con Blackwell que necesitan mayor throughput de decodificacion que un despliegue BF16 convencional, con 544 tok/s en conversacion y 1.005 tok/s en salida estructurada en una RTX 5090.

## Benchmarks y rendimiento

Rendimiento de inferencia medido con `basalt-bench --seed 1 -r 2` en una RTX 5090 a 400 W, con `--kv int8` y drafter MTP por defecto:

| Prueba | tok/s | Aceptacion del drafter |
|---|---:|---:|
| Lectura de prompt, 16K tokens | 25.517 | no aplica |
| Decodificacion, conversacion | 544 | 68,3% |
| Decodificacion, salida estructurada | 1.005 | 98,3% |
| Decodificacion, prosa | 503 | 62,3% |

Calidad frente al modelo BF16 de Qwen en vLLM, sobre la suite de calidad de Basalt (417 conversaciones de chat, codigo, razonamiento, multilingue, tool-call y contexto largo; 190.794 tokens puntuados; greedy, thinking off):

| Metrica | Valor |
|---|---|
| KLD media | 0,0119 ± 0,0004 |
| Coincidencia top-1 | 96,82 ± 0,10% |
| Ratio de perplejidad | 1,0113 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 21,1 GiB de pesos en NVFP4, mas cache KV; con `--kv int8` o `--kv nvfp4` la cache se reduce respecto a FP16.
- GPU objetivo: NVIDIA Blackwell (sm_120). El autor cita explicitamente la RTX 5090 como tarjeta validada; una sola tarjeta, con modos multi-GPU rechazados para este modelo.
- Cabe en GPU consumer: si, en RTX 5090 (32 GB de VRAM) con margen para cache KV y contexto extendido; no se garantiza en tarjetas de 24 GB por el tamano de pesos mas cache.
- Despliegue: exclusivamente mediante el motor Basalt (version 0.6.1 o superior), que expone API compatible con OpenAI y Anthropic. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Throughput: 544 tok/s en conversacion, 1.005 tok/s en salida estructurada y 503 tok/s en prosa en RTX 5090 a 400 W; lectura de prompt de 16K tokens a 25.517 tok/s.
- Descarga: `hf download jesdga/Qwen3.6-35B-A3B-Basalt Qwen3.6-35B-A3B-NVFP4.basalt --local-dir models`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Basalt (este) | 35B totales, ~3B activos | 262.144 | `.basalt`, NVFP4 + Q8_0 + BF16 | Apache-2.0 | Hugging Face, motor Basalt |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales, ~3B activos | no disponible | safetensors BF16 | Apache-2.0 | Hugging Face, vLLM y otros motores |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion relevante es contra el checkpoint BF16 original: misma arquitectura y misma licencia, con la diferencia de que el artefacto Basalt ocupa 22,6 GB frente al BF16 y requiere un motor especifico para Blackwell. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es una version oficial de Qwen: es una modificacion (cuantizacion y reempaquetado) distribuida bajo la misma licencia Apache-2.0, sin soporte del fabricante original.
- Dependencia total del motor Basalt 0.6.1 o superior y de GPU NVIDIA Blackwell (sm_120); no se puede ejecutar en vLLM, llama.cpp, Ollama ni TGI, ni en GPU Ampere, Ada o anteriores.
- Modos multi-GPU rechazados para este modelo: el despliegue queda limitado a una sola tarjeta.
- Perdida de calidad por cuantizacion: KLD 0,0119 y coincidencia top-1 del 96,82% frente a BF16, con ratio de perplejidad 1,0113; aceptable para muchos usos, pero no identico al modelo original.
- La evaluacion de calidad se realizo con thinking off y decodificacion greedy; el comportamiento con thinking activo o muestreo no esta documentado.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; deben asumirse los del modelo base Qwen3.6-35B-A3B.
- Idiomas soportados no especificados; la suite de calidad incluye conversaciones multilingues pero no detalla que idiomas.
- El contexto maximo de 262.144 tokens requiere ajustar `--max-context` y consume VRAM adicional para la cache KV, incluso con int8 o nvfp4.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el artefacto y el motor Basalt se distribuye aparte bajo MIT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jesdga/Qwen3.6-35B-A3B-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Web del proyecto Basalt: https://basalt.jgulfo.com
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentacion del modelo en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen36-35b-a3b.md
- Suite de calidad: https://github.com/jesdga95/basalt/blob/main/docs/precision/quality-suite.md
- Dataset de referencia de calidad: https://huggingface.co/datasets/jesdga/basalt-quality-v2
