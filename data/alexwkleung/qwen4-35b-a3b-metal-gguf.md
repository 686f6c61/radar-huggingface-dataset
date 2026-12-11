# alexwkleung/Qwen4-35B-A3B-Metal-GGUF

## Resumen

Qwen4-35B-A3B-Metal-GGUF es una cuantización GGUF de 2 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario alexwkleung con el objetivo explícito de ejecutarlo en un Apple MacBook Air M2 con solo 16 GB de memoria unificada. Parte del archivo UD-IQ2_XXS de unsloth y aplica una única modificación de almacenamiento: los 41 routers MoE (`ffn_gate_inp`) se guardan en BF16 en lugar de F32, conversión que es bit-idéntica porque todo valor F32 original es exactamente representable en BF16. El resto de bytes son los de unsloth.

El repo incluye además una receta de llama.cpp parcheado (repositorio qwen4-35b-a3b-metal) con una cabeza de salida en dos etapas: una cabeza Q2_K en GPU que selecciona los 256 tokens más probables y una cabeza Q5_K en CPU que re-puntúa exactamente esos tokens, manteniendo la generación greedy idéntica token a token. También se distribuye como espejo byte a byte la tabla n-gram de 20B parámetros de Qwen4 en Q5_1 (15,36 GB), necesaria para cargar el modelo mediante `--ple`.

El modelo es relevante porque demuestra que un MoE de 35B parámetros totales y 3B activos puede ejecutarse en hardware de consumo con memoria unificada limitada, a costa de una pérdida de calidad cuantificable (KL media de 0,205 en wikitext-2 frente al Q8_0 de unsloth) y con velocidades de decodificación de 25 t/s en un M2 base. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con tabla n-gram externa (engram) |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); el campo safetensors del repo indica 508.559.360, correspondiente a artefactos parciales |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 64k configurado en la receta de servicio (`serve.sh`) |
| Tipos de cuantizacion | IQ2_XXS (tronco), routers en BF16, cabeza Q2_K + Q5_K en dos etapas, tabla n-gram en Q5_1 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), compatible con Metal en Apple Silicon |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos de 35B parámetros totales y 3B activos por token, con 41 routers MoE en las capas feed-forward (`ffn_gate_inp`). Incorpora una tabla n-gram de 20B parámetros (engram) que se carga como archivo separado mediante `--ple`; sin ella el modelo no arranca, ya que la cabecera del tronco referencia un segundo shard que no se distribuye. La cabeza de salida tiene un vocabulario de 248k tokens y dimensión 2048.

Esta publicación no entrena el modelo: cuantiza los pesos de unsloth (UD-IQ2_XXS) y aplica cambios de almacenamiento y de motor. La innovación principal es la cabeza de salida en dos etapas: la cabeza Q2_K (159 MiB) elige los 256 tokens más probables y la Q5_K (333 MiB, bytes intactos de unsloth) re-puntúa esos tokens en CPU desde un archivo mapeado en memoria con una caché de 22 MiB. Un guard (patch 0011) re-puntúa también cualquier token fuera de la lista corta cuyo logit Q2_K quede a menos de 3,5 del vigésimo exacto, garantizando el top-20 exacto por construcción. Los routers en BF16 reducen su tamaño de 84 a 42 MB, lo que aporta un +1,9% de decodificación en máquinas limitadas por ancho de banda. La tabla n-gram en Q5_1 en lugar de IQ4_NL mejora la KL en 0,0082 (wiki) y 0,0043 (código) al mismo coste de velocidad y memoria.

## Capacidades

- Generación de texto y razonamiento general heredados del modelo base Qwen4-35B-A3B.
- Generación de código, con métricas de calidad medidas sobre el código fuente de llama.cpp.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Modo thinking: no disponible.
- Visión y audio: no disponible.
- Ejecución en Apple Silicon con Metal mediante llama.cpp.

## Casos de uso

