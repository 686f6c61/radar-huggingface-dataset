# CJY/CosyEdit2

## Resumen

CosyEdit2 es un modelo de edicion y sintesis de voz (text-to-speech) desarrollado por CJY (Junyang Chen y colaboradores), construido sobre FunAudioLLM/CosyVoice2-0.5B. Su propuesta central es aplicar aprendizaje por refuerzo orientado a la edicion de habla (GRPO con recompensas a nivel de forma de onda) sobre datos que no requieren el audio objetivo, lo que permite unificar en un solo modelo dos capacidades: edicion de voz zero-shot y sintesis TTS zero-shot. El trabajo ha sido aceptado en AAAI 2027.

El modelo se apoya en la arquitectura de CosyVoice2 (LLM + flujo Matcha-TTS + vocoder) y anade un vocoder BigVGAN entrenado especificamente para edicion, intercambiable con el HiFT-GAN nativo de CosyVoice2. Soporta chino, ingles, japones y coreano, y se distribuye bajo licencia Apache 2.0 con pesos en safetensors y componentes ONNX. Es relevante porque demuestra que el post-entrenamiento con RL a nivel de waveform mejora tanto la edicion como el TTS zero-shot, un enfoque poco explorado en modelos de voz open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CosyVoice2 (LLM + flujo Matcha-TTS + vocoder BigVGAN/HiFT-GAN) |
| Parametros totales | 0.5B (modelo base CosyVoice2-0.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo incluye componentes ONNX y safetensors) |
| Idiomas soportados | zh, en, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

CosyEdit2 hereda la arquitectura de CosyVoice2, que combina un modelo de lenguaje para la generacion de tokens de habla con un flujo Matcha-TTS y un vocoder neuronal. Sobre esta base, el trabajo introduce un post-entrenamiento con GRPO (Group Relative Policy Optimization) orientado a edicion: en lugar de supervision SFT a nivel de token, se optimiza mediante recompensas a nivel de forma de onda evaluadas por un reward model, y sin necesidad de disponer del audio objetivo durante el entrenamiento. Esto desplaza la optimizacion del LLM hacia juicios del reward model sobre la senal generada.

El modelo incorpora un vocoder BigVGAN entrenado para edicion fiel en condiciones in-the-wild, que puede combinarse de forma plug-and-play con el HiFT-GAN nativo para TTS zero-shot limpio. Segun el autor, el vocoder BigVGAN liberado se entreno solo 460k pasos y permanece subentrenado. El dataset asociado es CJY/GigaEdit-S. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF/DPO.

## Capacidades

- Sintesis de voz zero-shot (TTS) en zh, en, ja y ko.
- Edicion de habla end-to-end: modificacion de segmentos de audio preservando el resto.
- Modelo unificado: una sola red cubre TTS y edicion.
- Vocoder intercambiable (BigVGAN para edicion, HiFT-GAN para TTS limpio).
- Compatibilidad total con el codebase de CosyVoice, incluyendo modelos TTS originales.
- No se documentan tool calling, agentes, vision ni modo thinking.

## Casos de uso

- Edicion de locuciones para doblaje y postproduccion: sustituir palabras o frases concretas de una grabacion manteniendo timbre y prosodia, gracias a la edicion zero-shot sin audio objetivo.
- Correccion de errores en audiolibros y podcasts: regenerar fragmentos mal pronunciados sin regrabar toda la pista.
- Localizacion multilingue: generar versiones en zh, en, ja y ko a partir de una referencia de voz usando la capacidad TTS zero-shot.
- Prototipado de asistentes de voz: integrar el modelo en pipelines de sintesis para pruebas rapidas con la libreria cosyvoice.
- Investigacion en RL para audio: usar el pipeline GRPO con reward model a nivel de waveform como referencia reproducible.
- Generacion de datos sinteticos de voz: producir muestras controladas para entrenar o evaluar otros sistemas de ASR/TTS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 4.4 GB y el modelo base es de 0.5B, por lo que cabe en GPUs consumer con holgura.
- GPU recomendadas: no disponible; por tamano, una RTX 3090/4090 o superior es suficiente, aunque no se confirma.
- Cabe en GPU consumer: previsiblemente si (modelo de 0.5B), sin cifras oficiales.
- Opciones de despliegue: libreria cosyvoice (repositorio oficial), con componentes ONNX y safetensors; no se documentan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CosyEdit2 | 0.5B | no disponible | Apache 2.0 | Hugging Face / ModelScope |
| CosyVoice2-0.5B | 0.5B | no disponible | Apache 2.0 | Hugging Face (base) |
| CosyEdit (v1) | no disponible | no disponible | no disponible | GitHub |

CosyEdit2 extiende CosyVoice2-0.5B anadiendo edicion de habla y RL orientado a edicion; frente a CosyEdit (v1) incorpora GRPO y vocoder BigVGAN. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El vocoder BigVGAN liberado se entreno solo 460k pasos y esta subentrenado: puede producir discontinuidades abruptas o artefactos metalicos/roboticos.
- Descargar solo un modelo CosyVoice sin modificar no habilita la edicion: es necesario usar la configuracion y recursos de CosyEdit2.
- Riesgo de alucinacion y artefactos en audio generado, especialmente en condiciones in-the-wild.
- Idiomas limitados a zh, en, ja y ko.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara que el contenido es solo para fines academicos y de demostracion.
- No se documentan sesgos especificos ni metricas de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/CJY/CosyEdit2
- Paper CosyEdit2: https://arxiv.org/abs/2605.25930
- Paper CosyEdit: https://arxiv.org/abs/2601.05329
- Codigo: https://github.com/CJY1018/CosyEdit2
- Demo: https://cjy1018.github.io/CosyEdit2DemoPage/
- Modelo base: https://huggingface.co/FunAudioLLM/CosyVoice2-0.5B
- CosyVoice: https://github.com/QwenAudio/CosyVoice
- BigVGAN: https://github.com/NVIDIA/BigVGAN
- BigVGAN v2 checkpoint: https://huggingface.co/nvidia/bigvgan_v2_22khz_80band_256x
