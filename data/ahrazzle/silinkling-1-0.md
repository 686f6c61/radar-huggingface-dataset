# ahrazzle/SilInkling-1.0

## Resumen

SilInkling-1.0 es un archivo de pesos y motor de inferencia de bajos recursos desarrollado por ahrazzle (Moissanite Labs / Foundation-0) a partir del modelo base thinkingmachines/Inkling-2-Mini. No es un modelo entrenado desde cero, sino una release cuantizada y empaquetada en formato propietario `.slqi` (12,07 GB, 11,239 GiB) que permite ejecutar un modelo MoE de 26,39B parámetros totales con solo 6,179 GiB de VRAM estática, sin asignación dinámica y sin Python ni PyTorch, mediante un motor escrito en CUDA `sm_86` con ruta CPU Intel AVX-512.

El modelo base es un transformer MoE con 24 capas físicas, un núcleo recurrente de 12 capas (L6..17) y 128 expertos enrutados por capa con top-8. La cuantización emplea "lattice quantization" A16 con extended Hamming y block Hadamard: 3,125 bits por peso (bpw) en los expertos L0..19, 4,5 bpw en los expertos de salida L20..23 y en las 132 lineales de atención y `lm_head`, y 168 tensores del núcleo recurrente sin cuantizar en BF16.

Su relevancia radica en la eficiencia extrema: alcanza 46,38 tok/s a B=1 K=3 y 144,13 tok/s a B=16 K=3 en una RTX 3080 Laptop de 8 GiB con un Intel Core i9-11900H, con una paridad FP32 de 9,06e-6 en logits a B=1. Está orientado exclusivamente a inferencia de texto en inglés, no a entrenamiento ni a entrada multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo recurrente de 12 capas (L6..17), 24 capas físicas, 128 expertos enrutados por capa top-8 |
| Parametros totales | 26,39B (26,07B de texto) |
| Parametros activos | 5,35B con K=3 |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Lattice quantization A16: 3,125 bpw (expertos L0..19), 4,5 bpw (expertos L20..23, 132 lineales de atención, `lm_head`), BF16 sin cuantizar (168 tensores del núcleo recurrente) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (heredada de Inkling-2-Mini) |
| Formato de pesos | `.slqi` (archivo binario propietario, 12,07 GB / 11,239 GiB) |

## Arquitectura y entrenamiento

El modelo base, thinkingmachines/Inkling-2-Mini, es un transformer MoE con 24 capas físicas y un núcleo recurrente de 12 capas (L6..17) que se ejecuta en bucle; 128 expertos enrutados por capa con top-8. SilInkling-1.0 no entrena pesos nuevos: reempaqueta los pesos del modelo base en un formato `.slqi` de "zero-overflow" con planos de bits limpios a 3,125 bpw para los expertos L0..19, 4,5 bpw para los expertos de salida L20..23, las 132 lineales de atención y el `lm_head`, y mantiene 168 tensores del núcleo recurrente en BF16 sin cuantizar. El archivo resultante ocupa 12.067.738.528 bytes (11,239 GiB).