- Inferencia local en portátiles Apple Silicon de 16 GB: el modelo está diseñado y medido para un MacBook Air M2 base, permitiendo ejecutar un MoE de 35B en memoria unificada sin GPU dedicada.
- Prototipado y evaluación de modelos grandes en estación de trabajo: útil para probar cargas de trabajo de 35B antes de desplegar en infraestructura mayor, con la calidad de 2 bits documentada.
- Generación de código asistida en local: la KL medida sobre código fuente (0,131, con 93,3% de coincidencia en el token superior) indica que la cuantización preserva razonablemente la distribución en dominios técnicos.
- Servicio de chat con contexto largo: la receta configura 64k de contexto con KV en q4_0, adecuado para conversaciones multi-turno o análisis de documentos extensos en local.
- Investigación sobre cuantización y decodificación especulativa: el repo documenta recetas reproducibles byte a byte y comparativas A/B intercaladas, útil para estudiar el impacto de cabezas de salida jerárquicas.
- Despliegue de bajo consumo en entornos sin GPU: con 25 t/s de decodificación y 246 t/s de prefill en M2, sirve para tareas interactivas no críticas en latencia.
- Evaluación comparativa de cuantizaciones: la tabla de KL frente a Q8_0 permite estudiar el compromiso calidad/memoria de esquemas de 2 bits.

## Benchmarks y rendimiento

Calidad (KL media frente al tronco Q8_0 de unsloth, misma tabla Q5_1, 6 × 2048 tokens, segunda mitad puntuada, 2026-12-06):

| Corpus | KL media | Mediana | Mismo token superior |
|---|---|---|---|
| wikitext-2 | 0,205 ± 0,005 | 0,083 | 82,1% |
| código de llama.cpp | 0,131 ± 0,006 | 0,0015 | 93,3% |

Velocidad en MacBook Air M2 base de 16 GB (A/B intercalado tras reinicio, 2026-12-06):

| Configuración | Decode | Prefill (pp1024) | Decode a 16k | Prefill a 16k |
|---|---|---|---|---|
| llama.cpp estándar + archivo de unsloth | 23,3–23,4 t/s | 227–235 t/s | 22,6–22,7 t/s | 187–191 t/s |
| Build parcheado + este archivo | 25,0–25,1 t/s (+7%) | 246 t/s (+7%) | 24,0–24,2 t/s (+6%) | 208 t/s (+10%) |

La cabeza en dos etapas aporta +6–7% de decodificación con contexto vacío y +2–4% a 16k, con prefill sin cambios y unos 0,17 GiB menos de memoria cableada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el modelo está pensado para 16 GB de memoria unificada en Apple Silicon; el repo ocupa 39,2 GB en disco, incluyendo la tabla n-gram de 15,36 GB.
- GPU recomendadas: Apple Silicon con Metal (medido en M2 base). No hay datos para A100, H100 ni RTX 4090 en la información disponible.
- Cabe en GPU de consumo: sí, en Apple Silicon de 16 GB; no hay datos para GPUs discretas de consumo.
- Despliegue: llama.cpp con soporte `qwen4exp`; el build parcheado del repo añade la cabeza en dos etapas y las velocidades indicadas. El llama.cpp estándar ejecuta el archivo correctamente a velocidad estándar.
- Latencia y throughput: 25 t/s de decodificación y 246 t/s de prefill en M2 base con el build parcheado; la cabeza en dos etapas añade ~0,1 ms por token no medible de extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Metal-GGUF (esta ficha) | 35B totales / 3B activos | 64k configurado | IQ2_XXS + routers BF16 + cabeza doble | Apache 2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | UD-IQ2_XXS y otras | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 y otras | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de benchmarks estándar para comparar cualitativamente con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 2 bits introduce error medible: KL media de 0,205 en wikitext-2 y 82,1% de coincidencia en el token superior frente al Q8_0.
- El tronco `-hq2k` sin el parche 0010 ejecuta solo la cabeza Q2_K, que no es exacta; en llama.cpp estándar debe usarse el tronco simple.
- Las herramientas que leen la distribución completa (perplejidad, KL) deben usar el tronco simple, ya que los tokens fuera del top-20 conservan logits aproximados de la cabeza Q2_K.
- El modelo no carga sin la tabla n-gram externa (`--ple`); la cabecera referencia un shard que no se distribuye.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no documentado específicamente para esta cuantización; aplican los riesgos del modelo base.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0, que permite uso comercial con las obligaciones habituales de atribución y aviso.
- Las ganancias de velocidad son modestas y dependen de estar limitado por ancho de banda; en máquinas no limitadas por ancho de banda el archivo original de unsloth es equivalente.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/alexwkleung/Qwen4-35B-A3B-Metal-GGUF
- Repositorio de motor y receta: https://github.com/alexwkleung/qwen4-35b-a3b-metal
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Tabla n-gram de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/engram
