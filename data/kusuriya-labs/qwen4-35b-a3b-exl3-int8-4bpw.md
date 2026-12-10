# kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8-4bpw

## Resumen

Qwen4-35B-A3B-EXL3-INT8-4bpw es una cuantizacion de los pesos del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen (Alibaba) y cuantizado por kusuriya-labs. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 40 capas, 256 expertos enrutados y 8 expertos activos por token, que procesa tanto texto como imagenes (pipeline image-text-to-text). El repositorio contiene unicamente los pesos del cuerpo del modelo en formato EXL3-INT8, una variante del formato de trellis EXL3 de ExLlamaV3 modificada para que todos los pesos decodificados caigan sobre una rejilla INT8 fija.

La relevancia de esta ficha radica en que no se trata de un modelo autonomo, sino de un artefacto de cuantizacion muy especializado: los pesos solo son cargables mediante la implementacion `kusuriya-labs/shelf` y no funcionan con Transformers estandar, vLLM ni ExLlamaV3 de upstream. El modelo base incorpora innovaciones como atencion QSA en 10 capas, capas de atencion lineal hibrida, decodificacion especulativa MTP (Multi-Token Prediction) y una tabla PLE (Per-Layer Embedding, Ngram4) publicada en un repositorio separado.

La cuantizacion emplea una tasa base de 4 bpw en el tronco con un refuerzo a 6 bpw en las 30 matrices `self_attn.{k_proj,v_proj,o_proj}` de las capas QSA, el LM head, el vision tower y el MTP a 4 bpw, resultando en una media efectiva de 4.01 bpw y un peso total de 18.23 GiB distribuido en 3 shards. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (QSA + linear attention), vision tower y MTP |
| Parametros totales | 10.117.734.016 (pesos del cuerpo cuantizado, dato real de safetensors); el modelo base se denomina 35B-A3B |
| Parametros activos | 8 expertos por token de 256 enrutados (A3B segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8 (4 bpw base, 6 bpw en subconjuntos), Int8W32 (embed_tokens y HyperConnection), F16 (HyperConnection capas 0-19 y MTP) |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3-INT8, marcador `.mul1 = 0x00DCD12D`, codebook `mul1`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE de 40 capas con 256 expertos enrutados y 8 activos por token. Incorpora atencion QSA (Qwen Sparse Attention) en 10 capas y capas de atencion lineal (`linear_attn`) en el resto, configurando una arquitectura hibrida. Dispone de un vision tower para entrada image-text-to-text, un modulo MTP (Multi-Token Prediction) para decodificacion especulativa y una tabla PLE (Per-Layer Embedding, Ngram4) que se publica por separado. Los pesos corresponden a la revision `e45bb9529f2e6c3f4c2c91984926a3e1619f296d` del modelo base, que incluye la actualizacion oficial del 7 de diciembre de 2026 con los pesos MTP revisados.

La cuantizacion EXL3-INT8 modifica el codebook del formato trellis EXL3 de ExLlamaV3 para que los pesos decodificados caigan sobre una rejilla INT8: se multiplica el estado trellis por la constante de 24 bits `0xDCD12D` (instruccion `v_mul_u32_u24`) y se obtiene `q = (B - 509) >> 2` con valor real `q * 4 * 887 * 2^-17`. El proceso de calibracion uso 6 corpus procesados con el tokenizador real (250 filas x 2.048 tokens = 512.000 tokens), acumulacion de matrices de Gram sobre activaciones enrutadas por experto, suavizado con la media de la capa para expertos con menos de 1.024 filas validas, regularizacion `--sigma-reg` y fallback de Cholesky. El resultado son 31.923 modulos EXL3 con marcador `.mul1` comun.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) gracias al vision tower incluido a 6 bpw.
- Procesamiento de lenguaje natural en ingles y japones (idiomas declarados en la model card).
- Razonamiento multi-paso y decodificacion especulativa mediante el modulo MTP (4 bpw) con aceptacion de hasta el 97,7% en tareas de edicion de codigo.
- Generacion y edicion de codigo: los benchmarks de velocidad del autor se realizan sobre tareas de codigo y edicion de codigo.
- Soporte de KV cache en `bf16`, `rotg4:k5v4` y `rotg4:k4v4` (formatos de cuantizacion de cache del runtime shelf).
- Capacidades de atencion hibrida (QSA + linear attention) que reducen el coste de contexto largo, aunque la longitud exacta de contexto no esta declarada en la informacion disponible.
- No se documenta soporte explicito de tool calling ni function calling en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en produccion: el modelo puede integrarse en pipelines de generacion y edicion de codigo, donde el MTP ofrece tasas de aceptacion del 85-97,7% y velocidades de 170-188 tok/s en una Radeon AI PRO R9700, adecuado para autocompletado interactivo.
- Analisis de documentos con imagenes: al ser un modelo image-text-to-text, permite extraer informacion de capturas, diagramas o documentos escaneados junto con texto, usando el vision tower a 6 bpw.
- Atencion al cliente multilingue en ingles y japones: el modelo declara soporte para ambos idiomas, adecuado para entornos de soporte en empresas con operaciones en Japon.
- Razonamiento multi-paso con decodificacion especulativa: el modulo MTP permite acelerar tareas de razonamiento encadenado donde la latencia es critica, con K=2 o K=3 tokens borrador.
- Despliegue en hardware AMD ROCm: la cuantizacion esta etiquetada como `rocm` y validada en Radeon AI PRO R9700, por lo que encaja en entornos con GPUs AMD profesionales.
- Experimentacion en investigacion de cuantizacion: el formato EXL3-INT8 con codebook `mul1` y la separacion de la tabla PLE en otro repositorio lo hacen util para estudiar tecnicas de cuantizacion trellis con rejilla INT8 y calibracion por activaciones enrutadas.
- Evaluacion de calidad de cuantizacion: los datos de KLD (0.0255 con bf16) y Top-1 (95,84%) permiten usarlo como referencia en estudios comparativos de tecnicas de cuantizacion MoE.

