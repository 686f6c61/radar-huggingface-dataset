# biali/VoxCPM2

## Resumen

VoxCPM2 es un modelo de síntesis de voz (text-to-speech) de tipo difusión autorregresiva y sin tokenizador, desarrollado por el equipo OpenBMB y publicado bajo el identificador biali/VoxCPM2 en Hugging Face. Con 2.290.004.544 parámetros (aproximadamente 2B) y un backbone basado en MiniCPM-4, resuelve la generación de voz multilingüe de alta fidelidad con clonación y diseño de voz controlables, sin necesidad de etiquetas de idioma en la entrada.

Su relevancia actual radica en tres factores: cubre 30 idiomas (incluidos dialectos del chino), produce audio a 48 kHz mediante un VAE de audio con superresolución integrada y ofrece streaming en tiempo real con un factor de tiempo real (RTF) de ~0.30 en una RTX 4090, que baja a ~0.13 con Nano-VLLM. Todo ello con licencia Apache-2.0, lo que lo hace apto para uso comercial.

La arquitectura combina un codificador local (LocEnc), un modelo de lenguaje de texto-habla (TSLM), un modelo autorregresivo de audio (RALM) y un decodificador de difusión local (LocDiT), con una tasa de tokens de lenguaje de 6.25 Hz y una longitud máxima de secuencia de 8192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion autorregresiva sin tokenizador (LocEnc → TSLM → RALM → LocDiT), backbone MiniCPM-4 |
| Parametros totales | 2.290.004.544 (~2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens de secuencia máxima |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | 30 idiomas: zh, en, ar, my, da, nl, fi, fr, de, el, he, hi, id, it, ja, km, ko, lo, ms, no, pl, pt, ru, es, sw, sv, tl, th, tr, vi; mas dialectos del chino (sichuanes, cantonés, wu, dongbei, henan, shaanxi, shandong, tianjin, minnan) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 5.0 GB) |

## Arquitectura y entrenamiento

VoxCPM2 es un modelo de difusión autorregresiva sin tokenizador. El pipeline interno se organiza en cuatro componentes: LocEnc (codificador local), TSLM (modelo de lenguaje texto-habla), RALM (modelo autorregresivo de audio) y LocDiT (decodificador de difusión local). El backbone está basado en MiniCPM-4 y suma un total de 2B parámetros. La generación de audio se apoya en AudioVAE V2, un VAE de audio asimétrico que acepta referencia de 16 kHz y produce salida a 48 kHz mediante superresolución integrada, sin necesidad de un upsampler externo. La tasa de tokens del modelo de lenguaje es de 6.25 Hz y la secuencia máxima es de 8192 tokens.

El entrenamiento se realizó sobre más de 2 millones de horas de datos de habla multilingüe. La model card no detalla la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. Entre las innovaciones técnicas destacables están la inferencia en streaming con RTF de ~0.30 en RTX 4090 (~0.13 con Nano-VLLM), el diseño de voz a partir de descripción en lenguaje natural sin audio de referencia, y la clonación controlable con guía de estilo (emoción, ritmo, expresión) preservando el timbre. El modelo se distribuye en bfloat16 y requiere aproximadamente 8 GB de VRAM.

## Capacidades

- Generación de voz multilingüe en 30 idiomas sin etiqueta de idioma, incluyendo dialectos del chino.
- Diseño de voz (voice design): creación de una voz nueva a partir de una descripción en lenguaje natural (género, edad, tono, emoción, ritmo) sin audio de referencia.
- Clonación controlable: clonación de cualquier voz a partir de un clip corto, con guía de estilo opcional para modular emoción, ritmo y expresión manteniendo el timbre.
- Clonación de máxima fidelidad (ultimate cloning): con audio de referencia y su transcripción exacta, reproduciendo matices vocales.
- Salida de audio a 48 kHz con calidad de estudio, partiendo de referencia de 16 kHz gracias a AudioVAE V2.
- Síntesis consciente del contexto: infiere prosodia y expresividad a partir del contenido del texto.
- Streaming en tiempo real mediante `generate_streaming`.
- Control de generación mediante parámetros como `cfg_value` e `inference_timesteps`.
- Soporte de ajuste fino (SFT completo, según la model card).

## Casos de uso

