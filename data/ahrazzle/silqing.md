# ahrazzle/Silqing

## Resumen

SilInkling 1.0 (`ahrazzle/Silqing`) es un motor de inferencia bare-metal y archivo de pesos cuantizados para `thinkingmachines/Inkling-2-Mini`, un modelo de texto de tipo Mixture of Experts (MoE) con 26,39B parámetros totales (26,07B de texto) y 5,35B activos con `K=3`. Lo desarrolla Moissanite Labs / Foundation-0 y se distribuye bajo licencia Apache 2.0 heredada del modelo base.

El proyecto no es un modelo entrenado desde cero, sino una reimplementación de inferencia escrita en CUDA para GPUs Ampere (`sm_86`) con una ruta heterogénea en CPU mediante Intel AVX-512. El objetivo es ejecutar un modelo MoE de 26B en una GPU de 8 GiB de VRAM manteniendo el modelo en 6,179 GiB estáticos de memoria gráfica y transmitiendo expertos "fríos" desde la RAM del host, sin Python ni PyTorch en tiempo de ejecución.

Su relevancia reside en la combinación de cuantización por retícula (lattice quantization) a 3,125 bits por peso para los expertos `L0..19`, un núcleo recurrente de 12 capas (`L6..17`) con contracción de doble Gram-Schmidt para amortiguar oscilaciones, y una caché de expulsión `ClassLRU` que reduce los intercambios de caché un 96,22% frente a una LRU filtrada. El repositorio ocupa 12,1 GB y acumula 390 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo recurrente de 12 capas (`L6..17`) sobre 24 capas físicas; 128 expertos enrutados por capa con top-8 |
| Parametros totales | 26,39B (26,07B de texto) |
| Parametros activos | 5,35B con `K=3` |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Lattice quantization a 3,125 bpw (SoA `g=128`) para expertos `L0..19`; 4,5 bpw (`g=32`) para expertos de salida `L20..23`, 132 lineales de atención y `lm_head`; 168 tensores del núcleo recurrente en BF16 sin cuantizar |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (heredada de `thinkingmachines/Inkling-2-Mini`) |
| Formato de pesos | Archivo binario `.slqi` de 12.067.738.528 bytes (11,239 GiB); librería `custom-cuda` |

## Arquitectura y entrenamiento

El modelo base `Inkling-2-Mini` es un MoE de 24 capas físicas con 128 expertos enrutados por capa y top-8, del que se activan 5,35B parámetros con `K=3`. Una particularidad estructural es el núcleo recurrente de 12 capas (`L6..17`) que se reejecuta en bucle; para evitar la oscilación que produce la reaplicación del bucle, SilInkling aplica una contracción de doble Gram-Schmidt que ortogonaliza la actualización (`keep_leak = 1,93e-7`, `rho = 0,5600 < 0,618` para `K=4/5`). Además, se enmascara un canal atípico que alcanza 38,34 veces su RMS antes de la extrapolación del bucle.

El archivo de pesos usa un esquema "zero-overflow": en lugar de tablas dispersas de desbordamiento, la mayoría de los pesos de expertos se empaquetan en bitplanes limpios a 3,125 bpw. Los 39 kernels principales se mantienen dentro de 48 registros sin derrames a memoria local (`0 B` spill, `0` instrucciones `LDL`/`STL`). No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si se aplicó RLHF o DPO al modelo base.

## Capacidades

- Generación de texto en inglés, con pipeline `text-generation`.
- Razonamiento y matemáticas: el autor reporta evaluaciones de NLL sobre GSM8K (`K=4`), aunque sin métricas de precisión publicadas.
- Ejecución de modelos MoE de gran tamaño en hardware de consumo mediante descarga selectiva de expertos desde RAM del host.
- Inferencia heterogénea GPU + CPU: la GPU ejecuta el trabajo "caliente" y la CPU los expertos "fríos" mediante AVX-512.
- Decodificación adaptativa con número variable de expertos activos (`mean_k = 2,011` en la evaluación `WT2`).
- Caché de expertos con `ClassLRU` (puntuación exponencial, vida media de 128 pasos) y prefetch con 89,67% de recall.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Inferencia local de un MoE de 26B en un portátil con GPU de 8 GiB: el motor mantiene 6,179 GiB estáticos de VRAM y transmite expertos fríos desde la RAM del host, lo que permite ejecutar el modelo en un RTX 3080 Laptop sin recurrir a cuantizaciones agresivas adicionales.
- Servicio de generación de texto en inglés con baja latencia por usuario: a `B=1 K=3` alcanza 46,38 tok/s con 1,653 J/tok, adecuado para asistentes de texto interactivos en un único equipo.
- Procesamiento por lotes de alto rendimiento: a `B=16 K=3` rinde 144,13 tok/s con 0,514 J/tok (1,947 tok/J), lo que lo hace apto para generación masiva de texto en entornos con restricciones energéticas.
- Despliegue en entornos sin Python ni PyTorch: al ser un motor bare-metal con librería `custom-cuda`, se puede integrar en sistemas embebidos o contenedores mínimos donde no se quiere arrastrar el stack de PyTorch.
- Investigación en cuantización por retícula: el archivo `.slqi` a 3,125 bpw con paridad FP32 de `9,06e-6` en `B=1` sirve como referencia reproducible para estudiar esquemas de cuantización de expertos MoE.
- Evaluación de políticas de caché de expertos: la implementación de `ClassLRU` con 95,07% de hit rate y 96,22% de reducción de swaps frente a LRU filtrada es un banco de pruebas para técnicas de gestión de memoria en MoE.
- Prototipado de decodificación adaptativa: el modo Adaptive (`60,93 tok/s` a `B=1`) permite experimentar con selección dinámica de `K` según la carga.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del motor de inferencia sobre RTX 3080 Laptop GPU + Intel Core i9-11900H, no benchmarks de calidad del modelo (MMLU, HumanEval, etc.):

