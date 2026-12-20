# darkem0/whisper-large-v3-turbo-turkish

## Resumen

`darkem0/whisper-large-v3-turbo-turkish` es un ajuste fino (fine-tune) para turco del modelo de reconocimiento automático del habla `openai/whisper-large-v3-turbo` de OpenAI, con 808.878.080 parámetros en FP16. Lo publica el usuario de Hugging Face `darkem0` y está orientado a transcripción de voz en turco en entornos locales, en tiempo real y con requisitos reducidos de VRAM.

El modelo se distribuye en múltiples formatos de ejecución (safetensors para Transformers, CTranslate2 para faster-whisper, GGML para whisper.cpp y MLX para Apple Silicon), lo que permite desplegarlo tanto en GPU como en CPU o en equipos con chip de Apple. Incluye además un kit de integración con plantillas para servidores MCP, agentes de voz (LiveKit, Pipecat), Home Assistant y WebGPU.

Es relevante porque cubre un nicho concreto: ASR en turco con la arquitectura turbo de Whisper, que reduce el número de capas del decoder respecto a large-v3 y acelera la inferencia, manteniendo una licencia permisiva (Apache-2.0) y compatibilidad con el ecosistema OpenAI. El repositorio indica que esta versión es un checkpoint antiguo (`v41-turbo-rc1`) y remite a `darkem0/whisperturbo-fp` para la versión actual V48.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) en variante turbo |
| Parametros totales | 808.878.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; no se especifica en la información) |
| Tipos de cuantizacion | FP16 (safetensors, CTranslate2 y MLX); GGML en el repositorio; el autor menciona una variante MLX 4-bit en el modelo sucesor |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, CTranslate2 (FP16), GGML, MLX (FP16) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un modelo encoder-decoder de tipo transformer para reconocimiento automático del habla. La variante turbo de Whisper reduce el número de capas del decoder respecto a large-v3, lo que disminuye el coste computacional y facilita la inferencia en tiempo real. El modelo resultante tiene 808.878.080 parámetros en FP16.

La información disponible no detalla el proceso de entrenamiento del fine-tune: no se indica el número de tokens de audio, la composición del dataset turco, ni si se aplicaron técnicas como RLHF, DPO o aumentación de datos. Tampoco se describen innovaciones técnicas adicionales más allá de las propias de la arquitectura Whisper turbo. El autor empaqueta los pesos en cuatro formatos de runtime (Transformers, CTranslate2, GGML y MLX) para maximizar la portabilidad.

## Capacidades

- Reconocimiento automático del habla (ASR) en turco, con salida de texto transcrito.
- Transcripción de audio con detección de idioma configurable (el ejemplo de la model card fija `language="tr"`).
- Soporte de filtro VAD (detección de actividad de voz) en el flujo de faster-whisper.
- Inferencia local en GPU, CPU y Apple Silicon mediante distintos runtimes.
- Integración con agentes y herramientas de voz: servidor MCP de STT, configuración para Claude/Cursor, OpenCode Voice, LiveKit Agent, Pipecat, Home Assistant/Wyoming y OpenAI Node SDK.
- Exportación a WebGPU mediante `transformers.js`.
- Compatibilidad con la API de OpenAI para transcripción (según las etiquetas del repositorio).
- Descubrimiento automático por agentes mediante `llms.txt` y `mcp-stt-metadata.json`.

## Casos de uso

- Transcripción de reuniones y llamadas en turco: el modelo convierte audio en texto con la ventana de 30 s propia de Whisper y puede ejecutarse en local con faster-whisper o whisper.cpp, evitando enviar audio a servicios externos.
- Subtitulado y generación de actas: integrado en un pipeline de post-procesado que segmenta el audio y produce transcripciones con marcas temporales.
- Asistentes de voz en tiempo real: las plantillas de LiveKit y Pipecat permiten conectar el modelo a agentes conversacionales en turco con baja latencia.
- Atención al cliente automatizada: el modelo actúa como capa STT en un sistema de IVR o chatbot telefónico, transcribiendo la intervención del usuario para pasarla a un LLM.
- Automatización del hogar: la integración con Home Assistant/Wyoming permite comandos de voz en turco para controlar dispositivos.
- Herramientas para desarrolladores: el servidor MCP de STT expone la transcripción como herramienta invocable desde Claude, Cursor u otros clientes compatibles con MCP.
- Procesamiento offline en dispositivos: la variante GGML con whisper.cpp y la variante MLX permiten transcribir en portátiles sin GPU dedicada o en equipos Apple.
- Accesibilidad: generación de transcripciones para contenido audiovisual en turco en aplicaciones web mediante WebGPU y `transformers.js`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,6 GB solo para pesos (808 M de parámetros), más overhead de activaciones y memoria del runtime; el repositorio se etiqueta como `low-vram`.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para FP16; el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores. No se especifican requisitos para A100/H100, aunque son compatibles.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más de VRAM.
- Opciones de despliegue: Transformers (PyTorch), faster-whisper con CTranslate2, whisper.cpp con GGML, mlx-whisper en Apple Silicon y `transformers.js` con WebGPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor lo etiqueta como `realtime` y `turbo`, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `darkem0/whisper-large-v3-turbo-turkish` | 808.878.080 | Ventana de 30 s (Whisper) | Turco | Apache-2.0 | Hugging Face, múltiples formatos |
| `openai/whisper-large-v3-turbo` | no disponible en la información | Ventana de 30 s (Whisper) | Multilingüe | Apache-2.0 (según el modelo base) | Hugging Face |
| `openai/whisper-large-v3` | no disponible en la información | Ventana de 30 s (Whisper) | Multilingüe | Apache-2.0 (según el modelo base) | Hugging Face |

La comparativa se limita al modelo base y a la variante no turbo de Whisper large-v3, ya que la información proporcionada no incluye otros fine-tunes turcos comparables. El fine-tune de `darkem0` se diferencia por estar especializado en turco y por incluir exportaciones a CTranslate2, GGML y MLX, además de plantillas de integración con agentes.

## Limitaciones y advertencias

- El modelo está especializado únicamente en turco; no se garantiza un rendimiento adecuado en otros idiomas.
- No se han publicado benchmarks que permitan verificar la mejora del fine-tune frente al modelo base en turco.
- Al ser un modelo de ASR, puede producir errores de transcripción en audio con ruido, acentos marcados o vocabulario técnico; no se documentan tasas de error (WER) en la información disponible.
- El repositorio indica que esta versión es un checkpoint antiguo (`v41-turbo-rc1`) y que la versión actual es V48, disponible en `darkem0/whisperturbo-fp`; los archivos MLX FP16 de este repositorio siguen vinculados a v41.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio incluye un `OPENAI-MIT-LICENSE.txt` y un `NOTICE` que conviene revisar para cumplir con las atribuciones del modelo base.
- La longitud de contexto de audio no se detalla en la información; se asume la ventana de 30 s estándar de Whisper, pero no está confirmada explícitamente.
- No se documentan sesgos específicos del fine-tune ni el proceso de curación del dataset turco.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darkem0/whisper-large-v3-turbo-turkish
- Modelo sucesor (V48): https://huggingface.co/darkem0/whisperturbo-fp
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Audio de ejemplo: https://huggingface.co/darkem0/whisper-large-v3-turbo-turkish/resolve/main/sample_tr.wav
