# applepines/drama3-fitq2-3.20bpw

## Resumen

Drama 3 — Say-A FITQ 2.0 (3.20 bpw) es un checkpoint cuantizado de Fish Audio Drama 3 (`fishaudio/s2-pro`), un modelo de síntesis de voz (TTS) con clonación de voz publicado por el usuario applepines. La cuantización emplea el formato propietario FITQ 2.0 a 3,20 bits por peso y está pensada para ejecutarse en el motor Say-A Native Engine, escrito sin Python ni PyTorch y con soporte para CUDA (sm_75+) y ROCm/HIP. El repositorio es autocontenido: incluye el códec de audio `drama3_codec.safetensors` (1,46 GiB) junto a los 14,62 GiB del LLM cuantizado, para un total de 16,08 GiB en disco.

El modelo resuelve un problema concreto de despliegue: el checkpoint oficial en FP8 de Drama 3 requiere entre 36 y 42,2 GiB de VRAM, lo que obliga a hardware de centro de datos. Esta versión reduce el pico a 14,5–15,4 GiB, lo que permite inferencia residente en GPU de 16 GB y, con offload automático, en GPU de 8 GB. Según las mediciones del autor, la fidelidad determinista frente al FP8 oficial se mantiene con un KL de 0,01487 (c0) y 0,00754 (tw), y un top-1 del 91,89 % en una evaluación teacher-forced de 1.024 fotogramas.

Su relevancia radica en que habilita TTS multilingüe de alta fidelidad con clonación de voz en hardware de consumo, manteniendo una calidad dentro del intervalo de confianza del 95 % del modelo oficial según la suite de 36 clips `public_v1` en coreano, japonés e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM de síntesis de voz con códec de audio acoplado (el repositorio incluye `drama3_codec.safetensors`); arquitectura interna del LLM base no disponible |
| Parametros totales | no disponible (tamano en disco: 14,62 GiB del LLM + 1,46 GiB del códec; 16,08 GiB totales) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 a 3,20 bpw (este checkpoint); el autor publica también una variante FITQ 2.0 a 2,13 bpw |
| Idiomas soportados | coreano, japonés e inglés (según la suite de evaluación `public_v1`); lista completa de idiomas no disponible |
| Licencia | fish-audio-community-license-v1.0 |
| Formato de pesos | safetensors (con códec `drama3_codec.safetensors` incluido) |

## Arquitectura y entrenamiento

El modelo base es `fishaudio/s2-pro`, denominado Drama 3 por el autor del cuantizado, un sistema de síntesis de voz con clonación de voz que combina un LLM con un códec de audio. Esta ficha no dispone de detalles sobre la arquitectura interna del LLM (tipo de transformer, número de capas, atención) ni sobre el proceso de entrenamiento del modelo original: composición del dataset, número de tokens, horas de audio o si hubo etapas de RLHF o DPO. Todos esos datos figuran como no disponibles.

La innovación destacable de este repositorio es la cuantización FITQ 2.0 a 3,20 bits por peso, diseñada específicamente para el motor Say-A Native Engine (sin Python ni PyTorch). El autor reporta que la decodificación con offload de baja VRAM produce WAV con SHA-256 idéntico bit a bit a la ejecución con residencia completa en VRAM, lo que implica un pipeline de cuantización determinista. El repositorio también incluye un script de referencia para comparar fidelidad frente al FP8 oficial mediante evaluación teacher-forced de 1.024 fotogramas.

## Capacidades

- Síntesis de voz (TTS) de alta fidelidad a partir de texto.
- Clonación de voz (voice cloning), tanto con referencia de audio como sin referencia (zero-reference), según los ejemplos de la model card.
- Diálogo multilingüe: los ejemplos publicados cubren coreano, japonés e inglés, con clips cortos y largos.
- Generación de audio con control de parámetros de muestreo (temperatura 0,8, top_k 30, top_p 0,8 en los ejemplos).
- Ejecución determinista: misma semilla y parámetros producen el mismo audio reproducible.
- Inferencia sin Python ni PyTorch mediante el motor Say-A Native Engine, con soporte para CUDA sm_75+ y AMD ROCm/HIP (RDNA2/3/4, CDNA2/3, Strix Halo UMA).
- Offload automático de memoria para GPU de 8 GB con salida bit-idéntica a la ejecución residente.
- No se documentan capacidades de tool calling, agentes, visión ni razonamiento multi-paso: se trata de un modelo especializado exclusivamente en voz.

## Casos de uso

