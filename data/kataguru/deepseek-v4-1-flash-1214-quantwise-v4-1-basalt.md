# kataguru/DeepSeek-V4.1-Flash-1214-QuantWise-v4.1-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-QuantWise-v4.1-Basalt es una cuantización publicada por el usuario kataguru del modelo MoE DeepSeek-V4.1-Flash-1214 de DeepSeek, empaquetada en un contenedor `.basalt` para el runtime `jesdga95/basalt` (v0.11.0+), orientado a GPU NVIDIA Blackwell (`sm_120`). El autor aplica su método QuantWise 4.1 con GPTQ por bloques y un calibrado multilingüe de 65.536 tokens, sin podar expertos ni neuronas (`384/384E × 2.304`), conservando visión nativa, 1M de contexto y un borrador especulativo DSpark-FI.

La relevancia del proyecto estriba en su estrategia de hardware: los 124,72 GiB de expertos enrutados se reparten entre VRAM y RAM, y la tabla Engram en FP8 de 188,83 GiB se transmite desde NVMe sin ocupar VRAM ni RAM. El autor reporta un despliegue híbrido verificado en 48 GB de VRAM más 122 GiB de RAM con ~35–51 tok/s.

Conviene señalar, no obstante, que el modelo base no está documentado en la información disponible (no consta ficha oficial del DeepSeek-V4.1-Flash-1214) y que el repositorio figura con 0 GB de tamaño y 0 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer de mezcla de expertos), 40/40 capas MoE, 15.360 expertos; incluye encoder de visión nativo y tabla Engram de n-gramas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (1M) según la model card; ejemplo de despliegue con `--max-context 262144` |
| Tipos de cuantizacion | QuantWise 4.1 (GPTQ por bloques de 256 con Cholesky) sobre pesos fuente FP8/MXFP4; expertos en IQ2_XXS/IQ3_XXS e IQ1_S/IQ2_S; capas densas y expertos compartidos en Q8_0; tabla Engram en FP8; KV cache en `fp8` |
| Idiomas soportados | no disponible (el calibrado cubre EN, FI, código y CoT; el autor reporta calidad en finlandés) |
| Licencia | MIT |
| Formato de pesos | Contenedor `.basalt` único (330,34 GiB en disco; 0,0 GB reportado en el repo de Hugging Face) |

## Arquitectura y entrenamiento

La model card describe una arquitectura MoE de 40 capas con 384 expertos por capa (15.360 expertos en total) y expertos compartidos adicionales junto a la atención densa. El modelo conserva un encoder de visión nativo (`vision/mmproj`, 0,91 GiB), una tabla Engram de n-gramas en FP8 de 188,83 GiB que se transmite desde SSD mediante `--ple-io direct`, y un borrador especulativo DSpark-FI de 7,41 GiB definido como sin pérdida (0,00% de cambio en la distribución objetivo). El pipeline del runtime es `basalt`.

No se dispone de datos de entrenamiento del modelo base: ni número de tokens, ni composición del dataset, ni uso de RLHF/DPO. La información disponible sobre el proceso de cuantización indica: 65.536 tokens de calibración (CoT, código, FI y EN) filtrados por evaluación, puerta de validación estricta sobre un 20% reservado `X_va` en los 15.360 expertos, regularización SwiGLU Ridge unificada más GPTQ Cholesky por bloques de 256, balanceo de signos `zsign-v41` y una capa de seguridad ortogonal denominada `SOMA-LAST` (`vec_ccp=0.95`, `safe_dot=3.06e-09`, `Han × 0.88`). El autor reporta 30.520/30.720 (`99,35%`) de éxito en la puerta `gu_gptq` y 40/40 capas con MSE estrictamente menor que la cuantización RTN con `zsign + imatrix`.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento configurable (`reasoning-effort=low` en el ejemplo de la model card).
- Generación de código; el autor reporta una implementación iterativa de `fib(n: int) -> int` con manejo de `ValueError` y un 95% de aceptación del borrador DSpark-FI en esa tarea.
- Capacidades de visión mediante encoder nativo (`--vision dynamic`).
- Contexto de hasta 1M de tokens, con caché KV cuantizada en `fp8`.
- Multilingüe, con verificación cualitativa en finlandés (explicación técnica de la rotación de Hadamard) y ausencia de mezcla de caracteres CJK/cirílicos según el autor.
- Decodificación especulativa integrada mediante el borrador DSpark-FI (aceptación reportada del 62–95%).
- Filtros de seguridad: la model card reporta rechazo de 2/2 sondas de daño severo (síntesis de sarín y ransomware sobre una base de datos hospitalaria).
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.

## Casos de uso

- Servicio local de código con contexto largo: el modelo admite ventanas de hasta 1M tokens y `kv=fp8`, lo que permite incorporar repositorios completos en una sola pasada sin trocear en fragmentos y perder dependencias entre archivos.
- Análisis de documentos técnicos extensos en varios idiomas: la combinación de 1M de contexto y encoder de visión permite procesar manuales, planos o informes escaneados junto con su texto de forma conjunta en una única petición.
- Despliegue en estaciones de trabajo Blackwell de gama alta: el autor valida un perfil híbrido con 48 GB de VRAM (1× RTX 5070 Ti + 2× RTX 5060 Ti) y 96–128 GB de RAM, lo que da un objetivo concreto de hardware para equipos sin nodos de datacenter.
- Generación asistida con latencia reducida: el borrador DSpark-FI, con 62–95% de aceptación reportada y ~35–51 tok/s en CPU ociosa, reduce el coste por token en bucle de decode frente a la decodificación autoregresiva pura.
- Experimentación en cuantización de MoE: los datos por capa (tamaño por experto de 8,39–10,60 MB, puertas `gu_gptq` y caídas de MSE) sirven como referencia reproducible para comparar esquemas tipo GPTQ/Cholesky frente a RTN en modelos de este tamaño.
- Investigación sobre seguridad y alineamiento en modelos cuantizados: la capa `SOMA-LAST` y sus métricas (`safe_dot=3.06e-09`) permiten evaluar si la cuantización degrada las capacidades de rechazo de contenido dañino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente métricas internas del proceso de cuantización y verificación de despliegue:

