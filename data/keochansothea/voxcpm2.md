# keochansothea/VoxCPM2

## Resumen

VoxCPM2 es un modelo de síntesis de voz (text-to-speech) de tipo diffusion autoregressive y sin tokenizer, desarrollado por el equipo OpenBMB (repo original `openbmb/VoxCPM2`; esta ficha corresponde al espejo subido por el usuario `keochansothea`). Con 2.290.004.544 parámetros (~2B) y un backbone basado en MiniCPM-4, genera audio a 48 kHz a partir de texto en 30 idiomas sin necesidad de etiqueta de idioma.

Su propuesta diferencial es combinar tres modos de control de voz: diseño de voz a partir de una descripción en lenguaje natural (sin audio de referencia), clonación controlable con guía de estilo y clonación de alta fidelidad con audio de referencia más su transcripción. El modelo se entrenó con más de 2 millones de horas de habla multilingüe y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial.

Es relevante ahora porque ofrece salida a 48 kHz con superresolución integrada en su AudioVAE V2 (entrada de 16 kHz, salida de 48 kHz sin upsampler externo), streaming en tiempo real con un RTF de ~0.30 en RTX 4090 (~0.13 con Nano-vLLM) y un requisito de VRAM de aproximadamente 8 GB en bfloat16, lo que lo sitúa al alcance de GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion autoregressive sin tokenizer (LocEnc → TSLM → RALM → LocDiT), backbone MiniCPM-4, AudioVAE V2 |
| Parametros totales | 2.290.004.544 (~2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens de secuencia máxima; tasa de tokens del LM de 6,25 Hz |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | 30 idiomas: árabe, birmano, chino, danés, neerlandés, inglés, finés, francés, alemán, griego, hebreo, hindi, indonesio, italiano, japonés, jemer, coreano, lao, malayo, noruego, polaco, portugués, ruso, español, suajili, sueco, tagalo, tailandés, turco y vietnamita; además 9 dialectos del chino (sichuanés, cantonés, wu, dongbei, henanés, shaanxi, shandong, tianjin, min nan) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 5,0 GB) |

## Arquitectura y entrenamiento

VoxCPM2 es un modelo de TTS diffusion autoregressive sin tokenizer, organizado en cuatro etapas: LocEnc, TSLM (language model temporal), RALM y LocDiT (diffusion transformer local). El backbone del language model está basado en MiniCPM-4 y suma 2B parámetros en total. El componente de audio es AudioVAE V2, con codificación y decodificación asimétricas: acepta audio de referencia a 16 kHz y produce salida a 48 kHz mediante superresolución integrada, sin necesidad de un upsampler externo. El LM opera a una tasa de 6,25 tokens por segundo y admite secuencias de hasta 8192 tokens.

El entrenamiento se realizó sobre más de 2 millones de horas de habla multilingüe. La model card no detalla la composición exacta del dataset, el número de tokens de texto ni si se aplicaron etapas de RLHF o DPO. El modelo soporta fine-tuning completo (SFT), aunque la descripción de la model card se corta en ese punto y no se detallan los hiperparámetros del procedimiento.

## Capacidades

- Síntesis de voz multilingüe en 30 idiomas sin etiqueta de idioma: el texto de entrada se detecta y procesa directamente.
- Diseño de voz (voice design) a partir de una descripción en lenguaje natural entre paréntesis al inicio del texto (género, edad, tono, emoción, ritmo), sin audio de referencia.
- Clonación controlable: clonación de una voz a partir de un clip corto, con guía de estilo opcional para modular emoción, ritmo y expresión manteniendo el timbre.
- Clonación de alta fidelidad (ultimate cloning): audio de referencia más su transcripción exacta, con reproducción fiel de matices vocales.
- Salida a 48 kHz con calidad de estudio a partir de referencias de 16 kHz.
- Síntesis consciente del contexto: infiere prosodia y expresividad a partir del contenido del texto.
- Streaming en tiempo real mediante `generate_streaming`, con RTF de ~0.30 en RTX 4090 y ~0.13 con Nano-vLLM.
- Control de inferencia mediante `cfg_value` (guidance) y `inference_timesteps` (pasos de diffusion).
- Dialectos del chino: sichuanés, cantonés, wu, dongbei, henanés, shaanxi, shandong, tianjin y min nan.
- No dispone de tool calling, function calling ni razonamiento multi-paso: es un modelo específico de TTS, no un modelo de lenguaje conversacional.

## Casos de uso

