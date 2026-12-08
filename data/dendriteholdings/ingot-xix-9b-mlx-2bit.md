# dendriteholdings/Ingot-XIX-9B-MLX-2bit

## Resumen

Ingot-XIX-9B-MLX-2bit es un modelo de generacion de texto derivado de Prism ML Ternary Bonsai 2 9B, un transformer de aproximadamente 9.410 millones de parametros cuantizado a 2 bits (codigos ternarios con escala fp16 cada 128 pesos). Lo publica el usuario dendriteholdings como espejo publico de una submission ganadora en Ingot, una subnet de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que mas se le aproxima en divergencia KL.

El modelo parte del checkpoint ternario de Prism ML y aplica un refinamiento adicional de los pesos no ternarios para acercarse al profesor Qwen3.5-9B. El resultado son los mismos codigos ternarios del modelo base, pero con el resto de pesos reajustados por el minero. La relevancia practica es acotada: es un artefacto de competicion empaquetado en formato MLX para Apple Silicon, con un caso de uso muy especifico (inferencia local en Mac con huella de memoria reducida) y sin datos publicos de capacidades, idiomas o benchmarks estandar.

El pack ocupa 3,46 GB en safetensors y usa el layout propietario `prism_hadamard_qwen35`, que mlx-lm no carga de forma nativa; requiere MTPLX para servirse como API compatible con OpenAI. No incluye cabeza de borrador MTP, por lo que decodifica un token por paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-9B via Ternary Bonsai 2), cuantizacion ternaria 2-bit con transformada de Hadamard |
| Parametros totales | 9.410.903.280 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit ternario (codigos de 2 bits, escala fp16 y bias por bloque de 128 pesos; 2,25 bits por peso efectivos) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX affine 2-bit, layout `prism_hadamard_qwen35`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-9B, un transformer denso de unos 9.400 millones de parametros. Sobre esa base, Prism ML produjo Ternary Bonsai 2 9B, una version ternaria (pesos en {-1, 0, +1} con escala por bloque) que reduce la huella a unos 2,25 bits por peso. El layout `prism_hadamard_qwen35` aplica una transformada de Hadamard con vectores de signo para redistribuir la energia de los pesos antes de la cuantizacion, lo que reduce el error de reconstruccion.

El proceso de "entrenamiento" en este caso no es un preentrenamiento clasico, sino un ajuste fino de cuantizacion realizado por un minero de la subnet Ingot (hotkey `5FbGddh6eJ4VEjcXXi6ohZfPB3XzmZGHZj7wQSXhBNfujTyR`, uid 185). El minero reajusto los pesos no ternarios para minimizar la divergencia KL respecto al profesor BF16 Qwen3.5-9B, manteniendo intactos los codigos ternarios. La conversion al formato MLX es sin perdida: cada bloque de 128 pesos conserva su codigo ternario y su escala fp16, de modo que cada peso decodifica al mismo valor que usa el kernel GGUF. No hay informacion publica sobre volumen de datos de ajuste, uso de RLHF/DPO ni composicion del dataset.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y conocimiento general heredados del profesor Qwen3.5-9B, sujetos a la degradacion propia de una cuantizacion a 2 bits.
- Capacidad multilingue: no documentada; se desconoce que idiomas conserva tras el ajuste de cuantizacion.
- Tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (modo thinking, vision, audio): no documentadas. La model card menciona una torre de vision heredada de Prism, pero no confirma que este operativa en este pack.
- Decodificacion: sin cabeza de borrador MTP, un token por paso (sin decodificacion especulativa).

## Casos de uso

