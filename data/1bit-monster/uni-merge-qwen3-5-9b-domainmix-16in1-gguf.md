# 1bit-MONSTER/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF es la conversion a formato GGUF del checkpoint fusionado Uni-Merge-Qwen3.5-9B-DomainMix-16in1, publicado por 1bit-MONSTER a partir del modelo original de inclusionAI (revision `b60667cfb38744b29d26aa1cb9ae0e505cb9bfad`). Se trata de un modelo de 9.197.093.888 parametros (9B, denso) derivado de Qwen/Qwen3.5-9B, en el que se han fusionado dieciseis checkpoints comunitarios abiertos mediante el metodo CalibFlow (lambda_gen=1.0, dos pasadas).

La relevancia de esta ficha reside en que es una distribucion GGUF lista para inferencia local, con dos cuantizaciones (Q8_0 y Q4_K_M), y en que el autor documenta de forma inusual la calidad medida de cada cuantizacion frente a su conversion BF16 de referencia. Ademas, el repositorio aclara explicitamente una exclusion importante: el tower de vision multimodal no se incluye, por lo que el resultado es un modelo solo de texto pese a que la arquitectura fuente sea `Qwen3_5ForConditionalGeneration`.

Al publicarse el 24 de diciembre de 2026 con 0 descargas y 0 likes, no hay adopcion registrada. La arquitectura subyacente es hibrida (atencion lineal con gated delta-net mas atencion completa) con una ventana de contexto de 262.144 tokens y un vocabulario de 248.320 entradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: gated delta-net (linear attention) + full attention; 32 capas, hidden 4096, 16 cabezas de atencion / 4 KV heads, 32 value heads de linear-attention (`Qwen3_5ForConditionalGeneration`, `qwen35`) |
| Parametros totales | 9.197.093.888 (9B, denso) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF Q8_0 (9.786.062.176 B) y Q4_K_M (5.831.996.768 B); referencia BF16 de 18.407.322.976 B |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Apache-2.0, sujeta a las licencias upstream de los checkpoints fusionados (MIT, CC-BY-4.0, otras sin etiqueta) |
| Formato de pesos | GGUF (safetensors BF16 en el modelo base, 5 shards, 19.306.303.880 B) |
| Vocabulario | 248.320 tokens, plantilla y tokenizador identicos al modelo base Qwen3.5 |
| Tamano del repo | 15,6 GB |
| Libreria / pipeline | transformers, text-generation |

## Arquitectura y entrenamiento

El modelo es denso, no MoE, y emplea una arquitectura hibrida que combina capas de atencion lineal basadas en gated delta-net con capas de atencion completa. Cuenta con 32 capas, dimension oculta de 4096, 16 cabezas de atencion con 4 KV heads (GQA) y 32 value heads en la parte de linear attention, sobre una ventana de contexto de 262.144 tokens. El vocabulario es de 248.320 tokens y tanto la plantilla como el tokenizador proceden sin cambios del modelo base Qwen3.5.

No se trata de un entrenamiento desde cero: el checkpoint resultante bordea la fusion de dieciseis checkpoints comunitarios abiertos sobre Qwen/Qwen3.5-9B empleando CalibFlow con lambda_gen=1.0 en dos pasadas. La model card no documenta el numero de tokens de entrenamiento, la composicion efectiva del dataset ni si se aplico RLHF o DPO a este checkpoint concreto. El autor si menciona el bloque MTP base presente en el GGUF (sin fichero MTP separado) y confirma que el vision tower multimodal queda excluido.

La parte de conversion corresponde a 1bit-MONSTER: `convert_hf_to_gguf.py` de llama.cpp (commit `ba8cc9a5a2155a051af9c2b2cec977bc6ffd44df`) con `--outtype bf16` para producir la referencia BF16 y despues `llama-quantize` para Q8_0 y Q4_K_M. No se reutiliza ninguna conversion anterior.

## Capacidades