- Audiolibros y narración automatizada: el modelo acepta textos largos (hasta 8192 tokens de secuencia) y mantiene una voz consistente mediante clonación con audio de referencia; la salida a 48 kHz evita postprocesado de audio.
- Atención al cliente con voz sintética: la clonación controlable permite fijar el timbre de la marca y ajustar el estilo (ritmo, emoción) según el contexto de la conversación, con streaming para respuestas de baja latencia.
- Doblaje y localización de contenidos: con 30 idiomas y clonación de voz, se puede doblar un vídeo manteniendo el timbre del hablante original en el idioma destino.
- Generación de voces para videojuegos y avatares: el modo voice design permite crear voces nuevas a partir de una descripción textual, sin necesidad de grabar a un actor de doblaje.
- Accesibilidad y lectura de pantalla: síntesis en tiempo real (RTF ~0.13 con Nano-vLLM) adecuada para lectores de pantalla y asistentes por voz en dispositivos con GPU de gama media.
- Producción de audio publicitario y podcasts: el control de estilo y la salida a 48 kHz permiten generar locuciones con matices de emoción y ritmo ajustables por parámetros.
- Asistentes de voz embebidos en aplicaciones: el requisito de ~8 GB de VRAM en bfloat16 permite desplegarlo en GPUs de consumo (por ejemplo, RTX 4090) para prototipos y producción de baja escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que VoxCPM2 alcanza resultados "state-of-the-art o competitivos" en benchmarks de TTS zero-shot y controlable (Seed-TTS-eval, CV3-eval, InstructTTSEval, MiniMax Multilingual Test), pero remite al repositorio de GitHub para las tablas completas y no incluye cifras en la información proporcionada.

Datos de rendimiento sí disponibles en la model card:

| Metrica | Valor |
|---|---|
| RTF en NVIDIA RTX 4090 (estándar) | ~0,30 |
| RTF en NVIDIA RTX 4090 (Nano-VLLM) | ~0,13 |
| VRAM estimada | ~8 GB |
| dtype | bfloat16 |

## Requisitos de hardware

- VRAM estimada para inferencia: ~8 GB en bfloat16, según la model card.
- GPU recomendadas: NVIDIA RTX 4090 (referencia de los datos de RTF); no se especifican otras GPU en la información disponible.
- GPU de consumo: cabe en GPUs consumer de gama alta con al menos 8 GB de VRAM (por ejemplo, RTX 4090); no se confirma compatibilidad con GPUs de gama media o inferior.
- Opciones de despliegue: librería `voxcpm` (Python ≥ 3.10, PyTorch ≥ 2.5.0, CUDA ≥ 12.0) y Nano-VLLM (repositorio `a710128/nanovllm-voxcpm`) para aceleración. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de ~0,30 en RTX 4090 en modo estándar y ~0,13 con Nano-VLLM; el modo streaming está soportado mediante `generate_streaming`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible elaborar una comparativa cuantitativa fiable. Como referencia cualitativa, la model card cita los benchmarks Seed-TTS-eval, CV3-eval, InstructTTSEval y MiniMax Multilingual Test, que son los conjuntos de evaluación habituales para TTS zero-shot y controlable, pero no se incluyen resultados numéricos de VoxCPM2 ni de los modelos con los que se compara.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos específicos del modelo.
- Riesgo de alucinación: no disponible; no se documenta el comportamiento ante textos ambiguos o fuera de dominio.
- Limitaciones de contexto o idioma: la secuencia máxima es de 8192 tokens a una tasa de 6,25 Hz; no se detallan limitaciones por idioma más allá de la lista de 30 idiomas y 9 dialectos del chino.
- Restricciones de licencia: Apache-2.0, uso comercial permitido; no se indican restricciones adicionales.
- Caveats para producción: la model card no documenta el impacto del uso de clonación de voz en términos de consentimiento o derechos de imagen; el modelo se publica en un repositorio espejo (`keochansothea/VoxCPM2`, 0 descargas y 0 likes en el momento de la consulta) y el código de ejemplo apunta al repositorio original `openbmb/VoxCPM2`, por lo que conviene verificar la procedencia de los pesos antes de usarlos en producción.
- No se documentan requisitos de cuantización ni formatos alternativos a safetensors/bfloat16.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/keochansothea/VoxCPM2
- Repositorio original en Hugging Face (referenciado en el código de ejemplo): https://huggingface.co/openbmb/VoxCPM2
- GitHub: https://github.com/OpenBMB/VoxCPM
- Documentación: https://voxcpm.readthedocs.io/en/latest/
- Demo en vivo (Hugging Face Spaces): https://huggingface.co/spaces/OpenBMB/VoxCPM-Demo
- Página de muestras de audio: https://openbmb.github.io/voxcpm2-demopage
- Discord: https://discord.gg/KZUx7tVNwz
- Wiki de MiniCPM: https://openbmb.cn/docs/
- Nano-VLLM para VoxCPM: https://github.com/a710128/nanovllm-voxcpm
- Paper (arXiv:2509.24650): https://arxiv.org/abs/2509.24650
