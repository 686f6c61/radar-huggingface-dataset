# maxhuangmax/Qwen4-35B-A3B-ApexRL-Max-Strata

## Resumen

Qwen4-35B-A3B-ApexRL-Max-Strata es un paquete de pesos cuantizados en formato nativo Strata v3 del modelo Qwen4-35B-A3B-ApexRL-Max, un ajuste posterior por refuerzo (RLVR) del Qwen4-35B-A3B oficial publicado por el usuario maxhuangmax en Hugging Face. Se trata de un modelo de mezcla de expertos (MoE) de 35B parámetros totales con aproximadamente 3B activos por token, orientado a razonamiento matemático de nivel olimpiada, ciencia de posgrado, código y agentes, con soporte multimodal de imagen y vídeo. El repositorio objeto de esta ficha no contiene pesos en precisión completa, sino packs Strata v3 de entre 15,26 y 28,08 GB pensados para GPUs de 12 a 32 GB.

La relevancia del modelo radica en su relación entre rendimiento y requisitos de hardware: según la model card del autor, alcanza un 92,50 % en AIME 2025 completo con solo 3B parámetros activos, y mantiene la arquitectura y velocidad del Qwen4-35B-A3B original (contexto nativo de 1M tokens, salida nativa de 128K, cuatro niveles de esfuerzo de razonamiento seleccionables por petición). El repositorio incluye tres variantes de cuantización Strata v3 (`Compact-v3`, `Balanced-v3` y `Ultra`) más ficheros complementarios compartidos con el modelo base.

