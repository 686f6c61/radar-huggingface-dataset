# Aitherium/AitherCore-14B-Hadamard-PTQ2_A32

## Resumen
AitherCore-14B-Hadamard-PTQ2_A32 es una compresion cuantizada en formato GGUF del modelo denso Ministral-3-14B-Instruct-2512-BF16 de Mistral AI, publicada por Aitherium. Se trata de un checkpoint de 40 capas con arquitectura transformer densa GQA (Grouped Query Attention) que aplica una rotacion Hadamard (`H_128`) sobre las matrices FFN y una cuantizacion post-entrenamiento de 2,5 bits por peso (`PTQ2_A32`), reduciendo el peso del modelo de 27,89 GB en BF16 a 4,57 GiB.

El modelo esta disenado para ejecucion en una unica GPU de consumo (12 GiB o menos) mediante el runtime propio `awzeal-core`, escrito en C/CUDA sin dependencia de PyTorch, con soporte nativo de FlashAttention-2 y LoRAs FP16 pre-Hadamard intercambiables en caliente. Su relevancia practica reside en que permite servir un modelo de 14B con contexto heredado de 256K y tokenizer Tekken de 131K tokens en hardware de portatil, manteniendo velocidades de decodificacion de ~31 tok/s.

La ficha describe la variante PTQ2_A32 base (`4,57 GiB`), que segun la model card obtiene 0,3070 en el benchmark propietario AitherBench (225 items) y 3/6 en sondas de codigo, frente a la variante Mixed del mismo autor (`6,04 GiB`) que alcanza 0,6636.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa GQA, 40 capas, base Mistral 3 (Ministral-3-14B) |
| Parametros totales | 14B (heredados del modelo base; no verificados en el repo GGUF) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens (heredada del modelo base) |
| Tipos de cuantizacion | PTQ2_A32 con rotacion Hadamard `H_128` sobre FFN (~2,5 bits/peso); variante Mixed con atencion en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | ORRL-1.0 (licencia propia del autor, distinta de la Apache-2.0 del modelo base) |
| Formato de pesos | GGUF (`AitherCore-14B-Hadamard-PTQ2_A32.gguf`, 4,57 GiB) |
| Tamano del repo | 17,9 GB (incluye variantes y artefactos asociados) |
| Tokenizer | Tekken, 131K tokens (heredado del modelo base) |

## Arquitectura y entrenamiento
El modelo parte de `mistralai/Ministral-3-14B-Instruct-2512-BF16`, un transformer denso de 40 capas con atencion GQA. Aitherium no reentrena el modelo: aplica una cuantizacion post-entrenamiento (PTQ) de 2,5 bits con rotacion Hadamard `H_128` sobre las proyecciones FFN (`ffn_gate`, `ffn_up`, `ffn_down`), manteniendo el resto de la red en precision superior segun la variante. La rotacion Hadamard reduce los valores atipicos antes de cuantizar, lo que permite bajar a ~2,5 bits sin colapso severo de calidad en el benchmark propietario.

La innovacion tecnica destacada por el autor es el soporte de LoRAs FP16 pre-Hadamard intercambiables en caliente (`116 MiB` por adaptador) sobre el modelo cuantizado, con una perdida de velocidad de prefill de entre el 4% y el 5% respecto al modelo base. El runtime `awzeal-core` implementa FlashAttention-2 con tiles SRAM, chunks de `T=256` y prefill de LoRA en TensorCore FP16. El autor menciona tambien consolidacion sleep-wake y world-model halting en la variante Anima, aunque no se detalla su implementacion en esta ficha. No se han publicado datos sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO en la informacion disponible.

## Capacidades
- Generacion de texto conversacional en ingles y otros idiomas del modelo base (idiomas exactos no disponibles).
- Razonamiento y matematicas: 3/6 en sondas de matematicas segun la model card.
- Generacion de codigo: 3/6 en sondas de codigo segun la model card.
- Soporte de contexto largo (hasta 256K tokens, heredado del base).
- Compatibilidad con LoRAs FP16 pre-Hadamard intercambiables en caliente (scout, ignis v2, aither, entre otros).
- Integracion con el runtime `awzeal-core` (C/CUDA sin PyTorch) y con `awsh`, `awdk`, `AitherOS` y `awnix`.
- Compatible con endpoints estandar de generacion de texto (tag `endpoints_compatible`).
- No se documenta soporte explicito de tool calling, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso
- Despliegue en portatiles con GPU de 12 GiB: el modelo cabe en 4,57 GiB y alcanza ~31 tok/s en una RTX 5070 Laptop, lo que permite ejecutar un 14B localmente sin depender de la nube.
- Asistentes conversacionales de contexto largo: los 256K tokens heredados permiten mantener historiales extensos o analizar documentos largos en una sola pasada.
- Generacion de codigo en entornos con recursos limitados: las sondas de codigo (3/6) y la compatibilidad con LoRAs permiten especializar el modelo por dominio sin reentrenar el base.
- Prototipado rapido de agentes con adaptadores: el hot-swap de LoRAs FP16 (116 MiB) permite cambiar de especialidad (scout, ignis, aither) sin recargar el modelo base, util para pipelines multi-tarea.
- Investigacion sobre cuantizacion extrema: el checkpoint sirve como referencia reproducible de PTQ a 2,5 bits con rotacion Hadamard y permite comparar frente a la variante Mixed (Q8_0 en atencion).
- Servicio embebido en dispositivos edge: el runtime `awzeal-core` sin PyTorch reduce dependencias y huella de memoria, adecuado para entornos con restricciones de instalacion.
- Evaluacion comparativa de calidad bajo cuantizacion: util para medir la degradacion entre BF16, Mixed y PTQ2_A32 usando el AitherBench del autor.

