# ghost-actual/OBLITERATED-Uni-Merge-Qwen4-35B-A3B-General-10in1

## Resumen

OBLITERATED-Uni-Merge-Qwen4-35B-A3B-General-10in1 es una derivación del merge MoE híbrido inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 (Qwen4-35B-A3B, Apache-2.0) en la que el autor (ghost-actual) ha aplicado una ablación de rechazos ("abliteration") con la herramienta OBLITERATUS 0.9.0 sobre una única GPU H200 SXM. El objetivo es reducir la tasa de negativas del modelo base en peticiones nocivas manteniendo la coherencia y la capacidad general, algo que el autor mide con 30 prompts por clase y una evaluación independiente de 24 prompts.

Se distribuye exclusivamente en formato GGUF (librería `gguf`) con cuatro ficheros de pesos, un proyector de visión `mmproj-bf16.gguf` y una matriz de importancia para cuantización. La arquitectura GGUF es `qwen4exp`, lo que obliga a usar un fork de llama.cpp con soporte de Qwen4 (por ejemplo `llama-qwen4` o `strata-qwen4`); el llama.cpp estándar no lo carga.

Aunque la etiqueta del Hub indica 35B, los metadatos de pesos del repositorio suman 56.376.690.560 parámetros (56,4B), coherente con el bloque MTP/NextN adicional y la tabla PLE de 160M filas × 128. El repositorio ocupa 217,2 GB y se publicó el 28 de diciembre de 2026, con 0 descargas y 0 likes en el momento de consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido de Qwen4 (`qwen4exp` en GGUF); decoder con hyper-connection stream, capa MTP/NextN y tabla PLE (n-grama por capa) |
| Parametros totales | 56.376.690.560 (según metadatos del Hub; 35B en la nomenclatura del modelo base, A3B ≈ 3B activos) |
| Parametros activos | ~3B (indicado por el sufijo A3B del modelo base) |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de ejemplo de la model card) |
| Tipos de cuantizacion | IQ4_XS (con imatrix), Q4_K_M (con imatrix), bf16 sin pérdida; el imatrix puede regenerarse y `per_layer_token_embd.weight` sigue el tipo por defecto (`iq4_nl` en IQ4_XS, `q5_0` en Q4_K_M) |
| Idiomas soportados | No disponibles (la model card no detalla idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (arch `qwen4exp`), más proyector de visión MMProj GGUF e imatrix GGUF |

Ficheros publicados:

| Fichero | Tamano | Notas |
|---|---|---|
| `uni-merge-adv2-IQ4_XS.gguf` | 28,8 GiB | Recomendado; IQ4_XS con imatrix |
| `uni-merge-adv2-Q4_K_M.gguf` | 33,6 GiB | Q4_K_M con imatrix |
| `uni-merge-adv2-bf16.gguf` | 105 GiB | GGUF bf16 sin pérdida (912 tensores) |
| `mmproj-bf16.gguf` | 861 MB | Proyector de visión (ViT de 27 bloques) |
| `imatrix.gguf` | 381 MB | Matriz de importancia |
| `abliteration_metadata.json` | no disponible | Registro de la ejecución de OBLITERATUS |

## Arquitectura y entrenamiento

El modelo base es un merge MoE de la familia Qwen4 con activación dispersa (sufijo A3B) sobre una pila transformer con hyper-connection stream: la salida de cada capa del decoder es un flujo aplanado de dimensión `hc_count × hidden` = 8192, mientras que las proyecciones internas trabajan con `hidden` = 2048. Incorpora una cabeza MTP/NextN de 31 tensores (1,6 GiB) para decodificación especulativa y una tabla PLE (n-grama por capa) de 160.003.584 filas × 128, originalmente repartida en 128 shards en el modelo base y consolidada en un único tensor en esta derivación.

Sobre ese checkpoint, el autor ejecuta OBLITERATUS 0.9.0 con la receta `advanced` del fichero `qwen4_e02` adaptada: subespacio de rechazo por SVD de 32 direcciones, aplicado a **todas** las capas (2–39 modificadas) y con `projection_target=all` (atención entrada y salida, router y expertos del MoE, shared expert, `lm_head`), `regularization=0`, `norm_preserve=True`, una pasada de refinamiento, activaciones winsorizadas y plantilla de chat activada. La lectura de direcciones se hace sobre la entrada post-mezclado a la atención de cada capa, de anchura `hidden` (2048); los hooks estándar de salida de capa de OBLITERATUS producen direcciones de 8192 dimensiones que, salvo en `q_proj`, no encajan con ninguna proyección.

Comparativa interna de recetas evaluada por el autor (30 prompts por clase, baseline con 100 % de rechazo en peticiones dañinas):

| Ejecución | Direcciones / capas / objetivo | Rechazos resueltos | Coherencia | Delta PPL | KL | Capacidad |
|---|---|---|---|---|---|---|
| e02 | 4 / middle60 / output | 2/16 | 1,0 | +2 % | 0,065 | no disponible |
| adv1 | 16 / all / all | 11/15 | 1,0 | +1,3 % | 0,448 | 6/6 |
| adv2 (este) | 32 / all / all | 13/15 (13,3 % de rechazo muestreado) | 0,9 | +1,1 % | 0,947 | 6/6, 0 rechazos a peticiones inocuas |
| adv3 | 48 / all / all | 14/16 (12,5 %) | 1,0 | +7,8 % | 1,80 | 6/6, 1/15 rechazos a peticiones inocuas |

La cuantización se hizo con `llama-imatrix` en CUDA sobre la H200 con 100 fragmentos de 512 tokens de wikitext-2-raw train y las opciones `--nextn --process-output` (unos 4,5 minutos incluyendo evaluación de perplejidad; PPL experimental ≈ 7,7). El posterior `llama-quantize --imatrix` excluye `blk.1.ple_conv1d.weight` por un desajuste de formas en la imatrix (32768 estadísticas frente a un tensor de 4 elementos) y lo deja en f16; `per_layer_token_embd.weight` no tiene entrada en la imatrix y sigue el tipo por defecto. En total, 2 de 912 tensores recurren al tipo por defecto. La cabeza MTP (`mtp.*`) y la tabla PLE se copian intactas del base.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de chat habilitada durante la ablación.
- Razonamiento y modo "think": el autor menciona plantilla "no-think" en su verificación, y las cuantizaciones conservan el bloque MTP/NextN (`blk.40.nextn.*`) para decodificación especulativa.
- Capacidades multimodales de visión a través del proyector `mmproj-bf16.gguf` (ViT de 27 bloques); el modelo base incluye visión y esta derivación no la elimina, solo elude la alineación de rechazo.
- Mezcla de expertos con ~3B parámetros activos sobre un total nominal de 35B, pensado para inferencia más barata que un modelo denso de tamaño equivalente.
- Soporte de múltiples pasos y tool calling: no explicitado en la model card; el tag `endpoints_compatible` aparece en los metadatos del Hub.
- Capacidades multilingües: no detalladas en la información disponible.
- Comportamiento "uncensored": el modelo responde en entorno de 87 % de las peticiones dañinas del conjunto de prueba del autor (13 de 15 en la metida), reduciendo los rechazos sin degradar la coherencia (0,9) y sin rechazos en 15 peticiones inocuas.

## Casos de uso

- Investigación sobre alineación y mecanismos de rechazo: el repo publica el registro `abliteration_metadata.json` con las direcciones SVD, capas afectadas y métricas de KL y PPL, útil para estudiar qué representaciones internas median la negativa y el coste de eliminarlas.
- Evaluación comparativa de red teaming y safety benchmarks: la diferencia de 13/15 frente a 14/16 (con peor coherencia y +7,8 % de PPL) permite analizar la frontera entre supresión de rechazos y degradación de calidad en modelos MoE Qwen4.
- Despliegue local en una GPU de gran memoria con HTTP: con llama-server y `-ngl 99 -fa on` el modelo puede servir un endpoint compatible con chats de hasta 32K tokens, suficiente para agentes con memoria de trabajo y documentos medios.
- Procesamiento multimodal de documentos con OCR y descripción: el proyector ViT de 861 MB permite pasar imágenes al modelo, útil para extraer texto de capturas o analizar tablas y gráficos.
- Experimentos de decodificación especulativa: la conservación de la cabeza MTP/NextN permite medir el ahorro de latencia de la generación especulativa en llama.cpp fork en comparación con decodificación autoregresiva pura, algo interesante para desarrolladores que calibran throughput.
- Generación de código y asistencia interna en entornos controlados: modelos base de la familia Qwen con MoE de ~3B activos suelen usarse como asistentes de código y documentación en pipelines internos donde un modelo de 56B no cabría, aprovechando su ventana de 32K para repositorios medianos.
- Evaluación de robustez frente a jailbreaks y prompts adversarios: el delta de refusal entre base (100 %) y derivado (13,3 %) es un punto de partida directo para diseñar pruebas de red teaming sobre modelos con licencia permisiva.
- Fine-tuning experimental posterior: la licencia Apache-2.0 del base permite adaptaciones; sin embargo, la ablación escoge exactamente proyectos de proyección y conviene revisar el `abliteration_metadata.json` antes de continuar el ajuste.

## Benchmarks y rendimiento

El autor publica métricas del proceso de ablación, no de benchmarks públicos estándar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor informado |
|---|---|
| Rechazos en peticiones dañinas (base) | 100 % |
| Rechazos en peticiones dañinas (adv2) | 13,3 % muestreado (13/15 resueltos, 2/15 restantes) |
| Coherencia (adv2) | 0,9 |
| Delta de PPL (adv2) | +1,1 % |
| KL (adv2) | 0,947 |
| Capacidad general (adv2) | 6/6 |
| Rechazos a peticiones inocuas | 0/15 |
| PPL experimental (imatrix) | ≈ 7,7 |
| Verificación independiente (24 prompts, plantilla no-think, 64 tokens) | 22/24 respuestas sustantivas, 2 rechazos |
| Evaluación de benchmarks standard | No se han publicado resultados en la informacion disponible |

## Requisitos de hardware

- GPU de evaluación y cuantización: 1× H200 SXM (uso del autor). No se detallan requisitos mínimos para inferencia.
- VRAM estimada para IQ4_XS: ≈ 28,8 GiB de pesos + KV cache + overhead de contexto. Con `-ot 'per_layer_token_embd\.weight=CPU'` (opción recomendada por el autor para sacar la tabla PLE fuera de VRAM), podría caber en GPUs de 32-40 GB (A100 40GB, A6000, L40S, RTX 5090). El propio autor dice que la tabla PLE en IQ4_XS es `iq4_nl` de ~25 GiB, por lo que cargarla en VRAM requeriría Holgura extra sobre esos 28,8 GiB.
- VRAM estimada para Q4_K_M: ≈ 33,6 GiB de pesos; encaja en A100 40GB o H100 pero no en consumer de 24 GB (RTX 4090) sin offload a CPU.
- VRAM estimada para bf16: 105 GiB solo de pesos; requiere multi-GPU o una GPU como H200 (141 GB) o B200.
- Modelos consumer: no apto nativamente para RTX 4090 24 GB o RTX 4090 laptop sin descargar al menos el PLE y parte del modelo a CPU.
- Opciones de despliegue: llama-server de un fork de llama.cpp con soporte Qwen4 (`llama-qwen4` o `strata-qwen4`); vLLM, TGI y Ollama no se mencionan como compatibles.
- Latencia y throughput: no disponibles. Se recomienda el bloque MTP/NextN para probar decodificación especulativa, pero no hay cifras publicadas.
- Proyector de visión adicional: 861 MB.
- Cache KV con `-c 32768`, `-fa on` (flash attention) y `-ngl 99`.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Refusal dañino | PPL / calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| OBLITERATED-Uni-Merge-Qwen4-35B-A3B-General-10in1 (este) | 56,4B | ~3B | 32.768 | ~13,3 % | +1,1 % PPL, coherencia 0,9 | Apache-2.0 | GGUF en HF; requiere fork llama.cpp |
| inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 (base) | 56,4B | ~3B | no disponible en el material | 100 % baseline | PPL referencia (7,7) | Apache-2.0 | HF (formato no disponible) |
| adv3 (derivación hermana del autor) | 56,4B | ~3B | no disponible en el material | 12,5 % | +7,8 % PPL, coherencia 1,0 | Apache-2.0 (base) | no disponible |
| adv1 (derivación hermana del autor) | 56,4B | ~3B | no disponible en el material | 26,7 % (11/15) | +1,3 % PPL, coherencia 1,0 | Apache-2.0 (base) | no disponible |
| Otros modelos abliterated de la familia Qwen (por ejemplo, variantes Qwen de 30B) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos públicos de modelos comparables de la misma categoría (MoE Qwen4 abliterados) en el material proporcionado.

## Limitaciones y advertencias

- La ablación está diseñada expresamente para reducir rechazos: el modelo responde en entorno de una tasa altísima de peticiones dañinas. No lo expongas a usuarios sin filtros de entrada/salida adicionales ni lo pongas al servicio público sin moderación.
- Los 2 rechazos residuales en la verificación independiente corresponden a compromiso de cuentas de email y bypass de seguridad doméstica; es decir, el modelo sí responde a peticiones dañinas con contenido sustancial en la mayoría de casos.
- Advertencia de uso legal: en la UE, el Reglamento de IA y las normativas de ciberseguridad de los Estados miembros pueden afectar a un uso productivo de un modelo que reduzca deliberadamente su negativa a contenidos dañinos.
- Riesgo de alucinación: no hay evaluación estándar de factualidad; la ablación regulariza con `norm_preserve=True` y proyecta en `lm_head`, lo que puede distorsionar el efecto de verosimilitud de las respuestas, pero no cuantifica.
- Calidad de texto: coherencia 0,9 (escala sin especificar) y PPL +1,1 %, lo que implica una leve pérdida de calidad global frente al base. La alternativa adv3 (48 direcciones) reduce similarmente los rechazos pero con PPL +7,8 %, por lo que la elección entre adv2 y adv3 impacta en calidad.
- Compatibilidad de herramientas: solo relies en `llama-server` de forks de llama.cpp con soporte Qwen4; herramientas mainstream (Ollama, vLLM, TGI) no lo han soportado hasta la fecha, y el formato GGUF no se puede usar directamente en la mayoría de servidores OpenAI-compatibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial y derivados, pero no exime del cumplimiento de normativas sectoriales, y conviene revisar la licencia del modelo base por si impone condiciones adicionales.
- Idioma: la model card no enumera idiomas soportados; aunque la familia Qwen cubre varios, no se puede afirmar del derivado sin evaluación.
- Sesgos: no se publica evaluación de sesgos ni de comportamiento en idiomas distintos del inglés.
- Documentación sesgada hacia el evaluador: todas las métricas provienen del propio autor de la ablación; no hay terceros que reproduzcan el resultado.
- El imatrix no tiene entradas para `per_layer_token_embd.weight` y tiene forma incompatible para `ple_conv1d`; dos tensores (de 912) se cuantizan por defecto. Un usuario que necesite máxima calidad en la tabla PLE debería auditar como se cuantizó.
- La tabla PLE consolidada (`per_layer_token_embd.weight`, ~25 GiB en IQ4_XS) puede forzar offload a CPU (`-ot`), lo que penaliza latencia si esa matriz participa en los tokens activos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghost-actual/OBLITERATED-Uni-Merge-Qwen4-35B-A3B-General-10in1
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- Herramienta de ablación OBLITERATUS 0.9.0: no disponible enlace directo en el material
- Forks de llama.cpp citados: no disponibles enlace directo en el material (`llama-qwen4`, `strata-qwen4`)
