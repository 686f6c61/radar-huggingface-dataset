# momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v10-DGX-Spark

## Resumen

NemoChonk-Nano-95B-Heretic-spark-cu-v10-DGX-Spark es un repositorio de binarios precompilados y parches de código fuente para el motor de inferencia `andginja/spark.cu`, distribuido por el usuario momokokong. No contiene pesos de modelo: el repositorio ocupa 0.1 GB y agrupa ejecutables `aarch64` compilados con CUDA 13.1.115 para la arquitectura `sm_121a` de la NVIDIA DGX Spark (GB10, 128 GB de LPDDR5X unificada), junto con las versiones `v10.5.1-zhtw`, `v10.5.1-hybrid`, `v10.3-hybrid`, `v10.1` y `v10.0.2`.

El objetivo es servir el modelo NemoChonk-Nano-95B-A7B-Heretic (etiquetado como familia Mistral5, con capacidades de visión y decodificación especulativa EAGLE3) en un único nodo DGX Spark, con optimizaciones específicas para chino tradicional (`zh-TW`) y llamadas a herramientas. Su relevancia actual radica en que aplica parches propios sobre el kernel MXFP8 de `spark.cu` para corregir un fallo de salida basura con prompts de longitud exacta 64 y para reducir el número de filas de escaneo del borrador MTP en un 32.7 %.

La licencia declarada es MIT. El repositorio no publica idiomas soportados, pipeline ni parámetros del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia CUDA para transformer MoE con vision y decodificacion especulativa EAGLE3 (familia Mistral5 segun tags) |
| Parametros totales | 95B (segun el nombre del modelo; no disponible en la ficha del repo) |
| Parametros activos | 7B (sufijo A7B en la ruta `MODEL_DIR`; no especificado formalmente) |
| Longitud de contexto | No disponible como limite declarado; el repo reporta prefill medido a 44K y 88K tokens |
| Tipos de cuantizacion | MXFP8 (ruta principal en CUDA 13 cuBLASLt), FP8 rescore, bitplane inplace opcional para `w1` |
| Idiomas soportados | No disponibles; optimizaciones y benchmarks centrados en chino tradicional (`zh-TW`), con pruebas de japones |
| Licencia | MIT |
| Formato de pesos | No incluidos en el repo; binarios ELF `aarch64` y parches de codigo fuente. Los pesos se cargan desde `MODEL_DIR` externo (formato no especificado; el drafter EAGLE3 se distribuye en safetensors) |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo base. La información disponible describe exclusivamente el stack de inferencia: individuos binarios `aarch64` con CUDA 13.1.115 y `sm_121a`, parches unificados de `andginja/spark.cu` y una línea base de kernels que incluye cuBLASLt MXFP8 nativo de CUDA 13, ReLU2/WHT16-amax fusionados, MoE con `BN=256`, streaming de indexer con `QTILE=128` y 4-MMA ILP, interleaving C4 con ventana de 16K, FlashAttention-2 DSA MQA con Split-Q y un guard para un bug de UR impar en `sm_121a` con CUDA anterior a 13.4.

Las innovaciones destacadas de la versión recomendada `v10.5.1-zhtw` son tres. Primero, la inclusión del PR #16, que corrige los guards de prefill MXFP8 de `>= 64` a `> 64` y elimina las salidas basura en prompts de longitud exacta 64. Segundo, la reordenación de sub-tiers `Tier-1-zhTW`: el rango compartido CJK, puntuación, emoji y UTF-8 parcial se mueve a `Tier-1`, con lo que las filas de escaneo del borrador MTP W2 pasan de 63,488 a 42,752 (-32.7 %). Tercero, el sesgo nativo `--zh-tw-bias -3.0`, una tabla derivada de OpenCC con 5,203 tokens exclusivamente simplificados penalizados con -3.00 y 17 frases de TI continental con -1.50, que ocupa 1.00 MiB de VRAM y actúa en 23 de 23 sitios de rescore FP8. El modo opcional `--w1-bitplane-inplace` reduce la asignación de GPU de 75.41 a 54.41 GiB (-21.00 GiB de UMA), aunque el autor advierte de no activarlo en las versiones `v10.0.2`, `v10.1` y `v10.3`.

## Capacidades

