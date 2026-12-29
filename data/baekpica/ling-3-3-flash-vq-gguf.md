# Baekpica/Ling-3.3-flash-VQ-GGUF

## Resumen
Ling-3.3-flash-VQ-GGUF es una cuantización experimental, en formato GGUF, del modelo Ling-3.3-flash de inclusionAI, que da entrada multimodal de texto, imagen y vídeo. El original es un MoE de 560B-A25B con 1M de contexto y drafter DSpark; aquí se storage los expertos enroutados con cuantización vectorial hVQ de 8 dimensiones a 12/13 bits, dejando el cuerpo en Q4_K y el vision tower en BF16. Lo publica el usuario Baekpica el 26 de diciembre de 2026.

El modelo destaca por ser una apuesta extrema de compresión: los expertos enroutados, que suponen el 96 % de los pesos, se almacenan a unos 1,5 bits por peso, por debajo de los GGUF 4-bit habituales. Quien lo evalúe debe asumir experimentación y variabilidad entre revisiones; no es un reemplazo directo del modelo original. La cuantización se calibró con matrices de importancia y feedback de error estilo GPTQ por experto.

En el ecosistema open source interesa porque demuestra una ruta viable para servir un MoE de 560B con 1M de contexto en un único DGX Spark de 128 GB, incluyendo el drafter DSpark, a costa de un riesgo mayor de degradación de calidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con 72 capas: 63 KDA (story attented recurrent) y 9 CSA (compressed sparse attention) |
| Parámetros totales | 15.761.574.464 (metadatos del Hub); el modelo base declarado es 560B-A25B |
| Parámetros activos | A25B en el modelo base; no disponible en la ficha de la cuantización |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantización | GGUF Q4_K en cuerpo; expertos enroutados VQ hVQ 12/13 bits; vision tower BF16; drafter Q8_0 y source precision |
| Idiomas soportados | en, zh, ko |
| Licencia | MIT |
| Formato de pesos | GGUF; safetensors (repo base); mmproj BF16 para visión |

## Arquitectura y entrenamiento
Ling-3.3-flash tiene 72 capas: 63 usan KDA (Kimi Delta Attention, recurrente) y 9 usan CSA, una attention sparse comprimida sobre latente de 512 dimensiones con indexer de 32 cabezas que puntúa bloques de 4 tokens y deja que cada query atienda a los 512 bloques mejores (2.048 tokens). Las capas 0–3 son FFN denso y las capas 4–71 son MoE con 512 expertos enroutados (top-8 en 4 de 8 grupos, router sigmoide con sesgo de experto) más 1 compartido; hidden 4.096, FFN por experto 1.280, vocabulario 157.184. El M-RoPE usa `[8, 12, 12]` con θ = 20.000.000.

La cuantización es el punto central de esta ficha. Los expertos enroutados (68 capas MoE, 512 expertos × gate/up/down) se guardan con VQ de 8 dimensiones, un codebook E4M3 por capa compartido entre todos los expertos y las tres matrices, y una ganancia F16 por fila: 12 bits (K = 4.096) en 60 capas y 13 bits (K = 8.192) en 8 capas (27, 32, 33, 34, 35, 36, 37 y 40), elegidas tras medir el error que añaden al stream residual. El método hVQ usa codebooks Lloyd ponderados por importancia, índices con feedback de error por bloques de 8 columnas a través del segundo momento de entrada de cada experto y ganancias por mínimos cuadrados bajo la misma métrica. El vision tower es un ViT tipo Qwen3-VL (27 bloques, hidden 1.152, patch 16, patch temporal 2, merge 2×2) más un proyector de dos capas a 4.096. El drafter DSpark tiene tres bloques MoE de ventana deslizante (128 expertos, top-4).

