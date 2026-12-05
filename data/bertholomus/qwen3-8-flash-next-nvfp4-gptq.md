# bertholomus/Qwen3.8-Flash-Next-NVFP4-GPTQ

## Resumen

Qwen3.8-Flash-Next-NVFP4-GPTQ es una cuantización de precisión mixta del modelo multimodal Qwen3.8-Flash-Next, publicada por el usuario independiente BertholomusAI (bertholomus) sobre los pesos originales del equipo Qwen. El objetivo no es otro que hacer viable el despliegue del modelo completo, con sus 157.599.873.939 parámetros (unos 157,6 mil millones) y una ventana de contexto de 262.144 tokens, en una única GPU profesional Blackwell de 96 GB, en concreto una RTX PRO 6000. El resultado es un checkpoint de 112,8 GB de descarga que el motor TensorFold carga en aproximadamente 106,3 GB.

La receta combina NVFP4 (E2M1 con escala FP8 cada 16 elementos y escala tensorial FP32) para los expertos enrutados, calibrado con GPTQ y empaquetado en el layout `MIXED_PRECISION` de ModelOpt, con MXFP8 (FP8 E4M3 con escala UE8M0 cada 32) para las 384 capas lineales densas (proyecciones de atención, DeltaNet y expertos compartidos). Los routers, embeddings, LM head, cabeza MTP, torre de visión y normalizaciones permanecen en BF16, y las activaciones se mantienen también en BF16, por lo que se trata de una cuantización weight-only W4A16.

