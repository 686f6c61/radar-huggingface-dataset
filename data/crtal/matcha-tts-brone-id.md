# crtal/matcha-tts-brone-id

## Resumen

Matcha-TTS BRONE (Indonesian Childlike Mascot Voice) es un modelo de sintesis de voz (text-to-speech) desarrollado por el usuario crtal, consistente en un ajuste fino del modelo acustico Matcha-TTS de shivammehta25. Concretamente, se ha entrenado para reproducir la voz de BRONE (Brawijaya Robot One), el robot mascota oficial de la Universitas Brawijaya, con un timbre infantil y alegre en indonesio.

El modelo emplea una arquitectura de Conditional Flow Matching (CFM) con 18,2 millones de parametros, entrenada sobre 234 clips (aproximadamente 33,5 minutos de audio a 22,05 kHz mono) de voz de mascota. Se distribuye como un checkpoint de PyTorch Lightning (`brone_matcha_ep49.ckpt`, 209 MB) y requiere un vocoder externo (recomendado Vocos 22 kHz de BSC-LT) para convertir los mel-espectrogramas en audio.

Su relevancia es limitada pero especifica: se trata de un modelo de nicho para un caso de uso muy concreto (locucion de un personaje institucional en indonesio), util para proyectos de robotica social, animacion de mascotas digitales o demostraciones academicas. No esta pensado como un TTS generalista multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conditional Flow Matching (Matcha-TTS), modelo acustico mel |
| Parametros totales | 18,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; ventana acustica dependiente de la longitud del texto) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en FP32; no se publican versiones cuantizadas) |
| Idiomas soportados | indonesio (`id`) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch Lightning (`.ckpt`, 209 MB) |
| Frecuencia de muestreo | 22,05 kHz |
| Representacion acustica | mel de 80 bins |
| Vocoder recomendado | Vocos 22 kHz (`BSC-LT/vocos-mel-22khz`); compatible con `hifigan_univ_v1` |
| Fonemizador | IPA indonesio via `espeak-ng` (`id`) con normalizacion Unicode NFC |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Matcha-TTS, un modelo acustico basado en Conditional Flow Matching que genera mel-espectrogramas a partir de secuencias de fonemas IPA. El checkpoint base es `matcha_ljspeech.ckpt` (18,2 M de parametros, 22,05 kHz, 80 bins mel), originalmente entrenado sobre el corpus LJSpeech en ingles. El ajuste fino se realizo sobre 234 clips (unos 33,5 minutos) de voz infantil alegre en indonesio, divididos en 222 clips de entrenamiento y 12 de validacion, con el checkpoint `brone_matcha_ep49.ckpt` seleccionado por mejor perdida de validacion (`loss/val = 2.963`).

El preprocesado convierte texto indonesio a IPA mediante `espeak-ng` con normalizacion Unicode NFC y el cleaner `identity_cleaners`, logrando 0 simbolos fuera del vocabulario IPA de Matcha-TTS. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales; el entrenamiento es supervisado sobre pares texto-audio. Como innovacion practica, la model card recomienda `length_scale=0.82` y `n_timesteps=20` para compensar el ritmo mas lento heredado del checkpoint base en ingles y obtener una cadencia mas viva propia de una mascota.

## Capacidades

- Sintesis de voz (text-to-speech) en indonesio a partir de texto escrito.
- Conversion de texto a fonemas IPA mediante `espeak-ng` (idioma `id`).
- Generacion de mel-espectrogramas de 80 bins a 22,05 kHz mediante Conditional Flow Matching.
- Control de velocidad de locucion mediante `length_scale` (rango recomendado 0,75-0,85).
- Control de calidad/velocidad mediante `n_timesteps` (20 por defecto, 10 para sintesis rapida en CPU).
- Control de variabilidad mediante `temperature` (valor recomendado 0,667).
- Voz unica y fija: timbre infantil alegre de mascota (no hay soporte multi-hablante).
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo acustico TTS.

## Casos de uso

