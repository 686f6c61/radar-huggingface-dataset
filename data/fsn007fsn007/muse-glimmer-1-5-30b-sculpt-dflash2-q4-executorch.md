# fsn007fsn007/Muse-Glimmer-1.5-30B-Sculpt-dflash2-q4-ExecuTorch

## Resumen

Muse-Glimmer-1.5-30B-Sculpt-dflash2-q4-ExecuTorch es una exportación a ExecuTorch con backend CUDA del modelo base Muse-Glimmer-1.5-30B (Meta), en cuantización INT4 con caché KV q4_gs32_zpf16 y decodificación especulativa dflash-2. La modifica el usuario fsn007fsn007 respecto a la receta publicada original: sustituye la atención de prefill en las 13 capas de atención global por SculptAttention, una atención dispersa (sparse attention) propia. El resto del grafo (decode, pasos de verificación dflash, capas de ventana deslizante y modelo borrador) permanece sin cambios.

El objetivo declarado es reducir el tiempo hasta el primer token (TTFT) en contextos muy largos (hasta 1.048.576 tokens) sobre una única GPU de consumo, manteniendo el resto de la inferencia intacta. El autor reporta aceleraciones de 1,08x a 1,93x en una RTX 4090 (24 GB) entre 32K y 260K tokens, y de 2,43x a 3,51x en una H100 (80 GB) entre 520K y ~1M tokens. No está afiliado ni respaldado por Meta.

