# hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix

## Resumen

Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix es una cuantizacion en bloque de coma flotante (`bfloat4_b`) del checkpoint HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive, derivado a su vez de Qwen/Qwen3.6-35B-A3B. La publica el usuario hletrd y esta orientada a la ejecucion sobre las NPU Tensix de Tenstorrent (pila tt-metal/ttnn), no a GPU convencionales. Se trata de una variante solo texto: elimina la torre de vision y la capa MTP del modelo original.

El modelo conserva la arquitectura MoE de Qwen3.6-35B-A3B (35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del checkpoint base) y aplica una cuantizacion mixta: atencion, Gated DeltaNet, expertos enrutados y expertos compartidos en `bfloat4_b`, mientras que las puertas de expertos compartidos, `lm_head`, embeddings y normalizaciones permanecen en `bf16`. El resultado ocupa 20,991 GB, lo que permite desplegar el modelo en hardware de borde con memoria limitada manteniendo una fidelidad alta respecto al checkpoint de referencia.

Su relevancia radica en dos factores: demuestra que es posible comprimir un MoE de 35B a ~4 bits por peso con una divergencia KL media de 0,04970 y una coincidencia top-1 del 89,90 % frente a la referencia `Q8_K_P`, y ofrece una ruta practica para ejecutar modelos de razonamiento de gran tamano en aceleradores Tenstorrent sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion y capas Gated DeltaNet (segun tags `qwen3_5_moe`) |
| Parametros totales | 35B (segun nomenclatura del checkpoint base; no verificado en este repo) |
| Parametros activos | 3B (segun nomenclatura del checkpoint base; no verificado en este repo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (block floating point) en atencion, Gated DeltaNet y expertos; `bf16` en embeddings, `lm_head`, normas y puertas de expertos compartidos |
| Idiomas soportados | no disponible (la evaluacion de fidelidad usa texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |
| Tamano del repo | 69,3 GB |
| Tamano del checkpoint cuantizado | 20,991 GB |
| Hardware objetivo | Tenstorrent Tensix (tt-metal / ttnn) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.6-35B-A3B: un transformer con mezcla de expertos (MoE) y capas Gated DeltaNet, una variante de atencion lineal con estado recurrente que reduce el coste de contexto largo. Los tags de Hugging Face indican `qwen3_5_moe`, por lo que la implementacion en `transformers` corresponde a esa familia. No hay torre de vision ni capa MTP en esta version, de modo que el pipeline es estrictamente text-generation pese al tag `image-text-to-text` del repo.

El entrenamiento original no se documenta en la model card. Lo que si se detalla es el proceso de cuantizacion: se parte del checkpoint `Q8_K_P` (`f12a584f`) del modelo sin censura de HauhauCS, se de-cuantiza y se vuelve a cuantizar a `bfloat4_b` mediante un mapa por proyeccion recogido en `quant4.json`. La cuantizacion en bloque de coma flotante agrupa pesos en bloques que comparten exponente, lo que reduce el error frente a cuantizacion entera de 4 bits. La evaluacion de fidelidad se realiza sobre 8.188 tokens de texto en ingles y coreano comparando la salida del modelo cuantizado contra la referencia de-cuantizada.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (`apply_chat_template`).
- Razonamiento y matematicas: el checkpoint base obtiene 86,88 % en GSM8K (5-shot) y 82,36 % en MMLU (5-shot) en BF16.
- Instrucciones: 84,10 % de estricto y 88,97 % de flexibilidad en IFEval (0-shot) para el checkpoint base.
- Modo de razonamiento con etiquetas think, desactivable en generacion (la evaluacion se hizo con thinking off).
- Capacidad multilingue: no documentada en este repo; la evaluacion de fidelidad cubre ingles y coreano.
- Sin capacidades de vision ni audio: la torre de vision fue eliminada en esta cuantizacion.
- Soporte de tool calling y agentes: no documentado en la model card.
- Variante sin censura: el ajuste de HauhauCS reduce los rechazos del modelo base, con una perdida medida de 0,14 a 1,59 puntos porcentuales en los benchmarks evaluados.

## Casos de uso

- Inferencia en hardware Tenstorrent: el proposito principal del repo es ejecutar un MoE de 35B en NPU Tensix (Blackhole o Wormhole) mediante tt-metal/ttnn. La cuantizacion a 20,991 GB permite cargar el modelo en memorias de placa de 24-32 GB.
- Servicio de chat conversacional en borde: con 3B parametros activos por token, el modelo ofrece un coste de computo bajo por token y latencia reducida, adecuado para asistentes desplegados en dispositivos con presupuesto energetico limitado.
- Generacion de codigo y resolucion de problemas matematicos: el checkpoint base mantiene 86,88 % en GSM8K y 82,36 % en MMLU, suficiente para tareas de analisis y scripting en pipelines internos.
- Evaluacion de modelos sin censura: util como referencia para estudiar el efecto de ajustes de alineacion en la calidad del modelo (la tabla de capacidad frente al base cuantifica la perdida por tarea).
- Investigacion sobre cuantizacion en bloque: el repo incluye `quant4.json`, `BENCHMARKS.md` y graficas de KL/top-1 que permiten reproducir y comparar el impacto de `bfloat4_b` frente a otras precisiones.
- Prototipado de agentes con contexto largo: la arquitectura Gated DeltaNet del modelo base esta disenada para manejar secuencias extensas con coste lineal, aunque la longitud de contexto concreta de esta version no esta documentada.
- Despliegue en entornos sin GPU: para equipos que ya operan con tarjetas Tenstorrent, este checkpoint evita la dependencia de CUDA y de GPUs de datacenter.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion respecto al checkpoint `Q8_K_P` de-cuantizado, sobre 8.188 tokens de ingles y coreano:

| Cuantizacion | Tamano | KL media | Top-1 |
|---|---:|---:|---:|
| BFP4 | 20,991 GB | 0,04970 | 89,90 % |

Capacidad del checkpoint sin censura frente al base Qwen/Qwen3.6-35B-A3B, evaluado en BF16 con vLLM, decodificacion greedy (`temperature=0`), thinking off y `max_length=8192`:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,36 % | 80,90 % | -1,46 pp |
| GSM8K (5-shot) | Strict / Flex | 86,88 % / 88,78 % | 85,90 % / 87,19 % | -0,99 / -1,59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,27 % | 72,10 % | -0,17 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,78 % | 82,64 % | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 84,10 % / 88,97 % | 83,18 % / 88,85 % | -0,92 / -0,12 pp |

No se han publicado resultados de benchmarks del checkpoint `bfloat4_b` en tareas de capacidad (MMLU, GSM8K, etc.); las cifras anteriores corresponden al checkpoint sin censura en BF16.

## Requisitos de hardware

- VRAM/espacio equivalente para inferencia: 20,991 GB de pesos en `bfloat4_b`, mas memoria para activaciones y cache KV. En el ejemplo de `transformers` se carga con `dtype="bfloat16"` y `device_map="auto"`, lo que implica de-cuantizacion a bf16 en memoria y un requisito de ~70 GB si se hace asi; para uso en Tensix se recomienda la ruta nativa con tt-metal/ttnn.
- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole, Wormhole). No esta pensado para GPU NVIDIA/AMD.
- GPU consumer: no aplica directamente; el formato `bfloat4_b` no es compatible con llama.cpp ni con kernels CUDA estandar.
- Opciones de despliegue: `transformers` (carga y de-cuantizacion), y la pila `tt-metal`/`ttnn` para ejecucion nativa en Tensix. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix | 35B (3B activos) | no disponible | Apache 2.0 | safetensors `bfloat4_b`, Tenstorrent Tensix | Solo texto, sin censura, 20,991 GB |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 35B (3B activos) | no disponible | Apache 2.0 | safetensors, GPU/CPU | Checkpoint de referencia sin cuantizar |
| Qwen/Qwen3.6-35B-A3B | 35B (3B activos) | no disponible | Apache 2.0 | safetensors, GPU/CPU | Modelo base alineado, con torre de vision y MTP |

## Limitaciones y advertencias

- El modelo esta ajustado para eliminar censura; puede generar contenido sensible, ofensivo o ilegal segun la jurisdiccion. No se recomienda su uso en aplicaciones orientadas al publico sin filtros adicionales.
- La cuantizacion `bfloat4_b` introduce perdida de precision: 0,04970 de KL media y 89,90 % de coincidencia top-1 frente a la referencia `Q8_K_P`. No hay medicion de esa perdida sobre benchmarks de capacidad.
- El checkpoint sin censura pierde hasta 1,59 puntos porcentuales en GSM8K flex y 1,46 pp en MMLU respecto al modelo base.
- Solo texto: se han eliminado la torre de vision y la capa MTP. El tag `image-text-to-text` del repo no refleja capacidades reales de vision.
- El formato `bfloat4_b` es especifico de Tenstorrent y no es portable a GPU sin de-cuantizar, lo que multiplica el requisito de memoria.
- La longitud de contexto y los idiomas soportados no estan documentados en este repo.
- El modelo es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a dicha empresa.
- Riesgo de alucinacion inherente a modelos de lenguaje de 35B; no se documentan mitigaciones especificas en esta cuantizacion.

## Enlaces

- https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix
- https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- https://huggingface.co/Qwen/Qwen3.6-35B-A3B