- Generación de texto servida en un nodo DGX Spark con 128 GB de memoria unificada.
- Capacidades de visión: el repositorio reporta 4/4 aciertos en una prueba de OCR, caracterizada como Vision OCR.
- Decodificación especulativa EAGLE3 con un drafter específico para `zh-TW` y uso de herramientas.
- Sesgo de pureza lingüística en chino tradicional que rebaja tokens simplificados y fraseología de TI continental, con escape hatch para citas literales.
- Desactivación automática del sesgo cuando `allow_shortlist=false`, pensada para japonés, coreano, árabe y cirílico.
- Atención con ventana operativa de 16K mediante interleaving C4.
- Servidumbre multichannel: agregado de 4 flujos concurrentes (`conc_4_zh`) con degradación controlada.
- Llamadas a herramientas y servidor de escritura compatibles con lo que el autor denomina OpenClaw serving, aunque el detalle del protocolo no está disponible.

## Casos de uso

- Despliegue de un modelo MoE de aproximadamente 95B totales y 7B activos en un único nodo NVIDIA DGX Spark GB10: los binarios `sm_121a` precompilados eliminan la compilación en destino y permiten servir el modelo con 128 GB de memoria unificada sin enlazar GPUs por NVLink.
- Servicio de chat en chino tradicional: el sesgo `--zh-tw-bias -3.0` rebaja 5,203 tokens simplificados y 17 frases de TI continental, y los benchmarks propios reportan la eliminación completa de filtraciones simplificadas medidas en 152 caracteres dentro de las etiquetas think.
- Atención al cliente multilingüe en Taiwán y Asia oriental: combinación de pureza `zh-TW` con pruebas verificadas de japonés sin degradación (0 garble) y desactivación automática del shortlist para otros alfabetos.
- Procesamiento documental con OCR: la ruta de visión reporta 4/4 aciertos en una prueba propia, con prefill medido a 7,980 tok/s a 44K y 7,858 tok/s a 88K, adecuada para cargar documentos extensos de una sola pasada.
- Servicio concurrente de alto throughput: 165.90–166.97 token/s agregados con cuatro flujos `conc_4_zh`, útil para gateways que reparten peticiones cortas entre varios usuarios.
- Uso en entornos con restricciones de memoria: la bandera `BITPLANE_INPLACE=1` libera unos 21 GiB de UMA (de 75.41 a 54.41 GiB) a cambio de una ruta de cálculo alternativa documentada como segura en `v10.5.1-hybrid` y posteriores.
- Integración en pipelines de agentes con herramientas: el drafter EAGLE3 específico para tool calling acelera la generación de texto estructurado de llamadas a funciones, según el autor sin archivos de cuantización adicionales.
- Reproducibilidad y auditoría de despliegues: el repositorio publica cinco sumas SHA-256 de binarios y un archivo `SHA256SUMS.txt`, lo que facilita la verificación de artefactos en producción.

## Benchmarks y rendimiento

Los únicos datos disponibles son mediciones de inferencia del autor para la configuración DGX Spark, comparando `v10.5.1-hybrid` (Run 13), `Tier-1-zhTW` puro (Run 15) y `v10.5.1-zhtw` (Run 16).

| Metrica | v10.5.1-hybrid (Run 13) | Tier-1-zhTW (Run 15) | v10.5.1-zhtw (Run 16) | Variacion Run 16 vs Run 13 |
|---|---:|---:|---:|---:|
| Filas de escaneo `Tier-1` | 63,488 | 42,752 (-32.7 %) | 42,752 (-32.7 %) | -32.7 % |
| Caracteres simplificados en etiquetas think | 152 | 139 | 0 | 100 % eliminado |
| Simplificados visibles / escape hatch | 0 / PASS | 0 / PASS | 0 / PASS | Sin cambios |
| Purity media E2E (tok/s) | 97.17 | 96.56 | 101.27 | +4.2 % |
| `zh_prose_low_t0` mediana (pico) | 104.52 (104.71) | 109.40 (111.37) | 106.33 (147.07) | +1.7 % |
| `conc_4_zh` (agregado, 4 flujos) | 160.62 | 166.97 | 165.90 | +3.3 % |
| `Tech2Wild C1` mediana / agregado | 137.10 / 119.64 | 133.96 / 121.45 | 135.31 / 122.38 | Agregado +2.3 % |
| Prefill en frio 44K / 88K (tok/s) | 7,953 / 7,861 | 7,861 / 7,888 | 7,980 / 7,858 | Paridad |
| `MemAvailable` tras 88K | 22.36 GiB | 22.32 GiB | 23.07 GiB | +0.71 GiB |

