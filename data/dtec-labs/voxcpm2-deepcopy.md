# dtec-labs/VoxCPM2-DeepCopy

## Resumen

VoxCPM2 es un modelo de síntesis de voz (text-to-speech) de tipo difusión autorregresiva sin tokenizador, desarrollado por OpenBMB y distribuido en el repositorio de Hugging Face por dtec-labs bajo el identificador `dtec-labs/VoxCPM2-DeepCopy`. Con 2.290.004.544 parámetros (aproximadamente 2B), está construido sobre un backbone derivado de MiniCPM-4 y combina un codificador local, un modelo de lenguaje temporal, un modelo de lenguaje autorregresivo y un decodificador de difusión local para generar audio a 48 kHz.

El modelo aborda tres problemas clásicos de la síntesis de voz: la cobertura multilingüe (30 idiomas sin necesidad de etiqueta de idioma), el clonado de voz (desde un clip corto, con control de estilo opcional o con transcripción de referencia para máxima fidelidad) y el diseño de voces nuevas a partir de una descripción en lenguaje natural, sin audio de referencia. Su salida a 48 kHz se obtiene mediante superresolución integrada en el AudioVAE V2, que acepta referencias de 16 kHz.

Es relevante ahora por su licencia Apache-2.0 (uso comercial sin restricciones), su reducido requisito de VRAM (~8 GB) y su capacidad de streaming en tiempo real, con un RTF de ~0.30 en una RTX 4090 y ~0.13 con aceleración mediante Nano-VLLM. Entrenado con más de 2 millones de horas de habla multilingüe, se posiciona como una alternativa abierta a sistemas TTS propietarios para despliegues en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión autorregresiva sin tokenizador (LocEnc → TSLM → RALM → LocDiT), backbone basado en MiniCPM-4 |
| Parametros totales | 2.290.004.544 (~2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (secuencia máxima del modelo de lenguaje, tasa de 6,25 Hz) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; el repo no detalla variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | 30: árabe, birmano, chino, danés, neerlandés, inglés, finés, francés, alemán, griego, hebreo, hindi, indonesio, italiano, japonés, jemer, coreano, lao, malayo, noruego, polaco, portugués, ruso, español, suajili, sueco, tagalo, tailandés, turco y vietnamita; además de dialectos chinos (sichuanés, cantonés, wu, dongbei, henan, shaanxi, shandong, tianjin, minnan) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 5,0 GB) |

## Arquitectura y entrenamiento

VoxCPM2 emplea una arquitectura de difusión autorregresiva sin tokenizador organizada en cuatro componentes: LocEnc (codificador local), TSLM (modelo de lenguaje temporal), RALM (modelo de lenguaje autorregresivo) y LocDiT (decodificador de difusión local). El backbone se basa en MiniCPM-4 y el modelo opera con una tasa de tokens de lenguaje de 6,25 Hz sobre una secuencia máxima de 8192 tokens, lo que permite sintetizar utterances de duración considerable manteniendo coherencia prosódica.

El audio se gestiona mediante AudioVAE V2, un VAE de audio con codificación y decodificación asimétricas que acepta referencias de 16 kHz y genera salida a 48 kHz mediante superresolución integrada, sin necesidad de un upsampler externo. El entrenamiento se realizó sobre más de 2 millones de horas de habla multilingüe. La model card menciona soporte de ajuste fino (SFT completo), aunque el texto disponible se interrumpe y no detalla la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Síntesis de voz multilingüe en 30 idiomas sin etiqueta de idioma: el texto de entrada se procesa directamente en el idioma detectado.
- Diseño de voz (voice design): generación de una voz nueva a partir de una descripción en lenguaje natural (género, edad, tono, emoción, ritmo), sin audio de referencia.
- Clonado de voz controlable: clonación desde un clip corto con guía de estilo opcional para modular emoción, ritmo y expresión preservando el timbre.
- Clonado de máxima fidelidad (ultimate cloning): audio de referencia más su transcripción para clonación por continuación de audio, reproduciendo matices vocales.
- Salida de audio a 48 kHz con calidad de estudio a partir de referencias de 16 kHz.
- Síntesis consciente del contexto: inferencia automática de prosodia y expresividad a partir del contenido del texto.
- Streaming en tiempo real con RTF de ~0.30 en RTX 4090 y ~0.13 con Nano-VLLM.
- Ajuste fino Supervisado (SFT) completo soportado.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje general).

## Casos de uso

