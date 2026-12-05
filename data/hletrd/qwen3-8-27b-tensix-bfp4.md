# hletrd/Qwen3.8-27B-Tensix-BFP4

## Resumen

Qwen3.8-27B-Tensix-BFP4 es una cuantización del modelo Qwen/Qwen3.8-27B, publicada por el usuario hletrd (con código y utilidades de Xylolabs), orientada específicamente a la ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución de pesos del modelo base de Qwen con formatos de coma flotante por bloques (block floating point) propios del hardware Tensix: `bfloat4_b` y `bfloat8_b`. El objetivo es permitir que el modelo de 27.781 millones de parámetros quepa y se ejecute de forma eficiente en NPUs de Tenstorrent, un ecosistema alternativo a las GPU de NVIDIA.

El repositorio contiene dos carpetas de cuantización, `bfp4/` y `bfp8/`, con pesos empaquetados de 17,596 GB y 30,963 GB respectivamente, además de utilidades (`pack_tensix.py`, `verify_grid.py`) para volcar las matrices a memoria del dispositivo y verificar la ida y vuelta de los valores. La cuantización se aplica a las capas de atención, DeltaNet y MLP, mientras que el resto de componentes (incluida la LM head en bfp4) permanece en bf16. La licencia es Apache 2.0, heredada del modelo base.

La relevancia de esta ficha es doble: por un lado documenta un formato de cuantización poco habitual (BFP frente a los clásicos GPTQ/AWQ/GGUF) y su fidelidad medida en KL; por otro, muestra el estado del soporte de modelos Qwen de gran tamaño en hardware Tenstorrent, un nicho creciente para despliegues de inferencia con restricciones de consumo energético y disponibilidad de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención y capas DeltaNet (según model card), derivada de Qwen3.8-27B; no se detalla el número de capas ni configuración completa |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | bfloat4_b (BFP4), bfloat8_b (BFP8); resto de tensores en bf16 |
| Idiomas soportados | no disponible (la evaluación KL usa inglés y coreano, pero no se declara lista oficial de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos `quant4.json` / índice de shards); no hay GGUF en este repo |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer de la familia Qwen3 (informe técnico arXiv:2505.09388). La model card de esta cuantización menciona explícitamente capas de "DeltaNet" junto con atención y MLP, lo que sugiere una arquitectura híbrida con componentes de atención lineal o de estado recurrente, aunque no se aportan detalles de número de capas, dimensiones ocultas ni proporción de capas DeltaNet frente a atención completa. No hay información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO; esos datos corresponderían a la model card original de Qwen, no a esta redistribución.

La innovación técnica de esta ficha es la cuantización BFP (block floating point) para Tensix. Cada matriz se empaqueta en formato `bfloat4_b` o `bfloat8_b`, que comparte un exponente por bloque y almacena mantisas de 4 u 8 bits, y se vuelca a DRAM del dispositivo con `ttnn.as_tensor`. La fidelidad se mide con divergencia KL frente a BF16: para `bfp4/` el KL medio es 0,02894 sobre 16.240 posiciones (inglés y coreano, textos de Wikipedia y respuestas del propio modelo), lo que equivale a 1,39 veces el KL de una referencia Q4_K_M de llama.cpp (0,02081); para `bfp8/` el KL es 0,00074 sobre 4.094 posiciones, muy por debajo del límite de 1,5 veces la referencia Q4_K_M. No se documenta entrenamiento adicional ni calibración con datos distintos de los usados en la evaluación.

## Capacidades

- Generación de texto y conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a preguntas, heredado del modelo base Qwen3.8-27B.
- Procesamiento image-text-to-text según el `pipeline_tag` del repo, aunque la model card no detalla el codificador visual ni ejemplos multimodales.
- Ejecución en hardware Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal v0.81.1 y el demo `qwen38_27b_qb2`.
- Ejecución en CPU/GPU con transformers cargando los pesos cuantizados como bf16 (la cuantización BFP es específica del dispositivo Tensix; fuera de él los tensores se leen y se convierten).
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: la evaluación KL cubre inglés y coreano; no se declara cobertura oficial.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de inferencia en NPU Tenstorrent: cargar la carpeta `bfp4/` en un Wormhole o Blackhole y ejecutar el demo de tt-metal para servir un modelo de 27,8 mil millones de parámetros con 17,6 GB de pesos, útil en entornos donde no hay GPU NVIDIA disponibles.
- Evaluación de hardware alternativo: comparar la calidad (KL 0,02894 en bfp4) y el rendimiento del mismo modelo en Tensix frente a Q4_K_M en llama.cpp, para decidir la plataforma de inferencia.
- Prototipado de cuantización BFP: usar `pack_tensix.py` y `verify_grid.py` como referencia para empaquetar otras matrices o modelos en `bfloat4_b`/`bfloat8_b` y validar la ida y vuelta con `ttnn.to_torch`.
- Investigación en formatos de bajo bit: estudiar la degradación de KL de BFP4 frente a BFP8 y frente a Q4_K_M con los datos de evaluación publicados (16.240 posiciones en inglés y coreano).
- Generación de texto asistida en inglés y coreano: el modelo se evaluó con textos de Wikipedia en ambos idiomas, por lo que es adecuado para tareas de redacción y resumen en esos idiomas, con la cautela de que no se declara una lista oficial de idiomas.
- Docencia y reproducción de resultados: el repositorio incluye instrucciones completas (descarga con `hf download`, script de empaquetado, demo de tt-metal) que permiten reproducir la evaluación de fidelidad en un laboratorio con hardware Tensix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica publicada es la divergencia KL frente a BF16:

