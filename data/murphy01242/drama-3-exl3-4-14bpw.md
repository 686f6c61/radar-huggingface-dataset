# murphy01242/Drama-3-EXL3-4.14bpw

## Resumen

Drama-3-EXL3-4.14bpw es una cuantización comunitaria en formato EXL3 (ExLlamaV3) del modelo de síntesis de voz Fish Audio Drama 3, publicada por el usuario murphy01242. El modelo subyacente, FishOmniModel, es un transformer híbrido MoE de 35B parámetros totales con 3B activos, acompañado de una torre de audio con 13 capas de Codebook-MTP y un vocoder DAC causal a 44,1 kHz. Esta cuantización reduce los pesos del backbone a 4,14 bits por peso con calibración sobre representaciones semánticas de voz, manteniendo el objetivo de una fidelidad casi sin pérdidas respecto a la referencia FP8.

El propósito declarado de esta variante no es solo reducir VRAM, sino habilitar síntesis de voz en streaming de baja latencia sobre una única GPU de 24-32 GB. El autor incluye un motor de streaming con CUDA Graphs (`drama3_exl3_engine.py`) que alcanza un tiempo hasta el primer audio (TTFA) de 113 ms de media y un factor de tiempo real de 0,4829 (2,07 veces más rápido que tiempo real). La torre de audio se ofrece en dos variantes: EXL3 con K=6 (5,3 veces más rápida en decodificación) y BF16 nativo para máxima fidelidad.

