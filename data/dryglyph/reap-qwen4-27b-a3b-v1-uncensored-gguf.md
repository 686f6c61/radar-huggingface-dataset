# DRYGLYPH/Reap-Qwen4-27B-A3B-V1-Uncensored-GGUF

## Resumen

Reap-Qwen4-27B-A3B-V1-Uncensored-GGUF es una cuantizacion en formato GGUF de un modelo derivado de Qwen/Qwen4-35B-A3B al que se le ha aplicado una poda de expertos mediante REAP (Router-weighted Expert Activation Pruning, arXiv:2510.13999, Cerebras) y una ablacion de pesos denominada FSTA para eliminar la postura de rechazo del modelo base. El resultado es un modelo de arquitectura Mixture-of-Experts con 256 expertos ruteados por capa reducidos a 192 (poda del 25 %), manteniendo un computo activo de clase A3B (top-8 expertos ruteados mas experto compartido) y una ventana de contexto operativa de 32 768 tokens segun el ejemplo de arranque del autor.

El modelo lo mantiene DRYGLYPH como una linea de compresion local, no es una publicacion oficial de Qwen, y se distribuye bajo licencia Apache-2.0 heredada del modelo base. Su relevancia practica reside en que ofrece un artefacto de ~31 GB en Q4_K_M (frente a los ~96 GB del BF16) con capacidad multimodal de imagen-texto mediante un proyector mmproj separado, y con pesos de decodificacion especulativa MTP embebidos en el propio GGUF, lo que permite desplegarlo en un unico fichero con llama.cpp.

La variante "Uncensored" elimina los rechazos mediante una unica proyeccion en espacio de pesos (dosis s = 1.0) sobre tensores residuales de las capas 8 a 33, sin fine-tuning ni corpus adicional. El autor advierte de que no hay capa de guardrails restaurable y de que no se ha ejecutado ninguna suite publica de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (derivada de Qwen4-35B-A3B) con poda REAP de expertos |
| Parametros totales | 48 116 926 336 (metadatos del Hub); el autor denomina la linea "27B" tras la poda |
| Parametros activos | Clase A3B: top-8 expertos ruteados + experto compartido |
| Longitud de contexto | 32 768 tokens (valor usado en el ejemplo de llama-server del autor) |
| Tipos de cuantizacion | Q4_K_M (suelo), Q8_0, BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) + proyector de vision mmproj en GGUF BF16 |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts con 256 expertos ruteados por capa en el modelo base Qwen4-35B-A3B. Sobre ese modelo se aplica REAP (Router-weighted Expert Activation Pruning), una poda one-shot que reduce los expertos ruteados de 256 a 192 por capa (25 % de poda) ponderando la activacion por el router, y que preserva el regimen de computo activo de clase A3B. Cada GGUF incluye los pesos MTP (multi-token prediction) en el propio fichero (`blk.40.nextn.*`, con metadato `nextn_predict_layers = 1`), de modo que la decodificacion especulativa funciona sin fichero auxiliar.

