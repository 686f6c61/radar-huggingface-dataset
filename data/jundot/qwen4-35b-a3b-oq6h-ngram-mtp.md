# Jundot/Qwen4-35B-A3B-oQ6h-ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ6h-ngram-mtp es una cuantizacion mixta en formato MLX del modelo multimodal Qwen4-35B-A3B, desarrollado por el usuario Jundot sobre el checkpoint oficial de Qwen. Se trata de un modelo de mezcla de expertos (MoE) vision-lenguaje con 35.038B parametros en el modelo de lenguaje, 3B activos por token, un codificador de vision de 0.447B, una cabeza de prediccion multi-token (MTP) de 0.859B y una tabla de embeddings n-gram de 20.480B, lo que suma 56.823B parametros logicos y 66.668 GiB de almacenamiento.

El checkpoint aplica cuantizacion mixta de precision en formato oQh trellis v2, una variante propietaria del motor oMLX que almacena la mayoria de pesos como codigos trellis en lugar de niveles uniformemente espaciados, manteniendo mas calidad por bit que la cuantizacion afin estandar. El resultado son 6.741 bits por peso de media efectiva excluyendo la tabla n-gram, o 10.078 bits por peso para el checkpoint completo, con una divergencia KL frente al modelo BF16 de 0.043 en el corpus Aya (304 documentos en 7 idiomas) y 0.00431 en 64 documentos de codigo Python.