- Atención al cliente automatizada: el modelo puede sintetizar respuestas en 30 idiomas sin etiqueta de idioma, lo que simplifica el enrutamiento multilingüe en centros de contacto y permite clonar la voz de un locutor corporativo para mantener coherencia de marca.
- Audiolibros y narración: con 8192 tokens de secuencia máxima y síntesis consciente del contexto, puede narrar pasajes largos infiriendo prosodia adecuada al contenido, y la salida a 48 kHz evita postprocesado de upsampling.
- Doblaje y localización de vídeo: la clonación controlable permite preservar el timbre de un actor mientras se ajusta emoción y ritmo, y el streaming con RTF ~0.13 (Nano-VLLM) facilita la generación casi en tiempo real.
- Asistentes de voz en tiempo real: el modo streaming y el bajo RTF en RTX 4090 (~0.30) permiten integrar el modelo en agentes conversacionales con latencia reducida.
- Diseño de personajes para videojuegos: la función de voice design genera voces nuevas a partir de descripciones textuales, útil para prototipado rápido de personajes sin bancos de audio previos.
- Accesibilidad y lectores de pantalla: la cobertura de 30 idiomas y la salida a 48 kHz permiten generar contenido hablado de alta calidad para usuarios con discapacidad visual en múltiples mercados.
- Generación de contenido publicitario: la clonación de máxima fidelidad con transcripción permite reproducir matices vocales de un locutor concreto para campañas, con licencia Apache-2.0 que habilita uso comercial.

## Benchmarks y rendimiento

La model card indica que VoxCPM2 alcanza resultados de vanguardia o competitivos en los principales benchmarks de TTS zero-shot y controlable, y remite a las tablas completas del repositorio de GitHub para Seed-TTS-eval, CV3-eval, InstructTTSEval y MiniMax Multilingual Test. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~8 GB según la model card (pesos en bfloat16).
- GPU recomendadas: NVIDIA RTX 4090 para streaming en tiempo real (RTF ~0.30 estándar, ~0.13 con Nano-VLLM); no se especifican otras GPU en la información disponible.
- Cabe en GPU de consumo: sí, en tarjetas con al menos ~8 GB de VRAM, como la RTX 4090 citada.
- Opciones de despliegue: paquete `voxcpm` (Python ≥ 3.10, PyTorch ≥ 2.5.0, CUDA ≥ 12.0); aceleración con Nano-VLLM (repositorio `a710128/nanovllm-voxcpm`).
- Latencia y throughput estimados: RTF ~0.30 en RTX 4090 en modo estándar y ~0.13 con Nano-VLLM.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La model card menciona los benchmarks Seed-TTS-eval, CV3-eval, InstructTTSEval y MiniMax Multilingual Test, pero no incluye tablas comparativas con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse con más de 2 millones de horas de habla multilingüe, es razonable esperar sesgos de dominio y de acento no cuantificados.
- Riesgo de alucinación: no aplica en el sentido de texto factual, pero la síntesis puede producir prosodia o pronunciación incorrecta en textos fuera de dominio; no se documenta tasa de error.
- Limitaciones de contexto o idioma: secuencia máxima de 8192 tokens; aunque cubre 30 idiomas, no se detalla la calidad relativa por idioma ni el soporte de code-switching.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones de los datos de entrenamiento no detalladas.
- Caveats para producción: requiere Python ≥ 3.10, PyTorch ≥ 2.5.0 y CUDA ≥ 12.0; la clonación de voz implica riesgos de suplantación y requiere consentimiento y controles de uso; el modelo se distribuye en bfloat16 sin cuantizaciones oficiales documentadas, lo que limita el despliegue en hardware de menor VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/biali/VoxCPM2
- GitHub: https://github.com/OpenBMB/VoxCPM
- Documentación: https://voxcpm.readthedocs.io/en/latest/
- Demo en vivo: https://huggingface.co/spaces/OpenBMB/VoxCPM-Demo
- Página de muestras de audio: https://openbmb.github.io/voxcpm2-demopage
- Discord: https://discord.gg/KZUx7tVNwz
- Wiki de MiniCPM: https://openbmb.cn/docs/
- Nano-VLLM para VoxCPM: https://github.com/a710128/nanovllm-voxcpm
- Paper (arXiv): https://arxiv.org/abs/2509.24650