Es relevante para desarrolladores que despliegan modelos de 30B con ventanas de contexto de un millón de tokens en hardware limitado y quieren evaluar el compromiso entre velocidad de prefill y calidad de recuperación en tareas de aguja en pajar (needle-in-a-haystack) difíciles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención global (13 capas) + capas de ventana deslizante; prefill con SculptAttention dispersa; decodificación especulativa dflash-2 |
| Parametros totales | 30B (según nombre del modelo base; no se detalla desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (max-seq-len); en ejemplo de uso se arranca con 270.000 |
| Tipos de cuantizacion | INT4 con caché KV q4_gs32_zpf16 (grupo 32, zero-point fp16); activaciones en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | ExecuTorch: `model.pte` (93.538.272 bytes) y `aoti_cuda_blob.ptd` (16.130.275.456 bytes) |
| Tamano del repositorio | 16,3 GB |
| Backend | CUDA (ExecuTorch), compilado con receta PTX-fallback `TORCH_CUDA_ARCH_LIST=8.0` |
| Versión de runtime | muse-inference 0.1.0rc6 |
| Secuencias KV máximas | 16 |
| Forward sizes | 1, 2, 4, 8, 16, 32 |
| Max step tokens | 4096 |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer de 30B parámetros con un patrón híbrido de atención: 13 capas de atención global y el resto (39 capas según el log de exportación, "global layers swapped: 13; kept: 39") con atención de ventana deslizante. La exportación usa backend CUDA de ExecuTorch con caché KV fuera de grafo (`--use-offgraph-kv-cache`), layout por secuencia, dtype q4_gs32_zpf16 y activaciones en bfloat16.

La innovación de esta variante es SculptAttention aplicada únicamente al prefill de las 13 capas globales: selección dispersa por pasos de 512 filas de prompt, sin enlazado n-gram y sin cola densa exacta de las últimas 2048 filas (diferencias explícitas frente al método publicado). El decode, los pasos de verificación dflash-2 y las capas de ventana deslizante no se modifican. La decodificación especulativa usa un borrador dflash-2 con `--dflash-n-draft 15` y hasta 4 propietarios de borrador. No se aportan datos de entrenamiento del modelo base (tokens, composición, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto autoregresiva en contextos de hasta 1.048.576 tokens.
- Recuperación de información en contexto largo (needle-in-a-haystack): 100/100 en aguja única entre 32K y 1M según el autor.
- Modo de decodificación especulativa con borrador dflash-2 (hasta 15 tokens de borrador).
- Prefill acelerado con atención dispersa SculptAttention en capas globales.
- Ejecución en una sola GPU con caché KV cuantizada en INT4.
- Capacidad multimodal: no (solo texto; no se construyó ruta de visión).
- Tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes / multi-step reasoning: no disponible (no se documenta).
- Capacidades multilingües: no disponible.

## Casos de uso

- Análisis de documentos extensos (contratos, expedientes, bases de código): el modelo admite prompts de hasta ~1M tokens con caché KV INT4, lo que permite cargar documentos completos sin troceado y hacer preguntas de recuperación sobre ellos.
- Recuperación de aguja única en corpus masivos: el autor reporta 100/100 en aguja única entre 32K y 1M, adecuado para localizar un dato concreto en un archivo enorme.
- Despliegue en estación de trabajo con RTX 4090 (24 GB): con contexto de 260K el pico de memoria es de 23,1 GB, lo que cabe en una GPU de consumo de gama alta y evita infraestructura de centro de datos.
- Servicio de inferencia de un solo usuario con baja concurrencia: el export está pensado para una GPU y una petición a la vez (`--concurrency 1`), útil para asistentes locales o entornos de desarrollo.
- Evaluación de métodos de atención dispersa: el repositorio incluye parche, receta de compilación y resultados, por lo que sirve como banco de pruebas reproducible para comparar SculptAttention frente a atención densa.
- Generación de texto con decodificación especulativa: el borrador dflash-2 aporta 98-116 tokens/s de decode en las pruebas del autor, útil en tareas de generación larga donde el TTFT no es el único cuello de botella.
- Prototipado de pipelines de contexto largo en H100: con 520K-1M tokens el TTFT baja de 761,6 s a 216,7 s (3,51x), lo que hace viable iterar sobre prompts de un millón de tokens en laboratorio.

## Benchmarks y rendimiento

TTFT con dflash-2, RTX 4090 (24 GB), caché de prefijo desactivada, greedy, 2 repeticiones (export publicado frente a este export):

| Prompt tokens | Export publicado | Este export | Aceleración |
|---|---|---|---|
| 32.612 | 6,28 s | 5,84 s | 1,08x |
| 65.168 | 14,15 s | 11,95 s | 1,18x |
| 129.261 | 34,67 s | 24,32 s | 1,43x |
| ~260.000 | 99,04 s | 51,24 s | 1,93x |

Contextos largos en una H100 80 GB (una ejecución cronometrada tras calentamiento completo, arranque en frío excluido):

| Prompt tokens | Export publicado + dflash-2 | + Sculpt (por defecto) | Aceleración |
|---|---|---|---|
| 520.906 | 216,46 s | 89,18 s | 2,43x |
| ~1.033.600 | 761,6 s | 216,7 s | 3,51x |

Memoria GPU pico con Sculpt: 24,8 GB a 512K y 28,7 GB a 1M (export publicado: 24,0 / 28,0 GB). A 260K, 23,1 GB. Decode con borrador: 98-116 tokens/s, dependiente del texto generado y no atribuible a Sculpt.

Calidad: en aguja única, SculptAttention iguala al export publicado (100/100 entre 32K y 1M). En casos difíciles (claves distractoras, agujas multi-valor y multi-consulta) la calidad baja a 71-94/100 en el ajuste por defecto, con media de 90,1/100 sobre 36 casos entre 32K y 1M; con el ajuste más denso (x=0,20) alcanza 99,3/100 con menor aceleración. A 512K se respondieron 3 de 4 casos de aguja (el export publicado, 4 de 4), fallando uno de clave distractora.

## Requisitos de hardware

- VRAM estimada: 23,1 GB a 260K tokens; 24,8 GB a 512K; 28,7 GB a 1M (pico medido con Sculpt). El blob CUDA pesa 16,13 GB.
- GPU probadas por el autor: RTX 4090 (24 GB) y H100 (80 GB).
- Cabe en GPU de consumo: sí, en RTX 4090 para contextos de hasta ~260K; a 512K y 1M supera los 24 GB y requiere GPU de mayor memoria (H100 80 GB o similar).
- Compilación: el export se compiló con receta PTX-fallback (`TORCH_CUDA_ARCH_LIST=8.0`), por lo que compila JIT en el primer arranque en RTX 4090.
- Despliegue: runtime `muse-inference` 0.1.0rc6 (`muse-inference serve --model sculpt_q4/model.pte --port 8765 --context 270000 --prefix-cache-entries 0 --concurrency 1 --dflash --dflash-n-draft 15`). No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Concurrencia: una GPU, una petición a la vez.
- Latencia y throughput: TTFT de 5,84 s a 32K y 51,24 s a 260K en RTX 4090; 89,18 s a 520K y 216,7 s a ~1M en H100. Decode de 98-116 tokens/s con borrador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Sculpt-dflash2-q4-ExecuTorch (este) | 30B | 1.048.576 | Apache-2.0 | ExecuTorch CUDA (INT4, KV q4) | Prefill disperso SculptAttention; 1,08x-3,51x TTFT |
| Export publicado de Muse-Glimmer-1.5-30B INT4 + dflash-2 | 30B | 1.048.576 | Apache-2.0 | ExecuTorch CUDA (INT4, KV q4) | Referencia del autor; atención densa en prefill |
| Muse-Glimmer-1.5-30B (modelo base) | 30B | no disponible | Apache-2.0 | pesos del modelo base | Sin cuantizar ni exportar a ExecuTorch |

No se dispone de datos de benchmarks frente a otros modelos de 30B de la misma categoría (por ejemplo, familias Llama, Qwen o Mistral) en la información proporcionada.

## Limitaciones y advertencias

- La calidad no es sin pérdidas en el ajuste por defecto: en experimentos emparejados en bf16, Sculpt perdió recuperación en prompts multi-aguja difíciles (diferencia emparejada -0,27 a 65K y -0,11 a 130K). En este export q4 + dflash-2 el conjunto de calidad es muy pequeño (n=4 fáciles / 6 difíciles por celda) y los resultados son no concluyentes por celda, con la misma dirección (0,90 frente a 1,00 a 65K; 0,89 frente a 1,00 a 130K).
- La calidad a 260K no se midió: la cifra de 1,93x es solo de velocidad.
- La tasa de aceptación de dflash-2 no se midió (el runtime CUDA no tiene contador).
- Diferencias frente al método SculptAttention publicado: sin enlazado n-gram, sin cola densa exacta de las últimas 2048 filas de prompt y selección por pasos de 512 filas de prefill.
- Solo texto: no se construyó ruta de visión.
- Una GPU y una petición a la vez; no apto para servicio multiusuario sin réplicas.
- A 512K y 1M el pico de memoria (24,8 / 28,7 GB) supera los 24 GB de una RTX 4090.
- La caché de prefijo está desactivada en el ejemplo de uso (`--prefix-cache-entries 0`).
- Sesgos conocidos del modelo base: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; la caída de calidad en recuperación multi-aguja aumenta el riesgo de respuestas incorrectas en preguntas que requieren combinar varias referencias del contexto.
- Licencia Apache-2.0 permite uso comercial, pero el export usa ExecuTorch (BSD-3-Clause) y el borrador dflash-2 distribuido con el modelo; el código de integración es Apache-2.0 con NOTICE en el repositorio.
- No afiliado ni respaldado por Meta Platforms, Inc.

## Enlaces

- Hugging Face: https://huggingface.co/fsn007fsn007/Muse-Glimmer-1.5-30B-Sculpt-dflash2-q4-ExecuTorch
- Repositorio de código, parche y receta de compilación: https://github.com/fsn007fsn007/sculptattention-executorch
- Método y paper de SculptAttention: https://github.com/fsn007fsn007/sculptattention
- DOI del paper: https://doi.org/10.5281/zenodo.24794081
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card; sin URL directa en la información disponible)
