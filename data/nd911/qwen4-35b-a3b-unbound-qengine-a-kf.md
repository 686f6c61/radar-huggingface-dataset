# ND911/Qwen4-35B-A3B-Unbound-QEngine-A-KF

## Resumen

Qwen4-35B-A3B-Unbound-QEngine-A-KF es una conversión no oficial de la comunidad del modelo Qwen4-35B-A3B-Unbound v2.0 (fine-tune sin censura de nokeep) al formato de checkpoint `qwen4:a-kf` de QEngine, en modo calidad y generada a partir del modelo BF16 publicado. El autor de la conversión es ND911, y combina el fine-tune Unbound con los activos base oficiales de Qwen/Qwen4-35B-A3B y la receta QEngine de bpx03. El resultado es un build mixto en precisión que cuantiza el 99,99 % de las unidades de expertos enrutados (20.478 de 20.480) a 4 bits con GPTQ.

Se trata de un modelo MoE con 35.000 millones de parámetros totales y 3.000 millones activos (según el identificador), orientado a roleplay, tool calling y visión (image-text-to-text), con 262.144 tokens de contexto verificados en una RTX 4090. Es relevante ahora porque permite ejecutar un MoE de esa escala con ventana de 256K sobre hardware de consumo (24 GB), algo que normalmente exige GPUs de centro de datos, a costa de quedar atado a un único motor de inferencia: QEngine.