- Doblaje y localización de contenido: el modelo sintetiza diálogo en coreano, japonés e inglés con voces clonadas, lo que permite doblar vídeos o pódcast manteniendo el timbre del hablante original y ejecutando la inferencia en una única GPU de 16 GB.
- Audiolibros y narración larga: los ejemplos de la model card incluyen clips largos (varias frases) en los tres idiomas, adecuados para narración de textos extensos con coherencia de voz entre fragmentos.
- Personajes de videojuego y experiencias interactivas: la clonación de voz permite asignar timbres consistentes a personajes y generar líneas de diálogo bajo demanda sin depender de servicios en la nube, con latencia de 8,72 ms por paso en una RTX 3090.
- Atención al cliente con voz sintética: la síntesis multilingüe y la clonación permiten generar respuestas de voz con la identidad sonora de la marca; la ejecución completamente local evita enviar texto de clientes a terceros.
- Prototipado y evaluación de modelos TTS en investigación: el repositorio incluye el script de comparación frente a FP8 oficial, útil para estudiar el impacto de la cuantización en fidelidad de audio (KL, top-1, similitud de coseno de hidden states).
- Despliegue en hardware de consumo y equipos AMD: el soporte ROCm/HIP (RX 9060 XT 16 GB a 2,22× tiempo real) y el offload en GPU de 8 GB permiten montar un servicio de TTS en estaciones de trabajo modestas sin infraestructura de centro de datos.
- Generación de muestras de voz para accesibilidad: conversión de texto a voz en varios idiomas para lectores de pantalla o contenido accesible, ejecutada localmente con 8–16 GB de VRAM según el modo.

## Benchmarks y rendimiento

Fidelidad determinista frente al FP8 oficial (evaluación teacher-forced de 1.024 fotogramas):

| Modelo | VRAM pico | c0_KL (↓) | tw_KL (↓) | Top-1 / Top-5 (↑) | Coseno de hidden states (↑) |
|---|---:|---:|---:|---:|---:|
| FP8 oficial (referencia) | 36,0–42,2 GiB | 0,00000 | 0,00000 | 100,0 % / 100,0 % | 1,00000 |
| INT8 (ComfyUI) | 21,74 GiB (offload) | 0,00432 | 0,00169 | 95,12 % / 100,00 % | 0,99956 |
| Say-A FITQ 2.0 3.20bpw | 14,5–15,4 GiB | 0,01487 | 0,00754 | 91,89 % / 100,00 % | 0,99808 |
| GGUF Q4_K (audio.cpp) | 20,7–23,1 GiB | 0,01722 | 0,00696 | 90,33 % / 100,00 % | 0,99603 |
| Say-A FITQ 2.0 2.13bpw | 10,3–11,2 GiB | 0,02580 | 0,01091 | 87,79 % / 100,00 % | 0,99496 |

Velocidad medida con Say-A (sin Python ni PyTorch):

| Hardware | Modo | VRAM pico | Velocidad de decodificación |
|---|---|---:|---:|
| RTX 3090 24 GB (CUDA) | Residente completa | 15,13 GiB | 5,33× tiempo real (8,72 ms/paso) |
| AMD RX 9060 XT 16 GB (HIP) | Residente completa | 15,09 GiB | 2,22× tiempo real (20,88 ms/paso) |
| RTX 3050 8 GB (CUDA) | Offload automático | 6,48 GiB | 0,79× tiempo real (58,96 ms/paso) |

Calidad perceptiva: según el autor, ambos checkpoints FITQ 2.0 quedan dentro del intervalo de confianza del 95 % del FP8 oficial en la suite `public_v1` de 36 clips (coreano, japonés e inglés) evaluada con WavLM SIM-o, UTMOS, DNSMOS y Whisper, con un 0,000 % de clipping. Los 24 clips de demostración pasaron la verificación ASR con `whisper-large-v3-turbo`. No se publican valores absolutos de MMLU, HumanEval ni GSM8K por tratarse de un modelo de voz.

## Requisitos de hardware

- VRAM para inferencia residente: 14,5–15,4 GiB medidos en modo completo; se recomienda GPU de 16 GB o más.
- Offload mínimo: GPU de 8 GB (medido 6,48 GiB de pico en una RTX 3050 8 GB, a 0,79× tiempo real).
- 1× tiempo real mínimo recomendado: GPU de 12 GB.
- GPUs soportadas: NVIDIA CUDA sm_75+ (GTX 16xx a RTX 50xx, T4, L4, A100) y AMD ROCm/HIP (RDNA2/3/4, CDNA2/3, Strix Halo UMA).
- GPUs de consumo: cabe en RTX 3090 (5,33× tiempo real), RX 9060 XT 16 GB (2,22× tiempo real) y RTX 3050 8 GB con offload (0,79× tiempo real, por debajo de tiempo real).
- RAM recomendada: 16 GB con residencia completa en VRAM; 24–32 GB con offload en GPU de 8 GB.
- Espacio en disco: 16,08 GiB (14,62 GiB del LLM + 1,46 GiB del códec), 17,3 GB de repositorio en Hugging Face.
- Despliegue: motor Say-A Native Engine (`applepines/say-a`). Las alternativas habituales como llama.cpp, vLLM, TGI u Ollama no están documentadas para este formato FITQ 2.0; el autor sí menciona una comparación con GGUF Q4_K ejecutado en `audio.cpp`, lo que sugiere que existen variantes GGUF del modelo base, aunque este checkpoint concreto se distribuye en safetensors para Say-A.

