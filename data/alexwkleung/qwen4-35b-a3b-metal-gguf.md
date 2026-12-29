# alexwkleung/Qwen4-35B-A3B-Metal-GGUF

## Resumen

Repositorio de cuantizaciones GGUF para Apple Silicon del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) desarrollado por Qwen (Alibaba). El autor, alexwkleung, redistribuye la cuantización UD-IQ2_XXS de Unsloth Dynamic v3.1 con una modificación de almacenamiento: los 41 routers MoE (`ffn_gate_inp`) pasan de F32 a BF16 sin pérdida de precisión (valores bit-idénticos), lo que reduce su tamaño de 84 a 42 MB y aporta aproximadamente un +1,9 % de velocidad de decodificación en máquinas limitadas por ancho de banda de memoria.

El paquete incluye además una cabeza de salida en dos etapas (trunk `-hq2k` con cabeza Q2_K en GPU más una cabeza Q5_K exacta en CPU), la tabla n-gram de 20B de Qwen4 (engram Q5_1, 15,36 GB) y el proyector multimodal `mmproj-F16.gguf` (858 MiB) para entrada de imágenes. Está pensado para ejecutarse en equipos con poca memoria unificada, como un MacBook Air M2 de 16 GB, mediante llama.cpp con soporte `qwen4exp`.