Es relevante ahora porque combina dos tendencias: la cuantización agresiva de modelos grandes para despliegue en hardware de consumo y la demanda de bucles de voz conversacionales totalmente locales sin dependencia de servicios en la nube. El modelo soporta clonación de voz, múltiples hablantes y siete idiomas declarados (chino, inglés, japonés, alemán, coreano, francés y español).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (FishOmniModel) con torre de audio Codebook-MTP de 13 capas y vocoder DAC causal a 44,1 kHz |
| Parametros totales | 9.579.469.824 (según safetensors del repo cuantizado); el modelo base declara 35B-A3B |
| Parametros activos | 3B (según la model card del modelo base, 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 4,14 bpw (backbone); torre de audio en EXL3 K=6 o BF16 nativo |
| Idiomas soportados | zh, en, ja, de, ko, fr, es, multilingüe |
| Licencia | fish-audio-community-license-1.0 |
| Formato de pesos | safetensors (EXL3), más `codec.pth` para el vocoder |

## Arquitectura y entrenamiento

El modelo base Drama 3 emplea una arquitectura híbrida que combina capas GatedDeltaNet (30 en total, según los estados KV pre-cacheados descritos) con capas de atención completa (10), lo que da un total de 40 capas en el backbone. Sobre este se añade una torre de audio de 13 capas con mecanismo Codebook-MTP (multi-token prediction sobre codebooks) y un vocoder DAC causal que genera PCM a 44,1 kHz. La variante aquí descrita es una cuantización EXL3 a 4,14 bits por peso, calibrada específicamente sobre representaciones semánticas de voz para preservar la fidelidad acústica.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La innovación técnica destacable de esta publicación es el envoltorio de streaming con CUDA Graphs multi-bucket (512/1024/2048/4096), las instantáneas de estado de hablante pre-cacheadas en GPU (restauración en 2,3-9,3 ms) y una cabeza semántica BF16 troceada de `[4097, 2048]` que ejecuta en 0,12 ms por paso. La decodificación de la torre de audio en EXL3 K=6 logra un paso GEMV de 3,9 ms frente a 20,8 ms en BF16, con un coseno de similitud ≥ 0,999.

## Capacidades

- Síntesis de voz (text-to-speech) en streaming con generación de PCM a 44,1 kHz.
- Clonación de voz a partir de audio de referencia, con restauración de estado de hablante en menos de 5 ms.
- Soporte multihablante con cambio de voz en 2,3-9,3 ms.
- Generación multilingüe en chino, inglés, japonés, alemán, coreano, francés y español.
- Salida de audio en tiempo real con factor RTF de 0,4829 (2,07 veces más rápido que tiempo real).
- Integración en bucles de voz conversacionales locales junto a ASR (por ejemplo, Qwen3-ASR-1.7B-EXL3 o MOSS Live).
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; es un modelo especializado en TTS.

## Casos de uso

- Asistentes de voz conversacionales locales: el TTFA de 113 ms y la restauración de hablante en menos de 5 ms permiten turnos de conversación fluidos e interrumpibles, sin ida y vuelta a la nube, combinando este modelo con un ASR local.
- Atención al cliente automatizada por voz: la clonación de voz y el soporte multihablante permiten asignar voces consistentes a distintos agentes virtuales, con contexto de referencia cacheado para evitar re-prefill en cada turno.
- Lectura de documentos y accesibilidad: la generación a 2,07 veces tiempo real sobre una GPU de 24-32 GB permite convertir texto largo en audio en una sola máquina, útil para lectores de pantalla o audiolibros.
- Doblaje y localización multilingüe: al soportar siete idiomas con la misma voz de referencia, se puede generar una misma locución en varios idiomas manteniendo el timbre del hablante original.
- Sistemas de interacción por voz embebidos en estaciones de trabajo con GPU: el consumo de 22,98 GiB de VRAM con la torre EXL3 K=6 encaja en GPUs de 24 GB, lo que habilita prototipos de voz en hardware de gama alta de consumo o estaciones DGX Spark/GB10.
- Investigación en síntesis de voz: la disponibilidad de dos variantes de torre de audio (EXL3 K=6 y BF16 nativo) permite comparar fidelidad frente a velocidad en experimentos controlados.
- Pruebas de concepto de agentes de voz con baja latencia: la integración con ASR cuantizado en EXL3 permite montar un pipeline completo de voz a voz local con latencias de extremo a extremo del orden de cientos de milisegundos.

## Benchmarks y rendimiento

Rendimiento de latencia medido por el autor sobre una NVIDIA GB10 con streaming PCM a 44,1 kHz:

| Metrica | Resultado medido |
|---|---|
| TTFA medio | 113,0 ms (rango 107,4-118,3 ms) |
| Restauracion de estado de hablante | 2,3-9,3 ms |
| Prefill de texto | 68,5-78,6 ms |
| Paso GEMV de la torre de audio (EXL3 K=6) | 3,9 ms (frente a 20,8 ms en BF16) |
| Paso de la cabeza semantica | 0,12 ms |
| RTF medio | 0,4829 (2,07 veces tiempo real, pico 2,12) |
| VRAM total | 22,98 GiB |

Fidelidad frente a la referencia FP8 oficial sobre 609 tramas multilingües (zh/ja/en/de):

| Idioma | Tramas | KL media (FP8 → EXL3) | Top-1 | Top-5 | Coseno oculto final | PPL FP8 | PPL EXL3 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Chino (zh) | 151 | 0,00515 | 95,36% | 100,0% | 0,99928 | 17,631 | 17,683 |
| Japones (ja) | 168 | 0,00512 | 93,45% | 100,0% | 0,99938 | 15,773 | 15,816 |
| Ingles (en) | 148 | 0,00444 | 91,22% | no disponible | no disponible | no disponible | no disponible |

La model card no incluye resultados de benchmarks estándar de TTS (MOS, WER, SIM) ni de razonamiento o código, por lo que no se dispone de esos datos.

## Requisitos de hardware

- VRAM estimada: 22,98 GiB con el motor listo y la torre de audio EXL3 K=6; encaja en GPUs de 24-32 GB.
- GPU recomendadas: NVIDIA GB10 (hardware de las mediciones), DGX Spark; GPUs de 24 GB o más como RTX 4090 o A100 40 GB por capacidad de VRAM.
- GPU de consumo: sí cabe en RTX 4090 (24 GB) y en GPUs de 32 GB; no cabe en GPUs de 16 GB o menos con esta configuración.
- Opciones de despliegue: ExLlamaV3 con el motor `drama3_exl3_engine.py` proporcionado por el autor; requiere CUDA Graphs y una secuencia CUDA dedicada para el vocoder DAC.
- Latencia y throughput: TTFA de 113 ms, RTF de 0,4829 (2,07 veces tiempo real) y prefill de texto de 68,5-78,6 ms, medidos en GB10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Latencia / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drama-3-EXL3-4.14bpw (este) | 35B-A3B (cuantizado a 9,58B en safetensors) | no disponible | TTFA 113 ms, RTF 0,4829 | fish-audio-community-license-1.0 | Hugging Face |
| fishaudio/drama-3 (FP8 oficial) | 35B-A3B | no disponible | referencia de fidelidad, sin metricas de latencia publicadas aquí | fish-audio-community-license-1.0 | Hugging Face |
| Qwen3-ASR-1.7B-EXL3-4.25bpw | 1,7B | no disponible | 123-148 ms, 2,13 GiB VRAM (ASR, no TTS) | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos TTS comparables en la información proporcionada; la comparativa con alternativas de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- Es una cuantización comunitaria no oficial: el autor no es Fish Audio, y la fidelidad puede degradarse fuera de los idiomas y condiciones evaluados (solo se midieron zh, ja, en y de).
- La licencia fish-audio-community-license-1.0 impone restricciones que deben revisarse antes de cualquier uso comercial; no es una licencia de código abierto estándar.
- El rendimiento reportado se midió en una única NVIDIA GB10; en otras GPUs la latencia y el RTF pueden diferir.
- El motor requiere ExLlamaV3, CUDA Graphs y una configuración específica; no es un checkpoint genérico cargable en cualquier framework de TTS.
- Riesgo de alucinación acústica y artefactos en prosodia o pronunciación, especialmente en idiomas con menos datos de evaluación (ko, fr, es).
- No se documentan sesgos de voz, cobertura de acentos ni comportamiento ante entradas largas o ruidosas.
- El uso de clonación de voz plantea riesgos de suplantación; deben aplicarse salvaguardas y consentimiento explícito.
- El tamaño del repo (24,3 GB) y la VRAM requerida limitan su despliegue en entornos sin GPU dedicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/murphy01242/Drama-3-EXL3-4.14bpw
- Modelo base: https://huggingface.co/fishaudio/drama-3
- ASR complementario del mismo autor: https://huggingface.co/murphy01242/Qwen3-ASR-1.7B-EXL3-4.25bpw
- Licencia: archivo LICENSE en el repositorio del modelo
