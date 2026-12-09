# guibibeau/Inkling-2-Mini-Systems-v8

## Resumen

Inkling-2-Mini-Systems-v8 es un checkpoint post-entrenado del modelo base Inkling-2-Mini, publicado por el usuario guibibeau en Hugging Face. Se trata de un ajuste fino orientado a tareas de ingenieria de software, seguridad defensiva y generacion de kernels para GPU Blackwell (arquitectura SM120), construido sobre un modelo de aproximadamente 26.400 millones de parametros con licencia Apache 2.0. El checkpoint conserva intactos los pesos del modelo base y aplica adaptadores LoRA en BF16 sobre las capas de atencion, sin re-cuantizar los expertos MoE ni los controladores de bucle del modelo original.

La relevancia de esta version radica en su enfoque practico: mejora las capacidades del modelo base en la generacion de kernels CUDA/Triton que superan a PyTorch TF32 en velocidad, en la resolucion de tareas de ingenieria de software (SWE) y en parcheo defensivo de codigo, manteniendo la compatibilidad total con los perfiles de despliegue del modelo base (SGLang con perfiles 256k-x8 o 512k-x4). El entrenamiento se realizo en una unica GPU NVIDIA RTX PRO 6000 Blackwell de 98 GB de VRAM.

El modelo se distribuye en formato safetensors con un tamano de repositorio de 20,2 GB, e incluye cuantizaciones NVFP4, MXFP8 y BF16. Los datos de benchmarks publicados son evaluaciones de semilla unica, por lo que deben interpretarse con cautela, especialmente en subconjuntos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y controladores de bucle (loop controllers), segun se deduce de la model card |
| Parametros totales | 26.388.646.440 (aproximadamente 26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los perfiles SGLang del modelo base soportan 256k-x8 y 512k-x4, pero no se confirma el contexto exacto de este checkpoint) |
| Tipos de cuantizacion | NVFP4, MXFP8, BF16, 8-bit (modelopt) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye mtp.safetensors con DSpark) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura transformer con mezcla de expertos (MoE) y controladores de bucle, con pesos en formatos NVFP4, MXFP8 y BF16. El checkpoint Systems-v8 preserva esta arquitectura sin modificaciones: el ajuste se realiza unicamente mediante adaptadores rsLoRA (r=128, alpha=16.0) y LoRA+ (8x) en BF16 sobre las capas de atencion, sin tocar ni re-cuantizar los expertos MoE ni los controladores de bucle. Esto garantiza que el modelo resultante sea 100% compatible con los perfiles de despliegue del modelo base.

El entrenamiento combina dos iteraciones de RL online en una sola GPU, con los algoritmos DAPO, CISPO, IcePop y Selective KL-Cov, usando cache estatico de politica de referencia (disable_adapter()), credito multi-turno GiGPO para reparacion, verificadores de ejecucion (KBench-Guard, DefCyber-DualGate, CleanFilter-v2) y 300 ejemplos de replay NLL de razonamiento general. El alcance del entrenamiento se limita a tareas de parcheo defensivo de codigo y generacion de kernels GPU, partiendo de pesos con seguridad intacta.

## Capacidades

- Generacion de kernels CUDA y Triton optimizados para GPU Blackwell SM120.
- Ingenieria de software: resolucion de tareas de codigo en Python, C++20 y Node.
- Seguridad defensiva: parcheo de codigo vulnerable y tareas de ciberseguridad defensiva.
- Razonamiento general y matematicas (evaluado en AIME 2025).
- Generacion de codigo competitivo (evaluado en LiveCodeBench v6).
- Reparacion multi-turno de codigo mediante credito GiGPO.
- Compatibilidad con perfiles de despliegue SGLang del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking o vision: no disponible.

## Casos de uso

- Generacion de kernels GPU de alto rendimiento: el modelo produce kernels CUDA/Triton que superan a PyTorch TF32 en velocidad (hasta 1,250x de geomean en KernelBench-Verified L2), lo que lo hace util para optimizar cargas de trabajo en GPUs Blackwell.
- Optimizacion de capas de inferencia: equipos que necesitan acelerar operaciones concretas (L1, L2, L3 de KernelBench) pueden usar el modelo para generar y validar kernels alternativos con verificacion automatica.
- Reparacion automatizada de codigo en produccion: con soporte multi-turno (3 y 5 archivos) y verificadores de ejecucion, el modelo puede integrarse en pipelines de CI/CD para corregir fallos en Python, C++20 y Node.
- Parcheo defensivo de vulnerabilidades: el modelo alcanza 56,7% p@1 en tareas de ciberseguridad defensiva held-out, adecuado para revision y correccion de codigo inseguro en entornos controlados.
- Asistencia en desarrollo de software: generacion y correccion de codigo en multiples lenguajes con contexto de varios archivos, util para herramientas de asistencia al programador.
- Razonamiento matematico y algoritmico: con 76,7% en AIME 2025, puede emplearse en tareas que requieran razonamiento paso a paso y resolucion de problemas.
- Generacion de codigo para entrevistas tecnicas o evaluacion: con 57,1% en LiveCodeBench v6 y 31,2% en la categoria Hard, sirve como referencia para evaluar pipelines de generacion de codigo.

