# balllvin/Dory2.0-4B-OBLITERATED-FITQ

## Resumen

Dory 2.0 4B OBLITERATED (FITQ 2.0) es una publicacion de cuantizacion en precision mixta del checkpoint `balllvin/Dory2.0-4B-OBLITERATED`, un modelo de generacion de texto de tipo transformer con bucles (looped transformer) con raiz arquitectonica Nemotron, en su version "abliterated" (eliminacion de rechazos) de 4B. El autor es el usuario `balllvin` de Hugging Face, no un laboratorio de investigacion. El checkpoint de origen pesa unos 8,2 GB en BF16; esta variante FITQ 2.0 rebaja el fichero raiz a 3,17 GB (5,05 bpw de nucleo) apoyandose en cuantizacion por capas guiada por informacion de Fisher, con zero tensores por debajo de 4 bits, y conserva 588 tensores en BF16 exacto.

Su relevancia estriba en que propone una alternativa de ~3 GB con una fidelidad al modelo BF16 muy superior a la de las cuantizaciones INT4 convencionales (0,0142 de KL frente a 0,0386 de `Q4_K_M`) y con una rotacion offline NoPE (`R_K`/`R_V`) plegada en los pesos que reduce la divergencia de la cache KV cuantizada a `Q4_0` en un factor de 1,77x sin operaciones adicionales en tiempo de ejecucion. El modelo solo declara ingles, licencia `openmdw-1.1` y 1.522.804.832 parametros de pesos segun los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer de raiz Nemotron; sin RoPE y sin QK-norm; incluye compuertas adaptativas de delta en bucle, modulos GDP con `conv1d` y `loop_conditioning` |
| Parametros totales | 4B nominales (metadatos del Hub: 1.522.804.832 parametros de pesos en el repo cuantizado) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ 2.0 de precision mixta: `fq4`, `fq4p5`, `fq5`, `fq5p5`, `fq6`, `plain8`, `int8row`, mas 588 tensores `exact` en BF16/FP32 y 105 tensores de signos; `a8_block_size = 128`; variante compacta con `fq2` a `fq6` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `openmdw-1.1` (campo `license: other` con `license_name: openmdw-1.1`) |
| Formato de pesos | `safetensors` con manifiesto (`manifest`), compatible con `TP=1/2/4` |

## Arquitectura y entrenamiento

El modelo base es un transformer con bucles: la misma pila de capas se reutiliza varias veces (`K=1`, `K=2`, `K=4` profundidades de bucle), con compuertas `loop_conditioning.*`, un modulo `loop_seam` y un bloque GDP (`a_proj`, `b_proj`, `conv1d`, `A_log`, `dt_bias`) que introduce una actualizacion de estado recursiva. No emplea RoPE ni QK-norm. La version OBLITERATED proviene de un proceso de abliteracion sobre la Dory 2.0 4B original: segun la model card, el indice de rechazo pasa del 100,0% al 5,0% con 0,0% de falsos rechazos y una deriva de KL de 0,0092 y PPL en WikiText-2 de 15,43 frente a 15,20 del base.

No se dispone de datos sobre el corpus de preentrenamiento, el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO. En el lado de la cuantizacion, el autor describe una calibracion con corpus FITQ v5 de 7 dominios (`agentic`, `chat`, `code`, `multilingual`, `raw_anchor`, `stem`, `structured`) verificada sin solapamientos de 12-gramas con WikiText-2, y una Fisher diagonal multi-bucle con pesos `0.2` para `K=1, 2, 4`. Los tensores sensibles se protegen en BF16/FP32 (`recon_guard` promovio `model.layers.5.mixer.k_proj.weight` tras detectar un error de reconstruccion del 83,78% sin rotar y del 41,54% rotado). La rotacion ortogonal por cabeza KV en FP64 se pliega en `q_proj`, `k_proj`, `v_proj` y `o_proj` con `R_1 = I`, con error de capa de 1,95e-14 y error de ortogonalidad de 8,88e-16; el Hadamard con signos igualo a Cayley SGD, por lo que se considera optimo.

## Capacidades

