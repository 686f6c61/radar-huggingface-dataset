# Jundot/Qwen4-35B-A3B-oQ2h-mtp

## Resumen

Qwen4-35B-A3B-oQ2h-mtp es una cuantizacion mixta de precision del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Jundot el 13 de diciembre de 2026. El modelo base es un transformer de mezcla de expertos (MoE) de tipo vision-lenguaje con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, que combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuerta (Gated Residual). Esta version anade un modulo de prediccion multitoken (MTP) de 0,859B parametros y una tabla de embeddings n-gram de 20,480B parametros.

La ficha corresponde a un checkpoint en formato oQh trellis v2, disenado especificamente para el motor oMLX (a partir de la version 0.8.6rc2). La cuantizacion mixta asigna bits por tensor mediante un planificador oQ, con un promedio efectivo de 3,205 bits por peso sin contar la tabla n-gram y de 3,852 bits por peso para el checkpoint completo. El repositorio ocupa 27,4 GB, de los cuales 14,6 GB (13,6 GiB) son pesos en memoria con la descarga de n-gramas a SSD activada.

Su relevancia actual radica en que demuestra que con la codificacion trellis se pueden obtener mejoras sustanciales de calidad frente a la cuantizacion oQe equivalente, hasta un 61 % menos de divergencia KL en el nivel oQ2, manteniendo un tamano de archivo practicamente identico. La licencia Apache 2.0 heredada del modelo base permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-lenguaje: Gated DeltaNet + Qwen Sparse Attention (QSA) con Gated Residual streams, mas cabecera MTP y tabla n-gram |
| Parametros totales | 35,038B en el modelo de lenguaje; 56,823B en el checkpoint completo (incluye 20,480B de n-gram y 0,859B de MTP) |
| Parametros activos | Aproximadamente 3B (segun el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 2, 2,5, 3 y 6 bits con escala por fila; affine 4 bits grupo 64; affine 8 bits grupo 64 y 128; BF16; n-gram affine 4 bits grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato oQh trellis v2, libreria MLX |
| Bits efectivos por peso | 3,205 (sin tabla n-gram), 3,852 (checkpoint completo) |
| Repositorio | 27,4 GB (25,482 GiB de pesos) |
| Tarea | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un MoE de vision-lenguaje que sustituye la atencion clasica por una combinacion de Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente, y Qwen Sparse Attention (QSA), ademas de flujos residuales con compuerta. El checkpoint incluye el modelo de lenguaje (35,038B), el codificador de vision (0,447B), la tabla de embeddings n-gram (20,480B) y la cabecera de prediccion multitoken (0,859B). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en esta ficha.

La innovacion principal de esta version es el formato de cuantizacion oQh: en lugar de niveles uniformes, almacena codigos trellis con escala por fila, lo que conserva mas calidad por bit que la cuantizacion affine clasica. El planificador oQ decide los bits de cada tensor para mantener un tamano de archivo equivalente al de oQe en el mismo nivel. El desglose de almacenamiento muestra que el 39,7 % de los pesos logicos se guardan en trellis 2,5 bits y el 14,2 % en trellis 3 bits, mientras que la tabla n-gram (36 % del total) se cuantiza en affine 4 bits con grupo de 32. La decodificacion es un pocos por ciento mas lenta que con oQe.

## Capacidades

- Generacion de texto y razonamiento en formato multimodal image-text-to-text, con codificador de vision propio de 0,447B.
- Prediccion multitoken (MTP) para decodificacion especulativa interna.
- Soporte de conversaciones multimodales con imagenes y texto.
- Las etiquetas think aparecen referenciadas en las evaluaciones de calidad del autor (pruebas con thinking desactivado), lo que indica un modo de razonamiento.
- Tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multietapa: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; las evaluaciones de calidad usan el benchmark Aya con 304 documentos en 7 idiomas y 64 documentos de codigo Python.

## Casos de uso

- Asistentes multimodales en local para macOS con Apple Silicon: el checkpoint esta pensado para oMLX y permite ejecutar un modelo vision-lenguaje de 35B activando solo 3B parametros por token, con 14,6 GB de pesos en memoria si se activa la descarga de n-gramas a SSD.
- Analisis de documentos con imagenes: tareas de extraccion de texto de capturas, facturas o diagramas combinando el codificador de vision y el modelo de lenguaje en una sola peticion image-text-to-text.
- Evaluacion de tecnicas de cuantizacion extrema: el checkpoint sirve como referencia reproducible para medir divergencia KL frente a BF16 en niveles de 2 a 6 bits, con datos públicos del autor sobre Aya y codigo Python.
- Desarrollo de herramientas de inferencia MLX: al requerir oMLX 0.8.6rc2 o superior y formato oQh, es adecuado para validar implementaciones de decodificacion trellis y gestion de tablas n-gram en SSD.
- Prototipado de asistentes conversacionales de codigo: la cabecera MTP acelera la generacion autoregresiva y la distribucion de bits dedica 8 bits y BF16 a los tensores sensibles, lo que favorece tareas de autocompletado en Python.
- Investigacion sobre MoE con atencion hibrida: el modelo combina Gated DeltaNet y QSA, por lo que permite estudiar el comportamiento de arquitecturas lineales-esparsas bajo compresion de pesos.
- Despliegue en estaciones de trabajo Apple con memoria unificada de 32-64 GB, donde otros formatos de cuantizacion de 8 bits no caben con el codificador de vision y el MTP incluidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica medidas de divergencia KL frente al modelo BF16 en oMLX, donde menor es mejor:

| Nivel | Tamano oQe / oQh | Aya KL, oQe -> oQh | Code KL, oQe -> oQh |
|---|---|---|---|
| oQ2 | 13,09 GB / 13,18 GB | 0,525 -> 0,206 (-61 %) | 0,0455 -> 0,0205 (-55 %) |
| oQ2.5 | 13,62 GB / 13,68 GB | 0,469 -> 0,186 (-60 %) | 0,0438 -> 0,0159 (-64 %) |
| oQ3 | 16,68 GB / 16,77 GB | 0,182 -> 0,106 (-42 %) | 0,0179 -> 0,00912 (-49 %) |
| oQ4 | 21,01 GB / 21,00 GB | 0,0869 -> 0,0672 (-23 %) | 0,00963 -> 0,00673 (-30 %) |
| oQ6 | 29,19 GB / 29,02 GB | 0,0448 -> 0,0435 (-3 %) | 0,0049 -> 0,0044 (-10 %) |

Las mediciones se hicieron con thinking desactivado, sobre 304 documentos en 7 idiomas (Aya) y 64 documentos de Python, y excluyen la tabla n-gram y la cabecera MTP.

## Requisitos de hardware

- Pesos en memoria: 14,6 GB (13,6 GiB) con la opcion SSD N-gram Offload activada en oMLX; los 12,8 GB de la tabla n-gram permanecen en SSD y se leen por filas.
- Sin descarga a SSD, el repositorio completo suma 27,4 GB (25,482 GiB) de pesos, mas cache KV y buffers de ejecucion.
- Hardware objetivo: Apple Silicon con memoria unificada; el soporte es exclusivo de MLX a traves de oMLX 0.8.6rc2 o superior.
- GPU NVIDIA (A100, H100, RTX 4090): no disponible; el formato oQh trellis no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Inferencia en GPU de consumo: no disponible fuera de MLX.
- Latencia y throughput: el autor solo indica que la decodificacion es un pocos por ciento mas lenta que en formato oQe; no se publican tokens por segundo.
- Riesgo de seguridad: con oMLX 0.8.6rc2 hay que activar Trust Remote Code porque el tokenizador y el renderizado de chat ejecutan codigo Python incluido en el repositorio; oMLX 0.8.6 y posteriores lo cargan sin ese ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jundot/Qwen4-35B-A3B-oQ2h-mtp | 35B MoE (3B activos) + 20B n-gram + 0,859B MTP | no disponible | oQh trellis v2, 3,205-3,852 bits/peso | Apache 2.0 | Hugging Face, requiere oMLX 0.8.6rc2+ |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (3B activos) | no disponible | BF16 | Apache 2.0 | Hugging Face, motor original |
| oQe equivalente en oMLX | mismos pesos logicos | no disponible | oQe, formato MLX estandar | Apache 2.0 | Cualquier motor MLX compatible |

Frente al modelo base, el checkpoint oQh reduce el peso a 3.852 bits/medio con una divergencia KL de 0,206 en Aya en el nivel oQ2. Frente al formato oQe del mismo nivel, el archivo ocupa practicamente lo mismo (13,18 frente a 13,09 GB en oQ2) y reduce la KL entre un 42 % y un 64 % en los niveles bajos, a cambio de una decodificacion algo mas lenta y de la dependencia de oMLX.

## Limitaciones y advertencias

- Compatibilidad restringida: solo carga en oMLX 0.8.6rc2 o posterior; versiones anteriores fallan.
- Ejecucion de codigo remoto: el tokenizador y el renderizado de chat de oMLX 0.8.6rc2 requieren Trust Remote Code y ejecutan Python del repositorio; solo debe usarse con autores de confianza.
- La tabla n-gram de 12,8 GB necesita SSD para no ocupar memoria; sin la descarga a SSD, el consumo de memoria sube a mas de 25 GiB de pesos.
- Idiomas soportados y contexto no documentados en la ficha: no es posible asumir coberturas concretas sin comprobacion.
- La cuantizacion a 2-3,2 bits promedio implica perdida de calidad medible: la KL frente a BF16 es de 0,206 en Aya en oQ2, frente a 0,0869 en oQ4.
- Riesgo de alucinacion: no hay datos publicados en la informacion disponible; es previsible en un modelo comprimido a baja precision.
- Sesgos: no disponibles.
- Licencia Apache 2.0, sin restricciones comerciales conocidas, pero las dependencias oMLX y el codigo remoto deben revisarse por separado.
- El recuento de parametros no esta verificado por Hugging Face; los tamanos de pesos proceden de la model card del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ2h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- Pull request del formato oQh: https://github.com/jundot/omlx/pull/6211
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