El motor de inferencia es heterogéneo: la GPU (CUDA `sm_86`, Ampere) ejecuta el trabajo "caliente" y la CPU (Intel AVX-512) ejecuta los expertos "fríos" en streaming desde RAM de host. Incluye una caché ClassLRU con puntuación exponencial y semivida de 128 pasos, doble contracción de Gram-Schmidt para estabilizar el bucle recurrente (evitando oscilaciones), un "outlier guard" que enmascara un canal que alcanza 38,34 veces su RMS antes de la extrapolación del bucle, y 39 kernels principales que se mantienen en 48 registros sin spills a memoria local. El estado de VRAM es fijo: 6,179 GiB estáticos y 0 B de asignación dinámica.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`).
- Razonamiento y matemáticas mediante el núcleo recurrente de 12 capas ejecutado en bucle.
- Enrutamiento MoE con top-8 sobre 128 expertos por capa y K configurable (K=1, K=3, K=4/5).
- Decodificación adaptativa (Adaptive decoding) con 60,93 tok/s a B=1.
- Inferencia en lote (B=1, B=2, B=16) con paridad FP32 verificada.
- Ejecución sin Python ni PyTorch (motor bare-metal CUDA + AVX-512).
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio según la información disponible.

## Casos de uso

- Inferencia local en portátil con GPU de 8 GiB: el modelo cabe en 6,179 GiB de VRAM estática y ejecuta un MoE de 26,39B parámetros en una RTX 3080 Laptop, algo inviable con cuantizaciones convencionales de ese tamaño.
- Servicio de generación de texto en inglés con throughput moderado: a B=16 K=3 alcanza 144,13 tok/s con 0,514 J/tok, adecuado para cargas de batch offline en una sola GPU consumer.
- Evaluación de cuantización lattice A16: el archivo `.slqi` y el motor permiten reproducir la paridad FP32 (9,06e-6 a B=1) y comparar contra otras cuantizaciones del mismo modelo base.
- Despliegue en entornos sin Python/PyTorch: el motor bare-metal CUDA + AVX-512 evita la pila de dependencias de Python, útil en sistemas embebidos o entornos restringidos.
- Investigación sobre caché de expertos MoE: la ClassLRU con semivida de 128 pasos y el prefetch (89,67% de recall, 31,65% de cold stall) sirven como referencia para estudiar políticas de eviction en MoE con expertos en RAM de host.
- Benchmarking de eficiencia energética: las métricas de 1,653 J/tok (B=1 K=3) y 0,514 J/tok (B=16 K=3) permiten comparar coste energético por token frente a otras implementaciones.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Throughput B=1 K=3 | 46,38 tok/s (1,653 J/tok) |
| Throughput B=1 K=1 | 85,60 tok/s |
| Throughput B=1 Adaptive | 60,93 tok/s (2,02x V1) |
| Throughput B=16 K=3 | 144,13 tok/s (0,514 J/tok, 1,947 tok/J) |
| Paridad FP32 (max logit error) | 9,06e-6 (B=1); 2,35e-4 (B=16 seq_pos=0); 3,81e-5 (B=16 seq_pos=0..7, 16/16 top-1) |
| Reduccion de swaps de cache | 96,22% vs LRU filtrado (720 vs 19.030); 97,00% vs LRU 1-hit (23.972) |
| Hit rate de cache | 95,07% |
| Recall de prefetch | 89,67% |
| Cold stall | 31,65% (<= 35%) |
| VRAM estatica | 6,179 GiB (0 B dinamica) |
| Kernels | 39 principales / 135 bench / 135 compartidos, <= 48 registros, 0 B spill, 0 LDL/STL |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible; la model card menciona un NLL de GSM8K para K=4 (1,3874 frente a 1,2832 de la línea base Form A) como verificación fallida, no como resultado de benchmark.

## Requisitos de hardware

- VRAM estimada: 6,179 GiB estáticos en GPU (0 B de asignación dinámica); el resto de expertos se transmite desde RAM de host.
- GPU verificada: NVIDIA RTX 3080 Laptop GPU (8 GiB, Ampere, `sm_86`).
- GPU recomendadas: cualquier Ampere `sm_86` con al menos 8 GiB; no se especifican otras arquitecturas.
- CPU: Intel Core i9-11900H con AVX-512 (ruta CPU requerida para expertos fríos).
- Cabe en GPU consumer: sí, en RTX 3080 Laptop de 8 GiB; no se confirma compatibilidad con otras consumer.
- Opciones de despliegue: motor bare-metal CUDA `sm_86` + AVX-512 del repositorio Moissanite-Labs/qing; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 46,38 tok/s (B=1 K=3), 85,60 tok/s (B=1 K=1), 60,93 tok/s (B=1 Adaptive), 144,13 tok/s (B=16 K=3); 1,653 J/tok (B=1 K=3) y 0,514 J/tok (B=16 K=3).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SilInkling-1.0 | 26,39B totales / 5,35B activos (K=3) | No disponible | 46,38 tok/s B=1 K=3; 144,13 tok/s B=16 K=3 en RTX 3080 Laptop | Apache 2.0 | Hugging Face (447 descargas) |
| thinkingmachines/Inkling-2-Mini | 26,39B totales / 5,35B activos | No disponible | No disponible | Apache 2.0 | Hugging Face (modelo base) |
| ahrazzle/Inkling-2-Mini-A16-BlockH4-CUDA-sm86-AVX512-v1-mlabs | 26,39B totales (versión previa) | No disponible | Referencia V1: 2,17x inferior en B=1 K=3 | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el campo `language` declara únicamente `en`.
- No soporta entrenamiento ni entrada multimodal.
- Varios objetivos pre-registrados no se alcanzaron: 144,13 frente a 220 tok/s a B=16, 85,60 frente a 100 tok/s a B=1 K=1 y 60,93 frente a 65 tok/s en decodificación adaptativa.
- Verificaciones fallidas en la propia model card: `collapse_kv_1pass` A/B (1,61e-4 frente a umbral 1e-5), split-KV B=2 seq_pos=0..259 (1,06e-3 frente a 1e-3) y NLL de GSM8K K=4 (1,3874 frente a 1,2832 de la línea base Form A).
- Dependencia de hardware específico: CUDA `sm_86` (Ampere) y CPU con AVX-512; no se documenta soporte para otras GPU ni para ARM.
- Licencia Apache 2.0 heredada de Inkling-2-Mini; el uso comercial está permitido, pero conviene verificar la licencia del modelo base.
- Riesgo de alucinación no evaluado en la información disponible; no se publican benchmarks de calidad (MMLU, HumanEval).
- La longitud de contexto no está documentada, lo que impide planificar cargas de contexto largo.
- El formato `.slqi` es propietario y requiere el motor Moissanite-Labs/qing; no es compatible con safetensors, GGUF ni otras herramientas estándar.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SilInkling-1.0
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Versión previa: https://huggingface.co/ahrazzle/Inkling-2-Mini-A16-BlockH4-CUDA-sm86-AVX512-v1-mlabs
- Colección "Best in Class (Custom Stack)": https://huggingface.co/collections/ahrazzle/best-in-class-custom-stack-6b09fd348ec8b911eb469008
- Repositorio del motor: https://github.com/Moissanite-Labs/qing
- Licencia: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/LICENSE
