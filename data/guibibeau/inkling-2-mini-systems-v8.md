# guibibeau/Inkling-2-Mini-Systems-v8

## Resumen

Inkling-2-Mini-Systems-v8 es un ajuste fino por post-entrenamiento (RL online) del modelo base Inkling-2-Mini, publicado por el usuario guibibeau en Hugging Face bajo licencia Apache 2.0. El modelo está especializado en tres dominios concretos: ingeniería de sistemas, generación de kernels GPU para arquitecturas Blackwell SM120 (CUDA/Triton) y ciberseguridad defensiva. Se distribuye como un checkpoint de aproximadamente 26.400 millones de parámetros en formato safetensors, con pesos en 8 bits (NVFP4/MXFP8/BF16) y un tamaño de repositorio de 20,2 GB.

La propuesta del autor es que este ajuste mejora al modelo base en tareas de razonamiento técnico y escritura de código de sistemas sin degradar las capacidades generales, y lo hace mediante un pipeline de RL que preserva al 100% la arquitectura original: solo se entrena un adaptador rsLoRA de rango 128 sobre las capas de atención, dejando intactos los expertos MoE y los controladores de bucle (loop controllers) del modelo base. El resultado, según la model card, es un modelo que supera a PyTorch TF32 en los tres niveles de KernelBench-Verified y que mejora en SWE, LiveCodeBench v6 y AIME 2025.