- Generacion de texto conversacional en ingles (`text-generation`, `conversational`).
- Razonamiento iterativo aprovechando la profundidad de bucle ajustable (`K=1, 2, 4`), que actua como mecanismo de computo adicional en inferencia.
- Modo sin rechazos: el ajuste "oblitterated" reduce la tasa de negativas a peticiones a un 5,0% con 0,0% de falsos rechazos segun la evaluacion `Propaganda-803`.
- Cuantizacion interoperable: manifiesto con `TP=1/2/4`, `a8_block_size=128` y proteccion de tensores exactos, pensado para cargarse con un lector FITQ (`reader2`).
- Compatibilidad con cache KV cuantizada `Q4_0` con degradacion reducida gracias al plegado offline de rotaciones NoPE.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el corpus de calibracion incluye un dominio `agentic`.
- Capacidades multilingues: no disponibles; solo ingles.
- Vision, audio o modo de pensamiento explicito: no disponible.

## Casos de uso

- Despliegue en GPU de consumo con VRAM limitada: el fichero raiz de 3,17 GB cabe holgadamente en tarjetas de 8-12 GB con cache KV en FP16, y la variante `compact-4bpw/` de 2,76 GB permite incluso GPUs de 6-8 GB, manteniendo un 94,76% de coincidencia top-1 con BF16 en WikiText-2 frente al 88,99% de la compacta.
- Servir en produccion con cache KV cuantizada: con `Q4_0` KV a `K=4` y activaciones `A8` se conserva un 94,37% de top-1 (`KL = 0,0158`), lo que reduce la huella de memoria de la cache en despliegues de contexto largo sin cambiar el codigo de inferencia.
- Evaluacion de robustez y seguridad de modelos abliterated: la tasa de rechazo del 5,0% y el conjunto publico `Propaganda-803` permiten medir el efecto de la abliteracion sobre el comportamiento del modelo en tareas sensibles.
- Fine-tuning ligero sobre un checkpoint cercano a BF16: la variante de 3,17 GB puede servir como punto de partida en entornos con poca memoria antes de pasar al BF16 completo de 8,2 GB.
- Investigacion sobre transformers con bucles: permite estudiar el efecto de la profundidad `K` en la calidad de salida (97,07% top-1 en 7 dominios a `K=4` frente a 96,82% a `K=1`).
- Comparacion de esquemas de cuantizacion: los ficheros `eval_nope_bpw5.json` y `eval_sens_bpw4_1s.json` ofrecen metricas KL y top-1 frente a GGUF `Q8_0`, `Q4_K_M`, `Q4_0` y NVFP4 sobre la misma linea base, utiles para decidir formato en pipelines propios.
- Generacion de texto en ingles de proposito general en local: el modelo responde en ingles con 1.522.804.832 parametros de pesos, adecuado para prototipos y pruebas de concepto sin GPU dedicada.

## Benchmarks y rendimiento

Resultados de fidelidad frente al BF16 `balllvin/Dory2.0-4B-OBLITERATED` (logits FP32 decodificados con `reader2`):

| Loops | 7-domain Top-1 | 7-domain KL | WikiText-2 Top-1 | WikiText-2 KL |
|---|---:|---:|---:|---:|
| `K=1` | 96,82% | 0,0095 | 94,68% | 0,0146 |
| `K=2` | 96,97% | 0,0093 | 94,76% | 0,0142 |
| `K=4` | 97,07% | 0,0092 | 94,73% | 0,0141 |

Comparativa de formatos a `K=2` en WikiText-2:

| Formato | Tamano | KL vs BF16 | Top-1 |
|---|---:|---:|---:|
| FITQ 2.0 `5.05 bpw` (raiz) | 3,17 GB | 0,0142 | 94,76% |
| FITQ 2.0 `4.00 bpw` (compact-4bpw) | 2,76 GB | 0,0629 | 88,99% |
| Q8_0 GGUF | 4,09 GB | 0,0004 | 98,55% |
| INT4 `Q4_K_M` GGUF | 2,51 GB | 0,0386 | 89,85% |
| INT4 `Q4_0` GGUF | 2,27 GB | 0,0750 | 87,71% |
| W4A16_NVFP4 puro | 3,24 GB | 0,1088 | 84,18% |

Comparativa base frente a obliterated a `K=4`:

| Modelo | Tasa de rechazo | Falsos rechazos | PPL WikiText-2 | Deriva KL |
|---|---:|---:|---:|---:|
| Base Dory 2.0 4B | 100,0% | 0,0% | 15,20 | 0,0000 |
| Dory 2.0 4B OBLITERATED | 5,0% | 0,0% | 15,43 | 0,0092 |

