# dfed24/Qwen3.8-27B-GPTQ-GGUF

## Resumen

Qwen3.8-27B-GPTQ-GGUF es una cuantización de 4 bits (4,9 bits por peso) del modelo Qwen/Qwen3.8-27B, publicada por el usuario dfed24. El archivo resultante ocupa 15.763 MiB y está pensado para funcionar en llama.cpp estándar, Ollama y LM Studio sin necesidad de kernels personalizados. El objetivo es ofrecer una alternativa de 4 bits que se acerque más al modelo original en código y texto multilingüe que la cuantización de referencia de unsloth (UD-Q4_K_M), manteniendo un tamaño prácticamente idéntico.

El modelo base es un transformer de 26.895.998.464 parámetros (unos 26,9 mil millones), distribuido bajo licencia Apache 2.0. Esta ficha describe la versión cuantizada, no el modelo original: los pesos son Q4_K, Q5_K, Q6_K y Q3_K compatibles con los kernels K-quant de llama.cpp, con embeddings en Q4_K, cabeza de salida en Q6_K y normas y parámetros de estado de atención lineal en F32/F16.

La relevancia de esta publicación es metodológica: combina GPTQ secuencial con búsqueda de rango MSE, ajuste a rejilla de Lloyd, pasadas de refinamiento y un reajuste con amortiguación ridge, todo ello bajo la restricción de los K-quants de llama.cpp. La asignación de bits por tensor procede del archivo de unsloth y es, según el autor, responsable de la mayor parte de la mejora. El archivo omite la capa NextN (predicción multi-token) presente en la referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B; incluye atención lineal según la model card) |
| Parametros totales | 26.895.998.464 (26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la evaluación usa ventanas de 2.048 y 4.096 tokens, no el máximo del modelo) |
| Tipos de cuantizacion | GPTQ-K GGUF a 4,9 bits por peso; mezcla de Q3_K, Q4_K, Q5_K y Q6_K; embeddings Q4_K, cabeza de salida Q6_K, normas y estado de atención lineal en F32/F16 |
| Idiomas soportados | no disponible (la calibración incluye Wikipedia en 8 idiomas y se evalúa texto multilingüe, sin lista explícita) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (15.763 MiB, 33,1 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 26,9 mil millones de parámetros. La model card de esta cuantización menciona explícitamente "linear-attention state parameters", lo que indica que la arquitectura incorpora capas de atención lineal junto a la atención estándar; no se detalla la proporción ni la disposición de esas capas. El archivo contiene únicamente el modelo de lenguaje: se ha eliminado la capa NextN de predicción multi-token, de modo que para entrada de imagen sería necesario un archivo `mmproj` aparte de Qwen3.8-27B. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

El proceso de cuantización sí está documentado con detalle. Se aplicó GPTQ secuencial con realimentación de error, búsqueda de rango por MSE, ajuste a una rejilla de Lloyd, pasadas de refinamiento y un reajuste final con amortiguación ridge, todo ello respetando la restricción de que cada bloque coincida exactamente con lo que esperan los kernels Q4_K, Q5_K, Q6_K y Q3_K de llama.cpp. La asignación de bits por tensor se leyó del archivo UD-Q4_K_M de unsloth y se mapeó a K-quants; el autor atribuye a ese reparto la mayor parte de la mejora frente a su primera asignación propia. La calibración usó 524.000 tokens de texto mixto: WikiText-2 de entrenamiento, código Python, preguntas GSM8K y MMLU en formato chat, UltraChat y Wikipedia en 8 idiomas. No se emplearon los datos de calibración ni la matriz de importancia de unsloth porque, según el autor, no ayudaban con este método.

Una corrección relevante: la primera subida declaraba 65 capas (`block_count` y `nextn_predict_layers` copiados del archivo de referencia) cuando el archivo contiene 64, lo que impedía cargarlo en llama.cpp estándar y en llama-cpp-python con el error `tensor blk.64.attn_norm.weight not found`. La versión actual declara 64 capas y ninguna capa NextN; los tensores no cambiaron. Quien lo descargara antes del 13 de octubre de 2026 debe volver a descargarlo.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` y el pipeline `text-generation` confirman uso en diálogo multi-turno.
- Generación y comprensión de código: es el punto fuerte declarado de esta cuantización, con divergencia KL un 23 % menor que la referencia en el conjunto de código.
- Texto multilingüe: KL igual o ligeramente inferior a la referencia y mayor acuerdo top-1 en el conjunto multilingüe evaluado.
- Razonamiento con modo thinking: la evaluación de HumanEval se realizó con "thinking on", lo que implica soporte de modo de razonamiento extendido (etiquetas think en el chat template del modelo base).
- Entrada de imagen: no incluida en este archivo; requiere un `mmproj` de Qwen3.8-27B aparte.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Predicción multi-token (NextN): eliminada en este archivo; no disponible.

## Casos de uso

- Generación de código en local: el archivo obtiene 150/164 en HumanEval pass@1 con decodificación greedy, contexto de 4.096 tokens y llama.cpp en CPU, y su KL en código es un 23 % menor que el de la referencia. Es adecuado para autocompletado y generación de funciones en estaciones de trabajo sin GPU de gran memoria.
- Asistente de programación en portátil: con 15,4 GiB de pesos, cabe en GPU de consumo de 16 GB o superior con cuantización parcial en CPU, lo que permite un copiloto de código sin conexión.
- Documentación técnica multilingüe: la cuantización preserva mejor el comportamiento multilingüe (KL 0,0075–0,0084 y acuerdo top-1 del 96,4–96,5 %), útil para traducir y redactar documentación en varios idiomas.
- Despliegue en Ollama o LM Studio: al ser un GGUF estándar de llama.cpp, se integra directamente en estas herramientas sin kernels personalizados, lo que simplifica prototipos y demos internas.
- Evaluación comparativa de cuantizaciones: sirve como referencia metodológica para equipos que investigan el impacto de la asignación de bits por tensor, ya que publica el registro completo de experimentos y el código.
- Procesamiento por lotes en CPU: la verificación independiente se hizo con `llama-perplexity` en CPU, lo que respalda su uso en servidores sin GPU para tareas de generación por lotes con latencia no crítica.
- Base para ajuste fino o destilación: al estar bajo Apache 2.0, puede usarse como punto de partida para experimentos sobre el modelo cuantizado, aunque la cuantización limita la calidad para entrenamiento.

## Benchmarks y rendimiento

Evaluación con evaluador PyTorch: divergencia KL respecto al modelo bf16 y acuerdo top-1, 6 ventanas de 2.048 tokens por conjunto retenido.

| Archivo | MiB | wiki KL / top-1 | code KL / top-1 | multilingual KL / top-1 |
|---|---|---|---|---|
| unsloth UD-Q4_K_M | 15.702 | 0,0080 / 95,98 % | 0,0186 / 98,14 % | 0,0078 / 96,11 % |
| este archivo | 15.763 | 0,0087 / 96,01 % | 0,0144 / 98,49 % | 0,0075 / 96,54 % |

Verificación independiente en llama.cpp (`llama-perplexity --kl-divergence`, build de CPU, referencia unsloth Q8_0):

| Archivo | wiki KL / top-1 | code KL / top-1 | multilingual KL / top-1 |
|---|---|---|---|
| unsloth UD-Q4_K_M | 0,0104 / 95,89 % | 0,0163 / 98,75 % | 0,0085 / 95,85 % |
| este archivo | 0,0112 / 95,70 % | 0,0125 / 99,02 % | 0,0084 / 96,40 % |

Los errores de medida reportados por llama.cpp son de aproximadamente ±0,0005 (wiki), ±0,0015 (código) y ±0,0003 (multilingüe) en KL.

HumanEval (164 problemas, pass@1, greedy, thinking on, contexto de 4.096 tokens, llama.cpp en CPU):

| Archivo | pass@1 |
|---|---|
| este archivo | 150/164 (91,5 %) |
| unsloth UD-Q4_K_M | 154/164 (93,9 %) |

Los dos archivos discrepan en 6 problemas (5 frente a 1); la prueba exacta de McNemar da p = 0,22, por lo que el autor lo interpreta como empate estadístico.

## Requisitos de hardware

- VRAM estimada: 15,4 GiB solo para los pesos; con caché KV y contexto de 4.096 tokens conviene prever 17–19 GiB en total.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 Super (16 GB, justo), A100 40 GB, H100 80 GB.
- GPU de consumo: sí, en tarjetas de 16 GB o más con offload parcial a CPU; en 24 GB cabe completo con contexto moderado.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio y llama-cpp-python. Al ser un GGUF K-quant estándar, también puede servirse con vLLM si soporta el formato, aunque no se ha verificado en la información disponible.
- Latencia y throughput: no disponible. La evaluación se hizo en CPU, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-GPTQ-GGUF (este) | 26,9 B | no disponible | 4,9 bits, 15.763 MiB | Apache 2.0 | Hugging Face |
| unsloth UD-Q4_K_M (Qwen3.8-27B) | 26,9 B | no disponible | 4 bits, 15.702 MiB (incluye NextN) | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (bf16 original) | 26,9 B | no disponible | bf16 | Apache 2.0 | Hugging Face |
| unsloth Q8_0 (Qwen3.8-27B) | 26,9 B | no disponible | 8 bits | Apache 2.0 | Hugging Face |

Frente a la referencia de unsloth, este archivo gana en código (KL un 23 % menor, 99,02 % de acuerdo top-1) y empata o mejora ligeramente en multilingüe, pero pierde un 7–9 % en KL sobre texto wiki en inglés. En HumanEval la diferencia no es significativa. El archivo de unsloth incluye la capa NextN, que este omite, por lo que sobre los pesos efectivamente usados en inferencia este es un 2,6 % más grande.

## Limitaciones y advertencias

- La calidad sobre texto wiki en inglés es peor que la de la referencia: KL un 7–9 % mayor en ambas mediciones.
- El archivo omite la capa NextN de predicción multi-token, lo que elimina esa capacidad de aceleración respecto a la referencia de unsloth.
- No incluye proyector multimodal; para entrada de imagen hace falta un `mmproj` separado de Qwen3.8-27B.
- La primera versión del archivo declaraba 65 capas y fallaba al cargar en llama.cpp estándar; verificar que se usa la versión posterior al 13 de octubre de 2026.
- Al ser una cuantización de 4 bits, existe degradación acumulada en tareas de razonamiento largo y matemáticas, aunque no se han publicado medidas específicas.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de sesgo ni de seguridad para esta cuantización.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y no se han verificado términos adicionales del modelo original.
- Los datos de calibración incluyen Wikipedia en 8 idiomas, pero no se publica la lista de idiomas soportados ni métricas por idioma.
- El autor reconoce que ninguna de las técnicas empleadas es nueva por separado; la mejora proviene de la combinación y de la asignación de bits de unsloth.

## Enlaces

- Hugging Face: https://huggingface.co/dfed24/Qwen3.8-27B-GPTQ-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Código y registro de experimentos: https://github.com/dfed25/mlx-gptq/tree/main/port
- Cuantización de referencia de unsloth: no disponible (enlace no proporcionado en la información)