| Formato | Tamano empaquetado (GB) | KL medio vs BF16 | Referencia Q4_K_M (KL) | Posiciones evaluadas |
|---|---|---|---|---|
| bfp4/ | 17,596 | 0,02894 | 0,02081 | 16.240 (inglés y coreano) |
| bfp8/ | 30,963 | 0,00074 | 0,02084 | 4.094 (WikiText-2 y Wikipedia coreana) |
| BF16 (base) | 53,79 | 0 | 0 | - |

El KL de bfp4 es 1,39 veces el de Q4_K_M, dentro del límite de 1,5 veces fijado por el autor. No se aportan datos de latencia ni throughput.

## Requisitos de hardware

- VRAM/DRAM: los pesos empaquetados ocupan 17,596 GB (bfp4) y 30,963 GB (bfp8); a ello hay que sumar activaciones, caché KV y buffers de ejecución, no cuantificados en la model card.
- Hardware objetivo: NPUs Tenstorrent Tensix Wormhole y Blackhole, con tt-metal v0.81.1 compilado según el README del demo `models/demos/qwen38_27b_qb2`.
- GPU consumer: no se documenta soporte nativo de la cuantización BFP en GPU; los pesos pueden cargarse con transformers en bf16 (53,79 GB), lo que excede una RTX 4090 de 24 GB y requiere múltiples GPU o CPU.
- Opciones de despliegue: tt-metal/ttnn (nativo), transformers con `device_map="auto"` (carga en bf16), y scripts propios `pack_tensix.py` y `verify_grid.py`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| hletrd/Qwen3.8-27B-Tensix-BFP4 (este) | 27,78 B | no disponible | BFP4 / BFP8 | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen3.8-27B (base) | 27,78 B | no disponible | BF16 | Apache 2.0 | GPU/CPU genéricas |
| Q4_K_M de referencia (llama.cpp) | 27,78 B | no disponible | Q4_K_M (GGUF) | Apache 2.0 (derivada) | CPU/GPU con llama.cpp |

La comparativa se limita al modelo base y a la referencia de cuantización usada por el autor, porque no se dispone de datos de otros modelos de la misma categoría en la información proporcionada. La diferencia clave es el hardware: este repositorio solo tiene sentido en Tensix, mientras que el base y Q4_K_M cubren GPU y CPU.

## Limitaciones y advertencias

- La cuantización BFP4/BFP8 está pensada para Tensix; fuera de ese hardware los pesos se cargan en bf16 y se pierde la ventaja de tamaño (53,79 GB).
- El KL de bfp4 (0,02894) es un 39 % superior al de Q4_K_M, por lo que puede haber degradación adicional en tareas sensibles a la precisión numérica (matemáticas, código).
- No se declara lista oficial de idiomas; la evaluación solo cubre inglés y coreano.
- No hay datos de benchmarks de tareas ni de latencia/throughput, lo que impide estimar el rendimiento real en producción.
- Riesgo de alucinación y sesgos: no documentados en esta model card; deben asumirse los del modelo base Qwen3.8-27B.
- El repositorio tiene 0 likes y 216 descargas, y la model card referencia un repo hermano (`Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix`) con el que comparte contenido; conviene verificar la procedencia de los pesos antes de usarlos en producción.
- La licencia Apache 2.0 permite uso comercial, pero las utilidades `pack_tensix.py` y `verify_grid.py` son de Xylolabs bajo la misma licencia; los cambios se listan en `NOTICE`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio hermano citado en la model card: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix
- Código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Informe técnico Qwen3: https://arxiv.org/abs/2505.09388
