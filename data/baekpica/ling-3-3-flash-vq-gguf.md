# Baekpica/Ling-3.3-flash-VQ-GGUF

## Resumen

Ling-3.3-flash-VQ-GGUF es una conversión cuantizada en formato GGUF del modelo multimodal inclusionAI/Ling-3.3-flash, un Mixture-of-Experts de 560B parámetros totales con 25B activos. El autor de la conversión es Baekpica, que aplica una técnica experimental de cuantización vectorial (hVQ, Hybrid Vector Quantization) con codebooks calibrados por importancia y realimentación de error al estilo GPTQ sobre los expertos enrutados. El resultado es un build orientado a caber en una única DGX Spark de 128 GB con contexto nativo de 1.048.576 tokens.

El modelo base procesa texto, imagen y vídeo, y su arquitectura sustituye las capas MLA de atención completa por capas CSA (atención dispersa comprimida) junto con capas KDA recurrentes, lo que reduce el estado de caché residente y permite delegar a SSD las filas de contexto antiguo. La cuantización lleva los expertos enrutados (96% de los pesos) a aproximadamente 1,5-1,625 bits por peso, muy por debajo de los cuantizados GGUF convencionales de 4 bits, lo que convierte esta ficha en una referencia de investigación más que en un sustituto directo del modelo original.

Es relevante ahora porque documenta una ruta de despliegue de un MoE de 560B en hardware de 128 GB con ventana de 1M tokens, y porque el propio autor advierte de que los pesos aún no están subidos (tarjeta publicada como diseño previo a la conversión) y de que los ficheros pueden cambiar de revisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 72 capas (63 KDA recurrentes + 9 CSA de atención dispersa comprimida); capas 0-3 FFN densas, capas 4-71 MoE con 512 expertos enrutados + 1 compartido; visión ViT estilo Qwen3-VL |
| Parametros totales | 560B (566,7 GB en FP8 E4M3 en el modelo fuente) |
| Parametros activos | 25B (notación 560B-A25B) |
| Longitud de contexto | 1.048.576 tokens nativos, sin YaRN |
| Tipos de cuantizacion | hVQ de 8 dimensiones sobre expertos enrutados: 12 bits por vector en 60 capas (K=4.096) y 13 bits en 8 capas (K=8.192), equivalente a 1,5 y 1,625 bits por peso; cuerpo en Q4_K con importancia de columna derivada de calibración; DSpark en hVQ 12 bits + Q8_0; torre de visión en BF16 (mmproj de ~0,85 GiB); embeddings en BF16 |
| Idiomas soportados | en, zh, ko |
| Licencia | MIT |
| Formato de pesos | GGUF (con partes separadas para embeddings, mmproj de visión y drafter DSpark opcional) |

## Arquitectura y entrenamiento

El modelo base, inclusionAI/Ling-3.3-flash, es un MoE profundo de 72 capas con hidden size de 4.096, FFN de experto de 1.280 y vocabulario de 157.184 tokens. La columna vertebral alterna 63 capas KDA (Kimi Delta Attention, recurrente) y 9 capas CSA (compressed sparse attention sobre un latente de 512 dimensiones): un indexador de 32 cabezas puntúa bloques de 4 tokens y cada consulta asiste a los 512 mejores bloques, es decir, 2.048 tokens. Las capas MoE usan 512 expertos enrutados con top-8 dentro de 4 de 8 grupos, router sigmoide con sesgo por experto, más un experto compartido. La torre de visión es un ViT estilo Qwen3-VL de 27 bloques, hidden 1.152, patch 16 y patch temporal 2 con fusión 2×2, proyectado a 4.096 mediante un projector de dos capas; el codificado posicional es M-RoPE [8, 12, 12] con θ = 20.000.000. No incorpora capa MTP; el drafter especulativo es DSpark, publicado aparte en BF16 (12,9 GB).

La conversión de Baekpica se documenta mediante la receta `ling33-hvq8-r12x60-r13x8-q4k-dspark3-visbf16-embssd-v1`. Los expertos enrutados (512 expertos × matrices gate/up/down en 68 capas MoE) se cuantizan con VQ de 8 dimensiones: un codebook E4M3 por capa compartido por todos los expertos y las tres matrices, más una ganancia F16 por fila. El método hVQ usa codebooks Lloyd ponderados por importancia, índices obtenidos por realimentación de error en bloques de 8 columnas a través del segundo momento de la entrada de cada experto y ganancias por mínimos cuadrados bajo la misma métrica. Las ocho capas refitadas a 13 bits se eligieron midiendo el error que los expertos enrutados añaden al residual stream. No se dispone de datos del entrenamiento original (número de tokens, composición del dataset, si hubo RLHF o DPO), ya que la información proporcionada solo cubre la conversión.

## Capacidades

- Generación de texto y razonamiento de largo alcance sobre contexto nativo de 1.048.576 tokens.
- Entrada multimodal de imagen y vídeo mediante torre ViT y projector BF16 separados.
- Decodificación especulativa opcional con el drafter DSpark (tres bloques MoE de ventana deslizante con 128 expertos y top-4 en formato hVQ 12 bits), cargado bajo demanda.
- Atención dispersa CSA con indexador de 32 cabezas, que limita el coste de contexto largo a 2.048 tokens seleccionados por consulta.
- Soporte multilingüe para inglés, chino y coreano.
- Gestión de contexto con filas de CSA residentes para el contexto reciente y leídas desde SSD para el resto, y estado recurrente KDA.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modo de razonamiento dedicado.

