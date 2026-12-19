# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX

## Resumen

Qwen4-35B-A3B-Uncensored-MLX es una distribucion cuantizada en formato MLX del modelo Qwen4-35B-A3B, un modelo vision-lenguaje de tipo mixture of experts (MoE) desarrollado originalmente por Qwen y redistribuido por GCSA-AiLab en una variante "uncensored" (sin las capas de rechazo habituales). El modelo esta pensado para cargas de trabajo de documentos largos, generacion de codigo y tareas multi-paso, con una ventana de contexto nativa de 1.048.576 tokens.

La arquitectura consta de 40 capas MoE con un backbone de lenguaje de 35B parametros que activa aproximadamente 3B parametros por token (de ahi el sufijo A3B), complementado con 20B adicionales en embeddings de n-gramas y 2B para multi-token prediction (MTP). Incorpora atencion lineal alternada con atencion dispersa para reducir la cache necesaria en secuencias largas, y admite entradas de texto, imagen y video con salidas de texto o codigo.

Es relevante porque ofrece una via de ejecucion en Apple Silicon (Macs con chip M) mediante MLX, con variantes de 4, 6 y 8 bits que reducen el peso a 30,88 GiB, 43,91 GiB y 56,94 GiB respectivamente, y porque la variante uncensored elimina restricciones de contenido para casos de uso que requieren respuestas sin filtros de seguridad, algo que debe valorarse con cautela en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE), 40 capas, atencion lineal alternada con atencion dispersa |
| Parametros totales | 35B en el backbone de lenguaje + 20B en embeddings de n-gramas + 2B en MTP |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | MLX en 4-bit, 6-bit y 8-bit (variantes dedicadas y subdirectorios del collection) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); el repo incluye tambien variantes GGUF y FP8 en repositorios hermanos |
| Entradas / salidas | Texto, imagenes y video como entrada; texto o codigo como salida |
| Libreria | mlx |
| Tamano del repo | 141,4 GB (collection completa) |
| Modelo base | GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive |
| Modelo fuente upstream | Qwen/Qwen4-35B-A3B-FP8 |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mixture of experts con 40 capas. El backbone de lenguaje tiene 35B parametros y activa unos 3B por token, lo que permite un coste computacional por token comparable a un modelo denso de ~3B pese a disponer de la capacidad representacional de 35B. A esto se suman dos componentes separados: 20B parametros en embeddings de n-gramas y 2B en una cabeza de multi-token prediction (MTP).

La innovacion tecnica principal es la alternancia entre atencion lineal y atencion dispersa, disenada para reducir el tamano de la cache KV en secuencias muy largas y hacer viable el contexto de 1.048.576 tokens. El modelo incluye ademas MTP, que permite decodificacion especulativa y acelera la generacion cuando el runtime lo soporta (segun la model card, requiere un runtime con soporte Qwen4 MTP). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card distribuida por GCSA-AiLab no detalla el proceso de entrenamiento del modelo upstream.

## Capacidades