Su relevancia actual reside en que demuestra que un MoE multimodal de 35B puede ejecutarse en memoria unificada de un Mac con ~30.6 GB residentes cuando la tabla n-gram se mantiene en SSD mediante offload, gracias a la combinacion de Gated DeltaNet, Qwen Sparse Attention (QSA) y flujos de residuo con compuerta (Gated Residual). Requiere oMLX 0.8.6rc2 o superior (o 0.8.6 para cargar el codigo del tokenizer sin Trust Remote Code).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-lenguaje con Gated DeltaNet + Qwen Sparse Attention (QSA) y Gated Residual; incluye codificador de vision, cabeza MTP y embedding n-gram |
| Parametros totales | 56.823B logicos (35.038B LM + 20.480B n-gram + 0.447B vision + 0.859B MTP); el modelo base Qwen4-35B-A3B declara 35B |
| Parametros activos | 3B (por token, segun el modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta oQh trellis v2: trellis 6-bit (26.679B), afin 6-bit grupo 64 (0.805B), afin 8-bit grupo 64 (8.364B), afin 8-bit grupo 128 (0.025B) y BF16 (20.950B, correspondiente al embedding n-gram) |
| Idiomas soportados | no disponibles (el corpus de evaluacion Aya cubre 7 idiomas, sin detallar) |
| Licencia | Apache 2.0 (heredada del modelo fuente) |
| Formato de pesos | MLX safetensors en formato oQh trellis (oQh v2); requiere oMLX 0.8.6rc2 o superior |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE multimodal con 35B parametros totales y 3B activados por token. La pila combina capas de Gated DeltaNet —un mecanismo de atencion lineal con estado recurrente— con capas de Qwen Sparse Attention (QSA) para la atencion de rango completo, y utiliza Gated Residual streams para combinar las salidas de ambas ramas. El checkpoint incluye el encoder de vision (0.447B) que habilita la tarea image-text-to-text, una cabeza de prediccion multi-token (MTP) de 0.859B que permite decodificacion especulativa autocontenida, y un embedding n-gram de 20.480B que se mantiene en BF16 original para preservar su fidelidad.

La cuantizacion corre a cargo del planificador oQ de oMLX, que asigna bits por tensor segun sensibilidad. Los pesos masivamente dominantes son trellis 6-bit row scale (26.679B, 46.951% del total), seguidos de afin 8-bit grupo 64 (8.364B, 14.719%) que absorbe las capas consideradas mas fragiles. Frente a oQe (formato MLX estandar), oQh reduce la KL de Aya de 0.0448 a 0.0435 en nivel oQ6 y la de codigo Python de 0.0049 a 0.0044, con un coste de decodificacion un poco mayor (unidades porcentuales segun el autor, sin cifra concreta). No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni tecnicas de alineamiento como RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-turno con modo de pensamiento desactivable (las evaluaciones del autor se realizaron con thinking off).
- Comprension de imagen y texto combinados (pipeline image-text-to-text) mediante el encoder de vision integrado.
- Generacion de codigo, evaluada especificamente sobre 64 documentos Python.
- Capacidad multilingue: el benchmark Aya usa 304 documentos en 7 idiomas, aunque la lista explicita de idiomas no esta publicada.
- Decodificacion especulativa nativa mediante la cabeza MTP (multi-token prediction).
- Recuperacion de contexto mediante tabla n-gram de 20.480B parametros con offload a SSD en oMLX.
- Soporte de tool calling y agentes: no disponible explicitamente en la model card.

## Casos de uso

- Asistente de codigo local en Mac con memoria unificada: el checkpoint de 29.02 GB (solo LM) cabe en un Mac con 32 GB o mas si se activa SSD N-gram Offload, permitiendo autocompletado y revision de codigo Python con calidad equivalente a BF16 segun la KL de 0.00431.
- Analisis de documentos con imagenes: al incluir el encoder de vision, admite capturas, diagramas o PDF renderizado junto con consultas en texto; util en flujos de extraccion de informacion sobre documentos escaneados en escritorio sin GPU dedicada.
- Evaluacion comparativa de tecnicas de cuantizacion: los datos de KL por nivel (oQ2 a oQ6 frente a oQe) lo convierten en un punto de referencia para investigadores que quieran medir degradacion de calidad a distintos bits por peso.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP de 0.859B reduce pasos de generacion autorregresiva, adecuada para tareas de generacion larga o multi-turno en las que la latencia por token penaliza la iteracion.
- Despliegue en entornos air-gapped con oMLX: al cargar por completo desde safetensors MLX locales y con el tokenizer y plantilla de chat empaquetados como codigo Python, funciona sin acceso a red tras la descarga.
- Inferencia edge en Apple Silicon para asistentes de voz o chat en tiempo real: mantener la tabla n-gram en SSD libera ~38 GiB de memoria unificada que quedan disponibles para la cache KV y los buffers de runtime del asistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (tipo MMLU, HumanEval o GSM8K). El autor solo reporta divergencia KL respecto al modelo BF16 en dos corpus internos:

| Nivel | Tamano oQe / oQh | Aya KL (oQe -> oQh) | Codigo KL (oQe -> oQh) |
|---|---|---|---|
| oQ2 | 13.09 GB / 13.18 GB | 0.525 -> 0.206 (-61%) | 0.0455 -> 0.0205 (-55%) |
| oQ2.5 | 13.62 GB / 13.68 GB | 0.469 -> 0.186 (-60%) | 0.0438 -> 0.0159 (-64%) |
| oQ3 | 16.68 GB / 16.77 GB | 0.182 -> 0.106 (-42%) | 0.0179 -> 0.00912 (-49%) |
| oQ4 | 21.01 GB / 21.00 GB | 0.0869 -> 0.0672 (-23%) | 0.00963 -> 0.00673 (-30%) |
| oQ6 | 29.19 GB / 29.02 GB | 0.0448 -> 0.0435 (-3%) | 0.0049 -> 0.0044 (-10%) |

Para este build concreto (n-gram en BF16), las KL medidas son 0.043 en Aya y 0.00431 en codigo Python, frente a 0.0435 y 0.00438 del build oQ6h-mtp de referencia (n-gram en 4-bit). La comparativa de tamano excluye la tabla n-gram y la cabeza MTP.

Distribucion de bits por formato:

| Formato | Pesos logicos | Peso relativo | Almacenamiento | Bits/peso efectivos |
|---|---|---|---|---|
| Afin 6-bit, grupo 64 | 0.805B | 1.417% | 0.609 GiB | 6.50 |
| Trellis 6-bit, row scale | 26.679B | 46.951% | 18.736 GiB | 6.03 |
| Afin 8-bit, grupo 128 | 0.025B | 0.044% | 0.024 GiB | 8.25 |
| Afin 8-bit, grupo 64 | 8.364B | 14.719% | 8.276 GiB | 8.50 |
| BF16 | 20.950B | 36.869% | 39.023 GiB | 16.00 |
| I64 | 0.000B | 0.000% | 0.000 GiB | 64.00 |
| Total | 56.823B | 100% | 66.668 GiB | 10.078 |

## Requisitos de hardware

- Almacenamiento: repositorio de 71.584 GB en disco; el checkpoint completo ocupa 66.668 GiB contando todos los componentes.
- Memoria para inferencia: 30.6 GB / 28.5 GiB con SSD N-gram Offload activado (la tabla n-gram de 41.0 GB / 38.148 GiB permanece en disco y solo se leen las filas necesarias por token). Cache KV y buffers de runtime se suman a esa cifra.
- Sin offload: hay que sumar los 40.961 GB / 38.148 GiB de la tabla n-gram, lo que eleva el requisito total por encima de los ~60 GB residentes.
- GPU recomendadas: no disponibles explicitamente; el checkpoint es exclusivo para Apple Silicon via MLX y oMLX, no para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no; no cabe en GPUs consumer NVIDIA por el uso de MLX y por su huella de memoria. En Apple Silicon necesita maquinas con memoria unificada de al menos ~32 GB, y prefiere 64 GB o mas si no se usa el offload.
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2 o superior (0.8.6+ para cargar el codigo del tokenizer sin Trust Remote Code). No es cargable por vLLM, llama.cpp, Ollama ni TGI debido al formato oQh trellis v2.
- Latencia y throughput: no disponibles; el autor indica solo que la decodificacion oQh es "unos pocos por ciento mas lenta" que oQe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base BF16) | 35B / 3B activos | no disponible | Referencia de calidad (KL 0) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B oQ6h-mtp (n-gram 4-bit) | 35B / 3B activos + n-gram | no disponible | Aya KL 0.0435; codigo KL 0.00438 (vs 0.043 y 0.00431 en este build) | Apache 2.0 | Hugging Face, oMLX |
| Qwen4-35B-A3B oQe nivel oQ6 | 35B / 3B activos | no disponible | Aya KL 0.0448; codigo KL 0.0049 | Apache 2.0 | Hugging Face, cualquier motor MLX compatible |
| Qwen4-35B-A3B oQh nivel oQ3 | 35B / 3B activos | no disponible | Aya KL 0.106; codigo KL 0.00912 (16.77 GB) | Apache 2.0 | Hugging Face, oMLX |