## Casos de uso

- Análisis de documentos de gran extensión: el contexto nativo de 1.048.576 tokens permite procesar libros completos, expedientes o códigos de repositorios enteros sin troceado, delegando a SSD las filas de CSA antiguas para no agotar la memoria.
- Revisión de vídeo e imagen en pipelines de inspección: la torre ViT con patch temporal 2 y fusión 2×2 permite clasificar, describir y localizar eventos en clips o lotes de imágenes dentro de un flujo de image-text-to-text.
- Investigación en cuantización extrema: el build sirve como referencia reproducible para medir el impacto de VQ de 8 dimensiones con realimentación de error en MoE, comparando perfiles de 12 y 13 bits mediante los ficheros `alt-r12/`.
- Despliegue en hardware único de 128 GB: el tamaño resultante está dimensionado para una DGX Spark o placa GB10, lo que permite ejecutar un MoE de 560B en una sola máquina sin agregar GPUs.
- Decodificación especulativa local: el drafter DSpark incluido como parte opcional acelera la generación cuando se activa, y no consume memoria cuando permanece desactivado.
- Evaluación de atención dispersa frente a atención completa: los experimentos con CSA (indexador de 32 cabezas sobre bloques de 4 tokens) permiten estudiar pérdida de calidad en tareas de recuperación de contexto largo.
- Atención multilingüe en inglés, chino y coreano en aplicaciones de traducción o resumen, siempre teniendo en cuenta las advertencias de cambio de idioma a mitad de palabra del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete está dimensionado para 128 GB totales en una DGX Spark o GB10, incluyendo tronco cuantizado, torre de visión mmproj (~0,85 GiB BF16), drafter DSpark opcional y caché de contexto.
- Caché de contexto: contrato CSA con clave de índice de 128 dimensiones residente por cada 4 tokens y capa, filas latentes FP8 de 641 B por token y capa residentes para el contexto reciente y en SSD para el resto; estado recurrente KDA de 276 (unidad no especificada en la información disponible).
- GPU recomendadas: DGX Spark / GB10 (128 GB). No se indica compatibilidad con A100, H100 ni RTX 4090 en la información disponible; los 128 GB de memoria y el uso promovido de SSD hacen inviable una GPU de consumo habitual.
- Almacenamiento: se requiere SSD para las filas de contexto antiguo, los embeddings leídos por filas (8.192 B por token) y la torre de visión mapeada desde disco.
- Opciones de despliegue: formato GGUF compatible con runtimes GGUF; la etiqueta `ds4-dfm-rs` apunta a un runtime concreto (DFM) no detallado en la información disponible. No se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Baekpica/Ling-3.3-flash-VQ-GGUF | 560B totales / 25B activos | 1.048.576 | hVQ ~1,5-1,625 bit en expertos, Q4_K en cuerpo | MIT | Pesos aún no subidos (tarjeta de diseño) |
| inclusionAI/Ling-3.3-flash | 560B totales / 25B activos | 1.048.576 | FP8 E4M3 con escalas 128×128, 566,7 GB | MIT | Disponible en HF (commit dc830a57) |
| Baekpica/Ling-3.2-flash-VQ-GGUF | No disponible en la información | No disponible | hVQ 12 bits uniforme en todas las capas | No disponible | Disponible en HF |
| inclusionAI/Ling-3.3-flash-dspark | Drafter: 3 bloques MoE, 128 expertos, top-4 | No aplica | BF16, 12,9 GB | MIT | Disponible en HF (commit 209b980d) |

## Limitaciones y advertencias

- Los pesos no están subidos: la tarjeta se publicó antes de la conversión y todos los valores marcados como planificados son de diseño; los ficheros pueden cambiar de revisión, por lo que conviene fijar un commit con `--revision`.
- Cuantización experimental de bajo bit: los expertos enrutados, que contienen el 96% de los pesos, están a unos 1,5 bits por peso, muy por debajo de los GGUF de 4 bits habituales.
- Fallos esperados según el autor: razonamiento que entra en bucle o no concluye, texto roto a mitad de carácter (mostrado como carácter de reemplazo), cambio de idioma a mitad de palabra y respuestas más débiles en general.
- No es un sustituto directo del modelo fuente; el autor lo presenta como investigación exploratoria de cuantización.
- Idiomas limitados a inglés, chino y coreano; no se documenta cobertura de castellano.
- Licencia MIT heredada del modelo base, sin restricciones comerciales conocidas, pero sujeta a la inestabilidad de las revisiones.
- El drafter DSpark y la torre de visión añaden dependencias de memoria y de acceso a disco; desactivar el drafting evita cargar sus partes.
- No se documenta soporte de tool calling ni de agentes; cualquier uso agéntico debe validarse empíricamente.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Baekpica/Ling-3.3-flash-VQ-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash/tree/dc830a57e4d00d675978946b7a48f33115a6af6c
- Drafter DSpark: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark/tree/209b980dcb8f20f130dabf04f279fdb4ecfe6f0c
- Release predecesora: https://huggingface.co/Baekpica/Ling-3.2-flash-VQ-GGUF
- Pestaña de comunidad del repositorio: https://huggingface.co/Baekpica/Ling-3.3-flash-VQ-GGUF/discussions