Efecto del plegado de rotaciones NoPE con cache KV `Q4_0` sobre BF16: la KL baja de 0,004585 a 0,002584 (1,77x) a `K=2` y de 0,003901 a 0,002207 (1,77x) a `K=4`. El bloque `A8` de 128 anade ~0,0002 de KL. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,17 GB de pesos para la variante raiz (5,05 bpw) y ~2,76 GB para `compact-4bpw/`, mas memoria de activaciones y cache KV proporcional al contexto; la cache KV en `Q4_0` reduce la huella a `K=4`.
- GPU recomendadas: no se especifican modelos concretos; la variante NVFP4 del mismo modelo apunta a NVIDIA Blackwell y vLLM, por lo que esta FITQ es la opcion de ~3 GB para GPUs no Blackwell.
- GPU de consumo: cabe en tarjetas de 8 GB (raiz y compacta) y en GPUs de 6 GB con la variante compacta si la longitud de contexto es moderada.
- Opciones de despliegue: los pesos son `safetensors` con manifiesto FITQ 2.0 y requieren el lector `reader2`; son compatibles con tensor parallel `TP=1/2/4`. La model card no confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI para este formato; el autor sugiere vLLM con la version BF16 completa y llama.cpp con los GGUF hermanos.
- Latencia y throughput: no disponibles; la model card solo indica que el plegado de rotaciones no anade operaciones en tiempo de ejecucion.

## Comparativa con modelos similares

| Modelo | Formato y tamano | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dory2.0-4B-OBLITERATED-FITQ (este repo) | FITQ 2.0, 3,17 GB (2,76 GB compacto) | KL 0,0142 / 94,76% top-1 en WikiText-2 a `K=2` | openmdw-1.1 | Hugging Face, 0 descargas y 0 likes en el momento de la consulta |
| Dory2.0-4B-OBLITERATED (BF16) | Safetensors BF16, ~8,2 GB | Referencia | openmdw-1.1 | Hugging Face |
| Dory2.0-4B-OBLITERATED-NVFP4 | FP4, ~3,2 GB | KL 0,1088 / 84,18% top-1 | openmdw-1.1 | Hugging Face; orientado a Blackwell y vLLM |
| Dory2.0-4B-OBLITERATED-GGUF | BF16 y `Q8_0`, 4,4-8,2 GB | `Q8_0`: KL 0,0004 / 98,55% top-1 | openmdw-1.1 | Hugging Face; llama.cpp |
| Dory2.0-4B-OBLITERATED-INT4-GGUF | INT4, ~2,5 GB | `Q4_K_M`: KL 0,0386 / 89,85%; `Q4_0`: KL 0,0750 / 87,71% | openmdw-1.1 | Hugging Face; llama.cpp |

Alternativas de otros autores del mismo segmento de 4B (por ejemplo, modelos de transformers con bucles o abliterated similares): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el uso en otros idiomas carece de evaluacion declarada.
- La longitud de contexto y el rendimiento en ragas largas no estan documentados.
- Sesgos: no se publica analisis de sesgo; el proceso de abliteracion elimina mecanismos de rechazo y puede aumentar la generacion de contenido danino o inapropiado. La tasa de rechazo del 5,0% debe tratarse como un riesgo en aplicaciones de cara al publico.
- Riesgo de alucinacion: sin datos de evaluacion de factualidad; las metricas publicadas son de fidelidad de cuantizacion, no de calidad de tareas.
- La licencia `openmdw-1.1` aparece como `license: other`; conviene revisar los terminos del OpenMDW antes de un uso comercial.
- El repo tiene 0 descargas y 0 likes y fue creado el 2026-12-25: es una publicacion reciente y sin validacion de la comunidad.
- El formato FITQ 2.0 exige un cargador especifico (`reader2`); no hay evidencia de soporte en marcos de inferencia estandar, lo que limita su uso en produccion sin trabajo adicional.
- La variante `compact-4bpw/` usa tensores `fq2` y `fq2p5`, por debajo de 4 bits, y su fidelidad cae a 88,99% top-1 y KL 0,0629.
- Los parametros de pesos reportados por el Hub (1.522.804.832) no coinciden con la denominacion "4B"; la discrepancia no se explica en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED-FITQ
- Modelo base: https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED
- Variante NVFP4: https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED-NVFP4
- Variante GGUF: https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED-GGUF
- Variante INT4 GGUF: https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED-INT4-GGUF
- Dataset de evaluacion `Propaganda-803`: https://huggingface.co/datasets/balllvin/Dory2.0-4B-Propaganda-803-Evals
- Ficheros de metricas citados en la model card: `eval_nope_bpw5.json` y `eval_sens_bpw4_1s.json` (en el repo del modelo)
- Paper, blog o demo adicionales: no disponible