## Comparativa con modelos similares

| Modelo | Cuantización | VRAM pico | c0_KL (↓) | Top-1 (↑) | Velocidad | Licencia |
|---|---|---:|---:|---:|---|---|
| FP8 oficial (`fishaudio/s2-pro`) | FP8 | 36,0–42,2 GiB | 0,00000 | 100,0 % | no disponible | fish-audio-community-license-v1.0 |
| Say-A FITQ 2.0 3.20bpw (este) | FITQ 2.0 3,20 bpw | 14,5–15,4 GiB | 0,01487 | 91,89 % | 5,33× RT en RTX 3090 | fish-audio-community-license-v1.0 |
| Say-A FITQ 2.0 2.13bpw | FITQ 2.0 2,13 bpw | 10,3–11,2 GiB | 0,02580 | 87,79 % | no disponible | fish-audio-community-license-v1.0 |
| INT8 (ComfyUI) | INT8 | 21,74 GiB (offload) | 0,00432 | 95,12 % | no disponible | fish-audio-community-license-v1.0 |
| GGUF Q4_K (audio.cpp) | Q4_K | 20,7–23,1 GiB | 0,01722 | 90,33 % | no disponible | fish-audio-community-license-v1.0 |

La comparativa frente a otros modelos TTS de clonación de voz (por ejemplo, XTTS, F5-TTS o CosyVoice) no está disponible en la información proporcionada. Frente a las otras cuantizaciones del mismo modelo base, la FITQ 2.0 a 3,20 bpw ofrece el mejor equilibrio de VRAM y fidelidad: reduce el pico a menos de la mitad que el FP8 oficial y por debajo del Q4_K e INT8, con un KL c0 de 0,01487, ligeramente mejor que el Q4_K (0,01722).

## Limitaciones y advertencias

- Licencia: `fish-audio-community-license-v1.0` (etiqueta `license: other`). Es una licencia comunitaria, no estándar; conviene revisar sus términos antes de cualquier uso comercial, ya que no se detallan en la información disponible.
- Idiomas: la evaluación cubre coreano, japonés e inglés; el comportamiento en otros idiomas no está documentado.
- Rendimiento en GPU de 8 GB: con offload automático la velocidad cae a 0,79× tiempo real (58,96 ms por paso en RTX 3050 8 GB), insuficiente para aplicaciones en tiempo real o interactivas.
- Riesgo de artefactos de cuantización: con top-1 del 91,89 % frente al FP8 oficial, existe una pérdida medible de fidelidad respecto al modelo sin cuantizar; para aplicaciones críticas de voz puede preferirse el FP8 o el INT8.
- Fidelidad evaluada con métricas automáticas (WavLM SIM-o, UTMOS, DNSMOS, Whisper) e intervalos de confianza, no con estudios perceptivos formales a gran escala; los valores absolutos de esas métricas no se publican en la información disponible.
- Uso dual de la clonación de voz: la clonación de voz plantea riesgos de suplantación; es responsabilidad del desplegador aplicar salvaguardas y consentimiento.
- Documentación escasa de detalles técnicos del modelo base: no hay información sobre parámetros, contexto, arquitectura interna ni proceso de entrenamiento, lo que dificulta evaluaciones independientes.
- Repositorio recién creado (28-12-2026) con 0 descargas y 0 likes: sin validación de la comunidad ni issues públicos a la fecha de la ficha.
- Dependencia de un motor propio (Say-A): el checkpoint FITQ 2.0 no es portable a runtimes estándar sin reconversión.

## Enlaces

- Hugging Face: https://huggingface.co/applepines/drama3-fitq2-3.20bpw
- Repositorio del motor Say-A: https://github.com/applepines/say-a
- Modelo base: https://huggingface.co/fishaudio/s2-pro
- Muestras de audio (comparativa FP8/INT8/FITQ): https://huggingface.co/applepines/drama3-fitq2-3.20bpw/tree/main/demos
- Script de fidelidad teacher-forced: https://huggingface.co/applepines/drama3-fitq2-3.20bpw/resolve/main/scripts/fidelity_compare.py
- Licencia: https://huggingface.co/applepines/drama3-fitq2-3.20bpw/blob/main/LICENSE