- Inferencia local en Apple Silicon con memoria unificada limitada: el pack de 3,46 GB permite cargar un modelo de ~9.400 millones de parametros en Macs con 8-16 GB de RAM unificada, algo inviable con pesos BF16.
- Experimentacion con cuantizacion ternaria: util como referencia para estudiar la degradacion de calidad a 2 bits frente al profesor BF16 mediante la metrica KL reportada.
- Evaluacion de pipelines de cuantizacion en subnets de Bittensor: sirve como artefacto de comparacion para mineros y validadores que quieran reproducir el eval de Ingot.
- Servicio de API compatible con OpenAI en local: mediante `mtplx serve` se expone un endpoint HTTP para integrar el modelo en prototipos de aplicaciones sin depender de la nube.
- Generacion de texto offline en entornos con conectividad restringida: al caber en un portatil con Apple Silicon, permite demos y pruebas de concepto sin GPU dedicada.
- Investigacion sobre layouts de pesos no estandar: el uso de `prism_hadamard_qwen35` y la transformada de Hadamard lo convierten en un caso de estudio para implementar kernels de decodificacion personalizados.
- Base para fine-tuning ligero en local: al ser un checkpoint MLX de bajo peso, puede servir de punto de partida para adaptaciones con LoRA en hardware de consumo Apple.

## Benchmarks y rendimiento

La unica metrica publicada es la divergencia KL por token de respuesta frente al profesor BF16 Qwen3.5-9B, ponderada por dominio:

| Modelo | KL (menor es mejor) |
|---|---|
| Ingot-XIX-9B-MLX-2bit (eval ganador) | 0,06176 |
| Modelo rey al que supero, mismo eval | 0,06402 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~3,5 GB de pesos mas overhead de activaciones y cache KV; en la practica, unos 5-6 GB de memoria unificada para contextos moderados (estimacion, no dato del autor).
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 en sus variantes Pro, Max y Ultra) por el soporte MLX. No hay soporte documentado para CUDA.
- Cabe en GPU de consumo: si, en Macs con 8 GB o mas de memoria unificada; no aplica a GPUs NVIDIA/AMD por la dependencia de MLX.
- Opciones de despliegue: MTPLX (`pip install mtplx; mtplx serve --model ... --generation-mode ar --port 8080 --no-auth --yes`), que expone API compatible con OpenAI. mlx-lm no carga el layout. La variante GGUF gemela corre en el fork Dendrite de llama.cpp.
- Latencia y throughput: no disponibles. Al no incluir cabeza MTP, la decodificacion es de un token por paso, lo que limita el throughput frente a variantes con decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Ingot-XIX-9B-MLX-2bit | 9,41 B | 2-bit ternario | no disponible | no disponible | safetensors (MLX) |
| prism-ml/Ternary-Bonsai-2-9B-mlx-2bit | ~9,4 B | 2-bit ternario | no disponible | no disponible | safetensors (MLX) |
| dendriteholdings/Ingot-XIX-9B-Q2 | ~9,4 B | 2-bit ternario | no disponible | no disponible | GGUF |
| Qwen3.5-9B (profesor) | ~9,4 B | BF16 | no disponible | no disponible | safetensors |

La comparativa se limita a los derivados directos del mismo linaje; no se dispone de datos de rendimiento ni de contexto para contrastar con alternativas de otros autores.

## Limitaciones y advertencias

- La cuantizacion a 2 bits introduce degradacion medible: KL de 0,06176 frente al profesor BF16, lo que implica divergencia en la distribucion de siguiente token.
- Sin datos publicados de sesgos, alucinacion, idiomas o contexto; no es apto para produccion sin una evaluacion propia previa.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribucion.
- Dependencia de un layout no estandar (`prism_hadamard_qwen35`): requiere MTPLX o el fork Dendrite de llama.cpp; no funciona con mlx-lm, vLLM ni TGI de forma directa.
- Sin cabeza MTP: decodificacion de un token por paso, con throughput inferior a variantes especulativas.
- Solo Apple Silicon: descarta GPUs NVIDIA/AMD y entornos de servidor convencionales.
- Es un artefacto de competicion (subnet Bittensor): su proposito es la fidelidad al profesor, no la calidad absoluta ni la robustez en tareas reales.
- La torre de vision se hereda del modelo base pero no se confirma su operatividad en este pack.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XIX-9B-MLX-2bit
- Modelo base (Prism ML, MLX): https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-mlx-2bit
- Modelo base (Prism ML, GGUF): https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Variante GGUF gemela: https://huggingface.co/dendriteholdings/Ingot-XIX-9B-Q2
- MTPLX (runtime MLX): https://github.com/youssofal/mtplx
- Fork Dendrite de llama.cpp: https://github.com/DendriteLabs/llama.cpp