Datos adicionales declarados para `v10.5.1-hybrid`: aumento del 28.1 % en prefill a 44K y del 27.5 % a 88K respecto a la versión anterior, `conc_4_zh` de 160.62 tok/s agregados (+13.6 %), `zh_prose_low_t0` de 104.52 (+11.6 %) y `openclaw_zh_emoji_t1` de 94.01 (+14.2 %). No hay resultados de benchmarks académicos (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- Hardware objetivo único: NVIDIA DGX Spark con chip GB10 y 128 GB de memoria unificada LPDDR5X, incluyendo el modo `sm_121a`.
- Asignación de GPU medida: 75.41 GiB en el modo estándar y 54.41 GiB con `BITPLANE_INPLACE=1`, lo que libera 21.00 GiB de UMA.
- Espacio libre observado tras prefill de 88K: 22.32–23.07 GiB de `MemAvailable` según la versión.
- Compatibilidad de plataforma: exclusiva de `aarch64` con CUDA 13.1.115; no cabe en GPU de consumo convencional (RTX, A100, H100) porque los binarios están compilados para `sm_121a` y la carga de 95B en FP8/MXFP8 excede la VRAM de esas tarjetas.
- Opciones de despliegue incluidas: ejecutables `bin/spark-cu-v10.5.1-zhtw-visfix-cjk-aarch64-sm121a-cu131` y variantes, más `scripts/launch_heretic_v10.sh` con la variable de preset `v10-crown`. No se documentan vLLM, llama.cpp, Ollama ni TGI en esta ficha.
- Rendimiento de referencia (Run 16): 101.27 tok/s E2E medios en Purity, pico de 147.07 tok/s en `zh_prose_low_t0`, 7,980 tok/s de prefill a 44K y 7,858 tok/s a 88K.

## Comparativa con modelos similares

No hay datos suficientes para comparar con modelos base alternativos. Únicamente existen los artefactos previos del mismo autor, comparables como opciones de despliegue.

| Artifacto | Plataforma | Version | Notas | Licencia |
|---|---|---|---|---|
| spark.cu v10.5.1-zhtw (este repo) | DGX Spark GB10 `sm_121a`, CUDA 13.1.115 | 8f84f48030 + PR #16 + Tier-1-zhTW + sesgo -3.0 | Recomendado; elimina fugas simplificadas y baja filas Tier-1 un 32.7 % | MIT |
| spark.cu v10.5.1-hybrid | Misma plataforma | 8f84f48030 + PR #12 + Band-0 trunk W2 | `BITPLANE_INPLACE=1` seguro; 160.62 agg tok/s | MIT |
| spark.cu v10.3-hybrid | Misma plataforma | v10.3 | `BITPLANE_INPLACE` no seguro | MIT |
| spark.cu v10.1 / v10.0.2 | Misma plataforma | v10.x | `BITPLANE_INPLACE` no seguro | MIT |
| repositorio v9.0 del mismo autor | Misma plataforma | v9.0 | Más RAM libre, menor rendimiento | MIT |

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo: la licencia MIT cubre los binarios y parches, pero el modelo base y el drafter EAGLE3 se cargan desde rutas externas con licencias no indicadas.
- No se documentan idiomas oficialmente soportados, sesgos de entrenamiento ni protocolo de evaluación independiente; todas las cifras proceden del autor del repositorio.
- Riesgo de alucinación no evaluado en la información disponible. Los benchmarks académicos están ausentes.
- El sesgo de chino tradicional `--zh-tw-bias -3.0` puntúa tokens simplificados y frases de TI continental; aunque el autor indica escape hatch para citas y desactivación automática fuera de listas cortas, el modo puede penalizar contenido legítimamente simplificado si el shortlist no está bien definido.
- `--w1-bitplane-inplace` no debe activarse en `v10.0.2`, `v10.1` ni `v10.3`: el autor lo declara inseguro y solo corregido a partir de `v10.5.1-hybrid`.
- El guard de UR impar en `sm_121a` solo se aplica con CUDA anterior a 13.4; con compiladores/controladores fuera de esa combinación el comportamiento no está garantizado.
- El repositorio no incluye `pipeline` de Hugging Face ni metadatos de idiomas, y no hay menciones de viñetas de seguridad o red teaming.
- La advertencia de la model card sobre `PR #16` implica que cualquier versión previa a `v10.5.1-zhtw` produce salidas corruptas en prompts de longitud exacta 64.
- No se reportan latencias de primer token ni consumo energético, relevantes en el formato unificado GB10.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v10-DGX-Spark
- Código y parches: https://github.com/momokokong/spark.cu
- Motor base: https://github.com/andginja/spark.cu
- Drafter EAGLE3 zh-TW: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-EAGLE3-3Tap-zhTW
- Versión v9.0: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v9-DGX-Spark
- Pesos del modelo referenciado como `MODEL_DIR`: `NemoChonk-Nano-95B-A7B-Heretic` (ruta local indicada, no se proporciona enlace directo en la información disponible)
