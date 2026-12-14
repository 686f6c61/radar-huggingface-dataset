# arvedo/Voxtral-4B-TTS-2603-NVFP4-FP8Acoustic

## Resumen

Voxtral-4B-TTS-2603-NVFP4-FP8Acoustic es una cuantización NVFP4 (W4A4) del modelo de síntesis de voz `mistralai/Voxtral-4B-TTS-2603`, publicada por el usuario arvedo. El modelo base, desarrollado por Mistral AI, es un sistema de text-to-speech de 4.000 millones de parámetros que combina un backbone lingüístico autorregresivo de 26 capas con un transformer acústico de flow-matching de 3 capas y 7 pasos de integración ODE (Euler). Esta variante reduce el peso en disco de 7,55 GB a 3,31 GB y permite ejecutar el modelo en GPUs NVIDIA Blackwell (sm_120 y sm_121a), como la RTX 5090 y la DGX Spark GB10.

La aportación principal de esta ficha es la cuantización calibrada de ambos componentes: el LLM a NVFP4 y el transformer acústico a FP8, manteniendo las 20 voces predefinidas y los 9 idiomas oficiales del modelo original. El autor reporta una velocidad de generación de 3,10x en tiempo real (RTF = 0,3221) con concurrencia 1 y 9,96x con concurrencia 4, con una SNR del ODE de 14,91 dB y un CER del 7,30%.