La advertencia central es doble: el checkpoint solo carga en QEngine (no en llama.cpp, vLLM ni Transformers) y el fine-tune es explícitamente sin censura y sin controles de seguridad, por lo que su exposición a usuarios o herramientas externas requiere moderación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) sobre transformer híbrido; incluye atención QSA, proyecciones Gated DeltaNet, shared expert, tabla n-gram INT8 y torre de visión |
| Parámetros totales | 35B (según el identificador del modelo; recuento no verificado por el publicador) |
| Parámetros activos | 3B (según el identificador del modelo; recuento no verificado) |
| Longitud de contexto | 262.144 tokens (confirmado en la prueba de humo con `--max-ctx 262144`) |
| Tipos de cuantización | 4 bits GPTQ en expertos enrutados (formato `kf`), INT4 RTN en 520 unidades MTP, cómputo denso/shared en INT8, tabla n-gram INT8, caché KV en FP8 por defecto |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en layout propio de QEngine A-KF (no compatible con llama.cpp, vLLM ni Transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con componentes híbridos: proyecciones de atención QSA (40 unidades), proyecciones Gated DeltaNet (90), un shared expert (120 unidades), una tabla n-gram INT8 de 128 shards, proyecciones PLE key/value y una torre de visión con 333 tensores. Sobre esa base, la conversión prioriza el fine-tune Unbound en los pesos enrutados: de las 20.480 unidades de expertos enrutados, 20.478 se recuantizan con GPTQ al formato de 4 bits `kf` y 2 conservan los códigos del modelo base oficial. De las 1.317 unidades MTP, 520 se recuantizan a INT4 con la receta RTN del destino y 797 se copian tal cual de Unbound. Los tensores pasados a través de Unbound incluyen atención QSA, Gated DeltaNet, el shared expert y un tensor cambiado de la clase "other-tensors"; los activos reutilizados del base oficial incluyen la tabla n-gram INT8, las 2 proyecciones PLE y los 333 tensores de visión, además de los ficheros `token_rank.bin` y `expert_prior.bin`.

La calibración GPTQ utiliza las Hessianas medias por capa del base oficial A-KF (552 casos / 305.498 filas), sin pasada de calibración sobre el fine-tune, y se ejecutó con QEngine 2.7.3 (`qengine-convert r6.1`) en modo `quality`, sin fallbacks RTN entre las 20.478 unidades GPTQ. El conversor marca como clases con pérdida la capa MTP, la tabla n-gram y los expertos enrutados, de modo que no es una redistribución bit-exacta del BF16. No se detalla el volumen de tokens de entrenamiento ni si el fine-tune original usó RLHF o DPO. En inferencia, QEngine ejecuta el layout A-KF con expertos enrutados a 4 bits, cómputo denso/shared en INT8 donde lo indica la receta y decodificación especulativa (aceptación media de 7,47 y 110 de 111 tokens aceptados, 99,1 %, en una secuencia numérica corta).

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Comprensión de imágenes (input image-text-to-text) mediante la torre de visión, activable solo con `--vision 1`; en la prueba con una captura PNG de 847x624, 520 tokens de imagen en 0,45-0,51 s.
- Tool calling y function calling (etiqueta declarada por el autor).
- Soporte de agentes y razonamiento paso a paso (etiqueta declarada; no hay más detalle).
- Multilingüe, con inglés y chino como idiomas declarados.
- Fine-tune "uncensored" orientado a roleplay: elimina los rechazos de seguridad del modelo base.
- Mesa de contexto de hasta 262.144 tokens en una sola GPU de 24 GB.

## Casos de uso

- Atención al cliente automatizada: con 256K tokens de contexto verificados, el modelo mantiene historiales de conversación muy largos sin truncar, incluyendo adjuntos de imagen en forma de captura de pantalla para diagnóstico de incidencias. Requiere moderación externa por ser un fine-tune sin censura.
- Escribir code y tool calling en pipelines: admite función y razonamiento multi-paso, por lo que puede orquestar llamadas a APIs internas en flujos de CI/CD; conviene desplegarlo en un entorno con permisos acotados por su falta de guardrails.
- Roleplay y generación creativa interactiva: es el caso de uso original del fine-tune Unbound, adecuado para personajes persistentes con memoria de contexto extensa en aplicaciones de ocio conversacional.
- Análisis de documentación técnica extensa con imágenes: la combinación de 256K de contexto y torre de visión permite resumir manuales, diagramas y esquemas en una sola pasada sobre una RTX 4090.
- Doblaje interno de transcripciones multilingües: con soporte de inglés, chino y multilingüe, sirve para resumir y reescribir documentación bilingüe; los idiomas distintos de en/zh no están verificados.
- Despliegue en un único servidor con RTX 4090 para prototipado de agentes: el modelo carga en ~49 s en caliente y ofrece 161–184 tok/s de decodificación, suficiente para servidores internos de baja concurrencia con `--max-seqs 1`.
- Investigación sobre cuantización MoE: el fichero `qengine_convert.json` documenta cada tensor convertido y sirve de referencia reproducible para estudios de recuantización GPTQ en MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El publicador advierte explícitamente de que no ejecutó ningún benchmark de calidad estandarizado de este build cuantizado de Unbound y de que no deben asumirse los números publicados del BF16.

Mediciones puntuales del publicador en una RTX 4090 (24 GB, Windows 11, driver 621.47, 64 GB de RAM, QEngine 2.7.3, ejecución única, no benchmark estandarizado):

| Medición | Valor observado |
|---|---|
| Contexto confirmado | 262.144 tokens |
| Tiempo de carga | ~49 s en recarga con page-cache caliente; ~2 min en cargas frías |
| Decodificación de texto, page-cache (`FLASH_NGRAM_PIN=0`, visión activada) | 161,2 tok/s internos; 128 tokens en 793,81 ms; 102,9 tok/s cliente incluyendo 434,54 ms de prefill (1,244 s total) |
| Decodificación de texto, pinned-table (sin visión) | 184,1 tok/s internos; 128 tokens en 829 ms de pared (154,4 tok/s cliente) |
| Decodificación especulativa | Aceptación media 7,47; 110 de 111 tokens esbozados aceptados (99,1 %) en una secuencia numérica corta; la aceptación depende de la tarea |
| Codificación de imagen | 847x624 PNG: 520 tokens de imagen en 0,45–0,51 s; 0,00 s en caché |
| Salud de visión | `{"status":"ok","vision":"ok"}` |
| VRAM en RTX 4090 | ~23,1–23,2 GiB de 24 GiB, con ~0,4 GiB libres; QEngine llena la tarjeta a propósito |
| Pesos y estado en GPU | ~16,97 GB en GPU más ~8,5 GB de expertos enrutados fríos en RAM anclada |
| RAM del sistema | ~8,5 GB anclados para expertos en host más el mapa de la tabla n-gram INT8 de ~20,8 GB |

## Requisitos de hardware

- VRAM estimada: ~23,1–23,2 GiB en RTX 4090 con contexto máximo y visión, con ~8,5 GB de expertos enrutados residentes en RAM anclada; los pesos totales en GPU son ~16,97 GB. El repo pesa 46,1 GB en disco.
- GPU recomendadas: NVIDIA GeForce RTX 4090 24 GB es la única configuración realmente medida (Ada, `sm_89`). El publicador no documenta qué otras GPU funcionan con este layout.
- GPU de consumo: sí cabe en RTX 4090, aunque al límite (unos 0,4 GiB libres); no hay datos de RTX 3090, 4080 u otras tarjetas.
- RAM de sistema: al menos ~20,8 GB para mapear la tabla n-gram INT8 más ~8,5 GB anclados en el modo page-cache; además el autores indica 64 GB de RAM en el emisor, aunque no confirma el mínimo.
- Opciones de despliegue: exclusivamente QEngine (VRAM con `--vision 1` para visión y `--max-ctx 262144`). No carga en llama.cpp, vLLM, TGI, Ollama ni Transformers, por usar un layout propio.
- Rendimiento medido: 161,2–184,1 tok/s de decodificación con `--max-seqs 1`, prefill de 434,54 ms en el prompt medido, 0,45–0,51 s por primera imagen y ~49 s de carga en caliente. No hay datos de concurrencia superior a una secuencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad y formato |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-QEngine-A-KF (este) | 35B totales / 3B activos | 262.144 tokens | Apache 2.0 | Solo QEngine (A-KF); repo de 46,1 GB |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B / 3B activos | no disponible | no disponible | Activos oficiales BF16/INT8 reutilizados en este build; no se detalla el repo |
| nokeepai/Qwen4-35B-A3B-Unbound (fuente BF16) | 35B / 3B activos | no disponible | no disponible | BF16, rev `0da84d87f50cf834a8bcec7496d6b5f0ebed5306` |
| bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine (receta/unbased QEngine) | 35B / 3B activos | no disponible | no disponible | QEngine; rev `93d42a4a509a2ef71987ef459be52c59ba9e51c9` |

No hay datos de rendimiento comparativo entre variantes; solo el build de este repositorio tiene mediciones en RTX 4090.

## Limitaciones y advertencias

- Sin censura: nokeep declara que el modelo sigue instrucciones dañinas y no tiene barreras de seguridad; la cuantización no añade guardrails. Es necesario aplicar moderación y controles de permisos propios antes de exponerlo a usuarios o herramientas externas.
- Incompatibilidad total con motores estándar: no se puede usar con llama.cpp, vLLM, Transformers, TGI u Ollama.
- Bloqueo generado por la venta: la conversión es con pérdida en la capa MTP, la tabla n-gram y los expertos enrutados; no es bit-exacta respecto al BF16 y no se ha medido la degradación de calidad.
- Riesgo de alucinación: inherente a un modelo conversacional sin benchmarks de veracidad publicados; el contexto de 256K aumenta el riesgo de mezclar información entre documentos.
- Idiomas no verificados más allá de inglés y chino.
- Licencia Apache 2.0 en la cabecera, pero la model card no detalla las obligaciones derivadas del fine-tune Unbound ni del modelo base Qwen; faltan condiciones específicas más allá del enlace a la licencia.
- Requiere ~21 GB de RAM reservada para la tabla n-gram INT8 y ~8,5 GB anclados, además de una GPU de 24 GB; el modelo no está pensado para equipos con menos memoria.
- El recuento de 35B/3B procede del identificador y está marcado como no verificado por el propio autor.
- El layout QEngine limita la portabilidad a futuras versiones del motor; versiones distintas de 2.7.3 no están probadas.

## Enlaces

- [ND911/Qwen4-35B-A3B-Unbound-QEngine-A-KF en Hugging Face](https://huggingface.co/ND911/Qwen4-35B-A3B-Unbound-QEngine-A-KF)
- [nokeepai/Qwen4-35B-A3B-Unbound](https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound)
- [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine](https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine)
- [nokeep.ai](https://nokeep.ai)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