## Benchmarks y rendimiento

Resultados de semilla unica publicados por el autor (GPU RTX PRO 6000 Blackwell SM120):

| Benchmark | Base Inkling-2-Mini | Systems-v8 | Delta |
|---|---|---|---|
| KernelBench-Verified L1 (100) | 95% comp / 70% 4d / 36% f1 / 0,998x | 96% / 72% / 36% / 1,012x | +2% 4d, +0,014x |
| KernelBench-Verified L2 (100) | 88% / 65% / 40% f1 / 0,938x | 93% / 77% / 65% f1 / 1,250x | +25% f1, +0,312x |
| KernelBench-Verified L3 (50) | 76% / 58% / 20% f1 / 0,652x | 88% / 58% / 36% f1 / 1,072x | +16% f1, +0,420x |
| Held-Out SWE (84) | 45,2% p@1 / 56,0% p@2 | 48,8% p@1 / 61,9% p@2 | +3,6% / +5,9% |
| Held-Out Defensive Cyber (60) | 50,0% p@1 / 61,7% p@2 | 56,7% p@1 / 63,3% p@2 | +6,7% p@1 |
| 3-File SWE (25, 3 turnos) | 52% / 68% / 72% | 52% / 76% / 80% | +8% p@3 |
| 3-File Defensive Cyber (25, 3 turnos) | 56% / 72% / 80% | 56% / 80% / 88% | +8% p@3 |
| 5-File Defensive Cyber (13, 3 turnos) | — | 61,5% / 76,9% / 76,9% | — |
| AIME 2025 (30, effort=0,9) | 70,0% (21/30) | 76,7% (23/30) | +6,7% (+2/30) |
| LiveCodeBench v6 (175) | 53,7% (Hard: 20,0%) | 57,1% (Hard: 31,2%) | +3,4% (Hard: +11,2%) |

Advertencia del autor: los subconjuntos pequenos (AIME 2025 n=30, 3-File n=25, KBV L3 n=50) tienen varianza de muestreo sustancial; las diferencias deben interpretarse con cautela hasta disponer de ejecuciones multi-semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base ocupa aproximadamente 19 GB en NVFP4 + MXFP8 + BF16; el repositorio completo pesa 20,2 GB. La inferencia en BF16 requeriria del orden de 50-55 GB de VRAM (estimacion a partir de los 26,4 mil millones de parametros).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (98 GB), A100 (80 GB), H100 (80 GB); el entrenamiento se realizo en una unica RTX PRO 6000 Blackwell.
- Cabe en GPU consumer: no de forma comoda en BF16; en cuantizacion de 8 bits o inferior podria caber en GPUs con 24 GB o mas, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: SGLang con perfiles estandar de Inkling-2-Mini (256k-x8 o 512k-x4); compatibilidad total con config.json y mtp.safetensors (DSpark) del modelo base. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan confirmadas en la informacion proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El unico punto de comparacion documentado es el propio modelo base Inkling-2-Mini, cuyos resultados se incluyen en la tabla de benchmarks anterior. No se han publicado comparaciones con otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Los benchmarks publicados son evaluaciones de semilla unica; los subconjuntos pequenos (AIME 2025 n=30, 3-File n=25, KBV L3 n=50) presentan varianza de muestreo sustancial y sus deltas deben interpretarse con cautela.
- El entrenamiento se limita a tareas de parcheo defensivo de codigo y generacion de kernels GPU; el rendimiento en otras areas puede no haberse visto mejorado.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada, aunque es inherente a los modelos de lenguaje.
- Limitaciones de contexto e idioma: no disponible; no se confirma la longitud de contexto exacta ni los idiomas soportados.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las condiciones del modelo base Inkling-2-Mini.
- El modelo tiene muy pocas descargas (24) y ningun like, lo que sugiere una validacion comunitaria limitada.
- La compatibilidad con el modelo base depende de mantener los formatos NVFP4/MXFP8 y los perfiles SGLang; cambios en el entorno de despliegue pueden afectar al funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/guibibeau/Inkling-2-Mini-Systems-v8
- Modelo base: Inkling-2-Mini (no se proporciona URL directa en la informacion disponible)
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
