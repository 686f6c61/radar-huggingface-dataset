# darkem0/whisper-large-v3-turbo-turkish

## Resumen
Whisper Large-v3 Turbo Turkish (`darkem0/whisper-large-v3-turbo-turkish`) es un ajuste fino del modelo de reconocimiento automatico del habla `openai/whisper-large-v3-turbo` especializado en turco. Lo publica el usuario `darkem0` y esta empaquetado para inferencia local, en tiempo real y en flujos basados en agentes, con soporte para Transformers, CTranslate2 (`faster-whisper`), GGML (`whisper.cpp`) y MLX en Apple Silicon.

El modelo cuenta con 808.878.080 parametros en FP16 y una licencia Apache-2.0, lo que facilita su uso comercial. Su principal valor anadido frente al modelo base es la especializacion en turco (`tr`) y la inclusion de formatos optimizados para entornos de baja VRAM y despliegue en dispositivos locales.

La version actual del repositorio es el checkpoint `v41-turbo-rc1`, considerado legacy por el autor. El modelo V48 vigente, junto con su exportacion ONNX para Android/iOS y una variante MLX 4-bit, se distribuye desde el repositorio `darkem0/whisperturbo-fp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para speech-to-text) |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos propia de Whisper) |
| Tipos de cuantizacion | FP16 (safetensors, CTranslate2 FP16, MLX FP16); GGML en `formats/ggml/ggml-model.bin`; variante MLX 4-bit en el repositorio V48 |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, CTranslate2, GGML, MLX |

## Arquitectura y entrenamiento
El modelo es un ajuste fino de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder de Whisper con 808.878.080 parametros en FP16. La variante "turbo" de Whisper Large-v3 reduce el numero de capas del decoder respecto a `whisper-large-v3`, lo que acelera la inferencia manteniendo una calidad cercana, y es la base sobre la que se ha realizado el ajuste en turco.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales del ajuste fino. El autor empaqueta el modelo en cuatro formatos de runtime (safetensors, CTranslate2, GGML y MLX) para cubrir distintos entornos de despliegue.

## Capacidades
- Reconocimiento automatico del habla (ASR) y transcripcion speech-to-text en turco.
- Inferencia local y en tiempo real gracias al empaquetado en CTranslate2 (`faster-whisper`), GGML (`whisper.cpp`) y MLX.
- Compatibilidad con el pipeline `automatic-speech-recognition` de Hugging Face Transformers.
- Soporte de filtrado VAD (`vad_filter=True`) en `faster-whisper` para segmentar audio.
- Integraciones listas para agentes y asistentes: servidor MCP STT, configuracion de Claude/Cursor MCP, OpenCode Voice, LiveKit Agent, Pipecat, Home Assistant/Wyoming, OpenAI Node SDK y WebGPU via `transformers.js`.
- Descubrimiento para agentes mediante `llms.txt` y `mcp-stt-metadata.json`.
- No se mencionan capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso; el modelo es exclusivamente de transcripcion.

## Casos de uso
- Transcripcion de reuniones y llamadas en turco: el modelo convierte audio en texto con el pipeline de Transformers o `faster-whisper`, adecuado para actas automaticas y subtitulado.
- Subtitulado en tiempo real: el formato CTranslate2 con `compute_type="float16"` y el uso de VAD permiten transcripcion de baja latencia en streaming.
- Asistentes de voz integrados en agentes: los ejemplos de LiveKit Agent, Pipecat y MCP STT Server permiten conectar el modelo como capa de entrada de voz en pipelines de agentes conversacionales.
- Automatizacion del hogar: la integracion con Home Assistant/Wyoming permite comandos de voz en turco para domotica local.
- Despliegue en dispositivos con poca VRAM: el formato GGML para `whisper.cpp` y la variante MLX 4-bit (en el repo V48) habilitan inferencia en CPU y Apple Silicon.
- Aplicaciones web en el navegador: el ejemplo WebGPU con `transformers.js` permite transcripcion en cliente sin servidor.
- Procesamiento de audio en produccion: la compatibilidad con el OpenAI Node SDK facilita integrar la transcripcion en servicios backend existentes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 808.878.080 parametros en FP16 el peso ronda los 1,6 GB, por lo que la inferencia en FP16 requiere aproximadamente 2-3 GB de VRAM segun el runtime.
- GPU recomendadas: no se especifican modelos concretos; el autor menciona soporte para CUDA en `faster-whisper` y Transformers, y Apple Silicon para MLX.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 4 GB o mas de VRAM en FP16; el tag `low-vram` sugiere optimizacion para entornos modestos.
- Opciones de despliegue: Transformers, `faster-whisper` (CTranslate2), `whisper.cpp` (GGML), `mlx-whisper` (Apple Silicon) y `transformers.js` (WebGPU).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| darkem0/whisper-large-v3-turbo-turkish | 808.878.080 | no disponible | no disponible | Apache-2.0 | Hugging Face |
| openai/whisper-large-v3-turbo (base) | 808.878.080 | no disponible | no disponible | MIT/Apache-2.0 (segun repo) | Hugging Face |
| darkem0/whisperturbo-fp (V48) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

El modelo comparte arquitectura y numero de parametros con su base `openai/whisper-large-v3-turbo`, diferenciandose por el ajuste fino en turco y el empaquetado multi-formato. El autor indica que el V48 de `whisperturbo-fp` es la version vigente frente a este checkpoint legacy.

## Limitaciones y advertencias
- Es un checkpoint legacy (`v41-turbo-rc1`); el autor recomienda el modelo V48 de `whisperturbo-fp` para nuevos despliegues.
- El modelo esta especializado exclusivamente en turco; no se garantiza calidad en otros idiomas.
- No se han publicado benchmarks que permitan verificar la mejora frente al modelo base.
- Riesgo de alucinacion propio de los modelos Whisper en audio ruidoso o silencios; se recomienda usar VAD.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse `LICENSE`, `NOTICE` y `OPENAI-MIT-LICENSE.txt` incluidos en el repositorio.
- La variante MLX FP16 de este repositorio legacy solo es valida para la version v41.

## Enlaces
- Hugging Face: https://huggingface.co/darkem0/whisper-large-v3-turbo-turkish
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio V48 vigente: https://huggingface.co/darkem0/whisperturbo-fp
- Muestra de audio: https://huggingface.co/darkem0/whisper-large-v3-turbo-turkish/resolve/main/sample_tr.wav
