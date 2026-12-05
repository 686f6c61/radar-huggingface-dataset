# hletrd/Qwen2.5-7B-Instruct-BFP4-MLP

## Resumen

Qwen2.5-7B-Instruct-BFP4-MLP es una cuantizacion del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, adaptada especificamente para su ejecucion en las NPU Tensix de Tenstorrent. El trabajo lo firma el usuario hletrd sobre la infraestructura y el codigo de Xylolabs (repositorio tensix-bfp-gptq), y emplea formatos de coma flotante por bloques (block floating point, BFP) propios de la arquitectura Tensix: bfloat4_b y bfloat8_b. El modelo conserva la arquitectura transformer decoder-only del original, con 7.615.616.512 parametros totales, y anade metadatos de cuantizacion por capa en ficheros JSON auxiliares (quant4.json) junto a los pesos en safetensors.

La relevancia de esta ficha es doble. Por un lado, permite ejecutar un modelo de 7B en hardware no-GPU (las tarjetas Tensix de Tenstorrent, como Wormhole o Blackhole) con un peso empaquetado de 6,262 GB en la variante bfp4, frente a los 15,23 GB del BF16 original. Por otro, demuestra una via de cuantizacion especifica de hardware que mantiene una divergencia KL media de 0,0470 respecto a BF16 en la variante bfp4 y de 0,00158 en bfp8, medida sobre 16.104 posiciones de texto en ingles y coreano.

El modelo hereda todas las capacidades del Qwen2.5-7B-Instruct original (generacion de texto, codigo, matematicas, tool calling, contexto largo de 32.768 tokens nativo y hasta 131.072 con RoPE scaling), pero con la salvedad de que su proposito principal es el despliegue en Tensix. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizacion block floating point para Tensix |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nativo; hasta 131.072 con RoPE scaling (heredado del base) |
| Tipos de cuantizacion | bfloat4_b (MLP) + bfloat8_b (attention) en carpeta bfp4; bfloat8_b (attention y MLP) en carpeta bfp8; resto en bf16 |
| Idiomas soportados | en (declarado en la model card); el modelo base soporta multiples idiomas, pero la cuantizacion solo declara ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con index JSON y ficheros quant4.json por carpeta; pesos empaquetables a ttnn |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-7B-Instruct: un transformer decoder-only con atencion por grupos (GQA), RoPE y SwiGLU en el MLP. Sobre esa base, esta publicacion no reentrena el modelo, sino que aplica una cuantizacion post-entrenamiento en formatos block floating point nativos de Tensix. En la carpeta bfp4, las capas del MLP se almacenan en bfloat4_b y las de atencion en bfloat8_b, mientras que el resto de pesos permanece en bf16. En la carpeta bfp8, tanto atencion como MLP usan bfloat8_b. Los ficheros quant4.json registran, capa por capa, el formato aplicado, y el indice safetensors mapea cada tensor a su shard.

El metodo de cuantizacion se apoya en el repositorio tensix-bfp-gptq de Xylolabs, que aplica GPTQ adaptado a los formatos BFP de Tensix. La model card reporta la divergencia KL media frente a BF16 sobre 16.104 posiciones de WikiText-2 test y Wikipedia en coreano: 0,0470 para bfp4 y 0,00158 para bfp8. Como referencia, Q4_K_M de llama.cpp obtiene 0,0369 en la misma metrica, lo que situa a bfp4 ligeramente por encima en divergencia pero con un peso empaquetado mayor (6,262 GB frente a 4,683 GB). No se documentan datos de entrenamiento adicionales, RLHF ni DPO en esta publicacion, ya que se heredan del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat aplicable mediante apply_chat_template.
- Razonamiento y resolucion de problemas de matematicas y logica, heredados del Qwen2.5-7B-Instruct.
- Generacion y explicacion de codigo en multiples lenguajes, con soporte de instrucciones complejas.
- Tool calling y function calling, segun las capacidades del modelo base.
- Razonamiento multi-paso y uso en pipelines de agentes, limitado por el contexto efectivo configurado.
- Capacidades multilingues del base (la model card solo declara ingles para esta cuantizacion).
- Ejecucion en NPU Tensix mediante ttnn y tt-forge, con round-trip verificado de los pesos empaquetados.
- Compatibilidad con transformers estandar cargando los pesos en bfloat16 sobre GPU/CPU (la cuantizacion se materializa al empaquetar en Tensix).

## Casos de uso

