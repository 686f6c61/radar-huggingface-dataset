# arvedo/Voxtral-4B-TTS-2603-NVFP4

## Resumen

Voxtral-4B-TTS-2603-NVFP4 es una cuantización de alto rendimiento del modelo de síntesis de voz `mistralai/Voxtral-4B-TTS-2603`, publicada por el usuario arvedo. Se trata de una conversión a formato NVFP4 (W4A4) pensada específicamente para GPUs NVIDIA Blackwell (`sm_120`, `sm_121a`), como la RTX 5090 y la DGX Spark GB10, empleando las herramientas de cuantización de NVIDIA ModelOpt y el motor de inferencia vLLM con soporte omni para audio.

El modelo base es un sistema de text-to-speech de Mistral que combina un backbone lingüístico autorregresivo de 26 capas y aproximadamente 4.000 millones de parámetros con un transformer acústico de 3 capas basado en flow-matching con integración ODE de Euler en 7 pasos. La cuantización reduce el peso en disco de 7,55 GB a 3,31 GB y el consumo de RAM del contenedor a unos 10,00 GiB, manteniendo las 20 voces predefinidas nativas y los 9 idiomas oficiales del modelo original.

La relevancia de esta ficha radica en que demuestra que es viable ejecutar un TTS de 4B parámetros con calidad perceptual prácticamente intacta en hardware de consumo Blackwell, alcanzando un factor de tiempo real (RTF) de 0,3221 (3,10x tiempo real) en modo secuencial y hasta 9,96x con concurrencia 4. La licencia Apache 2.0 del modelo base facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone LLM autorregresivo (26 capas) + transformer acústico flow-matching (3 capas, ODE Euler de 7 pasos) |
| Parámetros totales | 4B (backbone lingüístico) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (W4A4) en el backbone; variantes FP8, BF16 y NVFP4 en el transformer acústico |
| Idiomas soportados | de, en, fr, es, it, nl, pt, ar, hi (9 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors cuantizados (compatible con vLLM, ModelOpt) |

## Arquitectura y entrenamiento

El modelo base Voxtral-4B-TTS-2603 de Mistral emplea una arquitectura de dos etapas: un backbone lingüístico autorregresivo de 26 capas y aproximadamente 4B parámetros que procesa el texto de entrada y genera representaciones latentes, seguido de un transformer acústico de 3 capas que convierte esas representaciones en audio mediante flow-matching con un solver ODE de Euler de 7 pasos. Esta separación permite cuantizar cada componente con distinta precisión según el compromiso entre fidelidad acústica y velocidad deseado.

La versión NVFP4 de arvedo aplica calibración NVFP4 (W4A4) al backbone lingüístico y ofrece tres variantes del transformer acústico: FP8 (rama `main`/`fp8-acoustic`, equilibrio por defecto), BF16 sin pérdida (rama `bf16-acoustic`) y NVFP4 completo (rama `nvfp4-acoustic`, máxima velocidad). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. La innovación técnica principal es la cuantización calibrada de un pipeline TTS completo, incluyendo el solver ODE iterativo, con métricas de SNR latente (14,91 dB en la variante FP8) y CER (7,30%) para validar la degradación perceptual.

## Capacidades

- Síntesis de voz (text-to-speech) de alta calidad en 9 idiomas: alemán, inglés, francés, español, italiano, neerlandés, portugués, árabe e hindi.
- 20 voces predefinidas nativas que se conservan íntegramente tras la cuantización.
- Generación de audio en tiempo real con RTF de 0,3221 (3,10x tiempo real) en modo secuencial y hasta 9,96x con concurrencia 4.
- Control de estilo y prosodia a través de las voces predefinidas del modelo base.
- Compatibilidad con el motor vLLM mediante el flag `--omni` para servir el modelo.
- Ejecución en GPUs NVIDIA Blackwell (RTX 5090, DGX Spark GB10) con soporte para `sm_120` y `sm_121a`.
- Tres variantes de precisión seleccionables por rama de Git para ajustar velocidad frente a fidelidad acústica.

## Casos de uso

- **Atención al cliente automatizada por voz**: el modelo puede generar respuestas habladas naturales en 9 idiomas con latencia baja (RTF 0,3221), lo que permite integrarlo en sistemas IVR o asistentes telefónicos que requieren respuestas en tiempo real sin esperas perceptibles.
- **Audiolibros y narración automatizada**: con 20 voces predefinidas y 9 idiomas, se puede generar contenido narrado a gran escala; la variante `bf16-acoustic` maximiza la fidelidad acústica para producción editorial.
- **Doblaje y localización de vídeo**: la cobertura multilingüe (español, francés, alemán, árabe, hindi, etc.) permite generar pistas de voz localizadas a partir de guiones de texto, reduciendo costes frente al doblaje tradicional.
- **Accesibilidad y lectores de pantalla**: integración en aplicaciones de lectura asistida donde el modelo sintetiza texto a voz con calidad natural en hardware de consumo (RTX 5090), sin necesidad de infraestructura en la nube.
- **Generación de contenido para podcasts y medios**: la variante `nvfp4-acoustic` alcanza 152,3 caracteres por segundo con concurrencia 4, adecuada para pipelines de producción masiva de audio bajo demanda.
- **Prototipado de asistentes conversacionales embebidos**: el consumo de 9,84-10,48 GiB de RAM permite desplegar el modelo en estaciones de trabajo con una sola GPU Blackwell, facilitando pruebas de concepto de asistentes de voz sin clúster dedicado.
- **Investigación en cuantización de modelos de audio**: las tres variantes publicadas con métricas de SNR y CER sirven como referencia para estudiar el impacto de la cuantización NVFP4/FP8 en pipelines TTS de dos etapas.

## Benchmarks y rendimiento

| Variante | Precisión acústica | Tamaño en disco | RAM del contenedor | Velocidad (c=1) | Velocidad (c=4) | SNR ODE | CER |
|---|---|---|---|---|---|---|---|
| `main` / fp8-acoustic | FP8 (7 pasos Euler ODE) | 3,31 GB | 10,00 GiB | 3,10x | 9,96x | 14,91 dB | 7,30% |
| `bf16-acoustic` | BF16 sin pérdida | 3,66 GB | 10,48 GiB | 2,42x | 7,02x | 14,90 dB | no disponible |
| `nvfp4-acoustic` | NVFP4 (7 pasos Euler ODE) | 3,15 GB | 9,84 GiB | 4,14x | 12,20x | 14,67 dB | no disponible |
| Referencia BF16 (modelo base) | BF16 sin pérdida | 7,55 GB | no disponible | 1,42x | no disponible | Referencia | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo TTS y las métricas relevantes son las acústicas recogidas en la tabla anterior.

## Requisitos de hardware

- **VRAM/RAM estimada**: entre 9,84 GiB (variante nvfp4-acoustic) y 10,48 GiB (variante bf16-acoustic) de RAM del contenedor para inferencia.
- **GPU recomendadas**: NVIDIA Blackwell con soporte `sm_120` o `sm_121a`, es decir, RTX 5090 y DGX Spark GB10. No hay soporte indicado para arquitecturas anteriores (Ampere, Hopper) en esta cuantización NVFP4.
- **Cabe en GPU de consumo**: sí, en RTX 5090 (Blackwell). No se indica compatibilidad con GPUs consumer de generaciones anteriores.
- **Opciones de despliegue**: vLLM con soporte omni (`vllm serve arvedo/Voxtral-4B-TTS-2603-NVFP4 --omni`). No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- **Latencia y throughput**: RTF de 0,3221 en secuencial (3,10x tiempo real) y hasta 9,96x con concurrencia 4 en la variante FP8; 4,14x y 12,20x respectivamente en la variante NVFP4 completa, con 152,3 caracteres por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Voces | Licencia | Cuantización | Hardware objetivo |
|---|---|---|---|---|---|---|
| Voxtral-4B-TTS-2603-NVFP4 (esta ficha) | 4B | 9 | 20 | Apache 2.0 | NVFP4/FP8/BF16 | Blackwell (RTX 5090, DGX Spark) |
| mistralai/Voxtral-4B-TTS-2603 (base) | 4B | 9 | 20 | Apache 2.0 | BF16 | GPU con suficiente VRAM (no especificado) |
| Alternativas TTS open source de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos TTS comparables en la documentación proporcionada. La comparación más directa es con el modelo base sin cuantizar, que ocupa 7,55 GB en disco y ofrece una velocidad de 1,42x tiempo real, frente a los 3,31 GB y 3,10x de esta versión.

## Limitaciones y advertencias

- **Restricción de hardware**: la cuantización NVFP4 está diseñada exclusivamente para GPUs NVIDIA Blackwell (`sm_120`, `sm_121a`); no funcionará en GPUs Ampere, Ada Lovelace ni Hopper sin conversión adicional.
- **Dependencia de vLLM omni**: el despliegue requiere vLLM con soporte `--omni`, lo que limita las opciones de integración frente a otros runtimes.
- **Pérdida acústica medible**: aunque pequeña, existe degradación en la variante NVFP4 completa (SNR ODE de 14,67 dB frente a la referencia BF16) y un CER del 7,30% en la variante FP8.
- **Riesgo de alucinación en texto**: como todo modelo generativo, el backbone lingüístico puede producir texto o prosodia no solicitada, especialmente en entradas ambiguas o muy largas.
- **Cobertura idiomática limitada a 9 idiomas**: no se garantiza calidad en idiomas fuera de los oficiales (de, en, fr, es, it, nl, pt, ar, hi).
- **Sesgos del modelo base**: no se documentan análisis de sesgos específicos para esta cuantización; los sesgos del modelo original de Mistral se heredan sin evaluación adicional.
- **Licencia Apache 2.0**: permite uso comercial, pero conviene verificar las condiciones del modelo base de Mistral y las dependencias de vLLM y ModelOpt.
- **Fecha de publicación futura**: el repositorio figura creado en 2026-11-06, lo que puede indicar que se trata de una publicación programada o de metadatos anómalos; conviene verificar la disponibilidad real de los pesos.

## Enlaces

- [Hugging Face: arvedo/Voxtral-4B-TTS-2603-NVFP4](https://huggingface.co/arvedo/Voxtral-4B-TTS-2603-NVFP4)
- [Rama fp8-acoustic (por defecto)](https://huggingface.co/arvedo/Voxtral-4B-TTS-2603-NVFP4/tree/fp8-acoustic)
- [Rama bf16-acoustic](https://huggingface.co/arvedo/Voxtral-4B-TTS-2603-NVFP4/tree/bf16-acoustic)
- [Rama nvfp4-acoustic](https://huggingface.co/arvedo/Voxtral-4B-TTS-2603-NVFP4/tree/nvfp4-acoustic)
- [Modelo base: mistralai/Voxtral-4B-TTS-2603](https://huggingface.co/mistralai/Voxtral-4B-TTS-2603)
- [Patrocinador: cDemy](https://cdemy.de/)
