# 1bit-MONSTER/Uni-Merge-Qwen3.5-2B-General-10in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-2B-General-10in1-GGUF es la conversion a formato GGUF del checkpoint comunitario inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1, un modelo denso de aproximadamente 1.943 millones de parametros (2B) construido sobre Qwen/Qwen3.5-2B mediante la fusion de diez checkpoints abiertos de la comunidad con CADS-Flow. La publicacion de esta variante GGUF corre a cargo de 1bit-MONSTER, que convierte los safetensors BF16 del autor original y genera cuantizaciones Q8_0 y Q4_K_M.

La arquitectura es un hibrido denso de atencion lineal gated delta-net combinada con atencion completa (Qwen3_5ForConditionalGeneration, 24 capas, hidden 2048, 8 cabezas de atencion y 2 KV heads, 16 cabezas de atencion lineal). Su longitud de contexto declarada en la model card es de 262.144 tokens y el vocabulario de 248.320 entradas, lo que lo convierte en una opcion interesante para despliegues en hardware modesto con ventanas de contexto muy largas.

Destaca especialmente por el rigor con el que el convertidor documenta la calidad de cada cuantizacion: la variante Q8_0 alcanza un 97,941 % de coincidencia top-1 frente a la referencia BF16 (supera el umbral del 95 % fijado por el autor), mientras que la Q4_K_M se queda en un 89,118 % y se distribuye con una advertencia explicita de calidad inferior al umbral. Todos los pesos son texto unicamente: la torre de vision multimodal ha sido excluida en la conversion GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido denso: gated delta-net linear attention + atencion completa (clase Qwen3_5ForConditionalGeneration) |
| Parametros totales | 1.942.653.248 (~1,94 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (declarada en la model card) |
| Tipos de cuantizacion | Q8_0 (cuantizacion maxima publicada, recomendada) y Q4_K_M (con advertencia de calidad inferior al umbral del 95 %) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (sujeta a las licencias ascendentes de los checkpoints de la comunidad fusionados) |
| Formato de pesos | GGUF (safetensors BF16 disponibles en el repositorio base inclusionAI) |
| Capas | 24 |
| Dimension oculta | 2048 |
| Cabezas de atencion | 8 cabezas / 2 KV heads; 16 cabezas de atencion lineal |
| Vocabulario | 248.320 tokens |
| Tamano del repositorio | 3,4 GB |
| Tamano Q8_0 | 2.076.675.488 bytes (1980,47 MiB) |
| Tamano Q4_K_M | 1.322.978.720 bytes (1261,69 MiB) |
| Referencia BF16 GGUF | 3.897.388.448 bytes |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5-2B de Qwen, en la que alternan capas de atencion lineal gated delta-net (eficiente en memoria para contextos largos) con capas de atencion completa. La model card describe 24 capas, dimension oculta 2.048, 8 cabezas de atencion con 2 KV heads y 16 cabezas de atencion lineal, con un vocabulario de 248.320 tokens y un contexto maximo de 262.144 tokens. La plantilla de chat y el tokenizador son identicos a los del modelo Qwen3.5 base en la revision de origen.

El checkpoint procede de la fusion con CADS-Flow de diez checkpoints comunitarios abiertos sobre Qwen/Qwen3.5-2B. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La conversion a GGUF se realizo con convert_hf_to_gguf.py de llama.cpp (commit ba8cc9a5a2155a051af9c2b2cec977bc6ffd44df) en BF16 y despues llama-quantize para Q8_0 y Q4_K_M. La model card indica que el bloque MTP (multi-token prediction) esta presente en el GGUF, pero no se incluye fichero MTP separado ni mmproj (la torre de vision ha sido excluida, es un GGUF solo texto).

## Capacidades

- Generacion de texto conversacional: el pipeline es text-generation y la etiqueta conversational esta presente; la plantilla de chat coincide con la del Qwen3.5 base.
- Contexto muy largo: ventana declarada de 262.144 tokens, util para documentos extensos o conversaciones multi-turno prolongadas.
- Modelo base generalista fusionado: al combinar diez especialistas comunitarios con CADS-Flow, el checkpoint esta orientado a tareas generales de lenguaje (razonamiento, redaccion, codigo), aunque la model card no detalla capacidades individuales verificadas.
- Soporte de etiquetas think: la model card hace referencia a pruebas con "thinking off", lo que implica que el modelo base Qwen3.5 admite modo de razonamiento con etiquetas think; no se documenta un modo thinking propio del checkpoint fusionado.
- Bloque MTP presente en el GGUF (sin fichero MTP separado).
- Capacidades multimodales: no disponibles en este GGUF (la torre de vision fue excluida en la conversion).
- Tool calling / function calling y soporte de agentes: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas en la informacion disponible.

## Casos de uso

- **Asistente conversacional local en portatil o mini-PC**: con Q8_0 ocupando ~1,98 GiB, cabe en GPU de consumo y permite un chatbot privado con llama-server o 1bit serve, sin depender de la nube.
- **Procesamiento de documentos largos**: la ventana declarada de 262.144 tokens permite resumir o hacer preguntas sobre contratos, informes o libros en una unica pasada, siempre acotando la longitud real a la memoria disponible.
- **Prototipado rapido de aplicaciones sobre Qwen3.5**: al compartir tokenizador y plantilla con Qwen3.5-2B, cualquier pipeline ya construido para ese modelo se puede probar con este checkpoint fusionado sin cambios de integracion.
- **Despliegue en AMD Strix Halo con el motor 1bit**: el autor publica guias y mediciones especificas para Ryzen AI MAX+ 395 (Radeon 8060S + NPU XDNA 2), lo que lo hace adecuado como modelo de referencia en ese hardware.
- **Entornos con restricciones de memoria para inferencia**: el Q4_K_M ocupa 1.261,69 MiB y sirve para pruebas o entornos muy limitados, aceptando la advertencia medida de 89,118 % same top-1 frente a BF16.
- **Investigacion sobre fusion de modelos**: sirve como caso de estudio reproducido de merging con CADS-Flow de diez checkpoints comunitarios sobre Qwen3.5-2B, con trazas de calidad documentadas y hashes verificables.
- **Evaluacion comparativa de cuantizaciones**: el repositorio publica la metodologia (llama-perplexity --kl-divergence, wikitext-2, 8 x 512 tokens, CPU, 4 hilos) y los hashes, lo que permite replicar la evaluacion y usar el modelo como banco de pruebas de cuantizacion.

## Benchmarks y rendimiento

Los unicos datos numericos publicados son las mediciones de fidelidad frente a la conversion BF16 con llama-perplexity --kl-divergence (wikitext-2, 8 fragmentos de 512 tokens = 2.040 tokens puntuados, CPU, 4 hilos, commit ba8cc9a5a2155a051af9c2b2cec977bc6ffd44df). El umbral declarado para publicar una cuantizacion "advertised" es del 95 % same top-1.

| Archivo | Tamano (B) | Same top-1 vs BF16 | Peor de 8 fragmentos | Veredicto |
|---|---:|---|---:|---|
| Uni-Merge-Qwen3.5-2B-General-10in1-Q8_0.gguf | 2.076.675.488 | 97,941 ± 0,314 % | 97,255 % | PASS (cuantizacion maxima recomendada) |
| Uni-Merge-Qwen3.5-2B-General-10in1-Q4_K_M.gguf | 1.322.978.720 | 89,118 ± 0,690 % | 89,118 % | FAIL (por debajo del 95 %) |
| Ruta local Loom (no subida al repo), Q4_K_M con layout partido | No disponible | 93,28 % (472/506; 24 prompts x 24 tokens, greedy, thinking off) | No disponible | Por debajo del 95 % de referencia |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: Q8_0 ocupa 1.980,47 MiB de pesos; Q4_K_M 1.261,69 MiB. A sumar el overhead de contexto KV, que crece con la longitud; la model card no publica cifras de VRAM para contextos largos mas alla de usar -c 4096 como ejemplo.
- **GPU recomendadas**: el fabricante se centra en AMD Strix Halo (Ryzen AI MAX+ 395, Radeon 8060S y NPU XDNA 2) con el motor 1bit. Al ser un modelo de 2B, cualquier GPU moderna con 4-8 GB de VRAM es suficiente para Q8_0 y contextos moderados; modelos tipo A100, H100 o RTX 4090 sobran para este tamano.
- **Cabe en GPU de consumo**: si. Q8_0 cabe en GPUs con >= 4 GB de VRAM efectiva (por ejemplo GTX 1650 4 GB, RTX 3050 6 GB, RTX 3060 12 GB), siempre que se ajuste la ventana de contexto (por ejemplo -c 4096) para no exceder la memoria.
- **Opciones de despliegue**: llama.cpp (llama-server / llama-cli), el motor 1bit (1bit serve --device hrx), y cualquier loader compatible con GGUF. El repositorio indica endpoints_compatible en el Hub. No se mencionan vLLM, TGI ni Ollama de forma explicita, aunque Ollama consume GGUF generico.
- **Latencia y throughput**: no disponible. Las pruebas publicadas son de calidad (same top-1), no de velocidad. Como referencia, las pruebas se ejecutaron en CPU con 4 hilos y llama.cpp; el rendimiento dependera del backend (CPU, GPU Radeon, NPU) y del tamano de contexto.
- **Carga recomendada**: usar Q8_0 como cuantizacion por defecto; reservar Q4_K_M para escenarios donde los 1,26 GiB sean obligatorios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-2B-General-10in1 (GGUF, este repo) | ~1,94 B denso, hibrido delta-net + atencion completa | 262.144 tokens | 97,941 % same top-1 para Q8_0 vs BF16; sin benchmarks de tareas | Apache-2.0 | Hugging Face (1bit-MONSTER); safetensors en inclusionAI |
| inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1 (BF16 original) | ~1,94 B denso | 262.144 tokens (heredado del base) | No disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2 B denso | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Apache-2.0 (segun la model card del repo) | Hugging Face |
| Otros modelos 2B de la familia Qwen con GGUF comunitario | ~2 B | Variable | Variable | Variable (habitualmente Apache-2.0) | Hugging Face |

La comparativa de rendimiento de tareas con alternativas no esta disponible: el autor no publica MMLU, HumanEval ni GSM8K, ni comparaciones frente a otros 2B. La ventaja medible y documentada de este repositorio es la trazabilidad de la cuantizacion (hashes SHA-256, misma revision fija del checkpoint base y medicion explicita del umbral del 95 %).

## Limitaciones y advertencias

- **Calidad de Q4_K_M por debajo del umbral del autor**: 89,118 % same top-1 frente a BF16, por debajo del 95 % fijado como referencia. Usar Q4_K_M implica perdida medible y documentada de fidelidad.
- **Sin torre de vision**: la conversion GGUF elimina el componente multimodal; el modelo no puede procesar imagenes aunque el base Qwen3.5 pudiera.
- **Sin fichero MTP separado ni mmproj**: la decodificacion especulativa MTP integrada puede no aprovecharse con todos los loaders; reducir la ventaja practica si el backend no la soporta.
- **Licencias ascendentes**: el autor indica que el checkpoint esta sujeto a las licencias de los diez checkpoints comunitarios fusionados; hay que verificar cada una antes de un uso comercial, pese a que el modelo base y estos se declaren Apache-2.0.
- **Sesgos y alucinacion**: no se ha publicado evaluacion de sesgos ni de tasa de alucinacion; un modelo de 2B fusionado de diez especialistas debe tratarse con precaucion en tareas sensibles.
- **Sin benchmarks de tareas**: no hay datos de MMLU, HumanEval, GSM8K ni similares; las unicas metricas son de fidelidad de cuantizacion.
- **Idiomas no documentados**: no se especifican idiomas soportados; probablemente los del Qwen3.5-2B base, pero no esta confirmado en la informacion disponible.
- **Contexto efectivo no verificado**: 262.144 tokens es una cifra declarada; el propio ejemplo de ejecucion usa -c 4096, y la memoria KV puede impedir contextos completos en GPU de consumo.
- **Ruta Loom local por debajo del 95 %**: 93,28 % same top-1 en la prueba registrada por el autor (24 prompts x 24 tokens, greedy, thinking off), inferior a la barra de referencia; no se sube ningun paquete Loom al repositorio.
- **Atribucion al redistribuir**: el autor pide preservar la atribucion ascendente y las condiciones de licencia al redistribuir los ficheros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/1bit-MONSTER/Uni-Merge-Qwen3.5-2B-General-10in1-GGUF
- Modelo base en Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Perfil del autor 1bit-MONSTER: https://huggingface.co/1bit-MONSTER
- Perfil de inclusionAI: https://huggingface.co/inclusionAI
- Guia de Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medida: https://1bit.gg/bench.html
- Notas de laboratorio semanales (CSV con resultados brutos): https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Codigo del motor 1bit (Apache-2.0): https://github.com/1bit-MONSTER/engine
- Convertidor llama.cpp utilizado (commit): https://github.com/ggml-org/llama.cpp/tree/ba8cc9a5a2155a051af9c2b2cec977bc6ffd44df
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
