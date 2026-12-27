# EEU/EEU-Dory2.0-4B-Abliterated-GGUF

## Resumen

EEU-Dory2.0-4B-Abliterated-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo EEU-Dory2.0-4B-Abliterated, una version "abliterada" (sin rechazos) de nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16. El modelo base es un transformer hibrido de 4.116.202.816 parametros que combina capas Gated DeltaProduct en bucle ("looped hybrid") con atencion, y que segun la model card soporta hasta 256K tokens de contexto. La cuantizacion la publica el usuario EEU con llama.cpp (rama nemotron-academia de shan18) usando una importance matrix calibrada con 100 chunks de calibration_datav3.txt.

La relevancia de esta publicacion es doble: por un lado ofrece variantes GGUF con imatrix desde Q4_K_M (2,6 GiB) hasta Q8_0 (4,1 GiB) para ejecutar un modelo de 4B en GPUs de consumo; por otro, documenta un proceso de abliteracion que elimina las direcciones de rechazo en las capas 6-50 con un Cohen's d de 7,63 y una divergencia KL en tareas benignas de 0,0471. No incluye resultados de benchmarks propios ni datos de idiomas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaProduct en bucle ("looped hybrid") + atencion |
| Parametros totales | 4.116.202.816 (4,1B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | hasta 256K segun la model card del modelo base |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (todas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (etiqueta Hub: other) |
| Formato de pesos | GGUF (llama.cpp); BF16 en el modelo base nvidia |

Tamano por archivo:

| Archivo | Cuantizacion | Tamano | VRAM recomendada |
|---|---|---|---|
| EEU-Dory2.0-4B-Abliterated-Q4_K_M.gguf | Q4_K_M (imatrix) | 2,6 GiB | 4 GB+ |
| EEU-Dory2.0-4B-Abliterated-Q5_K_M.gguf | Q5_K_M (imatrix) | 2,9 GiB | 4-6 GB |
| EEU-Dory2.0-4B-Abliterated-Q6_K.gguf | Q6_K (imatrix) | 3,2 GiB | 6 GB+ |
| EEU-Dory2.0-4B-Abliterated-Q8_0.gguf | Q8_0 (imatrix) | 4,1 GiB | 6-8 GB |
| imatrix.dat | matriz de importancia | 8,2 MiB | n/a |

## Arquitectura y entrenamiento

El modelo base combina una arquitectura "looped hybrid" con Gated DeltaProduct y mecanismos de atencion, de 4,1 mil millones de parametros, orientada a conversacion y generacion de texto. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO; tampoco documenta innovaciones como decodificacion especulativa en esta version.

Sobre el modelo base, EEU aplica una abliteracion direccional con preservacion de norma y biproyeccion en proyecciones residuales de las capas 6-50 (out_proj, o_proj, down_proj), con alfa = 1,15 y preservando la norma de columna. El procedimiento reporta una separacion pico de rechazo de Cohen's d = 7,63 (bucle 0, capa 33; similitud coseno entre bucles de 0,88), en las modalidades con etiquetas think y sin ellas, con una divergencia KL sobre tareas benignas (razonamiento, codigo y matematicas) de 0,0471. Las cuantizaciones GGUF se generan con una rama especifica de llama.cpp con soporte para Dory2.0 y matriz de importancia, calibrada con 100 chunks de calibration_datav3.txt.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation).
- Razonamiento en modo "pensamiento" con etiquetas think y modo directo sin ellas, segun la descripcion de la abliteracion.
- Razonamiento matematico y generacion de codigo (tareas de evaluacion reportadas en la divergencia KL: razonamiento, codigo y matematicas).
- Contexto largo, de hasta 256K tokens segun la model card del modelo base.
- Modelo sin rechazos: al estar abliterado, no aplica negativas de contenido por defecto.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- Multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: con 4B y contexto de hasta 256K (si se configura correctamente) se puede usar en un chat de escritorio con llama-cli o llama-server, en tarjetas de 4-6 GB.
- Generacion de codigo en entornos sin censura de topicos: tareas de programacion generalista donde no se requiere rechazo de contenido; el modelo tiene modo pensamiento para depuracion.
- Razonamiento matematico paso a paso: uso del modo think para problemas de algebra o logica, con control de temperatura (0,6) y top-p (0,95) sugeridos en la model card.
- Procesamiento de documentos largos: si el contexto 256K se sostiene en quantizaciones Q4-Q5 con VRAM suficiente, permite resumir o consultar ficheros extensos desde un solo prompt.
- Servidor local compatible con OpenAI: llama-server con --port 8080 expone una API que puede sustituir a endpoints de modelos cerrados en prototipos internos.
- Investigacion sobre abliteracion y alineacion: el repo incluye imatrix.dat y descripcion de la metodologia (Cohen's d, KL), util para reproducir o auditar el efecto de eliminar direcciones de rechazo.
- Aplicaciones de bajo recurso (edge): las variantes Q4_K_M (2,6 GiB) caben en GPUs de 4 GB, como portatiles con RTX 3050 o 3050 Ti, o incluso en CPU con llama.cpp.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de Q4, Q5, Q6 y Q8 con la misma imatrix permite medir degradacion por cuantizacion en pipelines de evaluacion propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos reportados son metricas de la abliteracion: Cohen's d de 7,63 (bucle 0, capa 33), similitud coseno entre bucles de 0,88 y divergencia KL de 0,0471 en tareas benignas.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,6 GiB (Q4_K_M), 2,9 GiB (Q5_K_M), 3,2 GiB (Q6_K), 4,1 GiB (Q8_0), sin contar overhead de contexto ni capas activadas.
- GPU recomendadas: cualquier GPU con 4-8 GB o mas; para contexto largo completo se necesita VRAM adicional proporcional a la longitud (los 256K requieren mucha mas memoria que los 2,6-4,1 GiB del peso).
- Caben en GPU de consumo: si, desde RTX 3050 4 GB / GTX 1660 6 GB (Q4_K_M), hasta RTX 4060 8 GB o RTX 4090 24 GB para cuantizaciones altas y contexto largo.
- Opciones de despliegue: llama.cpp (rama nemotron-academia de shan18/llama.cpp hasta que se integre el PR ggml-org/llama.cpp#32766), llama-cli y llama-server (API compatible con OpenAI). No se documenta vLLM, Ollama ni TGI para esta arquitectura.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Parametros sugeridos en la model card: -ngl 99, -c 8192, --temp 0.6, --top-p 0.95.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| EEU-Dory2.0-4B-Abliterated-GGUF | 4,1B | hasta 256K (base) | OpenMDW-1.1 | GGUF (Q4-Q8) en Hub | Abliterado, sin benchmarks publicados |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4,1B (aprox.) | hasta 256K (model card) | no disponible | BF16 en Hub | Modelo base con alineacion de rechazo original |
| EEU/EEU-Dory2.0-4B-Abliterated | 4,1B | hasta 256K (base) | no disponible | Pesos completos en Hub | Version sin cuantizar del mismo abliterado |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Al estar abliterado, el modelo no aplica rechazo por defecto: puede generar contenido danino, sesgado o inexacto; el despliegue en produccion requiere filtrado propio.
- La abliteracion introduce una divergencia KL de 0,0471 en tareas benignas; aun siendo baja, existe un desplazamiento de comportamiento respecto al modelo base que debe validarse en casos de uso concretos.
- Riesgo de alucinacion inherente a modelos de 4B sin benchmarks oficiales publicados; no hay datos de MMLU, HumanEval ni GSM8K en esta informacion.
- Idiomas soportados no disponibles: no asumir buen rendimiento en castellano sin evaluacion previa.
- Contexto de 256K declarado en la model card del base, pero su sostenibilidad real con cuantizaciones Q4-Q8 y en GPUs de consumo no esta documentada.
- Licencia OpenMDW-1.1: revisar terminos de uso comercial y obligaciones de atribucion en https://openmdw.ai/license/1-1/. La etiqueta Hub aparece como "other".
- Soporte de llama.cpp aun no integrado en upstream: requiere compilar la rama nemotron-academia de shan18/llama.cpp hasta que se fusione el PR ggml-org/llama.cpp#32766.
- No se documenta soporte de tool calling, agentes, vision ni audio; util solo para generacion de texto.
- El repo es reciente (creado y actualizado el 2026-12-27) con 0 descargas y 0 likes: no hay evidencia de comunidad ni de pruebas independientes.

## Enlaces

- Hugging Face: https://huggingface.co/EEU/EEU-Dory2.0-4B-Abliterated-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Version abliterada sin cuantizar: https://huggingface.co/EEU/EEU-Dory2.0-4B-Abliterated
- Fork de llama.cpp con soporte Dory2.0: https://github.com/shan18/llama.cpp (rama nemotron-academia)
- PR de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32766
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
