# dkXKwPKhQc50W/VoxCPM2

## Resumen

VoxCPM2 es un modelo de síntesis de voz (text-to-speech) de 2.290 millones de parámetros desarrollado por OpenBMB (el repositorio de referencia es `OpenBMB/VoxCPM`, aunque esta copia concreta se publica bajo el espacio `dkXKwPKhQc50W`). Se presenta como un sistema TTS "tokenizer-free" de tipo diffusion autoregressive que cubre 30 idiomas, genera audio a 48 kHz y se ha entrenado sobre más de 2 millones de horas de habla multilingüe. Su propuesta diferencial es combinar clonación de voz controlable, diseño de voz a partir de descripción en lenguaje natural y salida de estudio sin necesidad de upsampler externo.

El modelo se apoya en un backbone derivado de MiniCPM-4 y en una arquitectura en cascada (LocEnc → TSLM → RALM → LocDiT) con un VAE de audio asimétrico (AudioVAE V2) que acepta referencias a 16 kHz y produce 48 kHz. Frente a los TTS clásicos basados en tokens discretos, VoxCPM2 evita el tokenizador de audio, lo que según el autor reduce artefactos de cuantización y mejora la naturalidad en la prosodia.

Es relevante ahora porque ofrece licencia Apache-2.0 (uso comercial sin restricciones), requisitos de VRAM moderados (~8 GB) y streaming en tiempo real con un RTF de ~0.30 en una RTX 4090, lo que lo sitúa en el rango de modelos desplegables en hardware consumer para aplicaciones de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion autoregressive sin tokenizador (LocEnc → TSLM → RALM → LocDiT), backbone basado en MiniCPM-4 |
| Parametros totales | 2.290.004.544 (~2,29 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (secuencia máxima del LM) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | 30: ar, my, zh, da, nl, en, fi, fr, de, el, he, hi, id, it, ja, km, ko, lo, ms, no, pl, pt, ru, es, sw, sv, tl, th, tr, vi; además de dialectos del chino (sichuanés, cantonés, wu, dongbei, henan, shaanxi, shandong, tianjin, minnan) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 5,0 GB, dtype bfloat16) |

## Arquitectura y entrenamiento

VoxCPM2 es un TTS de difusión autoregresiva sin tokenizador de audio. La cadena de cómputo descrita en la model card encadena cuatro componentes: LocEnc (codificador local), TSLM (modelo de lenguaje temporal sobre el backbone MiniCPM-4), RALM (modelo autorregresivo de audio) y LocDiT (decodificador de difusión local). El modelo de lenguaje opera a una tasa de 6,25 Hz (tokens de LM por segundo de audio), lo que reduce la longitud de secuencia frente a esquemas de tokens de audio de mayor frecuencia. El decodificador de audio es un VAE asimétrico, AudioVAE V2, que codifica a 16 kHz y decodifica a 48 kHz con superresolución integrada, evitando un upsampler externo.

El entrenamiento se realizó sobre más de 2 millones de horas de habla multilingüe, según el autor. La model card no detalla la composición exacta del dataset, el número de tokens de texto ni si hubo etapas de RLHF o DPO; tampoco especifica la receta de alineación. Sí se documenta soporte de fine-tuning completo (SFT) y LoRA con tan solo 5-10 minutos de audio, lo que sugiere que el modelo base está pensado para adaptación rápida a voces concretas.

Entre las innovaciones técnicas destacan: la ausencia de tokenizador de audio (evita la pérdida de información del codec discreto), la síntesis consciente del contexto (infiere prosodia y expresividad del propio texto), el diseño de voz mediante descripción entre paréntesis al inicio del texto y la clonación en tres modos (básica, controlable con estilo y "ultimate" con audio + transcripción).

## Capacidades

- Generación de voz multilingüe en 30 idiomas sin etiqueta de idioma explícita; el texto de entrada determina el idioma.
- Diseño de voz (voice design): genera una voz nueva a partir de una descripción en lenguaje natural (género, edad, tono, emoción, ritmo) sin audio de referencia.
- Clonación de voz controlable: clona el timbre desde un clip corto y permite modular emoción, ritmo y expresión mediante directrices de estilo.
- Clonación "ultimate": con audio de referencia y su transcripción reproduce matices vocales con alta fidelidad (continuación de audio).
- Salida de audio a 48 kHz con superresolución integrada desde referencias de 16 kHz.
- Síntesis consciente del contexto: ajusta prosodia y expresividad según el contenido textual.
- Streaming en tiempo real con generación por chunks (`generate_streaming`).
- Soporte de dialectos del chino (sichuanés, cantonés, wu, dongbei, henan, shaanxi, shandong, tianjin, minnan).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia de voz para clonación.

## Casos de uso

