# dip999999/whisper2normal

## Resumen

whisper2normal es un modelo de mejora de voz desarrollado por el usuario dip999999 que convierte habla susurrada en ingles en habla natural sonora a 24 kHz. La tarea que aborda es la reconstruccion de voz susurrada (whispered-to-normal speech), un problema de procesamiento de audio en el que la entrada carece de excitacion vocal (pitch y armonicos) y la salida debe recuperar una voz con caracteristicas naturales manteniendo el contenido linguistico.

El modelo combina un nucleo generativo `FlowUNet` de 14,71 millones de parametros entrenado con Optimal-Transport Conditional Flow Matching, condicionado por caracteristicas de un encoder Whisper congelado (`openai/whisper-base`) para el contenido linguistico y por un embedding de hablante de 192 dimensiones obtenido con `speechbrain/spkrec-ecapa-voxceleb`. La salida se sintetiza con el vocoder congelado `charactr/vocos-mel-24khz` (espectrograma mel de 100 bins a 24 kHz).

Es relevante como ejemplo tecnico de aplicacion de flow matching a la sintesis de audio condicionada por hablante y contenido, con un tamano de 14,71M parametros que permite inferencia en GPU consumer, aunque se trata de un modelo de investigacion y demostracion, sin descargas ni validacion externa publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FlowUNet: U-Net 2D tiempo-frecuencia con self-attention axial (`AxialAttention2D`), condicionamiento sinusoidal de timestep y bloques residuales con FiLM; entrenado con Optimal-Transport Conditional Flow Matching |
| Parametros totales | 14,71 millones (parametros entrenables de FlowUNet; el encoder Whisper base, el speaker encoder ECAPA-TDNN y el vocoder Vocos estan congelados y suman parametros adicionales no cuantificados en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; clips de audio de hasta 15 segundos en la demo alojada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (entrenado sobre VCTK) |
| Licencia | MIT |
| Formato de pesos | `best.pt` (PyTorch); no se distribuyen pesos en safetensors ni GGUF segun la informacion disponible |

## Arquitectura y entrenamiento

El nucleo es `FlowUNet`, una U-Net 2D sobre el dominio tiempo-frecuencia con self-attention axial, condicionamiento sinusoidal del timestep y bloques residuales FiLM. Se emplea Optimal-Transport Conditional Flow Matching como objetivo de entrenamiento, lo que permite aprender una trayectoria directa entre la distribucion de entrada y la de voz normal. El contenido linguistico se inyecta mediante caracteristicas del encoder `openai/whisper-base` congelado, interpoladas a la resolucion de tramas mel. El hablante se condiciona con un embedding de 192 dimensiones de `speechbrain/spkrec-ecapa-voxceleb`, con dropout de classifier-free guidance desacoplado que permite generar tanto con condicionamiento de hablante como en modo solo-susurro (`null_spk`). La salida se convierte a audio mediante el vocoder congelado `charactr/vocos-mel-24khz` con 100 bins mel a 24 kHz.

El entrenamiento se realizo sobre el corpus pseudo-susurro derivado de VCTK, en 2x NVIDIA T4 con DDP, durante aproximadamente 6 horas. El checkpoint distribuido (`best.pt`) contiene los pesos EMA. La model card no detalla numero de tokens ni horas de audio de entrenamiento, composicion exacta del dataset ni si se aplico RLHF o DPO (no disponible en la informacion proporcionada).

## Capacidades

- Reconstruccion de voz susurrada a voz natural en ingles, a 24 kHz.
- Condicionamiento por hablante mediante embedding de 192 dimensiones (ECAPA-TDNN).
- Generacion sin condicionamiento de hablante (`null_spk`) usando solo el contenido de Whisper.
- Procesamiento de clips cortos (hasta 15 segundos en la demo alojada).
- Inferencia en PyTorch sobre GPU; el modelo no esta orientado a transcripcion ni a ASR.
- No soporta tool calling, agentes, vision, audio de entrada en otros formatos declarados ni generacion de texto.

## Casos de uso

- Prototipado de accesibilidad vocal: convertir grabaciones susurradas en voz audible para comunicacion asistida en entornos donde no se puede hablar en voz alta, aprovechando el condicionamiento de hablante para conservar la identidad vocal.
- Investigacion en mejora de voz: servir como baseline reproducible de whispered-to-normal speech con Flow Matching para comparar frente a modelos GAN o de difusion en la misma tarea.
- Demostraciones interactivas: integrar el modelo en una demo web con clips de hasta 15 segundos, tal y como plantea la model card, para ensenar reconstruccion de voz en tiempo casi real.
- Generacion de datos sinteticos: producir pares susurro-voz normal para aumentar datasets de ASR o de mejora de voz en ingles, condicionando hablante con VCTK.
- Preservacion de identidad vocal en postproduccion: reconstruir locuciones susurradas manteniendo el embedding de hablante del audio original para doblaje o audiolibros en ingles.
- Evaluacion de vocoders y codecs: usar el pipeline Whisper + FlowUNet + Vocos como banco de pruebas para medir el impacto del vocoder en calidad percibida a 24 kHz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el nucleo FlowUNet tiene 14,71M de parametros y se anaden el encoder Whisper base (~74M), el speaker encoder ECAPA-TDNN y el vocoder Vocos (~13M), por lo que el modelo completo cabe holgadamente en GPU consumer.
- GPU recomendadas: el entrenamiento se hizo en 2x NVIDIA T4 con DDP; para inferencia son adecuadas T4, RTX 3060 o superiores en VRAM, y cualquier A100 o H100 para lotes mayores.
- Cabe en GPU consumer: si, en tarjetas con 6-8 GB o mas de VRAM segun el modelo completo y el tamano de lote.
- Opciones de despliegue: inferencia en PyTorch (los pesos se distribuyen como `best.pt`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no es esperable porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; la model card solo indica soporte de clips de hasta 15 segundos en la demo alojada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / duracion | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| whisper2normal | Flow Matching audio (voz susurrada a normal) | 14,71M entrenables (FlowUNet) + encoders congelados | Clips de hasta 15 s en demo | Ingles | MIT | Hugging Face, 0 descargas |
| Whisper (openai/whisper-base) | ASR transformer | ~74M | 30 s | Multilingue | MIT | Ampliamente disponible |
| Vocos mel 24 kHz | Vocoder GAN | ~13M | No aplica (audio corto) | No aplica | MIT (segun repositorio) | Hugging Face |
| Modelos de whispered-to-normal speech dedicados | Mejora de voz | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de otros modelos directamente comparables de whispered-to-normal speech en la informacion proporcionada; Whisper y Vocos se incluyen como componentes reutilizados del propio pipeline.

## Limitaciones y advertencias

- Entrenado solo con datos pseudo-susurro de VCTK en ingles: el rendimiento fuera del ingles o con ruido de fondo intenso puede degradarse.
- Disenado para clips cortos, hasta 15 segundos en la demo alojada; no hay garantia para audio largo.
- Asume que el susurro y la voz reconstruida comparten velocidad de habla y duracion; no cambia la tasa de locucion.
- Riesgo de alucinacion en el contenido linguistico heredado del encoder Whisper y de artefactos del vocoder, aunque la model card no lo cuantifica.
- Datos de entrenamiento basados en pseudo-susurro (no susurro real), lo que puede introducir diferencias distribucionales frente a grabaciones reales.
- Modelo de investigacion y demostracion; sin descargas ni validacion externa publicada, no recomendado como componente critico de produccion.
- Licencia MIT permite uso comercial, pero sin garantias; revisar los terminos de los modelos congelados (Whisper, ECAPA-TDNN, Vocos) si se redistribuye.

## Enlaces

- Hugging Face: https://huggingface.co/dip999999/whisper2normal
- Encoder de contenido: https://huggingface.co/openai/whisper-base
- Speaker encoder: https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb
- Vocoder: https://huggingface.co/charactr/vocos-mel-24khz
- Dataset VCTK: https://datashare.ed.ac.uk/handle/10283/3443