- Generacion de texto conversacional en un unico turno y multi-turno (`conversational` en los tags del Hub).
- Razonamiento de contexto largo hasta 262.144 tokens gracias a la combinacion de atencion lineal y atencion completa.
- Capacidades de codigo, matematicas y razonamiento general. El autor no proporciona resultados de benchmark que las cuantifiquen.
- Soporte de tool calling y function calling: el tokenizador y la plantilla son identicos al modelo base Qwen3.5, que es la referencia funcional; la model card no documenta de forma explicita las capacidades de function calling del checkpoint fusionado.
- Capacidades de agente y razonamiento multi-paso: no documentadas de forma especifica en la model card.
- Capacidades multilingues: no disponibles como lista, aunque la fusion se apoya en checkpoints de dominio que incluyen `McGill-NLP/AfriqueQwen3.5-9B-50Langs-Instruct-v1`, orientado a decenas de idiomas.
- Aviso importante: es un modelo solo de texto. La torre de vision multimodal ha sido eliminada en el GGUF, por lo que no hay soporte de imagenes.
- El autor cita capacidad de "thinking" (menciona "thinking off" en las pruebas de enrutamiento Loom), aunque no describe el modo de razonamiento extendido con detalle.

## Casos de uso

- Asistente local de texto en estacion de trabajo: el GGUF Q8_0 (9,79 GB) cabe en una GPU consumer con 12-16 GB de VRAM y ofrece el 98,284 % de coincidencia top-1 frente al BF16, por lo que es una opcion directa para un chat personal sin dependencia de la nube.
- Procesado de documentos largos: los 262.144 tokens de ventana permiten cargar contratos, informes tecnicos o transcripciones completas en una sola peticion y mantener la coherencia gracias a la atencion lineal.
- Servidor de inferencia con llama.cpp: se puede levantar con `llama-server -m ... -c 4096` o mediante el motor 1bit (`1bit serve ... --device hrx`), lo que permite exponer un endpoint HTTP en entornos sin GPU dedicada o con CPU de 4 hilos, como es el caso de la medicion documentada.
- Evaluacion comparativa de fusiones de modelos: al ser un modelo de dominio mixto (16 checkpoints fusionados), sirve como banco de pruebas para estudiar como afecta la fusion a la perplexidad y a la deriva de distribucion respecto a Qwen3.5-9B base.
- Migracion de pesos y pipelines de cuantizacion: el repositorio documenta el flujo completo (safetensors BF16 -> GGUF BF16 -> Q8_0/Q4_K_M) con hashes y tamano, util como receta reproducible para ingenieros que quieran cuantizar modelos propios y medir la perdida con `llama-perplexity --kl-divergence`.
- Prototipado de aplicaciones solo texto que descartan vision: al eliminar el tower multimodal, el paquete es mas ligero y evita cargar componentes innecesarios en producción.
- Destilacion o evaluacion de idiomas africanos y de dominio: la presencia de checkpoints como AfriqueQwen3.5-9B-50Langs y otros de dominio en la fusion lo hace candidato para probar tareas multilingues, aunque estas no estan documentadas de forma oficial en esta ficha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos medidos son ratios de coincidencia top-1 frente a la conversion BF16 de referencia, con `llama-perplexity --kl-divergence` (CPU, 4 hilos, corpus wikitext-2, 8 fragmentos de 512 tokens = 2.040 tokens puntuados):

| Fichero | Tamano (B) | Same top-1 vs BF16 | Peor de 8 fragmentos | Veredicto |
|---|---:|---|---:|---|
| Uni-Merge-Qwen3.5-9B-DomainMix-16in1-Q8_0.gguf | 9.786.062.176 | 98,284 ± 0,288 % | 98,039 % | PASS (cuantizacion recomendada) |
| Uni-Merge-Qwen3.5-9B-DomainMix-16in1-Q4_K_M.gguf | 5.831.996.768 | 91,667 ± 0,612 % | 91,667 % | FAIL (por debajo del 95 %) |