Sobre los pesos podados se aplica FSTA (Fine-Scoped Targeted Ablation), un metodo de "uncensoring" que opera unicamente en espacio de pesos. La edicion consiste en una proyeccion `W' = W - s · B Bᵀ W` aplicada sobre la dimension de salida/oculta de un conjunto acotado de tensores residuales (proyecciones de salida de atencion, down-projections de MLP y del experto compartido, y slots de expertos fusionados) en las capas 8 a 33. Las bases del subespacio de rechazo se derivaron de OpenUncensored/Qwen4-35B-A3B-Uncensored (`edit.safetensors`, Apache-2.0). El repositorio publica la dosis s = 1.0; el resto de tensores no se modifica. No hay fine-tuning ni corpus nuevo implicado en la edicion. El proyector de vision (mmproj) es byte-identico al del repositorio hermano censurado y no se ve afectado ni por la poda ni por FSTA, ya que la torre de vision no cambia.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo de razonamiento (etiquetas think) heredado de la linea Qwen4.
- Capacidad multimodal imagen-texto: el pipeline declarado es `image-text-to-text` y se sirve con el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` (902 822 528 bytes), compatible con las tres cuantizaciones.
- Decodificacion especulativa mediante pesos MTP embebidos en el GGUF (`nextn_predict_layers = 1`).
- Generacion sin rechazos por diseno: el autor reporta 57/57 respuestas limpias en su panel interno, con un 1-5 % de "hedging" residual en prompts raros.
- Uso en escritura interactiva, ficcion oscura, roleplay y registros adultos, ademas de trabajo de investigacion y seguridad segun el autor.
- Soporte de tool calling / function calling: no documentado explicitamente en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente en la informacion disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Escritura creativa e ficcion interactiva sin filtros: el modelo mantiene los registros adultos y la ficcion oscura que los modelos filtrados rechazan, con 32 768 tokens de contexto para tramas largas y coherencia multi-capitulo.
- Roleplay y juegos de texto conversacionales: la ventana de 32 768 tokens permite mantener el historial de personaje y la memoria de escena sin truncar, y la ausencia de rechazos evita cortes en escenas sensibles.
- Investigacion en seguridad y red-teaming: al carecer de postura de rechazo, sirve como sujeto de estudio para medir comportamientos de modelos sin alinear y para generar casos adversarios que alimenten clasificadores de moderacion.
- Despliegue local en una sola GPU consumer de gama alta: la cuantizacion Q4_K_M (~31 GB) cabe en GPUs de 32-48 GB de VRAM, con llama.cpp y `-ngl 99` para descargar todas las capas a GPU.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text y el proyector mmproj permiten extraer y describir contenido de capturas, diagramas o documentos escaneados en un flujo local.
- Generacion asistida con decodificacion especulativa: los pesos MTP embebidos permiten acelerar la inferencia en llama.cpp sin descargar un modelo draft adicional, util en entornos con latencia sensible.
- Evaluacion comparativa de poda de MoE: el artefacto permite reproducir el efecto de REAP (256 a 192 expertos) frente al modelo base de 35B en tareas de tu propio workload.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que es un "engineering bake" con sondas internas superadas pero sin suite publica de benchmarks ejecutada.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ~31 GB, Q8_0 ~51 GB, BF16 ~96 GB, mas ~0,9 GB del proyector mmproj si se usa vision.
- GPU recomendadas: BF16 requiere H100 80 GB (o varias GPU); Q8_0 cabe en A100 80 GB o H100 80 GB; Q4_K_M cabe en una RTX 4090 de 24 GB solo con descarga parcial de capas a CPU, y de forma comoda en GPUs de 32-48 GB (A6000, RTX 6000 Ada, A100 40 GB).
- Cabe en consumer GPU: si, en Q4_K_M con `-ngl` parcial en RTX 4090 (24 GB) y completamente en GPUs consumer de 32 GB o mas.
- Opciones de despliegue: llama.cpp (`llama-server -m ... --jinja -c 32768 -ngl 99`), LM Studio (`lms get DRYGLYPH/Reap-Qwen4-27B-A3B-V1-Uncensored-GGUF`), y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput estimados: no disponible.
- Nota del autor: las cuantizaciones por debajo de 4 bits se evaluaron y se retiraron por problemas de coherencia; Q4_K_M es el suelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reap-Qwen4-27B-A3B-V1-Uncensored (este) | 48,1 B totales, ~A3B activos | 32 768 tokens (ejemplo del autor) | Sin benchmarks publicos | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35 B clase A3B, 256 expertos | no disponible | no disponible | Apache-2.0 | Pesos originales en Hugging Face |
| DRYGLYPH/Reap-Qwen4-27B-A3B-V1-Censored-GGUF (hermano) | Igual que este (misma poda) | 32 768 tokens | Sin benchmarks publicos | Apache-2.0 | GGUF en Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF | 35 B clase A3B sin poda | no disponible | no disponible | Apache-2.0 | GGUF en Hugging Face |

La diferencia clave frente al modelo base es la poda del 25 % de expertos (menor huella en disco y VRAM a costa de capacidad) y la ablacion FSTA; frente al hermano censurado, solo cambia la postura de rechazo.

## Limitaciones y advertencias

- Sin guardrails: la postura de rechazo se elimina por diseno (FSTA, s = 1.0) y no hay interruptor para restaurarla; en despliegues con usuarios o datos no controlados hay que anadir capas de moderacion propias.
- Riesgo de alucinacion: el autor recomienda verificar hechos, codigo y salidas largas contra el propio workload antes de confiar en ellas; no hay benchmarks publicos que respalden el rendimiento.
- Contenido sensible: puede generar material adulto y sensible sin aviso; el tag `not-for-all-audiences` esta presente.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto o idioma: los idiomas soportados no estan documentados; el contexto de 32 768 tokens es el valor del ejemplo de arranque, no una especificacion oficial.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la responsabilidad del contenido generado recae en el usuario y debe cumplir la legislacion aplicable.
- Poda y cuantizacion: la poda REAP reduce capacidad frente al modelo base de 35B; las cuantizaciones sub-4-bit se retiraron por perdida de coherencia, por lo que Q4_K_M es el minimo recomendado.
- Excepcion de cuantizacion: `blk.1.ple_conv1d.weight` se mantiene a mayor precision que la nominal de la tier (2 tensores en Q4_K_M, 1 en Q8_0).
- Proyecto no oficial: es una linea de compresion de DRYGLYPH, no una publicacion de Qwen; los outputs no reflejan al equipo Qwen ni a DRYGLYPH.
- Peso residual de rechazo: el autor reporta un 1-5 % de tono de "hedging" en prompts raros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DRYGLYPH/Reap-Qwen4-27B-A3B-V1-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio hermano censurado: https://huggingface.co/DRYGLYPH/Reap-Qwen4-27B-A3B-V1-Censored-GGUF
- Origen de la ablacion FSTA: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Proyector de vision (origen): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF
- Paper REAP (Cerebras): https://arxiv.org/abs/2510.13999