- Audiolibros y narración automatizada: el modelo infiere prosodia y expresividad del texto y mantiene coherencia de timbre en pasajes largos, lo que permite narrar capítulos completos con una sola voz clonada.
- Doblaje y localización multilingüe: con 30 idiomas y clonación controlable, se puede preservar el timbre del actor original y ajustar emoción y ritmo por idioma, reduciendo el coste frente al doblaje tradicional.
- Asistentes de voz y atención al cliente: el streaming con RTF ~0,30 en RTX 4090 y ~0,13 con Nano-vLLM permite respuestas de voz en tiempo real en sistemas conversacionales multi-turno.
- Accesibilidad y lectura de pantalla: síntesis de alta calidad (48 kHz) para usuarios con discapacidad visual, con voces personalizadas mediante voice design según preferencias del usuario.
- Creación de contenido y podcasts: generación de voces sintéticas con estilos definidos por descripción (edad, tono, emoción) sin necesidad de grabar referencias, útil para prototipado rápido de personajes.
- Videojuegos y experiencias interactivas: clonación de voces de personajes con control de emoción y ritmo, integrable en motores que requieran streaming de audio de baja latencia.
- Prototipado de productos de voz: fine-tuning LoRA con 5-10 minutos de audio permite adaptar el modelo a una marca o locutor concreto en pocas horas de GPU.

## Benchmarks y rendimiento

La model card indica que VoxCPM2 alcanza resultados "state-of-the-art o competitivos" en los benchmarks principales de TTS zero-shot y controlable (Seed-TTS-eval, CV3-eval, InstructTTSEval y MiniMax Multilingual Test), pero remite las tablas completas al repositorio de GitHub y no incluye cifras numéricas en la información disponible.

| Benchmark | Resultado |
|---|---|
| Seed-TTS-eval | no disponible (remite al repositorio) |
| CV3-eval | no disponible (remite al repositorio) |
| InstructTTSEval | no disponible (remite al repositorio) |
| MiniMax Multilingual Test | no disponible (remite al repositorio) |
| RTF en RTX 4090 | ~0,30 estándar; ~0,13 con Nano-vLLM |

## Requisitos de hardware

- VRAM estimada: ~8 GB según la model card (pesos en bfloat16, ~4,6 GB de parámetros más estados de activación y VAE de audio).
- GPU recomendadas: NVIDIA RTX 4090 para RTF ~0,30; el autor reporta ~0,13 con la integración Nano-vLLM.
- Cabe en GPU consumer: sí, con ~8 GB de VRAM es viable en RTX 3080/4070/4080/4090 y GPUs de gama alta con 8 GB o más.
- Opciones de despliegue: paquete oficial `voxcpm` (`pip install voxcpm`), con requisitos Python ≥ 3.10, PyTorch ≥ 2.5.0 y CUDA ≥ 12.0; integración con Nano-vLLM para aceleración. No se documentan soportes oficiales de llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF ~0,30 en RTX 4090 (inferencia más rápida que tiempo real) y ~0,13 con Nano-vLLM; soporte de streaming por chunks.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos numéricos de modelos comparables (parámetros, contexto, benchmarks, licencia) para construir una tabla rigurosa. Los benchmarks de referencia que el autor menciona (Seed-TTS-eval, CV3-eval, InstructTTSEval, MiniMax Multilingual Test) permitirían comparar contra otros TTS zero-shot, pero sus cifras no están incluidas en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VoxCPM2 | ~2,29 B | 8192 tokens | Apache-2.0 | Hugging Face / GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de uso indebido de clonación de voz: la clonación de alta fidelidad ("ultimate") exige consentimiento explícito del hablante y cumplimiento de la normativa de protección de datos y de derechos de imagen; la licencia Apache-2.0 no exime de estas obligaciones legales.
- Sesgos: no se documenta en la información disponible un análisis de sesgos por género, edad, acento o idioma; la cobertura de 30 idiomas no garantiza calidad homogénea entre ellos.
- Alucinación y artefactos: como modelo generativo de audio, puede producir prosodia incorrecta, pronunciaciones erróneas en nombres propios o palabras poco frecuentes, y artefactos en textos muy largos o con caracteres especiales.
- Límite de contexto: 8192 tokens de LM a 6,25 Hz implican una duración máxima de audio acotada por secuencia; para textos muy largos será necesario trocear y gestionar la coherencia entre fragmentos.
- Idiomas: aunque se listan 30, no se especifica el volumen de datos por idioma; es previsible un rendimiento inferior en idiomas de bajos recursos (por ejemplo, birmano, jemer, lao o suajili) frente a chino e inglés.
- Cuantización: no se publican variantes cuantizadas oficiales; el despliegue en GPUs con menos de ~8 GB requerirá cuantización propia no validada por el autor.
- Repositorio: esta copia concreta (`dkXKwPKhQc50W/VoxCPM2`) tiene 0 descargas y 0 likes en el momento de la consulta; para producción conviene verificar la procedencia y preferir el repositorio oficial `openbmb/VoxCPM2` referenciado en el código de ejemplo.
- Fine-tuning: el ajuste LoRA con 5-10 minutos de audio puede sobreajustar y degradar la generalización multilingüe si el corpus es muy reducido o de baja calidad.

## Enlaces

- Hugging Face (esta copia): https://huggingface.co/dkXKwPKhQc50W/VoxCPM2
- Repositorio oficial en Hugging Face (referenciado en el código): https://huggingface.co/openbmb/VoxCPM2
- GitHub: https://github.com/OpenBMB/VoxCPM
- Documentación: https://voxcpm.readthedocs.io/en/latest/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/OpenBMB/VoxCPM-Demo
- Página de muestras de audio: https://openbmb.github.io/voxcpm2-demopage
- Discord: https://discord.gg/KZUx7tVNwz
- Nano-vLLM para VoxCPM: https://github.com/a710128/nanovllm-voxcpm
- Paper (arXiv): https://arxiv.org/abs/2509.24650
