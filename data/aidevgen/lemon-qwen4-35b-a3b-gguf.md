# aidevgen/Lemon-Qwen4-35B-A3B-GGUF

## Resumen

Lemon-Qwen4-35B-A3B-GGUF es una cuantización GGUF en dos shards derivada del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario aidevgen. Se trata de una variante de investigación que recuantiza de forma uniforme los 413 tensores densos de lectura constante del modelo (bloques 0-39, cabeza de salida y mezclador final, originalmente en Q8_0) a Q5_K, dejando intactos los expertos enrutados. El resultado es un archivo Apache-2.0 con arquitectura `qwen4exp` que ocupa 34,3 GB en el repositorio y está pensado para ejecutarse en CPU con llama.cpp o ik_llama.cpp.

El propio autor marca esta variante como **superseded** (sustituida) y no recomendada para producción: fue el archivo CPU publicado brevemente el 2026-12-06 y se reemplazó el mismo día por Mango, que mide mayor velocidad con igual o mejor precisión. Lemon se mantiene público únicamente por transparencia investigadora, para documentar qué se probó y por qué se descartó. No es, por tanto, una recomendación de uso sino un punto de referencia dentro de la familia de variantes de aidevgen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (MoE, segun el modelo base Qwen4-35B-A3B) |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 8192`) |
| Tipos de cuantizacion | Q5_K en tensores densos (413 tensores); expertos enrutados sin recuantizar; tabla de embeddings n-grama en IQ4_NL |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (2 shards: `-00001-of-00002.gguf` y `-00002-of-00002.gguf`) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) cuya arquitectura en el GGUF se identifica como `qwen4exp`. Lemon no entrena nada: es una recuantización post-hoc del archivo `UD-Q4_K_M` de Unsloth, que a su vez deriva de Qwen/Qwen4-35B-A3B. En concreto, aidevgen recuantiza a Q5_K los 413 tensores densos de lectura constante (bloques 0-39, cabeza de salida y mezclador final) que en el original estaban en Q8_0, y deja sin tocar los expertos enrutados, los embeddings, el router y la cabeza MTP.

El segundo shard (11,52 GB) es un hardlink al archivo original de expertos enrutados de Unsloth, no una copia recuantizada de forma independiente; contiene la tabla de embeddings n-grama `per_layer_token_embd.weight` en IQ4_NL. Los metadatos GGUF siguen registrando `general.quantized_by = Unsloth`. No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional en inglés (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento y respuesta a preguntas de cultura general: el autor reporta una prueba de 300 preguntas con un 95,7 % de acierto.
- Ejecución local en CPU mediante llama.cpp (b12969 o superior) e ik_llama.cpp.
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte de decodificación especulativa MTP (multi-token prediction) con 1 token adelantado, según las mediciones del autor con ik_llama.cpp.
- Capacidades de tool calling, agentes, visión, audio o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- **Evaluación de recuantizaciones en CPU**: sirve como punto de referencia Q5_K para comparar curvas de pérdida (KLD, PPL ratio, same-top-token) frente a otras recetas de cuantización de la misma familia, como Mango o Cherry.
- **Reproducción de experimentos de investigación**: al estar marcado como `superseded` y `research`, permite reproducir las mediciones publicadas por aidevgen (KLD 0,0690; 95,7 % en 300 preguntas; 18,55-18,6 tok/s en Ryzen 9 5900X).
- **Despliegue local en CPU sin GPU**: con `-ngl 0` y el offload del tensor de embeddings a CPU, el archivo carga en llama.cpp b12969+ y puede servir como backend de generación de texto en máquinas sin acelerador, aunque el autor recomienda Mango para este fin.
- **Integración en pipelines con llama-server**: la compatibilidad con `--jinja` y con endpoints permite exponerlo como API HTTP local para pruebas de integración, siempre que se acepte su carácter experimental.
- **Estudio de arquitecturas MoE cuantizadas**: el archivo conserva intactos los expertos enrutados y solo degrada los tensores densos, lo que lo convierte en un caso de estudio útil sobre el impacto de cuantizar únicamente las capas densas de un MoE.
- **Banco de pruebas de decodificación especulativa**: la cabeza MTP presente en el archivo permite medir el efecto de MTP 1 ahead en ik_llama.cpp frente al archivo original.

## Benchmarks y rendimiento

| Metrica | Lemon (Q5_K denso) | Archivo original | Diferencia |
|---|---|---|---|
| KLD medio (held-out) | 0,0690 | referencia | — |
| Same-top-token | 89,96 % | referencia | — |
| PPL ratio | 1,0063 | 1,0000 | +0,63 % |
| Precision 300 preguntas | 95,7 % | 96,0 % | -0,33 puntos (IC 95 % [-1,67, +1,00], McNemar p = 1,0) |
| Velocidad CPU (Ryzen 9 5900X, ik_llama.cpp + MTP 1) | 18,55-18,6 tok/s | 14,62 tok/s | +27 % |
| Velocidad GPU (RTX 3060 12 GB, perfil max-speed) | 65,0 tok/s | — | inferior a Cherry (66,3 tok/s) |
| Velocidad GPU (RTX 3060 12 GB, perfil exact) | 59,8 tok/s | — | informativo, no aplica por ser lossy |

Comparación interna del autor: Mango alcanzó 19,51-20,34 tok/s en la misma CPU con 96,0 % frente a 96,0 % (sin pérdida medida), motivo por el que Lemon fue sustituido.

## Requisitos de hardware

- **Tamaño en disco**: 34,3 GB en el repositorio, repartidos en dos shards (el segundo, 11,52 GB).
- **VRAM estimada**: no disponible de forma explícita; el autor ejecuta con `-ngl 0` (sin offload a GPU) y solo mueve `per_layer_token_embd.weight` a CPU mediante `-ot`.
- **GPU recomendadas**: no disponible. Las mediciones del autor se hicieron en una RTX 3060 de 12 GB y en CPU Ryzen 9 5900X.
- **Cabe en GPU de consumo**: sí, con cuantización Q5_K y offload parcial; el autor lo probó en RTX 3060 12 GB.
- **Opciones de despliegue**: llama.cpp b12969 o superior, ik_llama.cpp, motor aidevgen-engine y llama-server con soporte `--jinja`.
- **Latencia y throughput**: 18,55-18,6 tok/s en CPU (Ryzen 9 5900X, ik_llama.cpp, MTP 1); 65,0 tok/s en RTX 3060 12 GB con perfil max-speed; 59,8 tok/s con perfil exact.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Estado |
|---|---|---|---|---|---|
| Lemon-Qwen4-35B-A3B-GGUF | 56,38 B (MoE) | no disponible | 95,7 % (300 preguntas); 18,55-18,6 tok/s CPU | apache-2.0 | superseded, no recomendado |
| Mango-Qwen4-35B-A3B-GGUF | mismo base | no disponible | 96,0 %; 19,51-20,34 tok/s CPU | apache-2.0 | recomendado en CPU |
| Cherry-Qwen4-35B-A3B-GPU-GGUF | mismo base | no disponible | 66,3 tok/s en RTX 3060 (max-speed) | apache-2.0 | recomendado en GPU |
| Kiwi-Qwen4-35B-A3B-1bit-GGUF | mismo base | no disponible | ~3x la pérdida de precisión de Mango; ~21 GB | apache-2.0 | variante mínima para poca RAM |

## Limitaciones y advertencias

- **Variante superseded**: el autor indica explícitamente que no se recomienda para producción; Mango es más rápido con igual o mejor precisión.
- **Cuantización con pérdida**: KLD 0,0690 y PPL ratio 1,0063 implican degradación medible frente al archivo original; no cumple el perfil "exact" por no ser byte-idéntico.
- **Rendimiento GPU inferior**: en RTX 3060 12 GB no supera a Cherry (65,0 frente a 66,3 tok/s), por lo que no se eligió para el perfil GPU.
- **Idioma**: solo inglés según los metadatos; no hay evidencia de capacidades multilingües.
- **Sesgos y alucinación**: no hay información específica sobre sesgos o tasas de alucinación en la documentación proporcionada.
- **Licencia**: Apache-2.0 permite uso comercial, pero los metadatos heredados de Unsloth y el estado experimental desaconsejan su uso en producción.
- **Longitud de contexto**: no disponible; el ejemplo de ejecución fija 8192 tokens, pero no se documenta el máximo del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/aidevgen/Lemon-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Sucesor recomendado en CPU (Mango): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Variante GPU (Cherry): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Variante sin censura (Durian): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Variante 1-bit (Kiwi): https://huggingface.co/aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF
- Otras variantes: Lime, Yuzu, Pomelo, Citron (mismo patrón de URL bajo aidevgen)
- Repositorio de resultados técnicos: https://github.com/aiddevgen-dev/aidevgen-findings
- Motor de inferencia: https://github.com/aiddevgen-dev/aidevgen-engine
- Web del autor: https://aidevgen.org
