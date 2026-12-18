# hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4

## Resumen

`hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4` es una cuantización en bloque de coma flotante (`bfloat4_b`) del modelo Qwen3.6-35B-A3B en su variante "Uncensored HauhauCS Aggressive", preparada específicamente para aceleradores Tenstorrent Tensix (NPU). El autor de la cuantización es `hletrd`, que parte del checkpoint de referencia `HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive` (a su vez derivado de `Qwen/Qwen3.6-35B-A3B`), de arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos según el nombre del modelo base.

El modelo conserva únicamente la parte de texto: se ha eliminado la torre de visión y la capa MTP (multi-token prediction), por lo que la pipeline declarada es `text-generation` aunque el tag incluya `image-text-to-text`. La cuantización reduce el peso a 20,991 GB y se distribuye con el formato `safetensors` y la librería `transformers`, pensada para desplegarse en hardware Tenstorrent mediante `tt-metal` y `ttnn`.

Su relevancia radica en que demuestra que un MoE de 35B puede comprimirse a 4 bits en bloque con una degradación medida de KL medio de 0,04970 y un 89,90 % de acuerdo top-1 frente al checkpoint de referencia `Q8_K_P`, manteniendo los módulos críticos (embeddings, `lm_head`, normas y compuertas de expertos compartidos) en `bf16`. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen3.6, con Gated DeltaNet y expertos enrutados y compartidos) |
| Parametros totales | 35B (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | 3B (según el nombre del modelo base; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`, block floating point) en atención, Gated DeltaNet, expertos enrutados y compartidos; `bf16` en compuertas de expertos compartidos, `lm_head`, embeddings y normas |
| Idiomas soportados | no disponibles (la evaluación de precisión se realizó sobre texto en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Tamaño del repo | 69,3 GB |
| Tamaño del checkpoint cuantizado | 20,991 GB |
| Librería | transformers |
| Pipeline | text-generation |
| Hardware objetivo | Tenstorrent Tensix (Blackhole, Wormhole) mediante tt-metal y ttnn |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts de la familia Qwen3.6, con 35B parámetros totales y 3B activos por token. La model card de la cuantización menciona explícitamente que la atención, la capa Gated DeltaNet (un mecanismo de atención lineal híbrido), los expertos enrutados y los expertos compartidos se cuantizan a `bfloat4_b`, mientras que las compuertas de expertos compartidos, `lm_head`, los embeddings y las normas permanecen en `bf16`. El mapa por proyección está documentado en el archivo `quant4.json` del repositorio.

La cuantización se realizó tomando como referencia el checkpoint `Q8_K_P` del modelo upstream `HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive` (identificador `f12a584f`), del que se de-cuantizaron los pesos antes de aplicar la cuantización en bloque a 4 bits. La variante "Uncensored Aggressive" implica que el modelo upstream ha sido ajustado para reducir los rechazos de contenido sensible; no se dispone de detalles sobre el método de ajuste ni sobre el proceso de entrenamiento original de Qwen3.6-35B-A3B. No se han publicado datos de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto conversacional en formato chat (la model card muestra el uso de `apply_chat_template`).
- Razonamiento y generación de código: heredados del modelo base Qwen3.6-35B-A3B, aunque no se documentan evaluaciones específicas en esta ficha.
- Capacidades multilingües: no documentadas; la evaluación de precisión se hizo con inglés y coreano.
- Modo "uncensored": el ajuste upstream reduce los rechazos ante contenido sensible, orientado a casos de uso sin filtros editoriales.
- Sin visión: la torre de visión fue eliminada en esta cuantización, por lo que no procesa imágenes pese al tag `image-text-to-text`.
- Sin capa MTP (multi-token prediction): eliminada en la cuantización, por lo que no se beneficia de decodificación especulativa nativa de ese módulo.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal del repositorio es ejecutar el modelo en NPUs Tensix (Blackhole o Wormhole) mediante `tt-metal` y `ttnn`, aprovechando la cuantización BFP4 para reducir el ancho de banda de memoria y el tamaño del checkpoint a 20,991 GB.
- Investigación en cuantización de MoE: sirve como referencia reproducible para estudiar el efecto de `bfloat4_b` en block floating point sobre atención, Gated DeltaNet y expertos, con métricas KL y top-1 publicadas frente al checkpoint `Q8_K_P`.
- Evaluación de hardware emergente: útil para equipos que comparan el rendimiento de NPUs Tenstorrent frente a GPUs en cargas de inferencia de modelos MoE de 35B.
- Asistentes conversacionales sin filtros editoriales: la variante "Uncensored Aggressive" está pensada para aplicaciones donde se requiere reducir rechazos ante contenido sensible, como investigación de seguridad o generación creativa sin restricciones.
- Prototipado de pipelines de texto con `transformers`: la model card incluye un ejemplo mínimo con `AutoModelForCausalLM` y `device_map="auto"` que permite integrar el modelo en flujos existentes de Hugging Face.
- Generación de texto en entornos con memoria limitada: al ocupar 20,991 GB en BFP4, el modelo puede caber en aceleradores con menos memoria que los necesarios para el checkpoint original en `bf16`.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente al checkpoint de referencia de-cuantizado `Q8_K_P`, medidas sobre 8.188 tokens de texto en inglés y coreano:

| Cuantización | Tamaño | KL medio | Top-1 |
|---|---:|---:|---:|
| BFP4 | 20,991 GB | 0,04970 | 89,90 % |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las comparativas completas se encuentran en el archivo `BENCHMARKS.md` del repositorio, no incluido en la información proporcionada.

## Requisitos de hardware

- VRAM/VRAM equivalente: el checkpoint cuantizado ocupa 20,991 GB en disco; la memoria necesaria en inferencia depende del runtime y de la caché KV, no disponible en la información proporcionada.
- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole, Wormhole) mediante `tt-metal` y `ttnn`.
- GPU consumer: no disponible; el repositorio está orientado a Tenstorrent y no documenta ejecución en GPUs NVIDIA o AMD.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `device_map="auto"` (ejemplo en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4 | 35B totales / 3B activos | no disponible | BFP4 (bfloat4_b) | Apache 2.0 | Hugging Face |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 35B totales / 3B activos | no disponible | Q8_K_P (referencia) | no disponible en la información | Hugging Face |
| Qwen/Qwen3.6-35B-A3B | 35B totales / 3B activos | no disponible | bf16 (original) | no disponible en la información | Hugging Face |

La diferencia principal entre las tres variantes es el formato de pesos y el hardware objetivo: la versión de `hletrd` está optimizada para Tenstorrent Tensix en BFP4, la de `HauhauCS` es el checkpoint de referencia en `Q8_K_P` y la de `Qwen` es el modelo original. No se dispone de datos de rendimiento de tarea para comparar calidad entre ellas más allá del KL y top-1 publicados.

## Limitaciones y advertencias

- El modelo es "uncensored": el ajuste upstream reduce los rechazos ante contenido sensible, lo que implica riesgos de generar contenido inapropiado y responsabilidad del operador en producción.
- La cuantización BFP4 introduce una degradación medible: KL medio de 0,04970 y 89,90 % de acuerdo top-1 frente al checkpoint `Q8_K_P`; no es equivalente al modelo original en `bf16`.
- No incluye torre de visión ni capa MTP, por lo que no procesa imágenes ni aprovecha decodificación especulativa de ese módulo.
- La evaluación de precisión se realizó solo con inglés y coreano; el comportamiento en castellano u otros idiomas no está verificado.
- La longitud de contexto no está documentada en la información disponible.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El recuento de parámetros (35B totales, 3B activos) proviene del nombre del modelo y está marcado como no verificado en la información de Hugging Face.
- Licencia Apache 2.0: permite uso comercial, pero el modelo upstream "Uncensored" puede tener condiciones adicionales no documentadas en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4
- Modelo base (cuantizado): https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Benchmarks completos: archivo `BENCHMARKS.md` en el repositorio de Hugging Face
- Mapa de cuantización por proyección: archivo `quant4.json` en el repositorio de Hugging Face