- Audiolibros y narración automatizada: el modelo infiere prosodia y expresividad del texto, y su ventana de 8192 tokens a 6,25 Hz permite sintetizar pasajes largos manteniendo coherencia tonal entre frases.
- Doblaje y localización multilingüe: con 30 idiomas y clonado controlable, se puede preservar el timbre del actor original y adaptar emoción y ritmo al idioma destino en un mismo pipeline.
- Asistentes de voz en atención al cliente: el streaming con RTF ~0.30 en RTX 4090 posibilita respuestas habladas de baja latencia; el diseño de voz permite crear una identidad sonora de marca sin grabar a un actor.
- Accesibilidad y lectura de contenido: conversión de artículos, documentos o interfaces a voz natural en 30 idiomas, con voces personalizadas mediante descripción en lenguaje natural.
- Creación de contenido y podcasting: generación de voces sintéticas nuevas (voice design) para locuciones, cuñas o personajes, sin necesidad de referencia de audio.
- Videojuegos y experiencias interactivas: clonado de voz de actores con control de estilo para generar líneas de diálogo variables en tiempo real, con salida a 48 kHz integrada en el motor.
- Preservación de voz personal: clonado de máxima fidelidad a partir de un clip y su transcripción para mantener el timbre en aplicaciones de comunicación asistida.

## Benchmarks y rendimiento

La model card indica que VoxCPM2 alcanza resultados de estado del arte o competitivos en los benchmarks principales de TTS zero-shot y controlable (Seed-TTS-eval, CV3-eval, InstructTTSEval y MiniMax Multilingual Test), pero remite al repositorio de GitHub para las tablas completas y no incluye cifras en la información disponible.

| Benchmark | Resultado |
|---|---|
| Seed-TTS-eval | no disponible (remite al repositorio GitHub) |
| CV3-eval | no disponible (remite al repositorio GitHub) |
| InstructTTSEval | no disponible (remite al repositorio GitHub) |
| MiniMax Multilingual Test | no disponible (remite al repositorio GitHub) |
| RTF en RTX 4090 | ~0.30 estándar / ~0.13 con Nano-VLLM |

## Requisitos de hardware

- VRAM estimada: ~8 GB según la model card, con pesos en bfloat16.
- GPU recomendadas: NVIDIA RTX 4090 (RTF ~0.30, ~0.13 con Nano-VLLM); se requiere CUDA ≥ 12.0 y PyTorch ≥ 2.5.0, Python ≥ 3.10.
- Cabe en GPU de consumo: sí, con ~8 GB de VRAM es viable en RTX 4090 y en tarjetas de gama alta con 8 GB o más.
- Opciones de despliegue: librería `voxcpm` (pip install voxcpm), con soporte de streaming mediante `generate_streaming`; aceleración con Nano-VLLM. No se documentan integraciones con llama.cpp, Ollama o TGI.
- Latencia y throughput: RTF ~0.30 en RTX 4090 (aproximadamente 3,3 veces más rápido que tiempo real) y ~0.13 con Nano-VLLM (unas 7,7 veces tiempo real).

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de parámetros, contexto ni benchmarks de modelos alternativos de TTS de la misma categoría, por lo que la comparación cuantitativa no está disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VoxCPM2 | ~2B | 8192 tokens (6,25 Hz) | Apache-2.0 | Hugging Face (`dtec-labs/VoxCPM2-DeepCopy`, `openbmb/VoxCPM2`) |
| Alternativas de TTS open source | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos específicos en la información disponible; al entrenarse con 2 millones de horas de habla multilingüe, es previsible que herede sesgos de acento, género y registro del corpus, pero no hay datos publicados al respecto.
- Riesgo de alucinación en el sentido de prosodia o pronunciación incorrecta en textos ambiguos, nombres propios o idiomas con menor representación en el corpus; no se cuantifica.
- El clonado de voz plantea riesgos de suplantación de identidad y uso indebido; la licencia Apache-2.0 no impone restricciones técnicas, por lo que la responsabilidad ética y legal recae en el desplegador.
- La model card no detalla los tipos de cuantización disponibles ni variantes GGUF, lo que limita el despliegue en entornos sin GPU NVIDIA.
- El identificador `dtec-labs/VoxCPM2-DeepCopy` tiene solo 18 descargas y 0 likes, y fue creado el 2026-12-02; conviene verificar que los pesos coinciden con el modelo original `openbmb/VoxCPM2` antes de usarlo en producción.
- El texto de la model card sobre ajuste fino está truncado; no se confirma el procedimiento completo de SFT ni los requisitos de datos.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no debe emplearse como modelo de lenguaje general.

## Enlaces

- Hugging Face: https://huggingface.co/dtec-labs/VoxCPM2-DeepCopy
- Modelo original en Hugging Face: https://huggingface.co/openbmb/VoxCPM2
- Repositorio GitHub: https://github.com/OpenBMB/VoxCPM
- Documentación: https://voxcpm.readthedocs.io/en/latest/
- Demo en vivo: https://huggingface.co/spaces/OpenBMB/VoxCPM-Demo
- Página de muestras de audio: https://openbmb.github.io/voxcpm2-demopage
- Discord: https://discord.gg/KZUx7tVNwz
- Wiki MiniCPM: https://openbmb.cn/docs/
- Acelerador Nano-VLLM: https://github.com/a710128/nanovllm-voxcpm
- Paper (arXiv): https://arxiv.org/abs/2509.24650