- Locucion de robot mascota institucional: el modelo genera frases de bienvenida, presentacion y respuestas guionizadas para BRONE (Brawijaya Robot One) en eventos y visitas guiadas de la universidad, con la ventaja de mantener un timbre coherente y reconocible en indonesio.
- Animacion de mascota digital en pantallas y kioscos: integrado en un pipeline TTS (texto -> IPA via `espeak-ng` -> mel -> Vocos 22 kHz) para dar voz a un avatar animado en ferias academicas o puntos de informacion.
- Contenido educativo en indonesio: narracion de videos cortos, tutoriales o material didactico con un tono infantil y cercano dirigido a publico joven, aprovechando el ritmo ajustado con `length_scale=0.82`.
- Prototipado de interfaces conversacionales: generacion rapida de prompts de voz para probar flujos de dialogo en un asistente de robotica social antes de grabar locuciones profesionales.
- Demostraciones academicas de TTS: caso de estudio reproducible de ajuste fino de Matcha-TTS sobre un corpus pequeno (33,5 minutos) con scripts de preprocesado, entrenamiento e inferencia incluidos en el repositorio.
- Accesibilidad y avisos sonoros: sintesis de mensajes breves en indonesio para sistemas embebidos o altavoces de robot, donde el modelo cabe en CPU y el checkpoint ocupa solo 209 MB.
- Investigacion en clonacion de voz de bajo recurso: base para experimentos de adaptacion de voz con pocos datos (few-shot) sobre arquitecturas CFM, comparando con el checkpoint original de LJSpeech.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la perdida de validacion del checkpoint seleccionado (`loss/val = 2.963`) y no incluye metricas objetivas como MOS, WER de ASR sobre la salida o comparativas con otros TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida, del orden de 1-2 GB, dado que el modelo acustico tiene 18,2 M de parametros; el vocoder Vocos 22 kHz anade una carga pequena adicional.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); tambien funciona en CPU, con `n_timesteps=10` para acelerar la sintesis.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM; tambien en CPU.
- Opciones de despliegue: inferencia directa con PyTorch y el script `synth_brone_matcha.py` incluido en el repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS acustico de este tipo).
- Latencia y throughput estimados: no disponibles; la model card solo indica que `n_timesteps=10` permite sintesis mas rapida en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Matcha-TTS BRONE (este) | 18,2 M | TTS acustico CFM | indonesio | MIT | Hugging Face (crtal/matcha-tts-brone-id) |
| Matcha-TTS base (shivammehta25) | 18,2 M | TTS acustico CFM | ingles (LJSpeech) | MIT | Hugging Face / GitHub |
| Piper TTS (voces indonesias) | variable (modelos ONNX pequenos) | TTS extremo a extremo | multiple, incluye `id` | MIT (varia por voz) | Hugging Face / GitHub |
| XTTS-v2 (Coqui) | ~467 M | TTS multilingue con clonacion | 17 idiomas | Coqui Public Model License (no comercial) | Hugging Face |

La comparativa se basa en caracteristicas publicas conocidas de estos proyectos; no se dispone de datos de rendimiento comparativo publicados para este checkpoint concreto. Frente a Matcha-TTS base, la diferencia es el idioma y el timbre (indonesio infantil frente a ingles adulto). Frente a Piper, este modelo ofrece un pipeline mas experimental y menos optimizado para produccion. Frente a XTTS-v2, carece de clonacion y multilingue, pero su licencia MIT permite uso comercial sin restricciones.

## Limitaciones y advertencias

- Sesgos conocidos: el corpus de entrenamiento es muy pequeno (33,5 minutos, 234 clips) y de un unico hablante/personaje, por lo que la voz resultante esta fuertemente sesgada hacia ese timbre y estilo.
- Riesgo de alucinacion acustica: al derivar de un checkpoint entrenado en ingles (LJSpeech), pueden aparecer artefactos de pronunciacion o prosodia en palabras indonesias poco frecuentes o prestamos.
- Limitaciones de idioma y contexto: solo soporta indonesio; el texto debe pasar por `espeak-ng` con idioma `id` y normalizacion NFC. No hay soporte multilingue ni de cambio de hablante.
- Restricciones de licencia: licencia MIT, por lo que el uso comercial esta permitido, pero el autor no ofrece garantias sobre la calidad ni sobre derechos de imagen/voz del personaje BRONE (marca institucional de Universitas Brawijaya).
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un modelo experimental sin validacion comunitaria. Requiere un vocoder externo no incluido en el repositorio y depende de la libreria `matcha-tts` y de `espeak-ng`. El checkpoint se carga con `weights_only=False`, lo que implica precaucion de seguridad al cargar ficheros pickle de terceros.
- No se han publicado evaluaciones objetivas (MOS, WER) ni pruebas de robustez sobre textos largos o fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crtal/matcha-tts-brone-id
- Repositorio Matcha-TTS (modelo base): https://github.com/shivammehta25/Matcha-TTS
- Checkpoint base en Hugging Face: https://huggingface.co/shivammehta25/Matcha-TTS
- Vocoder recomendado (Vocos 22 kHz): https://huggingface.co/BSC-LT/vocos-mel-22khz