La comparacion se limita a otras cuantizaciones del mismo modelo base, ya que no se publican datos de benchmarks que permitan contrastar con modelos de distinta familia. Los modelos comparables por tamano y arquitectura (otros MoE de ~35B activados a ~3B) son no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad estricta: oQh v2 no se puede cargar en oMLX anteriores a 0.8.6rc2 ni en ningun otro motor MLX; queda atado al ecosistema oMLX y a Apple Silicon.
- Seguridad: en oMLX 0.8.6rc2 es obligatorio activar Trust Remote Code porque el tokenizer y la plantilla de chat ejecutan codigo Python empaquetado en el repositorio. A partir de 0.8.6 ese codigo se carga sin el ajuste.
- Rendimiento sin garantizar: no hay metricas publicadas de MMLU, HumanEval, GSM8K ni de tarea image-text-to-text, solo KL interna en dos corpus pequeños; 64 documentos Python es una muestra reducida.
- Idiomas: no se detalla la lista de 7 idiomas evaluados en Aya; el soporte real fuera de esos idiomas no esta verificado.
- Contexto: la longitud de contexto no esta documentada en la ficha; no debe asumirse una ventana concreta sin consultar la del modelo base.
- Offload n-gram: la tabla de 41.0 GB reside en disco; el rendimiento de lectura por token no se cuantifica y puede degradar en discos lentos.
- Licencia: Apache 2.0 heredada del modelo fuente, sin restricciones adicionales para uso comercial; el codigo Python del tokenizer se distribuye bajo la misma licencia.
- Cuantizacion: la perdida de calidad es minima en oQ6 (KL 0.043/0.0043) pero crece de forma marcada en niveles bajos (oQ2 llega a KL 0.206 en Aya, un 61% menos bueno que oQe pero aun asi un 61% mejor que el oQ2 afin equivalente). Este build, con n-gram en BF16, es aproximadamente 1.3 GB mas grande por componente que oQ6h-mtp.
- Alucinacion y sesgos: no hay datos publicados especificos del checkpoint; deben atenderse las cautelas del modelo base Qwen4-35B-A3B.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ6h-ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