- Despliegue en servidores con NPU Tensix: el modelo se empaqueta con pack_tensix.py y se ejecuta con tt-transformers sobre tt-metal v0.81.1, aprovechando la reduccion de peso de 15,23 GB a 6,262 GB en bfp4 para liberar DRAM del dispositivo.
- Inferencia de bajo consumo en edge con aceleradores Tenstorrent: la variante bfp8 (9,114 GB) ofrece una divergencia KL de 0,00158, adecuada para tareas donde la fidelidad respecto a BF16 es critica y el presupuesto de memoria es ajustado.
- Asistente conversacional en ingles: el modelo mantiene la plantilla de chat de Qwen2.5 y puede gestionar dialogos multi-turno con contexto de hasta 32.768 tokens, suficiente para sesiones largas de soporte.
- Generacion de codigo en pipelines internos: al conservar las capacidades del base, puede integrarse en herramientas de autocompletado o revision de codigo, siempre que el backend sea Tensix o se cargue en bf16 sobre GPU.
- Prototipado de cuantizacion para hardware: util para investigadores que quieran validar el impacto de bfloat4_b y bfloat8_b en la calidad del modelo antes de desplegar en produccion, usando las metricas KL publicadas como referencia.
- Evaluacion comparativa de formatos: permite contrastar bfp4, bfp8, BF16 y Q4_K_M en la misma tarea con los scripts verify_grid.py y pack_tensix.py, midiendo divergencia y rendimiento en el dispositivo.
- Fine-tuning ligero o adaptadores sobre la version bf16: aunque la publicacion esta orientada a inferencia, los pesos base pueden reutilizarse en bf16 para experimentos de ajuste antes de recuantizar.

## Benchmarks y rendimiento

| Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| bfp4 (MLP bfloat4_b, attention bfloat8_b) | 6,262 | 0,0470 |
| bfp8 (attention y MLP bfloat8_b) | 9,114 | 0,00158 |
| BF16 (Qwen2.5-7B-Instruct) | 15,23 | 0 |
| Q4_K_M (llama.cpp) | 4,683 | 0,0369 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica de calidad reportada es la divergencia KL sobre 16.104 posiciones de WikiText-2 test y Wikipedia en coreano.

## Requisitos de hardware

- VRAM/DRAM del dispositivo: 6,262 GB para bfp4 y 9,114 GB para bfp8 en pesos empaquetados; el BF16 de referencia requiere 15,23 GB.
- Hardware objetivo: NPU Tensix de Tenstorrent (Wormhole, Blackhole) con tt-metal v0.81.1 y el plugin pjrt-plugin-tt 1.4.0.
- GPU consumer: los pesos pueden cargarse en transformers con dtype bfloat16 en una GPU con al menos 16 GB de VRAM (por ejemplo RTX 4090, RTX 4080 Super), aunque en ese caso no se aprovecha la cuantizacion BFP.
- GPU de datacenter: A100 40/80 GB, H100, L40S para carga en bf16 y experimentacion.
- Opciones de despliegue: tt-transformers con tt-forge y torch.compile backend "tt"; transformers estandar para carga en bf16; no se documenta soporte de vLLM, llama.cpp u Ollama para estos pesos concretos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen2.5-7B-Instruct-BFP4-MLP | 7,62 B | 32.768 (131.072 con RoPE scaling) | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face, 190 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7,62 B | 32.768 (131.072 con RoPE scaling) | BF16 | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-7B-Instruct en Q4_K_M (llama.cpp) | 7,62 B | 32.768 | GGUF Q4_K_M, 4,683 GB | Apache 2.0 | Amplia disponibilidad |
| Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix | 7,62 B | 32.768 | BFP4/BFP8, repo origen | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se han publicado comparaciones con otros modelos de 7B en la informacion disponible. Frente a Q4_K_M, la variante bfp4 ocupa mas espacio (6,262 GB frente a 4,683 GB) y tiene mayor divergencia KL (0,0470 frente a 0,0369), pero esta optimizada para el hardware Tensix en lugar de para CPU/GPU.

## Limitaciones y advertencias

- La cuantizacion BFP esta disenada para Tensix; cargarla en transformers sobre GPU obliga a materializar los pesos en bfloat16, perdiendo la ventaja de memoria.
- La model card solo declara soporte de ingles; el rendimiento en otros idiomas tras la cuantizacion no esta documentado.
- La divergencia KL de bfp4 (0,0470) es superior a la de Q4_K_M (0,0369), lo que sugiere una perdida de calidad algo mayor en ese formato.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-7B-Instruct, no mitigado por la cuantizacion.
- Sesgos conocidos del modelo base (sesgos de genero, culturales y de dominio) que se heredan sin cambios.
- Dependencia de versiones concretas de software (tt-metal v0.81.1, pjrt-plugin-tt 1.4.0, flag --use_hf_rope); incompatibilidades de version pueden impedir la ejecucion.
- El repositorio tiene 190 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero NOTICE por los cambios respecto al modelo base.
- No se han publicado benchmarks de tareas estandar, por lo que la evaluacion de calidad en produccion queda pendiente de validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen2.5-7B-Instruct-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repo origen Xylolabs en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2 (arXiv 2407.10671): https://arxiv.org/abs/2407.10671