## Benchmarks y rendimiento
Los unicos datos publicados son del benchmark propietario AitherBench (225 items, 15 dimensiones) y sondas internas del autor, medidos en una RTX 5070 Laptop de 12 GiB con `batch=1`:

| Variante | Tamano GGUF | Decode (batch=1) | AitherBench (225 items) | Sondas codigo | Sondas matematicas |
|---|---|---|---|---|---|
| 14B-Mixed + 5-Expert MoLoRA | 6,04 GiB | 27,64 tok/s | 0,6823 | 4/6 | 3/6 |
| 14B-Mixed + MoLoRA | 6,04 GiB | 28,37 tok/s | 0,6787 | 5/6 | no disponible |
| 14B-Mixed (base) | 6,04 GiB | 30,60 tok/s | 0,6636 | 3/6 | no disponible |
| 14B-PTQ2 + MoLoRA | 4,57 GiB | 30,24 tok/s | 0,3528 | 2/6 | no disponible |
| 14B-PTQ2 (base, esta ficha) | 4,57 GiB | 31,73 tok/s | 0,3070 | 3/6 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El AitherBench es un benchmark propio del autor, no comparable directamente con suites publicas.

## Requisitos de hardware
- VRAM estimada para inferencia: 4,57 GiB para el archivo GGUF PTQ2_A32; con contexto de 4096 tokens el autor reporta un consumo ligeramente superior (no se detalla cifra exacta en el extracto).
- GPU recomendadas: RTX 5070 Laptop 12 GiB (medida de referencia del autor); cualquier GPU con >= 8 GiB deberia poder cargar el modelo con margen para KV cache.
- Cabe en GPU de consumo: si, en tarjetas de 8 GiB o mas (RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070, RTX 5070, etc.).
- Opciones de despliegue: `awzeal-core` (runtime propio C/CUDA, sin PyTorch), compatible con endpoints estandar de generacion de texto; no se confirma soporte en vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: ~31,73 tok/s de decodificacion a `batch=1` en RTX 5070 Laptop; el autor menciona 490 tok/s de prefill en la misma GPU para la variante PTQ2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tamano en disco | Notas |
|---|---|---|---|---|---|
| AitherCore-14B-Hadamard-PTQ2_A32 (esta ficha) | 14B denso | 256K | ORRL-1.0 | 4,57 GiB | Cuantizacion 2,5 bits con Hadamard; AitherBench 0,3070 |
| AitherCore-14B-Hadamard-Mixed | 14B denso | 256K | ORRL-1.0 | 6,04 GiB | Atencion Q8_0 + FFN PTQ2; AitherBench 0,6636 |
| Ministral-3-14B-Instruct-2512-BF16 (base) | 14B denso | 256K | Apache-2.0 | ~27,89 GB | Modelo original sin cuantizar; calidad de referencia |
| AitherCore Anima 8B | 8B denso | no disponible | no disponible | 2,99 GiB | Version reducida del mismo autor |

No se dispone de comparativas con modelos externos de la misma categoria (por ejemplo, Llama 3.1 8B o Qwen 2.5 14B) en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion a 2,5 bits degrada notablemente la calidad: el AitherBench cae de 0,6636 (Mixed) a 0,3070 (PTQ2), una diferencia de 35,66 puntos porcentuales.
- Licencia ORRL-1.0 propia del autor, distinta de la Apache-2.0 del modelo base; es necesario revisar el archivo LICENSE antes de uso comercial.
- No se especifican los idiomas soportados en la model card; se asume el conjunto del modelo base, pero no esta confirmado.
- No hay resultados en benchmarks publicos estandar (MMLU, HumanEval, GSM8K), solo en el benchmark propietario AitherBench.
- El modelo depende del runtime `awzeal-core` para aprovechar sus optimizaciones (FlashAttention-2, LoRAs pre-Hadamard); en otros motores el rendimiento y la compatibilidad no estan garantizados.
- La model card contiene afirmaciones de marketing no verificadas de forma independiente (por ejemplo, "490 tok/s prefill" o "Production Flagship"); conviene tratarlas con cautela.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la cuantizacion agresiva puede incrementarlo.
- El recuento de parametros no esta verificado en el repositorio GGUF; el tamano de 14B se infiere del nombre y del modelo base.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Runtime awzeal-core: https://github.com/Aitherium/awzeal-core
- Blog de lanzamiento: https://aitherium.com/blog/aithercore-14b-train-clean-bf16-serve-2-5-bits/
- Paper tecnico: https://aitherium.com/blog/aithercore-14b-bf16-to-2-5-bit-pre-hadamard-lora-research/
- Blog de arquitectura Anima: https://blog.aitherium.com/blog/sleep-wake-spine-consolidation-and-world-model-halting/
- Demo interactiva: https://aitherium.com/demo/molora-proof/
- Variante 8B: https://huggingface.co/Aitherium/AitherCore-8B-Hadamard-PTQ2_A32
- Variante 3B: https://huggingface.co/Aitherium/AitherCore-3B-Hadamard-PTQ2_A32
- Modelo MoE relacionado: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