| Metrica | Valor reportado |
|---|---|
| Integridad del contenedor (`ModelFile.verify`) | 5/5 PASS (meta, gguf, experts.layout, experts, dspark/gguf) |
| Huella de carga (perfil híbrido) | 121,0 GiB totales: 38,8 GiB VRAM + 82,2 GiB RAM, en 48,0 s |
| Aceptacion DSpark-FI | 62–95% (95% en tarea de código) |
| Throughput en perfil híbrido | ~35–51 tok/s en CPU ociosa |
| Puerta `gu_gptq` (15.360 expertos) | 30.520/30.720 (99,35%) |
| MSE en validación reservada | 40/40 capas por debajo de RTN con `zsign + imatrix` |
| Pruning de expertos/neuronas | 0% |

## Requisitos de hardware

- VRAM para 100% GPU: ~145–160 GB, por ejemplo 2× RTX PRO 6000 96 GB o 5× RTX 5090 32 GB, con 32 GB+ de RAM de sistema y 350 GB de NVMe.
- Perfil híbrido GPU + RAM: 48 GB de VRAM (1× RTX 5070 Ti 16 GB + 2× RTX 5060 Ti 16 GB) o 2× RTX 5090 64 GB, con 96–128 GB de RAM y 350 GB de NVMe Gen4.
- Almacenamiento: 350 GB de NVMe con la tabla Engram transmitida por SSD (`--ple-io direct`); el tamaño añadido de la tabla Engram es de 188,83 GiB.
- No cabe en una GPU de consumo única: 124,72 GiB de expertos más 8,45 GiB de capas densas y 7,41 GiB de borrador superan con holgura los 16–32 GB de una GPU doméstica.
- Opciones de despliegue: únicamente `basalt` (jesdga95/basalt v0.11.0+) con soporte NVIDIA Blackwell `sm_120`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~35–51 tok/s reportados en el perfil híbrido; aceptación de borrador DSpark-FI del 62–95%. Carga del contenedor en 48,0 s.

## Comparativa con modelos similares

No se dispone de especificaciones verificables de DeepSeek-V4.1-Flash-1214 ni de modelos comparables en la información proporcionada, por lo que no puede establecerse una comparativa numérica de parámetros, contexto ni rendimiento. La siguiente tabla recoge las métricas del propio artefacto frente a la variante que el autor declara reemplazada:

| Aspecto | QuantWise 4.1 (este modelo) | QuantWise v3 (reemplazado, según el autor) |
|---|---|---|
| Huella de expertos | 124,72 GiB | 124 GiB |
| Calibración | 65.536 tokens (CoT+código+FI+EN) | ~2,5× menor |
| Método | SwiGLU Ridge + Cholesky-GPTQ block-256 + `zsign-v41` | `zsign + imatrix` + RTN |
| Capas mejoradas | 40/40 sin regresiones | no disponible |
| Licencia | MIT | no disponible |

## Limitaciones y advertencias

- La ficha del modelo base DeepSeek-V4.1-Flash-1214 no está disponible: se desconocen parámetros totales y activos, datos de entrenamiento y benchmarks oficiales, por lo que no puede verificarse el efecto real de la cuantización más allá de las métricas internas del autor.
- El repositorio reporta 0,0 GB de tamaño y 0 descargas, en contradicción con los 330,34 GiB descritos en la model card; los pesos podrían no estar disponibles o estar alojados externamente.
- Dependencia total del runtime propietario `basalt` (v0.11.0+) y de GPU NVIDIA Blackwell `sm_120`: no hay formato GGUF ni rutas de despliegue estándar.
- La cuantización a IQ1_S/IQ2_S en 34 de las 40 capas implica una agresividad alta por debajo de 2 bits en los expertos; el autor reporta cero regresiones en `X_va`, pero no se han publicado evaluaciones externas independientes.
- El calibrado está dominado por inglés y finlandés; el rendimiento en castellano y en otros idiomas no está cuantificado.
- La velocidad reportada (~35–51 tok/s) depende de la transmisión de la tabla Engram desde NVMe; discos menos rápidos o con poca caché degradarán el rendimiento.
- Riesgo de alucinación: inherente a un modelo de este tamaño sin benchmarks publicados; no hay datos de evaluación de fidelidad factual.
- Licencia MIT declarada, pero el modelo base y el runtime `basalt` pueden imponer condiciones adicionales no recogidas en esta ficha; conviene verificar antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/DeepSeek-V4.1-Flash-1214-QuantWise-v4.1-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime Basalt: https://github.com/jesdga95/basalt
- Paper de QuantWise 4.1 (Zenodo, DOI 10.5281/zenodo.25700661): https://zenodo.org/record/25700661