Es relevante ahora porque demuestra que es posible servir TTS de calidad en hardware de consumo de gama alta (RTX 5090) con un footprint de contenedor de 10,00 GiB, algo que el modelo BF16 original no permite. El repositorio ofrece tres ramas (fp8-acoustic, bf16-acoustic y nvfp4-acoustic) con distintos compromisos entre fidelidad acústica y velocidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: LLM autorregresivo (26 capas) + transformer acústico flow-matching (3 capas, 7 pasos Euler ODE) |
| Parámetros totales | 4.000 millones (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (W4A4) en el LLM; FP8 en el transformer acústico (rama principal). Variantes: BF16 acústico y NVFP4 acústico |
| Idiomas soportados | de, en, fr, es, it, nl, pt, ar, hi (9 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 10,2 GB, librería vllm; probablemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

El modelo base Voxtral-4B-TTS-2603 emplea una arquitectura en dos etapas: un backbone lingüístico autorregresivo de 26 capas que procesa el texto y genera representaciones latentes, seguido de un transformer acústico de 3 capas que aplica flow-matching con 7 pasos de integración Euler ODE para producir la forma de onda. Esta separación permite cuantizar cada componente de forma independiente, lo que el autor explota para ofrecer tres configuraciones con distinto equilibrio entre fidelidad y velocidad.

Esta variante concreta aplica cuantización calibrada NVFP4 (pesos y activaciones a 4 bits) al LLM y FP8 al transformer acústico. El autor reporta que la rama principal (fp8-acoustic) logra una SNR del ODE de 14,91 dB, prácticamente idéntica a la referencia BF16 (14,90 dB), lo que sugiere una degradación acústica despreciable. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO; esos datos corresponden a la model card de Mistral AI, no incluida en la información proporcionada.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en 9 idiomas: alemán, inglés, francés, español, italiano, neerlandés, portugués, árabe e hindi.
- 20 voces predefinidas nativas, preservadas íntegramente tras la cuantización según el autor.
- Generación de audio en tiempo real o más rápido: 3,10x en la rama fp8-acoustic con concurrencia 1, hasta 9,96x con concurrencia 4.
- Soporte de despliegue en vLLM mediante el flag `--omni` (vllm-omni).
- Compatibilidad con GPUs NVIDIA Blackwell (sm_120, sm_121a): RTX 5090 y DGX Spark GB10.
- No se mencionan capacidades de tool calling, agentes, visión ni audio de entrada; es un modelo exclusivamente TTS.
- No se menciona modo thinking ni etiquetas think.

## Casos de uso

- **Atención al cliente automatizada con voz**: el modelo puede generar respuestas habladas en español, inglés, francés y otros idiomas soportados, con 20 voces para segmentar por marca o persona. Su velocidad de 3,10x en tiempo real permite conversaciones fluidas sin latencia perceptible en una RTX 5090.
- **Generación de audiolibros y contenido largo**: con un throughput de 9,96x en tiempo real a concurrencia 4, se pueden producir horas de audio en minutos; la ventana de contexto no está documentada, por lo que conviene fragmentar textos largos.
- **Doblaje y localización de vídeo**: los 9 idiomas nativos permiten generar pistas de voz en distintos mercados manteniendo una voz consistente por personaje, con la rama bf16-acoustic si se prioriza fidelidad máxima.
- **Sistemas de accesibilidad (lectura de pantalla)**: el footprint de 10,00 GiB de RAM de contenedor permite desplegarlo en estaciones de trabajo con una sola RTX 5090, generando voz para usuarios con discapacidad visual en local sin depender de la nube.
- **Prototipado de asistentes por voz en DGX Spark**: el soporte explícito de sm_121a (GB10) facilita ejecutar el modelo en un dispositivo compacto para demos y pruebas de integración con pipelines de ASR.
- **Generación de voces para videojuegos y contenido interactivo**: las 20 voces predefinidas y la baja latencia (RTF 0,3221) permiten síntesis en tiempo de ejecución para NPCs o narración dinámica.
- **Investigación en cuantización de modelos multimodales**: las tres ramas publicadas con métricas de SNR y CER sirven como referencia reproducible para estudiar el impacto de NVFP4/FP8 en modelos TTS acoplados a un LLM.

## Benchmarks y rendimiento

| Métrica | BF16 referencia | fp8-acoustic (rama principal) | bf16-acoustic | nvfp4-acoustic |
|---|---|---|---|---|
| Tamaño en disco | 7,55 GB | 3,31 GB | 3,66 GB | 3,15 GB |
| RAM de contenedor | no disponible | 10,00 GiB | 10,48 GiB | 9,84 GiB |
| Velocidad (c=1) | 1,42x | 3,10x | 2,42x | 4,14x |
| Velocidad (c=4) | no disponible | 9,96x | 7,02x | 12,20x |
| SNR del ODE | referencia | 14,91 dB | 14,90 dB | 14,67 dB |
| CER | no disponible | 7,30% | no disponible | no disponible |
| Throughput | no disponible | no disponible | no disponible | 152,3 chars/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al tratarse de un modelo TTS.

## Requisitos de hardware

- **VRAM/RAM estimada**: 10,00 GiB de RAM de contenedor en la rama fp8-acoustic; 10,48 GiB en bf16-acoustic; 9,84 GiB en nvfp4-acoustic.
- **GPU recomendadas**: NVIDIA RTX 5090 (sm_120) y DGX Spark GB10 (sm_121a). Son los únicos targets explícitamente soportados por la cuantización NVFP4.
- **Compatibilidad con GPU de consumo**: sí, en RTX 5090. No se garantiza en generaciones anteriores (Ada, Ampere) al requerir instrucciones NVFP4 de Blackwell.
- **Opciones de despliegue**: vLLM con vllm-omni (`vllm serve arvedo/Voxtral-4B-TTS-2603-NVFP4 --omni`). No se mencionan llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: RTF = 0,3221 (3,10x tiempo real) a concurrencia 1; hasta 9,96x a concurrencia 4. En la rama nvfp4-acoustic, 152,3 caracteres por segundo.
- **Descarga**: `hf download arvedo/Voxtral-4B-TTS-2603-NVFP4` (rama principal); usar `--revision` para las otras dos ramas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voxtral-4B-TTS-2603-NVFP4-FP8Acoustic (esta ficha) | 4B | no disponible | 3,10x RT (c=1) | Apache 2.0 | Hugging Face, vLLM |
| mistralai/Voxtral-4B-TTS-2603 (BF16) | 4B | no disponible | 1,42x RT | Apache 2.0 | Hugging Face |
| Otras variantes del mismo autor (bf16-acoustic, nvfp4-acoustic) | 4B | no disponible | 2,42x / 4,14x RT | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos TTS comparables (por ejemplo, de otros fabricantes) en la documentación proporcionada, por lo que la comparativa se limita a las variantes del propio modelo base.

## Limitaciones y advertencias

- **Hardware restringido**: la cuantización NVFP4 requiere GPUs NVIDIA Blackwell (sm_120/sm_121a); no funcionará en RTX 4090, A100 ni H100 sin recompilar o recurrir al modelo base.
- **Idiomas limitados**: solo 9 idiomas oficiales; no se garantiza calidad en otros.
- **Contexto no documentado**: se desconoce la longitud máxima de texto de entrada; para textos largos conviene fragmentar.
- **Riesgo de alucinación y artefactos acústicos**: como todo TTS generativo, puede producir pronunciaciones erróneas, prosodia antinatural o ruido en casos límite, especialmente en la rama nvfp4-acoustic (SNR 14,67 dB frente a 14,91 dB).
- **CER del 7,30%** en la rama principal: implica que aproximadamente 7 de cada 100 caracteres pueden pronunciarse incorrectamente; inaceptable para aplicaciones críticas sin revisión.
- **Licencia Apache 2.0**: permite uso comercial, pero conviene verificar las condiciones del modelo base de Mistral AI y las licencias de las voces predefinidas.
- **Dependencia de vllm-omni**: el despliegue está atado a esta extensión de vLLM; no hay soporte documentado para otros runtimes.
- **Autor no oficial**: la cuantización la publica el usuario arvedo, no Mistral AI; no hay garantía de soporte a largo plazo ni de actualizaciones.
- **Datos de benchmarks limitados**: solo se reportan SNR, CER y velocidad; no hay evaluaciones perceptuales formales (MOS) en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arvedo/Voxtral-4B-TTS-2603-NVFP4-FP8Acoustic
- Rama bf16-acoustic: https://huggingface.co/arvedo/Voxtral-4B-TTS-2603-NVFP4/tree/bf16-acoustic
- Rama nvfp4-acoustic: https://huggingface.co/arvedo/Voxtral-4B-TTS-2603-NVFP4/tree/nvfp4-acoustic
- Modelo base: https://huggingface.co/mistralai/Voxtral-4B-TTS-2603
- Patrocinador (cDemy): https://cdemy.de/