Prueba adicional del autor, no subida al repositorio: un paquete local Loom con diseño Q4_K_M dividido, comparado contra la ruta HRX llama.cpp del motor 1bit (24 prompts x 24 tokens, greedy, thinking off), obtuvo 99,24 % (393/396) de coincidencia top-1 y 24/24 en posicion 0. No hay paquete Loom en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: Q8_0 necesita aproximadamente 9,79 GB solo de pesos mas el KV cache y buffers, lo que en la practica implica del orden de 11-12 GB. Q4_K_M necesita unos 5,83 GB de pesos, con una huella practica en torno a 7-8 GB para contexto reducido.
- GPU recomendadas: tarjetas de 16 GB o mas (RTX 4080, RTX 4090, A10G) para Q8_0 con contexto moderado; tarjetas de 8 GB son suficientes para Q4_K_M con contexto corto.
- Comportamiento en GPU consumer: Q8_0 entra en RTX 4090 y similares de 24 GB con holgura; en 16 GB conviene limitar el contexto. Q4_K_M entra en tarjetas de 8 GB (RTX 3070, RTX 4060 Ti) con margen justo.
- Despliegue: llama.cpp (`llama-server`) y el motor 1bit (`1bit serve --device hrx`), ambos documentados por el autor. Al ser un GGUF estandar, tambien es compatible con el resto de cargadores de llama.cpp; el soporte en Ollama, vLLM o TGI no esta documentado en la informacion disponible. El contexto maximo de 262.144 tokens no es realista en memoria consumer.
- Latencia y throughput: no disponibles. La unica referencia de proceso es la medicion de perplexidad en CPU con 4 hilos y el prospecto de la ruta HRX, sin cifras de latencia.
- Nota: al tratarse de un modelo denso, la inferencia es mas costosa por token que un MoE equivalente de parametros activos reducidos; es probable que la atencion lineal ayude a solo mantener el coste del contexto largo, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF (esta ficha) | 9B denso | 262.144 | Apache-2.0 (con restricciones upstream) | GGUF Q8_0, Q4_K_M | Solo texto; calidad medida vs BF16 |
| inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | 9B denso | 262.144 | Apache-2.0 | safetensors BF16, 5 shards | Modelo fuente sin cuantizar (19,3 GB) |
| Qwen/Qwen3.5-9B | 9B denso | no disponible en la informacion | Apache-2.0 (base declarada en la ficha) | safetensors | Modelo base de la arquitectura y del tokenizador |
| 1bit-MONSTER (otras publicaciones GGUF) | no disponible | no disponible | no disponible | GGUF | Mismo cuantizador, sin datos concretos en la informacion |

Comparativa en terminos de calidad y rendimiento: no disponible, porque el autor solo aporta la coincidencia top-1 frente a su propia referencia BF16 y no cifras frente a otros modelos.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M esta por debajo del estandar de calidad del autor (91,667 % de same top-1 frente al 95 % exigido); usarla conlleva degradacion de distribucion no despreciable y la model card lo advierte explicitamente.
- Es un modelo solo de texto: la torre de vision se ha excluido del GGUF, por lo que no sirve para tareas multimodales pese a la arquitectura fuente.
- La model card no documenta la composicion del dataset de entrenamiento ni el metodo de fusion a nivel de datos, lo que dificulta evaluar sesgos y cobertura en domino practico.
- Las licencias upstream no estan declaradas de forma uniforme: `ornith-ai/Ornith-1.5-9B` y `microsoft/Sico-GUI-9B` son MIT, `McGill-NLP/AfriqueQwen3.5-9B-50Langs-Instruct-v1` es CC-BY-4.0 (requiere atribucion) y `inclusionAI/ZoomGain-9B` y `ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200` no declaran etiqueta de licencia. Si se redistribuye o se hace uso comercial, conviene revisar cada upstream.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; no se han publicado evaluaciones de veracidad ni de seguimiento de instrucciones.
- La ventana de 262.144 tokens es teorica y no se han publicado mediciones de retencion ni de deriva en contextos muy largos.
- Sin datos de benchmarks estandar, no hay evidencia publica de rendimiento frente a Qwen3.5-9B base ni frente a otros 9B usados en produccion.
- El fichero MTP esta incluido en el GGUF sin fichero separado; herramientas que esperen un fichero MTP independiente no lo encontraran.
- El repositorio es de publicacion muy reciente y no tiene adopcion ni evaluacion de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/1bit-MONSTER/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF
- Modelo fuente: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Repositorio del cuantizador: https://github.com/1bit-MONSTER
- Checkpoint upstream citado: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Checkpoint upstream citado: https://huggingface.co/microsoft/Sico-GUI-9B
- Checkpoint upstream citado: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-9B-50Langs-Instruct-v1
- Revision del modelo fuente: `b60667cfb38744b29d26aa1cb9ae0e505cb9bfad`
- Commit de llama.cpp usado en la conversion: `ba8cc9a5a2155a051af9c2b2cec977bc6ffd44df`
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
