# Dao-Dung/Qwen4-35B-A3B-abliterated-CPU32GB-GGUF

## Resumen

`Dao-Dung/Qwen4-35B-A3B-abliterated-CPU32GB-GGUF` es una cuantización GGUF mixta de Qwen4-35B-A3B en su variante abliterated, publicada por el usuario Dao-Dung a partir de `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF`. Se trata de un modelo de tipo MoE de ~35B parámetros totales con ~3B activos por token, pensado para inferencia en CPU: el paquete completo ocupa unos 30,44 GB de disco y el runtime mantiene residentes aproximadamente 18 GiB de pesos troncales, cargando la tabla PLE bajo demanda desde disco.

El interés práctico del modelo reside en que permite ejecutar un MoE de esta escala en equipos sin GPU con 32 GB de RAM. Según la documentación del autor, se alcanzan 28,70 tok/s en decodificación sobre un AMD Ryzen 7 4800U a 16 W de límite de paquete SMU, con contexto probado de 48k (frente a los 1.048.576 tokens declarados en los metadatos del GGUF). El modelo deriva de una base abliterated, por lo que las salvaguardas originales están modificadas y los resultados deben revisarse antes de usarse.

La ficha se apoya en la información de Hugging Face y en la model card del autor; los datos no presentes en esas fuentes se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido `qwen4exp` con 30 capas Gated DeltaNet (atención lineal) y atención completa cada 4 capas; MoE en las 40 capas + 1 capa MTP |
| Parametros totales | 35B (56.376.690.560 según metadatos del Hub) |
| Parametros activos | ~3B por token (8 de 256 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | 1.048.576 en metadatos; liberación probada a 48k (`-c 49152`) |
| Tipos de cuantizacion | MIX-Q4_K: Q4_K (37%), IQ4_XS (35%), IQ3_K (28%) en expertos enrutados, ~4,06 bpw de media; Q5_K en capa MTP, proyección de entrada DeltaNet y embeddings; F32 en routers; BF16 en proyecciones PLE e indexador de atención; IQ4_NL en tabla PLE (shard 2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards, ~30,44 GB) + artefactos binarios del runtime (`scr512.bin`, `dbasis256.bin`, `py65536.txt`) |

## Arquitectura y entrenamiento

La arquitectura, según los metadatos del GGUF, es `qwen4exp`: 40 capas más 1 capa MTP (multi-token prediction), tamaño oculto 2048, 30 capas de atención lineal Gated DeltaNet y una capa de atención completa cada cuatro (16 cabezas de consulta / 2 de clave-valor con indexador de atención). El bloque MoE está presente en todas las capas con 256 expertos enrutados, 8 activos por token y 1 experto compartido. Incluye una tabla PLE de trigramas con hash (160M filas × 128) que alimenta la capa 1.

La cuantización se construyó con una matriz de importancia de 22 fragmentos × 512 tokens de texto de código. El autor no documenta el entrenamiento del modelo original (número de tokens, composición del dataset, RLHF/DPO ni proceso de abliteration), por lo que esos datos figuran como no disponibles. La variante abliterated modifica los pesos de la versión original para reducir rechazos; se desconocen los detalles exactos de ese procedimiento.

El runtime recomendado emplea `ik_llama.cpp` parcheado (la cuantización usa IQ3_K, ausente en llama.cpp principal), con decodificación especulativa MTP (`--spec-type mtp:n_max=5`), cabezal de salida de bajo rango con guarda, cabezal MTP disperso de bajo rango y kernels de replay/fusión para DeltaNet. Los tres artefactos binarios del repositorio son necesarios para esa configuración.

## Capacidades

- Generación de texto y conversación multirrotando, con pipeline `text-generation`.
- Razonamiento y generación de código; el autor reporta 148/164 en HumanEval (resultado en muestra).
- Decodificación especulativa mediante capa MTP, que acelera la generación en CPU.
- Contexto largo: probado a 48k tokens; los metadatos declaran hasta 1.048.576.
- Ejecución en CPU sin offload a GPU, con 8 hilos y límites de potencia de 16 W y 25 W.
- Compatibilidad con endpoints OpenAI (`endpoints_compatible` y servidor `run-server.sh`).
- Modo abliterated: peso modificado para reducir rechazos (revisar salidas).
- Tool calling / function calling: no disponible.
- Capacidades de agentes multi-paso: no disponible.
- Capacidades multimodales (visión/audio): no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones de varios turnos con contexto largo (48k probados) en equipos sin GPU, con servidor compatible con la API de OpenAI.
- Asistente local de programación: HumanEval 148/164 y decodificación ~28 tok/s en Ryzen 7 4800U permiten autocompletado y generación de código en un mini-PC sin GPU.
- Automatización en entornos aislados: al ser Apache 2.0 y ejecutarse en CPU con llama.cpp parcheado, es adecuado para despliegues en el borde sin acelerador gráfico.
- Procesamiento de documentos largos: el contexto probado de 48k admite resúmenes y extracción sobre contratos o informes extensos.
- Prototipado y evaluación de MoEs en CPU: sirve para estudiar el rendimiento de DeltaNet, PLE y MTP en hardware de bajo consumo (16 W).
- Servidor de inferencia de bajo coste: con 18 GiB residentes y 32 GB de RAM se puede servir un MoE de 35B sin GPU dedicada.

## Benchmarks y rendimiento

| Metrica | Valor | Entorno |
|---|---|---|
| HumanEval | 148/164 | Modo greedy, resultado en muestra |
| Decode, SPEED5 (5 prompts de código) | 28,70 tok/s | Ryzen 7 4800U, 16 W SMU, 32 GB DDR4-3200, 8 hilos, sin GPU |
| Decode, SPEED5, 25 W (una ejecución) | 30,50 tok/s | Mismo equipo |
| Decode, wide24 (24 prompts) | 26,90 tok/s | 16 W SMU |
| Decode, wide24, 25 W | 29,17 tok/s | Mismo equipo |

No se han publicado resultados de benchmarks en la información disponible más allá de estos datos de HumanEval y de velocidad de decodificación. No hay comparación directa con otros modelos en la información proporcionada.

## Requisitos de hardware

- RAM: 32 GB (se probó con 32 GB DDR4-3200); pesos totales ~30,44 GB en disco, ~18 GiB residentes en el tranco, ~11,52 GB de tabla PLE leída bajo demanda desde disco y ~0,6 GiB de KV a 48k.
- Disco: ~31 GB.
- CPU: Linux x86-64 con AVX2; probado en AMD Ryzen 7 4800U (Zen 2, 8 núcleos / 16 hilos) con 8 hilos.
- GPU: no requiere; no se realizó offload a GPU o iGPU. GPU recomendadas para este GGUF: no disponible (es una cuantización orientada a CPU).
- Opciones de despliegue: `ik_llama.cpp` parcheado del repositorio de GitHub (el principal no incluye IQ3_K); servidor OpenAI-compatible mediante `scripts/run-server.sh`. Ollama, vLLM o TGI: no disponible en la información proporcionada.
- Throughput: 28,70 tok/s (SPEED5) y 26,90 tok/s (wide24) a 16 W; 30,50 y 29,17 tok/s a 25 W. Latencia: no disponible. Las temperaturas Tctl alcanzaron ~102 °C a 16 W y ~104,5 °C a 25 W, con limitación térmica SMU a 100 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| Dao-Dung/Qwen4-35B-A3B-abliterated-CPU32GB-GGUF | 35B totales, ~3B activos (MoE) | 1.048.576 en metadatos, probado 48k | Apache 2.0 | Cuantización CPU-only, abliterated, `ik_llama.cpp` |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | no disponible | no disponible | no disponible | Modelo base directo de esta cuantización |
| unsloth/Qwen4-35B-A3B-GGUF (variante UD-IQ4_XS) | Qwen4-35B-A3B | no disponible | no disponible | Su shard 2 (tabla PLE) es byte-idéntica a la de esta liberación |
| samupitto/Qwen4-35B-A3B-abliterated-CPU32GB-GGUF | mismo modelo | 48k | Apache 2.0 | Repositorio GitHub con el parche, scripts y mediciones del runtime |

## Limitaciones y advertencias

- Base abliterated: los pesos originales fueron modificados para reducir rechazos; el autor advierte de revisar las salidas antes de confiar en ellas.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero la modificación abliterated y el requisito de `ik_llama.cpp` parcheado condicionan la reproducibilidad.
- Requiere Windows/Linux x86-64 con AVX2 y 32 GB de RAM; el runtime principal llama.cpp no soporta IQ3_K, y solo la compilación parcheada está probada.
- Los benchmarks de HumanEval y decodificación son en muestra (in-sample) y sin comparativas de línea base, por lo que deben interpretarse con cautela.
- Las temperaturas Tctl (~102-104,5 °C) y la limitación térmica del SMU a 100 °C indican que un chasis ventilado es necesario para rendimiento sostenido.
- Los metadatos indican un contexto de 1.048.576, pero solo se ha probado a 48k; no se recomienda asumir el máximo.
- El shard 2 de tabla PLE es compartido con `unsloth/Qwen4-35B-A3B-GGUF` (UD-IQ4_XS); conviene verificar sha256 antes de reutilizarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Dao-Dung/Qwen4-35B-A3B-abliterated-CPU32GB-GGUF
- Modelo base: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Repositorio de runtime y mediciones: https://github.com/samupitto/Qwen4-35B-A3B-abliterated-CPU32GB-GGUF
- ik_llama.cpp: https://github.com/ikawrakow/ik_llama.cpp
- Qwen4-35B-A3B GGUF (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