- Generacion de texto y razonamiento multi-paso con ajuste del esfuerzo de razonamiento (modos `off`, `low`, `high` y `xhigh` mediante el parametro `--thinking`).
- Generacion y analisis de codigo, incluyendo comparacion de capturas de pantalla de interfaz con codigo CSS.
- Vision-lenguaje: procesamiento de imagenes y video como entrada, con salida en texto o codigo.
- Contexto muy largo (1.048.576 tokens) para documentos extensos y conversaciones multi-turno prolongadas.
- Multi-token prediction (MTP) para decodificacion especulativa acelerada.
- Capacidades multilingues limitadas a ingles y chino.
- Variante "uncensored": el modelo no aplica las capas de rechazo del modelo original, lo que permite respuestas sin filtros de seguridad.
- No se menciona soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Revision de interfaces web: comparar una captura de pantalla con el CSS de la aplicacion para localizar elementos ocultos o mal posicionados y proponer el arreglo minimo, tal como ilustra el prompt de ejemplo de la model card.
- Analisis de documentos extensos: procesar contratos, informes o expedientes de cientos de miles de tokens en una sola pasada gracias al contexto nativo de 1.048.576 tokens, sin fragmentacion ni recuperacion externa.
- Asistencia a la programacion en local: generar y revisar codigo en un Mac con Apple Silicon usando MLX 4-bit (30,88 GiB), sin depender de la nube.
- Analisis de video: extraer descripciones, transcripciones o resumenes de clips de video como entrada multimodal, util en catalogacion de contenido o control de calidad.
- Generacion de codigo sin restricciones de contenido: escenarios de investigacion de seguridad, red teaming o generacion de pruebas adversariales donde la variante uncensored evita rechazos.
- Prototipado de agentes multi-paso: usar los modos de esfuerzo de razonamiento (`low`, `high`, `xhigh`) para equilibrar latencia y profundidad en tareas de planificacion.
- Evaluacion comparativa de cuantizaciones: desplegar las variantes 4/6/8-bit para medir el compromiso entre calidad y memoria en hardware Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a una evaluacion FP8 en el repositorio `GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/README_EN.md`, pero los valores numericos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM unificada estimada para inferencia (pesos): 30,88 GiB en 4-bit, 43,91 GiB en 6-bit y 56,94 GiB en 8-bit, segun los tamanos de descarga de cada variante. Hay que sumar la cache de contexto, los pesos de expertos no activos y los embeddings de n-gramas.
- Hardware objetivo: Macs con Apple Silicon (la libreria es MLX). No se indica soporte para GPU NVIDIA en esta distribucion concreta; para ello existen repositorios hermanos GGUF y FP8.
- Cabe en Macs consumer de gama alta con memoria unificada de 32 GB o superior para la variante 4-bit (con margen ajustado), 64 GB para 6-bit y 64-96 GB para 8-bit.
- Opciones de despliegue: scripts propios `chat_mlx.py` incluidos en el repositorio, con `requirements-mlx.txt`. Para GGUF, el repositorio hermano `GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive` (compatible con llama.cpp/Ollama, aunque no se detalla en la informacion disponible).
- Latencia y throughput: no disponibles. El uso de MTP puede acelerar la decodificacion cuando el runtime lo soporta.
- Nota de carga: para el collection hay que cargar el subdirectorio `4bit/`, `6bit/` u `8bit/`; para los repositorios dedicados (por ejemplo, MLX 4-bit, ~30,88 GiB) se carga la raiz del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX (este) | 35B MoE (3B activos) + 20B n-gram + 2B MTP | 1.048.576 tokens | Apache-2.0 | Hugging Face, MLX (4/6/8-bit), GGUF y FP8 en repos hermanos |
| Qwen/Qwen4-35B-A3B-FP8 (upstream) | 35B MoE (3B activos) | 1.048.576 tokens | Apache-2.0 (segun repo upstream) | Hugging Face, FP8 |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive | 35B MoE (3B activos) | 1.048.576 tokens | Apache-2.0 | Hugging Face, evaluacion FP8 |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive | 35B MoE (3B activos) | 1.048.576 tokens | Apache-2.0 | Hugging Face, GGUF |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- La variante "uncensored" elimina las capas de rechazo del modelo original: puede generar contenido que el modelo upstream bloquearia, con implicaciones legales y de seguridad en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Idiomas soportados limitados a ingles y chino; no hay soporte declarado de castellano.
- El contexto nativo de 1.048.576 tokens es una especificacion upstream: el contexto realmente utilizable depende de los archivos descargados, el runtime y la memoria disponible.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe asumir la responsabilidad sobre el contenido generado por la variante sin censura.
- El modelo solo se distribuye en formato MLX para Apple Silicon; para otros entornos hay que acudir a los repositorios GGUF o FP8.
- El repositorio tiene 141,4 GB y 0 descargas y 0 likes en el momento de la consulta: es un archivo publico sin validacion comunitaria amplia.
- La carga requiere `trust_remote_code=False` y un runtime con soporte Qwen4 MTP para aprovechar la decodificacion especulativa.
- El presupuesto de memoria debe incluir no solo los 3B parametros activos, sino tambien los pesos de expertos no activos, los embeddings de n-gramas y la cache de contexto.

## Enlaces

- Repositorio principal: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX
- Variante MLX 4-bit: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Repositorio archive (collection): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive
- Repositorio GGUF: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive
- Repositorio base: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Modelo upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Evaluacion FP8: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md
- Documentacion de uso: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/blob/main/USAGE.md
- Checksums: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/blob/main/SHA256SUMS.json
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/blob/main/LICENSE
- Pesos MTP 4-bit (oQ4e): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Pesos MTP 6-bit (oQ6e): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Pesos MTP 8-bit (oQ8e): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