## Capacidades
- Generación de texto y razonamiento conversacional multi-turno.
- Entrada de imagen y vídeo mediante el pipeline image-text-to-text y el mmproj BF16.
- Contexto nativo de 1.048.576 tokens, con attention sparse CSA que evita mantener residentes todas las filas de attention.
- Decodificación especulativa mediante el drafter DSpark incluido de forma opcional.
- Soporte multilingüe en inglés, chino y coreano.
- Cuantización de expertos enroutados con una receta reproducible (hVQ, error feedback, imatrix).
- No se documenta tool calling, function calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso
- Investigación en cuantización extrema de MoE: sirve para medir cuánto metraje de calidad se pierde al bajar los expertos enroutados a ~1,5 bits por peso y comparar perfiles 12-bit frente a 13-bit en las ocho capas críticas.
- Servido de 1M de contexto en un solo nodo: con CSA y la cache de attention indexada, un DGX Spark de 128 GB puede mantener sesiones largas de texto, imagen y vídeo; útil para análisis documental o de repositorios de gran volumen.
- Prototipado multimodal en local: el mmproj BF16 permite describir imágenes y vídeo sin GPU de gama alta si se acepta la degradación de la cuantización.
- Validación del drafter DSpark: permite medir ganancias de latencia de la decodificación especulativa en un MoE grande con expertos comprimidos.
- Evaluación de robustez en producción: útil para estudiar fallos de bucle, cortes de carácter y cambios de idioma en medio de palabra antes de adoptar un modelo cuantizado similar en serio.
- Experimentos de routing y attention sparse: las 9 capas CSA y el router con sesgo de experto se pueden inspeccionar con los pesos GGUF mediante runtimes compatibles (ds4-dfm-rs).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card menciona que las cifras de calidad provienen de una referencia PyTorch sobre GPU server, pero no incluye valores concretos.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el repo ocupa 131,3 GB y el objetivo declarado es un DGX Spark de 128 GB con el perfil 12/13-bit.
- GPU recomendadas: DGX Spark (GB10) como hardware medido; el modelo base FP8 exige ~566,7 GB de pesos y por tanto servidores de gran memoria.
- ¿Cabe en consumer GPU? No hay dato; por el tamaño del repo (131,3 GB) no cabe en tarjetas de 24 GB sin offload a SSD/RAM.
- Despliegue: ds4-dfm-rs (PR #189 o posterior) en DGX Spark; otros runtimes GGUF compatibles con modelos de código personalizado, no disponibles.
- Latencia y throughput: la model card menciona mediciones en DGX Spark, pero no se incluyen valores numéricos en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ling-3.3-flash (inclusionAI) | 560B-A25B | 1.048.576 | MIT | Hugging Face, 53 shards FP8 | Modelo original, calidad de referencia |
| Ling-3.2-flash-VQ-GGUF (Baekpica) | no disponible | 1.000.000 (no conf.) | no disponible | Hugging Face | Predecesor, 12 bits en todas las capas, MTP en vez de DSpark |
| Ling-3.3-flash-dspark (inclusionAI) | Drafter BF16 12,9 GB | no aplica | MIT | Hugging Face | Drafter opcional DSpark |

## Limitaciones y advertencias
- Liberación experimental de bajo bit: los expertos enroutados a ~1,5 bits por peso pueden provocar bucles de razonamiento, texto roto a mitad de carácter (`�`) y cambios de idioma a mitad de palabra.
- El rendimiento general puede ser inferior al del modelo original; no debe usarse como sustituto directo en producción crítica.
- Los archivos pueden cambiar de revisión; conviene fijar el commit (`hf download ... --revision <commit>`).
- Licencia MIT, pero el uso comercial del modelo cuantizado debe verificar las condiciones del repositorio base inclusionAI/Ling-3.3-flash.
- Idiomas limitados a en, zh y ko; no se documenta soporte de español.
- Riesgo de alucinación no cuantificado; la cuantización agresiva puede agravarlo.
- El repo ocupa 131,3 GB y exige un host con SSD rápido si las filas de attention se leen fuera de memoria.
- El perfil 12-bit alternativo (`alt-r12/`) está disponible solo para las ocho capas seleccionadas.

## Enlaces
- Hugging Face: https://huggingface.co/Baekpica/Ling-3.3-flash-VQ-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash/tree/dc830a57e4d00d675978946b7a48f33115a6af6c
- Drafter DSpark: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark/tree/75169994ab632375fed7c84011b090390ab04abc
- Predecesor Ling-3.2-flash-VQ-GGUF: https://huggingface.co/Baekpica/Ling-3.2-flash-VQ-GGUF
- Runtime ds4-dfm-rs: https://github.com/Baekpica/ds4-dfm-rs
- PR de soporte: https://github.com/Baekpica/ds4-dfm-rs/pull/189
- Comunidad: https://huggingface.co/Baekpica/Ling-3.3-flash-VQ-GGUF/discussions
