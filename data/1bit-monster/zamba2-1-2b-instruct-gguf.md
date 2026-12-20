# 1bit-MONSTER/Zamba2-1.2B-instruct-GGUF

## Resumen

Zamba2-1.2B-instruct-GGUF es la conversion a formato GGUF del modelo Zamba2-1.2B-instruct de Zyphra, publicada por el usuario 1bit-MONSTER. Se trata de un modelo de lenguaje conversacional de aproximadamente 1.727 millones de parametros (1.727.324.800 segun los metadatos del Hub) basado en una arquitectura hibrida que combina bloques Mamba2 (state space model) con capas de atencion, lo que le permite mantener un coste de inferencia lineal en la longitud de secuencia en lugar del coste cuadratico de un transformer clasico.

La relevancia de esta publicacion concreta es doble: por un lado ofrece una version cuantizada en Q8_0 lista para ejecutarse con llama.cpp y el motor 1bit; por otro, el autor documenta un parche en el kernel Vulkan `SSM_SCAN` que corrige el manejo de `d_state = 64` y multiplica por mas de diez la velocidad de decodificacion en la familia Zamba2 (de 4,3 a 45 tok/s en el 2.7B y de 2,1 a 17 tok/s en el 7B sobre el mismo hardware). El checkpoint esta bajo licencia Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba2 + atencion (Zamba2) |
| Parametros totales | 1.727.324.800 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (unica rung publicada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Zamba2 es una arquitectura hibrida que intercala bloques Mamba2 (SSM con matriz de estado de dimension `d_state = 64`) con capas de atencion. Esta combinacion busca el rendimiento de los modelos de espacio de estados en secuencias largas manteniendo la capacidad de recuperacion de informacion de la atencion. El soporte de Zamba2 en llama.cpp se incorporo desde el upstream `ggml-org#21412`; el autor de esta conversion anadio el arreglo del kernel Vulkan `SSM_SCAN` para `d_state = 64`, que era el cuello de botella en GPUs con backend Vulkan.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base. El checkpoint publicado es una conversion Q8_0 de `Zyphra/Zamba2-1.2B-instruct@c06b7897`, con referencia BF16 de comparacion (sha256 `6a3981d30a0e2b788958af5add04f828705702a59dd982f8829ef57ea40f256e`). La receta de conversion (comando del cuantizador y sha256 de origen) no esta registrada en la model card, segun la propia auditoria del autor (`gate-waived` en `engine#3723`).

## Capacidades

- Generacion de texto conversacional en ingles (el modelo base es un instruct; los idiomas exactos no estan documentados en la informacion disponible).
- Razonamiento de un solo turno y conversaciones multi-turno, segun el etiquetado `conversational` del Hub.
- Inferencia con coste lineal en longitud de secuencia gracias a los bloques Mamba2, ventajoso en contextos largos frente a transformers equivalentes.
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Inferencia en CPU y equipos sin GPU dedicada: el checkpoint Q8_0 mide 27,7 tok/s de decodificacion y 147,5 tok/s de prefill en CPU con 4 hilos (`llama-bench`), lo que permite servir un chatbot local en portatiles o servidores sin acelerador.
- Despliegue en GPU integrada (Strix Halo, Vulkan): el autor reporta 83,4 tok/s de decodificacion (tg128) y 3302 tok/s de prefill (pp512) con Q8_0 en esta APU, cifras suficientes para asistentes interactivos en tiempo real.
- Prototipado rapido de aplicaciones conversacionales: al ser un modelo de 1,73B con licencia Apache 2.0 y formato GGUF, se integra en pipelines de llama.cpp o el motor 1bit sin coste de licencia y con huella de memoria pequena.
- Evaluacion de arquitecturas SSM hibridas: util para investigadores que quieran comparar el comportamiento de Mamba2 frente a transformers del mismo tamano en tareas de generacion, con una referencia de calidad medida (KLD medio 0,001535 frente a BF16, top-1 coincidente del 97,843 %).
- Generacion de texto en entornos con restricciones de memoria: el repositorio completo ocupa 1,8 GB, por lo que cabe en dispositivos con 2-4 GB de RAM disponible en Q8_0.
- Base para fine-tuning ligero o destilacion: el modelo base instruct en BF16 esta disponible en Zyphra y esta conversion sirve como referencia de cuantizacion para validar recetas de cuantizacion (el autor documenta el instrumento `llama-perplexity --kl-divergence`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se documentan metricas de calidad de cuantizacion y de velocidad:

| Metrica | Valor | Instrumento / condiciones |
|---|---|---|
| Mean KLD (Q8_0 vs BF16) | 0,001535 ± 0,000031 | `llama-perplexity --kl-divergence`, 16 x 512 tokens wikitext-2, CPU |
| Max KLD | 0,050735 | mismo instrumento |
| Same top-1 | 97,843 ± 0,227 % (SE agrupado 0,175 % sobre 16 chunks) | mismo instrumento |
| Prefill pp512 (CPU, Q8_0) | 147,5 ± 22,9 tok/s | `llama-bench`, `-dev none -ngl 0 -t 4`, 3 repeticiones |
| Decode tg128 (CPU, Q8_0) | 27,7 ± 0,0 tok/s | mismo instrumento |
| Prefill pp512 (Strix Halo, Vulkan, Q8_0) | 3302 tok/s | medicion 2026-09, backend Vulkan retirado |
| Decode tg128 (Strix Halo, Vulkan, Q8_0) | 83,4 tok/s | misma medicion |
| Decode 2.7B (antes/despues del fix Vulkan) | 4,3 -> 45 tok/s | mismo hardware |
| Decode 7B (antes/despues del fix Vulkan) | 2,1 -> 17 tok/s | mismo hardware |

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q8_0 ocupa aproximadamente 1,8 GB (tamano del repo), por lo que se necesita del orden de 2 GB de memoria disponible para pesos mas el espacio de la KV cache y el estado SSM.
- GPU recomendadas: el autor reporta mediciones en Strix Halo (APU con Vulkan) a 83,4 tok/s de decodificacion. En la ruta HRX GPU del motor 1bit, la arquitectura Zamba2 devuelve error de computo ("Compute error", nodo de copia de estado no soportado, `engine#3491`) en la version v2026.49-rc1; el arreglo esta en el motor posterior a rc1 pero no re-testado para Zamba2.
- Cabe en GPU de consumo: si, por tamano (1,8 GB en Q8_0) cabe en cualquier GPU con 2-4 GB de VRAM; no hay mediciones publicadas en RTX 4090, A100 ni H100.
- Opciones de despliegue: llama.cpp (ruta GGUF), motor 1bit (`1bit serve -m Zamba2-1.2B-instruct-Q8_0.gguf --device hrx`), y cualquier runtime compatible con GGUF que soporte la arquitectura Zamba2 (soporte upstream en `ggml-org#21412`). No se documenta vLLM, TGI ni Ollama.
- Latencia y throughput: ver tabla de benchmarks. En CPU con 4 hilos, 27,7 tok/s de decodificacion; en Strix Halo con Vulkan, 83,4 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zamba2-1.2B-instruct-GGUF (este) | 1,73B | No disponible | Hibrida Mamba2 + atencion | Apache 2.0 | GGUF Q8_0 en este repo; BF16 en Zyphra |
| Zyphra/Zamba2-1.2B-instruct (base) | 1,73B | No disponible | Hibrida Mamba2 + atencion | Apache 2.0 | Hugging Face (safetensors/BF16) |
| Zamba2-2.7B-instruct | No disponible | No disponible | Hibrida Mamba2 + atencion | Apache 2.0 | Hugging Face (mencionado en la card) |
| Zamba2-7B-instruct | No disponible | No disponible | Hibrida Mamba2 + atencion | Apache 2.0 | Hugging Face (mencionado en la card) |

No se dispone de datos de benchmarks ni de contexto para comparar con modelos de otra familia (Llama, Qwen, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- La unica rung publicada es Q8_0; no hay escalera de cuantizaciones (Q4, Q5, etc.) para elegir segun presupuesto de memoria.
- La receta de conversion (comando del cuantizador y sha256 de origen) no esta registrada en la model card, lo que dificulta reproducir la cuantizacion.
- En el motor 1bit, la ruta HRX GPU no puede servir esta arquitectura en la version v2026.49-rc1 (error de computo por nodo de copia de estado no soportado); el arreglo esta en versiones posteriores a rc1 pero no re-testado para Zamba2.
- Las mediciones de rendimiento en Strix Halo se hicieron con el backend Vulkan, que ha sido retirado del motor; las cifras HRX estan pendientes de re-medicion.
- No hay datos publicados de benchmarks de tareas (razonamiento, codigo, matematicas) ni de idiomas soportados.
- No se documenta soporte de tool calling, function calling ni agentes; para esos casos de uso habria que validar el comportamiento empiricamente.
- Riesgo de alucinacion propio de un modelo de 1,73B; no hay evaluaciones de seguridad ni de sesgos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Zyphra y conviene revisar su model card original para condiciones adicionales.
- La longitud de contexto no esta documentada en esta ficha; no asumir ventanas largas sin verificar en el modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/1bit-MONSTER/Zamba2-1.2B-instruct-GGUF
- Modelo base: https://huggingface.co/Zyphra/Zamba2-1.2B-instruct
- Familia 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Issue del error HRX en Zamba2: https://github.com/1bit-MONSTER/engine/issues/3491
- PR del fix del nodo de copia de estado: https://github.com/1bit-MONSTER/llama.cpp/pull/510
- Auditoria de publicacion: https://github.com/1bit-MONSTER/engine/issues/3723
- Seguimiento del port Loom para Zamba2: https://github.com/1bit-MONSTER/engine/issues/3741
- Soporte upstream de Zamba2 en llama.cpp: `ggml-org#21412` (referencia citada en la model card)