Su relevancia radica en demostrar que un MoE de 35B parámetros totales con 3B activos puede ejecutarse en hardware de consumo Apple Silicon con una degradación de calidad medida y acotada (KL medio de 0,205 en wikitext-2 frente al Q8_0 de referencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con tabla n-gram y cabeza de salida multimodal opcional |
| Parametros totales | 35B (según nombre del modelo); metadatos del Hub: 508.559.360 |
| Parametros activos | 3B (según nombre del modelo, sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ2_XXS (Unsloth Dynamic v3.1), Q2_K (cabeza de salida), Q5_K (cabeza exacta), Q5_1 (tabla engram), F16 (proyector multimodal) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos shards para el trunk |

## Arquitectura y entrenamiento

Qwen4-35B-A3B es un modelo MoE con 35B parámetros totales y 3B activos por token, con 41 capas de routers MoE (`ffn_gate_inp`). El repositorio no contiene el modelo original sino una cuantización derivada de Unsloth Dynamic v3.1 (revisión `85a51187`, 2026-12-04). La única modificación respecto al archivo de Unsloth es el almacenamiento de los routers en BF16 en lugar de F32, conversión sin error de redondeo porque cada valor F32 es exactamente representable en BF16. El resto de bytes son idénticos a los de Unsloth.

La innovación principal del paquete es la cabeza de salida en dos etapas: el trunk `-hq2k` lleva una re-cuantización Q2_K de la cabeza (159 MiB) en GPU, y con el parche 0010 de llama.cpp (`LLAMA_HEAD_EXACT`) se re-puntúan en CPU los 256 tokens candidatos con la cabeza Q5_K original (333 MiB) mapeada en memoria. El resultado son generaciones greedy idénticas token a token al trunk sin modificar, con top-20 logprobs dentro de 2,3e-5, y una ganancia de decodificación del 6-7 % en contexto vacío y del 2-4 % a 16k. El parche 0011 añade una guarda que garantiza que el top-20 sea exacto por construcción. Adicionalmente, el modelo incorpora una tabla n-gram de 20B (engram) que se carga con `--ple` y que el trunk necesita obligatoriamente para cargar.

## Capacidades

- Generación de texto y razonamiento en un MoE de 35B con 3B parámetros activos por token.
- Capacidad multimodal opcional: acepta imágenes mediante el proyector `mmproj-F16.gguf` (858 MiB).
- Tabla n-gram de 20B (engram Q5_1) para modelado de secuencias largas.
- Ejecución en llama.cpp con soporte `qwen4exp`; el build parcheado del repositorio del autor añade la cabeza en dos etapas.
- Compatible con cuantización de 2 bits (UD-IQ2_XXS) para despliegue en memoria muy limitada.
- Soporte de tool calling, agentes o modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en MacBook Air M2 de 16 GB: el paquete está construido específicamente para este escenario, con la cuantización UD-IQ2_XXS y los routers en BF16 para reducir el ancho de banda consumido por token.
- Asistentes de código en local: la cuantización mantiene un KL de 0,131 sobre código fuente de llama.cpp y un 93,3 % de coincidencia en el token top-1, lo que permite autocompletado y generación de código en entornos sin GPU dedicada.
- Procesamiento de imágenes en local: con el proyector `mmproj-F16.gguf` se pueden pasar imágenes a llama-server para tareas de descripción o extracción de información sin salir del equipo.
- Evaluación de cuantizaciones: el repositorio incluye el script `make-gguf.sh build` que reconstruye los archivos byte a byte desde los de Unsloth, útil para reproducir y auditar experimentos de cuantización.
- Despliegue en servidores con memoria unificada limitada: la cabeza en dos etapas reduce el uso de memoria wired en aproximadamente 0,17 GiB y acelera la decodificación, adecuado para servicios de inferencia con presupuesto de VRAM ajustado.
- Investigación sobre MoE y engram tables: la tabla n-gram Q5_1 y su integración con `--ple` permiten estudiar el efecto del modelado de n-gramas en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de divergencia KL frente al trunk Q8_0 de Unsloth:

| Corpus | KL medio | Mediana | Mismo token top-1 |
|---|---|---|---|
| wikitext-2 | 0,205 ± 0,005 | 0,083 | 82,1 % |
| llama.cpp source | 0,131 ± 0,006 | 0,0015 | 93,3 % |

La versión Dynamic v3.5 de Unsloth midió 0,251 ± 0,007 (wiki) y 0,174 ± 0,008 (código) en la misma prueba, con 496 MiB más de tamaño, motivo por el que este repositorio mantiene v3.1.

## Requisitos de hardware

- VRAM/memoria unificada: el paquete está diseñado para caber en 16 GB de memoria unificada (MacBook Air M2 de 16 GB). El repo completo ocupa 40,1 GB en disco, incluyendo la tabla engram (15,36 GB), la cabeza Q5_K y el proyector multimodal.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con backend Metal; no se especifican GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en Apple Silicon de 16 GB o más con la cuantización UD-IQ2_XXS.
- Opciones de despliegue: llama.cpp (requiere soporte `qwen4exp`; el build parcheado del repositorio del autor añade la cabeza en dos etapas), llama-server. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; solo mejoras relativas (+1,9 % de decodificación por los routers BF16, +6-7 % en contexto vacío y +2-4 % a 16k por la cabeza en dos etapas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| alexwkleung/Qwen4-35B-A3B-Metal-GGUF | 35B totales / 3B activos | no disponible | apache-2.0 | GGUF | Cuantización UD-IQ2_XXS con routers BF16 y cabeza en dos etapas |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | apache-2.0 | GGUF | Fuente original; incluye Dynamic v3.5 y tabla engram IQ4_NL |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | apache-2.0 | safetensors (no confirmado) | Modelo base oficial |

La ventaja de este repositorio frente al de Unsloth es la reducción de memoria wired y la aceleración de decodificación en Apple Silicon; frente al modelo base, la posibilidad de ejecutarse en 16 GB.

## Limitaciones y advertencias

- La cuantización de 2 bits introduce error medible: KL medio de 0,205 en wikitext-2 y coincidencia del token top-1 del 82,1 %.
- La cabeza Q2_K del trunk `-hq2k` no es exacta si se ejecuta sin el parche 0010; en llama.cpp estándar debe usarse el trunk sin `-hq2k`.
- Las herramientas que leen la distribución completa (perplejidad, KL) deben usar el trunk sin modificar, ya que los tokens fuera del top-256 conservan logits aproximados.
- El modelo no carga sin la tabla engram (`--ple`); el header del trunk referencia un segundo shard que no se incluye.
- La tabla engram Q5_1 requiere 3,6 GiB adicionales de disco respecto a la IQ4_NL original.
- No se han publicado evaluaciones de benchmarks de agente o longitud de razonamiento para esta cuantización.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- Sesgos, idiomas soportados y riesgo de alucinación: no disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/alexwkleung/Qwen4-35B-A3B-Metal-GGUF
- Repositorio del motor y receta: https://github.com/alexwkleung/qwen4-35b-a3b-metal
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Revisión de Unsloth v3.1: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c