| Metrica | Resultado |
|---|---|
| Throughput `B=1 K=3` | 46,38 tok/s |
| Throughput `B=1 K=1` | 85,60 tok/s |
| Throughput `B=1` Adaptive | 60,93 tok/s |
| Throughput `B=16 K=3` | 144,13 tok/s |
| Energia `B=1 K=3` | 1,653 J/tok |
| Energia `B=16 K=3` | 0,514 J/tok (1,947 tok/J) |
| Paridad FP32 `B=1` | 9,06e-6 error máximo de logit |
| Paridad FP32 `B=16 seq_pos=0` | 2,35e-4 |
| Paridad FP32 `B=16 seq_pos=0..7` | 3,81e-5 (16/16 top-1) |
| Hit rate de cache | 95,07% |
| Reduccion de swaps vs LRU filtrada | 96,22% (720 vs 19.030) |
| Recall de prefetch | 89,67% |
| Cold stall | 31,65% |
| VRAM estatica | 6,179 GiB (0 B dinamica) |

El autor declara explícitamente que varios objetivos pre-registrados no se cumplieron: 144,13 frente a 220 tok/s a `B=16`, 85,60 frente a 100 a `B=1 K=1`, y 60,93 frente a 65 tok/s en Adaptive. Tampoco pasan la verificación en vivo `collapse_kv_1pass` (1,61e-4 frente a umbral 1e-5), el split-KV a `B=2` (1,06e-3 frente a 1e-3, con `cos_min = 0,99999994`), el NLL de GSM8K a `K=4` (1,3874 frente a 1,2832 de la línea base Form A) ni la deriva adaptativa `WT2` (+0,7237 con `mean_k = 2,011`).

## Requisitos de hardware

- VRAM: 6,179 GiB estáticos, con 0 B de asignación dinámica; el archivo de pesos ocupa 11,239 GiB en disco y los expertos fríos se transmiten desde la RAM del host.
- GPU objetivo: NVIDIA Ampere `sm_86`; el autor lo valida en un RTX 3080 Laptop GPU de 8 GiB.
- CPU: ruta AVX-512; el autor usa un Intel Core i9-11900H.
- Cabe en GPU de consumo: sí, en un RTX 3080 Laptop de 8 GiB; no se documentan pruebas en RTX 4090, A100 ni H100.
- Despliegue: motor bare-metal propio (`custom-cuda`, repositorio `Moissanite-Labs/silqing`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 46,38 tok/s a `B=1 K=3`, 144,13 tok/s a `B=16 K=3`, 31,65% de cold stall.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| SilInkling 1.0 (`ahrazzle/Silqing`) | 26,39B | 5,35B (`K=3`) | No disponible | Apache 2.0 | Motor bare-metal CUDA `sm_86` + AVX-512, 6,179 GiB VRAM |
| `thinkingmachines/Inkling-2-Mini` | 26,39B | 5,35B (`K=3`) | No disponible | Apache 2.0 | Modelo base original; formato y requisitos de ejecución no disponibles |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se dispone de información sobre modelos comparables |

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no hay soporte multilingüe documentado.
- No es un modelo multimodal: el autor indica explícitamente que no sirve para entrada multimodal ni para entrenamiento.
- La longitud de contexto no está documentada, lo que impide planificar cargas con ventanas largas.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K accuracy), por lo que no hay evidencia de fiabilidad factual.
- Varias verificaciones en vivo fallan los umbrales pre-registrados: `collapse_kv_1pass`, split-KV a `B=2`, NLL de GSM8K a `K=4` y deriva adaptativa `WT2`; deben considerarse funciones no aptas para producción sin revisión.
- Los objetivos de rendimiento a `B=16`, `B=1 K=1` y Adaptive no se alcanzaron.
- Dependencia de hardware concreto: requiere GPU Ampere `sm_86` y CPU con AVX-512; no hay ruta para otras arquitecturas.
- La licencia Apache 2.0 se hereda del modelo base; conviene verificar el archivo `LICENSE` del repositorio `thinkingmachines/Inkling-2-Mini` antes de uso comercial.
- El repositorio tiene 390 descargas y 1 like, con validación limitada a un único equipo (RTX 3080 Laptop + i9-11900H).
- El motor no usa Python ni PyTorch, lo que limita la integración con ecosistemas estándar de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/Silqing
- Version anterior: https://huggingface.co/ahrazzle/SilInkling-1.0
- Coleccion Best in Class (Custom Stack): https://huggingface.co/collections/ahrazzle/best-in-class-custom-stack-6b09fd348ec8b911eb469008
- GitHub del motor: https://github.com/Moissanite-Labs/silqing
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/LICENSE
- Autor: https://huggingface.co/ahrazzle
