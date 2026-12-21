# alexwkleung/Qwen4-35B-A3B-Metal-GGUF

## Resumen

Qwen4-35B-A3B-Metal-GGUF es una redistribución cuantizada del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario alexwkleung. Se trata de un modelo de arquitectura MoE (Mixture of Experts) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones de parámetros activos por token, según indica su nombre. El paquete está pensado para ejecutarse en Apple Silicon mediante llama.cpp con soporte Metal, y está optimizado para caber en un MacBook Air de 16 GB de memoria unificada.

La aportación principal de este repositorio no es un reentrenamiento, sino una receta de cuantización y una serie de parches sobre llama.cpp. Concretamente, parte de la cuantización UD-IQ2_XXS de unsloth y aplica dos cambios: almacenar los 41 routers MoE (`ffn_gate_inp`) en BF16 en lugar de F32 (conversión sin pérdida de redondeo, ya que todo valor F32 es exactamente representable en BF16) y añadir una cabeza de salida en dos etapas que combina una cabeza Q2_K en GPU con una cabeza Q5_K en CPU para re-puntuar el top-256 de tokens.

El modelo incluye además una tabla n-gram (engram) de 20B como archivo separado obligatorio para cargar el modelo, y un proyector multimodal (mmproj) opcional para entrada de imágenes. La relevancia actual radica en que demuestra que un MoE de 35B puede ejecutarse en hardware de consumo Apple con cuantización agresiva de 2 bits manteniendo una divergencia KL moderada frente a la referencia Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; 41 routers MoE (`ffn_gate_inp`) |
| Parametros totales | 35B (según nombre del modelo); metadatos del Hub: 508.559.360 (no coherente con el nombre, probablemente recuento parcial) |
| Parametros activos | ~3B (A3B en el nombre) |
| Longitud de contexto | No disponible (se mencionan pruebas a 16k y 64k en la model card) |
| Tipos de cuantizacion | UD-IQ2_XXS (tronco), Q2_K y Q5_K (cabeza de salida), Q5_1 (tabla engram), F16 (mmproj), BF16 (routers) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos shards (`-00001-of-00002.gguf`, `-00002-of-00002.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer con arquitectura MoE de 35B parámetros totales y 3B activos. Incluye una tabla n-gram de 20B parámetros (denominada "engram") que se carga mediante el flag `--ple` de llama.cpp y que es obligatoria: el modelo no carga sin ella. El repositorio incluye esta tabla como espejo byte a byte de la versión de unsloth en cuantización Q5_1 (15,36 GB), que según la model card reduce la KL en 0,0082 (wiki) y 0,0043 (código) respecto a la tabla IQ4_NL original, a igual velocidad y memoria.

No se detalla en la información disponible el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO. La innovación técnica de esta distribución concreta es la cabeza de salida en dos etapas: una cabeza Q2_K en GPU selecciona el top-256 de tokens y una cabeza Q5_K en CPU (mapeada en memoria, con caché de 22 MiB) re-puntúa exactamente esos tokens. Según la model card, el top-20 resultante es idéntico token a token a la generación greedy del tronco original, con logprobs top-20 dentro de 2,3e-5, y aporta entre un 6 y un 7 % de velocidad de decodificación en contexto vacío (2-4 % a 16k) con ~0,17 GiB menos de memoria wired. Existe un guard (patch 0011) que re-puntúa también tokens fuera de la lista corta cuyo logit Q2_K esté a menos de 3,5 del vigésimo exacto.

## Capacidades

- Generación de texto y razonamiento en el modelo base.
- Capacidad multimodal de visión: acepta imágenes mediante el proyector `mmproj-F16.gguf` (858 MiB), con codificación de imagen en CPU mediante `--no-mmproj-offload`. La model card indica que lee correctamente imágenes, texto en ellas y proporciones de gráficas.
- Soporte de cuantización de 2 bits con calidad controlada: KL media de 0,205 (wikitext-2) y 0,131 (código llama.cpp) frente a Q8_0.
- Ejecución en Apple Silicon (Metal) con llama.cpp; el repositorio asociado incluye un build parcheado con la cabeza en dos etapas.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes o modo de razonamiento explícito.

## Casos de uso

- **Inferencia local en portátiles Apple Silicon**: el objetivo declarado es ejecutar un MoE de 35B en un MacBook Air de 16 GB. La cuantización IQ2_XXS más la tabla engram Q5_1 y la cabeza en dos etapas permiten cargar el modelo con memoria unificada limitada, algo inviable con pesos en BF16 o Q8.
- **Asistencia de código en local**: la model card reporta KL de 0,131 sobre el código fuente de llama.cpp y 93,3 % de coincidencia en el token top-1, lo que lo hace adecuado para autocompletado y explicación de código sin conexión.
- **Análisis de imágenes y gráficas en local**: con el mmproj F16 y `--no-mmproj-offload`, el codificador de imagen corre en CPU, de modo que se pueden describir capturas, leer texto en imágenes e interpretar proporciones de gráficas sin coste de memoria adicional en Metal.
- **Investigación sobre cuantización extrema**: el repositorio sirve como referencia reproducible (`make-gguf.sh build` reconstruye los archivos byte a byte) para estudiar el impacto de cuantizar routers a BF16 y de la re-puntuación en dos etapas sobre la divergencia KL.
- **Prototipado de pipelines con contexto largo**: la model card menciona pruebas a 16k y 64k de contexto; con `--ple` y la tabla engram mapeada en memoria, se pueden procesar documentos largos en hardware de consumo, aunque con mayor uso de swap.
- **Evaluación de modelos MoE en entornos sin GPU dedicada**: permite comparar el comportamiento de un MoE de 35B/3B activos frente a modelos densos de tamaño similar en un mismo portátil, usando la cabeza Q2_K/Q5_K para medir latencia y calidad.

## Benchmarks y rendimiento

La model card proporciona métricas de divergencia KL frente al tronco Q8_0 de unsloth (6 × 2048 tokens, segunda mitad de cada bloque):

| Corpus | KL media | Mediana | Mismo token top-1 |
|---|---|---|---|
| wikitext-2 | 0,205 ± 0,005 | 0,083 | 82,1 % |
| Código llama.cpp | 0,131 ± 0,006 | 0,0015 | 93,3 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta ganancias de velocidad: +1,9 % de decodificación al pasar los routers de F32 a BF16 (84 a 42 MB) en un Mac limitado por ancho de banda, y +6-7 % de decodificación en contexto vacío (+2-4 % a 16k) con la cabeza en dos etapas, sin cambios en prefill. En el M2 de 16 GB, una imagen cuesta ~9-14 s de codificación (~400 tokens de imagen) y la velocidad de decodificación no cambia.

## Requisitos de hardware

- **Memoria**: el repositorio ocupa 40,1 GB, pero el tronco IQ2_XXS, la tabla engram Q5_1 (15,36 GB) y el mmproj F16 (858 MiB) se cargan por separado. El objetivo declarado es un MacBook Air M2 de 16 GB de memoria unificada.
- **GPU recomendadas**: Apple Silicon con Metal (M1/M2/M3/M4). No se documentan requisitos para GPU NVIDIA o AMD en la información disponible.
- **Cabe en GPU de consumo**: sí, en Apple Silicon de 16 GB o más; la model card advierte que a 64k de contexto con un navegador abierto se añadieron ~0,8 GiB de swap respecto a solo texto.
- **Despliegue**: llama.cpp con soporte `qwen4exp`; el repositorio github.com/alexwkleung/qwen4-35b-a3b-metal incluye el build parcheado y los scripts `make-gguf.sh` y `serve.sh`. Con llama.cpp estándar funciona el tronco sin la cabeza en dos etapas.
- **Latencia y throughput**: no se publican valores absolutos de tokens por segundo; solo mejoras relativas (+1,9 % y +6-7 % de decodificación) y el coste de codificación de imagen (~9-14 s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Metal-GGUF (este) | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF IQ2_XXS + engram Q5_1 | Optimizado para Apple Silicon 16 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | Apache 2.0 | Pesos originales | Referencia sin cuantizar; requiere mucha más memoria |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF (incluye UD-IQ2_XXS, Q8_0) | Fuente de la cuantización usada aquí; sin los parches de cabeza en dos etapas |
| Qwen4-35B-A3B-UD-IQ2_XXS (tronco unsloth) | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF | Mismo error de cuantización (KL 0,2049 vs 0,2048 en wiki); routers en F32 |

## Limitaciones y advertencias

- **Cuantización de 2 bits**: la KL media de 0,205 en wikitext-2 implica una degradación apreciable frente a Q8_0; la coincidencia del token top-1 es del 82,1 % en texto general.
- **Dependencia de la tabla engram**: el modelo no carga sin `--ple` y la tabla Q5_1 (15,36 GB), que añade 3,6 GiB de disco respecto a la tabla IQ4_NL original.
- **Cabeza en dos etapas no exacta sin parche**: sin el patch 0010 (`LLAMA_HEAD_EXACT`), el tronco `-hq2k` usa solo la cabeza Q2_K, que no es exacta; en llama.cpp estándar debe usarse el tronco normal.
- **Distribución completa de logits aproximada**: los tokens fuera del top-256 conservan logits aproximados de la cabeza Q2_K, por lo que herramientas que leen toda la distribución (perplejidad, KL) deben usar el tronco sin la cabeza en dos etapas.
- **Visión solo probada en el build de la receta**: la carga del mmproj sin parches específicos de visión está testeada en el repositorio de la receta, no en llama.cpp estándar.
- **Memoria en contexto largo**: a 64k con navegador abierto se observó ~0,8 GiB de swap adicional en un M2 de 16 GB.
- **Idiomas y sesgos**: no disponibles en la información proporcionada.
- **Licencia**: Apache 2.0, permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alexwkleung/Qwen4-35B-A3B-Metal-GGUF
- Motor, receta y benchmarks: https://github.com/alexwkleung/qwen4-35b-a3b-metal
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de unsloth (fuente del tronco y la tabla engram): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Tabla engram Q5_1 de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/engram