## Benchmarks y rendimiento

El autor publica metricas de calidad (KLD y Top-1) frente a la referencia BF16 oficial, y de velocidad y aceptacion del MTP. No se publican resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.).

Calidad frente a BF16 oficial (Hybrid-HC, 8 casos, 20.841 posiciones, media ponderada):

| KV cache | Mean KLD (version previa -> nueva) | Mejora KLD | Top-1 (previa -> nueva) |
|---|---:|---:|---:|
| bf16 | 0.026925 -> 0.025467 | -5.42% | 95.816% -> 95.845% |
| rotg4:k5v4 | 0.027498 -> 0.026591 | -3.30% | 95.648% -> 95.758% |
| rotg4:k4v4 | 0.028144 -> 0.026323 | -6.47% | 95.816% -> 95.643% |

Aceptacion del MTP y velocidad de decodificacion (Radeon AI PRO R9700, prompt de 2 Ki):

| Tarea | Borradores MTP | Aceptacion (previa -> nueva) | Decodificacion (previa -> nueva) |
|---|---:|---:|---:|
| Generacion de codigo | K=2 | 68.2% -> 85.0% | 162.4 -> 170.8 tok/s |
| Generacion de codigo | K=3 | 43.0% -> 76.5% | 134.0 -> 180.8 tok/s |
| Edicion de codigo | K=2 | 80.4% -> 97.7% | 177.1 -> 188.6 tok/s |

## Requisitos de hardware

- VRAM estimada: aproximadamente 18.3 GiB para los pesos del cuerpo (3 shards, 18.23 GiB) mas el espacio de la tabla PLE separada, el KV cache y las activaciones. El incremento por el refuerzo a 6 bpw es de solo +25 MiB.
- GPU validadas: Radeon AI PRO R9700 (ROCm) en las pruebas del autor. No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU consumer: no confirmado. El peso de 18.3 GiB mas overhead deja poco margen en GPUs de 24 GB, y no se documenta soporte en CUDA.
- Despliegue: exclusivamente mediante `kusuriya-labs/shelf` (rama `main` recomendada). No es cargable con Transformers estandar, vLLM ni ExLlamaV3 de upstream. La tabla PLE debe descargarse aparte desde `kusuriya-labs/Qwen4-35B-A3B-PLE-Ngram4`.
- Rendimiento: 170.8-188.6 tok/s de decodificacion en Radeon AI PRO R9700 con prompt de 2 Ki y MTP activo (K=2/K=3). No se publican cifras de prefill ni de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8-4bpw | 10.117.734.016 (cuerpo cuantizado) | no disponible | apache-2.0 | EXL3-INT8, solo shelf | Cuantizacion multimodal con MTP y PLE separada |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (8 expertos activos) | no disponible | apache-2.0 | safetensors BF16, Transformers/vLLM | Modelo original sin cuantizar; referencia BF16 |
| kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8 (revision 4bpw) | mismo cuerpo | no disponible | apache-2.0 | EXL3-INT8, shelf | Repositorio unificado al que migra este modelo |

No se dispone de datos de benchmarks academicos comparables con otras cuantizaciones ni con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio en migracion: sera eliminado despues del 31 de diciembre de 2026. Las nuevas descargas deben hacerse desde `kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8` con `--revision 4bpw`.
- No es compatible con Transformers, vLLM ni ExLlamaV3 de upstream; solo funciona con `kusuriya-labs/shelf`. Esto limita gravemente su portabilidad.
- El repositorio contiene solo los pesos del cuerpo: la tabla PLE (Ngram4) debe descargarse por separado, y sin ella el modelo no es funcional.
- Solo declara ingles y japones; no hay soporte documentado de castellano ni de otros idiomas.
- No se publica la longitud de contexto soportada, lo que impide planificar despliegues de contexto largo con garantias.
- El modelo base Qwen4-35B-A3B puede presentar sesgos y alucinaciones inherentes a los LLM; no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de un runtime especifico (`shelf`) y de la tabla PLE externa anade complejidad operativa.
- La cuantizacion a 4.01 bpw implica una perdida de calidad medible (KLD ~0.025 frente a BF16, Top-1 ~95.8%), aceptable para muchas tareas pero no despreciable en dominios de alta precision.
- No hay validacion documentada en GPUs NVIDIA; las metricas de rendimiento proceden exclusivamente de una Radeon AI PRO R9700 con ROCm.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8-4bpw
- Repositorio unificado (revision 4bpw): https://huggingface.co/kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8/tree/4bpw
- Tabla PLE (Ngram4): https://huggingface.co/kusuriya-labs/Qwen4-35B-A3B-PLE-Ngram4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Runtime shelf: https://github.com/kusuriya-labs/shelf
- ExLlamaV3 (referencia del formato EXL3): https://github.com/turboderp-org/exllamav3