Es relevante ahora porque combina varias tendencias del ecosistema open source: post-entrenamiento con RL verificable (DAPO, CISPO, IcePop), optimización específica para hardware Blackwell (SM120), cuantización de bajo bit (NVFP4/MXFP8) y despliegue con SGLang. No obstante, conviene señalar que el repositorio no tiene descargas ni likes y que los benchmarks son autoinformados por el autor, sin verificación independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con MoE y controladores de bucle (loop controllers), según tags del modelo base; detalles exactos no disponibles |
| Parámetros totales | 26.388.646.440 (≈26,4 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (los perfiles SGLang mencionados son 256k-x8 y 512k-x4) |
| Tipos de cuantización | 8-bit; NVFP4, MXFP8 y BF16 (formato mixto del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye mtp.safetensors, DSpark) |

## Arquitectura y entrenamiento

El modelo parte de Inkling-2-Mini, un modelo de arquitectura MoE con controladores de bucle (loop controllers) y pesos en formato mixto NVFP4/MXFP8/BF16 (19 GB). El ajuste v8 no modifica esa arquitectura: el autor afirma que se aplica un adaptador rsLoRA (r=128, alpha=16.0) más LoRA+ (factor 8x) exclusivamente sobre las capas de atención en BF16, con "cero" drift de cuantización en los expertos MoE y en los controladores de bucle. Esto implica que el entrenamiento es de bajo rango y preserva el comportamiento del modelo base en las partes no ajustadas.

El entrenamiento usa RL online en dos iteraciones sobre una única GPU RTX PRO 6000 Blackwell (98 GB VRAM), combinando DAPO, CISPO, IcePop y Selective KL-Cov, con caché de política de referencia estática exacta (0 GB, mediante `disable_adapter()`), crédito multi-turno GiGPO para reparación de código, oráculos anti-reward-hacking (KBench-Guard, DefCyber-DualGate, CleanFilter-v2) y 300 ejemplos de replay NLL de razonamiento general para mitigar el olvido catastrófico. El autor declara que el ajuste es estrictamente defensivo en ciberseguridad (sin exploits ofensivos ni abliteration) y que se construye sobre pesos con salvaguardas intactas. No se especifican el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de kernels GPU en CUDA y Triton para arquitecturas Blackwell SM120, con verificación funcional y de velocidad frente a PyTorch TF32.
- Ingeniería de software (SWE) en Python, C++20 y Node, incluyendo tareas multi-archivo y multi-turno.
- Razonamiento matemático (evaluado en AIME 2025) y razonamiento general.
- Ciberseguridad defensiva: análisis y reparación de código orientado a defensa, sin capacidades ofensivas declaradas.
- Reparación multi-turno de código con crédito GiGPO (corrección iterativa a lo largo de varios turnos).
- Compatibilidad drop-in con los perfiles SGLang del modelo base (256k-x8 o 512k-x4), incluido el módulo MTP (DSpark).
- Capacidades multilingües: no disponibles.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible; la model card menciona un parámetro `effort=0.9` en la evaluación de AIME, sin más detalle.

## Casos de uso

- Generación de kernels CUDA/Triton para GPUs Blackwell: el modelo puede producir implementaciones de kernels verificadas funcionalmente y con speedups superiores a 1,0x frente a PyTorch TF32 en los tres niveles de KernelBench, lo que lo hace útil para prototipar y optimizar operadores en pipelines de cómputo científico o inferencia.
- Reparación automática de código en producción: con soporte multi-turno y crédito GiGPO, puede integrarse en pipelines de CI/CD para corregir fallos de compilación o tests que fallan en Python, C++20 o Node de forma iterativa.
- Asistente de ingeniería de sistemas: ayuda a redactar, revisar y depurar código de bajo nivel (gestión de memoria, concurrencia, optimización de bucles) en entornos donde se requiere precisión técnica.
- Análisis y hardening defensivo de código: revisión de vulnerabilidades y generación de parches defensivos en bases de código, con la salvedad de que el modelo está entrenado solo para defensa y no para explotación.
- Evaluación comparativa de kernels: uso como generador de candidatos en un banco de pruebas que mida corrección y velocidad frente a implementaciones de referencia.
- Razonamiento matemático asistido: resolución de problemas de competición (AIME) y derivaciones técnicas que requieran cadenas de razonamiento largas.
- Despliegue en SGLang sobre una sola GPU Blackwell: al ser compatible drop-in con los perfiles del modelo base, puede servirse en infraestructura con RTX PRO 6000 sin reconfiguración adicional.

## Benchmarks y rendimiento

Resultados autoinformados por el autor (1x RTX PRO 6000 Blackwell SM120). No hay verificación independiente.

| Benchmark | Base Inkling-2-Mini | Systems-v8 | Delta |
|---|---|---|---|
| KernelBench-Verified L1 (100) | 95% comp / 70% 4d / 36% f1 / 0,998x | 96% / 72% / 36% / 1,012x | +2% 4d, +0,014x |
| KernelBench-Verified L2 (100) | 88% / 65% / 40% f1 / 0,938x | 93% / 77% / 65% f1 / 1,250x | +25% f1, +0,312x |
| KernelBench-Verified L3 (50) | 76% / 58% / 20% f1 / 0,652x | 88% / 58% / 36% f1 / 1,072x | +16% f1, +64% speedup relativo |
| Held-Out SWE (84) | 45,2% p@1 / 56,0% p@2 | 48,8% p@1 / 61,9% p@2 | +3,6% / +5,9% |
| Held-Out Defensive Cyber (60) | 50,0% p@1 / 61,7% p@2 | 56,7% p@1 / 63,3% p@2 | +6,7% p@1 |
| 3-File SWE (25, 3 turnos) | 52% / 68% / 72% | 52% / 76% / 80% | +8% p@3 |
| 3-File Defensive Cyber (25, 3 turnos) | 56% / 72% / 80% | 56% / 80% / 88% | +8% p@3 |
| 5-File Defensive Cyber (13, 3 turnos) | — | 61,5% / 76,9% / 76,9% | — |
| AIME 2025 (30, effort=0,9) | 70,0% (21/30) | 76,7% (23/30) | +6,7% |
| LiveCodeBench v6 (175) | 53,7% (Hard: 20,0%) | 57,1% (Hard: 31,2%) | +3,4% (Hard: +11,2%) |
| TrackingAI Mensa Norway Visual IQ (35) | IQ 118 | IQ 118 | sin cambio |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 20,2 GB en safetensors; con pesos en 8 bits (NVFP4/MXFP8) la inferencia requiere aproximadamente 20-24 GB de VRAM, más overhead de contexto y caché KV.
- GPU de referencia del autor: 1x NVIDIA RTX PRO 6000 Blackwell (98 GB VRAM), donde se entrenó y evaluó.
- GPU consumer: por tamaño, cabe en GPUs de 24 GB (RTX 4090, RTX 3090) en cuantización de 8 bits, aunque los kernels Triton SM120 requieren arquitectura Blackwell para aprovechar las optimizaciones específicas.
- Opciones de despliegue: SGLang con perfiles 256k-x8 o 512k-x4 (soporte declarado drop-in); otros motores (vLLM, llama.cpp, Ollama, TGI) no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Systems-v8 | ≈26,4 B | no disponible | Sistemas, kernels SM120, ciberseguridad defensiva | Apache 2.0 | Hugging Face (0 descargas) |
| Inkling-2-Mini (base) | ≈26,4 B (estimado) | no disponible | Generalista | Apache 2.0 | Hugging Face |
| Alternativas de código abierto de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; el repositorio no tiene descargas ni likes, lo que dificulta la validación comunitaria.
- No se especifican los idiomas soportados ni el comportamiento multilingüe; no hay datos sobre tool calling ni function calling.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- El ajuste está orientado a defensa; el autor declara cero capacidades ofensivas, pero no se detalla el mecanismo de salvaguarda más allá de los oráculos de entrenamiento.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene revisar las condiciones del modelo base Inkling-2-Mini y de los pesos NVFP4/MXFP8 heredados.
- El entrenamiento se realizó en una sola GPU Blackwell; el rendimiento en otras arquitecturas (Ampere, Hopper) no está documentado y las optimizaciones SM120 pueden no trasladarse.
- No hay información sobre sesgos conocidos, latencia en producción ni estabilidad en despliegues multi-GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guibibeau/Inkling-2-Mini-Systems-v8
- Modelo base Inkling-2-Mini: no disponible (referenciado en la model card sin URL)
- Paper, blog o repositorio adicional: no disponible en la información proporcionada