Es relevante ahora porque demuestra que un modelo de esta escala, con arquitectura híbrida y capacidades image-text-to-text, puede servirse con latencia interactiva (159 tok/s en decodificación de un solo flujo) y contexto largo real (aguja encontrada a 130K y 250K tokens) en hardware de una sola tarjeta, sin modificar el motor de inferencia. La licencia aplicable es la Qwen Community License 1.0, con restricciones específicas para uso comercial como servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención y capas DeltaNet, mezcla de expertos (MoE) enrutada y cabeza MTP; torre de visión integrada (image-text-to-text) |
| Parametros totales | 157.599.873.939 (≈157,6 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (ventana completa soportada por el motor) |
| Tipos de cuantizacion | NVFP4 (E2M1, escala FP8 por grupo de 16, escala tensorial FP32) para expertos enrutados y tabla n-gram; MXFP8 (E4M3, escala UE8M0 por grupo de 32) para 384 lineales densas; BF16 para router, embeddings, LM head, MTP, visión y normas; activaciones BF16 (W4A16) |
| Idiomas soportados | no disponible (la model card no detalla la cobertura lingüística) |
| Licencia | Qwen Community License 1.0 (`qwen-community-1.0`, etiquetada como `other`) |
| Formato de pesos | safetensors (librería `tensorfold`; layout ModelOpt `MIXED_PRECISION`; GPTQ en expertos) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura híbrida que alterna mecanismos de atención con capas DeltaNet, e incorpora una mezcla de expertos con expertos enrutados y expertos compartidos, además de una cabeza MTP (multi-token prediction) y una torre de visión que habilita el pipeline image-text-to-text. Esta cuantización se construyó a partir de la revisión `812d96e10a0dd82b69d749e68693698cf6c36daa` del checkpoint original.

El proceso de cuantización aplica GPTQ (Frantar et al., 2022) sobre los expertos enrutados en NVFP4, calibrado con artículos de entrenamiento de WikiText-2 y código fuente Python de exllamav3, sin compartir documentos con el conjunto de evaluación. Las capas densas se cuantizaron a MXFP8 desde la fuente BF16, replicando el layout del checkpoint FP4 de NVIDIA. La versión v1.1 (19 de noviembre de 2026) sustituye el BF16 de las capas densas por MXFP8, lo que reduce la descarga en 2,8 GB, libera 2,65 GiB adicionales para contexto, mejora la velocidad entre un 5 y un 7 % y rebaja ligeramente la perplejidad, a costa de un KL medio algo mayor (0,096 frente a 0,083). La v1.0 con capas densas en BF16 sigue disponible en la rama `bf16-dense`.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de hasta 262.144 tokens.
- Procesamiento de imagen y texto de entrada (pipeline image-text-to-text) gracias a la torre de visión en BF16.
- Razonamiento matemático y resolución de problemas verificados en las pruebas de humo del autor (4/4 en matemáticas, hechos, código y JSON exacto).
- Generación de código, incluyendo salida estructurada en JSON exacto.
- Recuperación de información en contextos muy largos: aguja encontrada tanto a 130K como a 250K tokens.
- Decodificación determinista en modo greedy: la salida se repite exactamente.
- Soporte de prompt caching y de múltiples flujos paralelos (hasta 16 agentes probados, 8 en paralelo real).
- Capacidad de predicción multi-token mediante la cabeza MTP.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Modo thinking: la model card menciona pruebas con "thinking off", lo que implica que el modelo base dispone de modo de razonamiento; no se detalla su comportamiento en esta cuantización.
- Idiomas: no disponible.

## Casos de uso

- Asistencia sobre documentación extensa: con 262.144 tokens de contexto y recuperación verificada a 250K, el modelo puede ingerir manuales técnicos, contratos o bases de conocimiento completas y responder preguntas sin fragmentar el material en trozos.
- Procesamiento de documentos escaneados con imagen: al ser image-text-to-text, permite extraer y razonar sobre el contenido de capturas, formularios o páginas escaneadas junto con instrucciones en lenguaje natural.
- Atención al cliente multi-turno: el prompt caching y el soporte de 8 agentes en paralelo con primer token en 0,14 s permiten mantener conversaciones concurrentes con un prompt de sistema compartido de unos 8K tokens.
- Generación de código en pipelines internos: la salida JSON exacta y el rendimiento de 159 tok/s en decodificación lo hacen adecuado para tareas de transformación de código y generación estructurada dentro de flujos automatizados.
- Análisis de repositorios o corpus de código: la ventana completa permite cargar módulos enteros o varios ficheros relacionados y razonar sobre dependencias sin truncamientos.
- Agentes autónomos con memoria larga: la cabeza MTP y la tabla n-gram integrada aceleran la decodificación especulativa, lo que reduce la latencia en bucles de razonamiento de varios pasos.
- Evaluación de calidad de cuantizaciones: el checkpoint sirve como referencia práctica para comparar NVFP4+MXFP8 frente a BF16 en tareas de prosa y código (KL medio de 0,096, perplejidad de 6,20 frente a 6,19 en BF16).

## Benchmarks y rendimiento

Rendimiento medido por el autor en una RTX PRO 6000 Blackwell (96 GB, sm_120) con TensorFold 1.2.9, thinking off y decodificación greedy:

| Prueba | v1.1 (MXFP8 denso) | v1.0 (BF16 denso) |
|---|---|---|
| Decodificación, un flujo (768 tokens nuevos) | 159 tok/s | 152 tok/s |
| Prefill, prompt de 32.797 tokens, en frío | 6.076 tok/s | 6.702 tok/s |
| Contexto | 262.144 tokens | 262.144 tokens |
| Aguja a 130K / 250K | encontrada / encontrada | encontrada / encontrada |
| Salida greedy repetible | sí | sí |
| 4 pruebas de humo (matemáticas, hecho, código, JSON) | 4/4 | 4/4 |

Concurrencia (`--parallel 8 --context 32768`, prompt cache activo, 0 errores en todas las filas):

| Agentes | tok/s totales | tok/s por agente | Primer token p50 |
|---|---|---|---|
| 1 | 120 | 169 | 0,11 s |
| 4 | 320 | 94 | 0,14 s |
| 8 | 445 | 62 | 0,14 s |
| 16 (8 en espera) | 405 | 56 | 4,8 s |

Cuatro agentes con ventana completa (`TF_FLASHNEXT_KV_PAGES=256 --parallel 4 --context 262144`): 4/4 agujas encontradas en documentos de ~241K tokens, con tiempos de 54 a 194 s; el pool de páginas es de 1.410 páginas y algunas peticiones aún esperan.

Calidad frente al modelo BF16 (KL por token, teacher-forced, prosa y código retenidos, incluyendo el error de la tabla n-gram):

| Comprobación | v1.1 (MXFP8) | v1.0 (BF16) | NVFP4 round-to-nearest |
|---|---|---|---|
| KL medio | 0,096 | 0,083 | 0,107 |
| Coincidencia top-1 | 88,3 % | 89,3 % | 88,8 % |
| Perplejidad (BF16 = 6,19) | 6,20 | 6,22 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el motor carga 106,3 GB (77,5 GB de tensores del modelo más 28,8 GB de tabla n-gram) sobre una GPU de 96 GB; una ventana completa de 262.144 tokens requiere la reserva de memoria por defecto, y dos ventanas completas caben con `TENSORFOLD_MEMORY_RESERVE_GIB=1`.
- GPU recomendada: RTX PRO 6000 Blackwell (96 GB, sm_120), único hardware probado.
- No cabe en GPUs de consumo convencionales (RTX 4090 de 24 GB, RTX 5090 de 32 GB); se necesita una tarjeta profesional de 96 GB o un conjunto multi-GPU no probado.
- Despliegue: exclusivamente con el binario de TensorFold 1.2.9 (Apache-2.0), mediante `tensorfold-native serve bertholomus/Qwen3.8-Flash-Next-NVFP4-GPTQ`. Otros motores (vLLM, llama.cpp, Ollama, TGI) no están soportados ni probados.
- Latencia y throughput: 159 tok/s en decodificación de un flujo, 6.076 tok/s en prefill en frío, 445 tok/s agregados con 8 agentes y primer token de 0,11-0,14 s en configuraciones concurrentes.
- Modos de memoria: `TF_FLASHNEXT_KV_PAGES=256` con `--parallel 4 --context 262144` permite compartir un pool de páginas entre cuatro flujos; TensorFold lo marca como experimental y desactiva el prompt cache en ese modo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (BF16) | 157,6 mil millones | 262.144 | safetensors BF16 | Qwen Community License 1.0 | Hugging Face (Qwen) |
| Qwen3.8-Flash-Next-NVFP4-GPTQ v1.1 (este) | 157,6 mil millones | 262.144 | safetensors NVFP4/MXFP8/BF16 | Qwen Community License 1.0 | Hugging Face (bertholomus) |
| Qwen3.8-Flash-Next-NVFP4-GPTQ v1.0 | 157,6 mil millones | 262.144 | safetensors NVFP4/BF16 | Qwen Community License 1.0 | Hugging Face (rama `bf16-dense`) |

Frente al checkpoint BF16 original, esta cuantización reduce la huella de 106,3 GB cargados y permite servirlo en una sola GPU de 96 GB con una pérdida de calidad mínima (KL medio de 0,096, perplejidad de 6,20 frente a 6,19). Frente a una cuantización NVFP4 round-to-nearest del mismo layout, la calibración GPTQ mejora el KL medio (0,096 frente a 0,107). No se dispone de datos de benchmarks estándar para comparar con alternativas de otros fabricantes; no disponible.

## Limitaciones y advertencias

- Solo se ha probado con TensorFold 1.2.9 sobre sm_120; otros motores y GPUs no están verificados y pueden no cargar el layout `MIXED_PRECISION`.
- La licencia Qwen Community License 1.0 exige una licencia adicional de Qwen para ofrecer el modelo como servicio (Model as a Service) o como asistente de IA empresarial; el uso interno sin acceso de terceros está exento.
- La cuantización introduce degradación medible: 88,3 % de coincidencia top-1 con el modelo BF16 y un KL medio de 0,096, con mayor riesgo de divergencia en tareas sensibles a la precisión numérica.
- El modo de cuatro agentes con ventana completa es experimental, desactiva el prompt cache y algunas peticiones esperan páginas del pool.
- La tabla n-gram de 28,8 GB añade un error propio al cómputo de calidad y consume una parte importante de la VRAM.
- No hay información sobre idiomas soportados ni sobre sesgos del modelo base en la documentación proporcionada.
- El autor no está afiliado ni respaldado por Qwen ni por TensorFold; el soporte y las actualizaciones dependen de un mantenedor independiente.
- Riesgo de alucinación: no cuantificado en la información disponible, aunque es inherente a los modelos generativos de esta escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bertholomus/Qwen3.8-Flash-Next-NVFP4-GPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Receta y herramientas (inicio en un comando, fichero de instalación de agente, smoke test, utilidades de calidad): https://github.com/bertholomus/Qwen3.8-Flash-Next-NVFP4-Recipe
- Motor TensorFold: https://github.com/ashhart/TensorFold
- Licencia Qwen Community License 1.0: https://huggingface.co/bertholomus/Qwen3.8-Flash-Next-NVFP4-GPTQ/blob/main/LICENSE
- GPTQ (Frantar et al., 2022): no disponible enlace directo en la información proporcionada
- WikiText-2 (CC BY-SA 4.0): no disponible enlace directo en la información proporcionada
- exllamav3 (turboderp, MIT): no disponible enlace directo en la información proporcionada