La licencia es Apache-2.0, lo que permite uso comercial sin restricciones significativas, y los idiomas declarados son inglés y chino. El modelo está publicado con fecha de diciembre de 2026 y cuenta con un ecosistema asociado: aplicación de escritorio ModelBank, motor de inferencia Strata (versión mínima 0.2.34) y un benchmark ejecutable propio denominado ApexRL-Eval-Bench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, multimodal (visión + vídeo), con cabezal MTP (multi-token prediction) |
| Parametros totales | 35B (20.480.395.008 parámetros en los metadatos del Hub para los pesos del repo) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.000.000 tokens nativa; salida nativa de 131.072 tokens (128K) |
| Tipos de cuantizacion | Strata v3: `Compact-v3` (15,26 GB), `Balanced-v3` (24,87 GB), `Ultra` (28,08 GB); esquemas STRP S2_E8P / S3_K / S4_K con FWHT-128 y S6_K–S8_K según pack. Complementos PLE en GGUF Q4 / Q8_0 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Strata v3 (packs `.strata`), con ficheros complementarios GGUF (`Qwen4-35B-A3B-PLE-Q4.gguf`, `PLE-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE derivada del Qwen4-35B-A3B oficial, con 35B parámetros totales y ~3B activos por token, atención con contexto nativo de 1M tokens y soporte de entrada de imagen y vídeo (pipeline `image-text-to-text`). ApexRL-Max añade un post-entrenamiento por refuerzo con verificación de recompensa (RLVR) sobre ese modelo base: según la model card, el ajuste solo actualiza los pesos de atención y de MLP/MoE, por lo que los módulos de visión (Vision), multi-token prediction (MTP) y PLE permanecen idénticos bit a bit a los complementos oficiales del Qwen4-35B-A3B. El repositorio Strata v3 incluye un pack de pesos principal más los ficheros compartidos `Vision.strata`, `MTP.strata`, los GGUF de PLE y el tokenizador.

El autor documenta cuatro niveles de esfuerzo de razonamiento seleccionables por petición (`off`, `low`, `high`, `xhigh`) y una decodificación con MTP (predicción multi-token) para acelerar la generación. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset de RLVR ni si se emplearon técnicas adicionales como DPO o RLHF clásico. El formato Strata v3 introduce esquemas propietarios de cuantización (STRP S2_E8P, S3_K, S4_K con transformada FWHT-128 y S6_K/S8_K) orientados a reducir el tamaño de los pesos manteniendo una paridad de rendimiento indicada por el autor de ~96,8 % (Balanced) y ~97,6 % (Ultra) frente al modelo de referencia.

## Capacidades

- Generación de texto con cambio dinámico de nivel de razonamiento (`off`, `low`, `high`, `xhigh`).
- Razonamiento matemático de nivel olimpiada (AIME, GPQA-Diamond).
- Generación y depuración de código en Python, Rust, SQL, GLSL/WebGL2 y otros lenguajes.
- Capacidades multimodales: entrada de imagen y vídeo (pipeline `image-text-to-text`).
- Soporte de tool calling / function calling y conversaciones multi-turno con herramientas.
- Razonamiento agéntico de múltiples pasos.
- Capacidades multilingües en inglés y chino.
- Predicción multi-token (MTP) para acelerar la generación.
- Contexto extendido de 1M tokens y salidas de hasta 128K.
- Compatibilidad con el motor Strata (>= 0.2.34), vLLM, llama.cpp, LM Studio, Ollama (vía packs GGUF equivalentes) y la aplicación de escritorio ModelBank.

## Casos de uso

- **Atención al cliente automatizada multilingüe**: el modelo gestiona conversaciones multi-turno con hasta 1M tokens de contexto, con niveles de razonamiento bajos para latencia reducida y soporte de inglés y chino.
- **Generación de código en producción**: soporta tool calling y puede integrarse en pipelines de CI/CD para generar parches, tests o refactorizaciones, con el nivel `low` de esfuerzo de razonamiento para equilibrar coste y calidad.
- **Resolución de problemas matemáticos y científicos de posgrado**: los niveles `high` y `xhigh` activan cadenas de razonamiento profundas, adecuadas para tareas tipo AIME 2025 o GPQA-Diamond desde GPUs de 24 GB.
- **Agentes autónomos con herramientas**: la combinación de tool calling, contexto largo y multi-step reasoning permite construir agentes que consultan APIs o bases de datos y encadenan pasos de planificación.
- **Análisis multimodal de documentos y vídeo**: al aceptar imagen y vídeo, sirve para extracción de información estructurada de capturas, diagramas o fotogramas clave en flujos de revisión técnica.
- **Despliegue local en estaciones de trabajo**: con el pack `Compact-v3` (15,26 GB) o `Balanced-v3` (24,87 GB), puede ejecutarse en una sola GPU RTX 4090 con razonamiento en local, sin envío de datos a la nube.
- **Generación de código gráfico y shaders**: los benchmarks del autor incluyen tareas de WebGL2/GLSL, física en Canvas, SVG estricto y OpenSCAD, casos de uso directo en herramientas de visualización o diseño paramétrico.
- **Investigación y ajuste fino sobre el modelo base**: el modelo BF16 y los packs Strata comparten arquitectura, permitiendo prototipar sobre la versión cuantizada y desplegar en la versión BF16 (113,65 GB) si el rendimiento lo exige.

## Benchmarks y rendimiento

Datos tomados de la model card del autor (no verificados de forma independiente):

| Benchmark | ApexRL-Max | Base limpio Qwen4-35B-A3B | Diferencia |
|---|---:|---:|---:|
| AIME 2025 (avg@4) | 92,50 % | 88,33 % | +4,17 |
| AIME 2025 (cons@4) | 93,33 % | no disponible | — |
| AIME 2025 (pass@4) | 96,67 % | no disponible | — |
| GPQA-Diamond | 86,87 % (172/198) | 85,86 % (170/198) | +1,01 |
| ApexRL-Eval-Bench (media global) | 82,90 % | 74,15 % | +8,75 |
| ApexRL-Eval-Bench (Python) | 90,0 % | 80,0 % | +10,0 |
| ApexRL-Eval-Bench (restricciones estrictas chino) | 58,3 % | 33,3 % | +25,0 |
| Media de 4 suites | 80,25 % | — | +2,54 |
| Tareas no vistas de generalización (12) | 12/12 | no disponible | — |
| Sonda frontier (5 ejes, 12 tareas) | 10/12 | no disponible | — |
| Velocidad en BF16, stream único | 160,0 tok/s | no disponible | — |

Nota: el autor indica que el modelo base de referencia obtiene 88,33 % en AIME 2025, lo cual contrasta con la etiqueta de "3B-active open model"; la información disponible no permite verificar metodológicamente los números ni el harness empleado, aunque se publica el dataset `ApexRL-Eval-Bench` con recetas ejecutables bajo Apache-2.0.

## Requisitos de hardware

- **VRAM estimada por variante** (según el autor):
  - `Compact-v3`: 15,26 GB — GPU de 12 GB (con offloading) o Mac de 16 GB+.
  - `Balanced-v3`: 24,87 GB — GPU de 24 GB recomendada (RTX 4090, RTX A6000 24 GB) o Mac de 32 GB.
  - `Ultra`: 28,08 GB — GPU de 32 GB (RTX 5090, A6000) o Mac de 48 GB+.
  - Modelo BF16 de referencia: 113,65 GB (necesita GPU de 96 GB o Mac de 128 GB con PLE activo).
  - Versión FP8 oficial 2D: 60,17 GB (GPU 80–96 GB, p. ej. H100 80 GB, A100 80 GB).
- **Cabe en GPUs de consumidor**: sí, en RTX 4090 (24 GB) con `Balanced-v3`; en RTX 3090/4080 (16–24 GB) con `Compact-v3`; en 32 GB con `Ultra`.
- **Opciones de despliegue**: motor Strata >= 0.2.34 (formato nativo de este repo), vLLM (para FP8), llama.cpp / LM Studio / Ollama (para GGUF), y la aplicación ModelBank Desktop (motor local con backend vLLM, llama.cpp o Strata) en macOS, Windows y Linux.
- **Latencia y throughput**: el autor indica 160,0 tok/s en stream único sobre BF16; no se publican latencias por variante Strata v3 ni throughput batch.
- **Requisitos adicionales**: para este repo hay que descargar además los complementos compartidos `Qwen4-35B-A3B-PLE-Q4.gguf` (o `PLE-Q8_0.gguf`), `Vision.strata`, `MTP.strata`, `tokenizer/` y verificar con `SHA256SUMS.txt`.

## Comparativa con modelos similares

| Modelo | Total / activos | Contexto | Licencia | Tamaño de despliegue | Rendimiento (AIME 2025) |
|---|---|---:|---|---|---:|
| Qwen4-35B-A3B-ApexRL-Max-Strata (este repo) | 35B / ~3B | 1M | Apache-2.0 | 15,26–28,08 GB (Strata v3) | 92,50 % |
| Qwen4-35B-A3B-ApexRL-Max (BF16) | 35B / ~3B | 1M | Apache-2.0 | 113,65 GB | 92,50 % |
| Qwen4-35B-A3B-ApexRL-Max-FP8 | 35B / ~3B | 1M | Apache-2.0 | 60,17 GB | no publicado en la información disponible |
| Qwen4-35B-A3B-ApexRL-Max-GGUF (UD-Q4_K_XL) | 35B / ~3B | 1M | Apache-2.0 | 38,24 GB | no publicado en la información disponible |
| Qwen4-35B-A3B base oficial | 35B / ~3B | 1M | no disponible en la información | no disponible | 88,33 % |

No se dispone en la información proporcionada de comparativas verificadas contra otros modelos open source de la misma categoría (tamaño o tarea) distintas del ecosistema Qwen4-35B-A3B y las variantes del propio ApexRL-Max; por tanto, la comparativa con tercera generación de modelos competidores queda marcada como no disponible.

## Limitaciones y advertencias

- **Sesgos**: no se documentan análisis de sesgos en la model card; el modelo cubre solo inglés y chino con calidad declarada, por lo que su comportamiento en español u otros idiomas no está garantizado.
- **Riesgo de alucinación**: como modelo RLVR sin verificación externa obligatoria de las salidas, puede generar código o afirmaciones científicas plausibles pero incorrectas; conviene añadir verificación en producción.
- **Benchmarks no verificados**: las cifras AIME, GPQA y ApexRL-Eval-Bench provienen de la model card del autor y no se han reproducido de forma independiente en esta ficha; el dataset `ApexRL-Eval-Bench` está publicado para poder hacerlo.
- **Formato propietario**: los packs Strata v3 requieren el motor Strata >= 0.2.34, un formato y motor menos extendidos que GGUF o safetensors; su interoperabilidad con otros motores está limitada a las versiones disponibles de Strata.
- **Dependencia de ficheros complementarios**: Vision, MTP y PLE no están incluidos en los packs principales y deben descargarse aparte, manteniendo compatibilidad bit a bit con los del Qwen4-35B-A3B oficial; mezclar versiones puede degradar el rendimiento.
- **Licencia**: Apache-2.0 permite uso comercial, pero el repo base (`Qwen4-35B-A3B`) y sus términos de uso originales deben revisarse antes de producción; la información disponible no detalla restricciones adicionales del modelo base.
- **Contexto de 1M**: el coste de atención y la memoria KV crecen con el contexto; aunque el contexto nativo es de 1M tokens, no se publican datos de VRAM ni de latencia para ventanas muy largas.
- **Repositorio de autor único**: publicación bajo el espacio de usuario `maxhuangmax` con 155 descargas y 2 likes en el momento de la ficha; conviene validar con evaluación propia antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face (objeto de la ficha): https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-Max-Strata
- Modelo base BF16: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-Max
- Variante FP8 oficial: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-Max-FP8
- Variante GGUF dinámica 2.0: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-Max-GGUF
- Dataset benchmark ApexRL-Eval-Bench: https://huggingface.co/datasets/maxhuangmax/ApexRL-Eval-Bench
- Repositorio ModelBank Desktop & Engine: https://github.com/modelbank-ai/modelbank
- Organización ModelBank en Hugging Face: https://huggingface.co/ModelBank
- Sitio del autor: https://modelbank.ai
- Perfil del autor en X: https://x.com/MaxChinaMax
