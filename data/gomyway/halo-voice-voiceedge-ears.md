# gomyway/halo-voice-voiceedge-ears

## Resumen

VoiceEdge ears (frozen) for the Halo voice stack es un repositorio de componentes congelados de reconocimiento de voz (ASR) publicado por el usuario gomyway como parte de su entrada para la competición White Circle Halo (track ft-hf). No es un modelo entrenado en este repositorio: agrupa el stack VoiceEdge (gomyway/VoiceEdge, Apache-2.0), que incluye el codificador de audio de etapa 2 de MOSS-Audio-4B, una cabeza CTC de reconocimiento de voz a texto de 39 MB, un modelo de lenguaje KenLM de 3-gramas y una cabeza de emoción basada en MLP.

El repositorio actúa como dependencia de inferencia para el Space de demostración `gomyway/halo-voice-demo`, que descarga esta revisión fijada y verifica el sha256 del codificador antes de cargarlo. Los componentes que consumen estas "orejas" (el rescorer Qwen3 y el cerebro) se entrenaron con el framework Halo y se publican en repositorios separados.

Su relevancia es acotada: se trata de un artefacto de competición con 0 descargas y 0 likes en el momento de la consulta, con fecha de creación en diciembre de 2026, y su utilidad práctica depende del ecosistema Halo/VoiceEdge. El tamaño del repositorio es de 1,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline ASR híbrido: codificador de audio MOSS-Audio-4B (etapa 2) + cabeza CTC + KenLM 3-gramas + cabeza de emoción MLP |
| Parametros totales | No disponible (el codificador procede de MOSS-Audio-4B; la cabeza CTC pesa 39 MB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (los datasets de entrenamiento y evaluación son mayoritariamente en inglés: LibriSpeech, VoxPopuli en, AMI) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`audio_encoder.safetensors`, `mlp_weights.safetensors`), PyTorch (`best_model.pt`), KenLM ARPA (`lm.arpa`) |

## Arquitectura y entrenamiento

El repositorio no entrena nada: las "orejas" están congeladas y provienen del stack VoiceEdge. La arquitectura combina un codificador de audio derivado de MOSS-Audio-4B-Thinking (etapa 2) con una cabeza CTC de 39 MB para transcripción, un modelo de lenguaje KenLM de 3-gramas para rescoring de hipótesis y una cabeza de emoción implementada como MLP. El pipeline se completa con un normalizador de evaluación (`pipeline/40_eval`).

Los datos de entrenamiento y evaluación declarados en la tabla de licencias incluyen LibriSpeech (train-clean-100 para SFT, dev para selección, test-clean/other como evaluación retenida), texto de dominio de OpenSLR 11 librispeech-lm-norm para el rescorer, y RIRS_NOISES para aumentación de ruido y reverberación. La evaluación retenida usa VoxPopuli (inglés y acentuado), AMI SDM (campo lejano) y VoiceBench (prompts de respuesta y seguridad). No se especifica el número de tokens ni si hubo RLHF o DPO en estos componentes congelados.

## Capacidades

- Reconocimiento de voz a texto (ASR) mediante cabeza CTC sobre representaciones del codificador de audio.
- Rescoring de hipótesis con KenLM de 3-gramas para mejorar la precisión léxica.
- Clasificación de emoción a partir de características de audio mediante cabeza MLP.
- Integración como etapa de entrada ("ears") de un pipeline de voz completo que incluye rescorer Qwen3 y cerebro Qwen3-8B.
- Verificación de integridad del codificador por sha256 en el Space de demostración.
- No se documentan capacidades de tool calling, agentes, visión ni multilingüismo explícito.

## Casos de uso

- Transcripción de audio en pipelines de voz propios: el stack puede usarse como etapa ASR inicial combinando el codificador MOSS-Audio-4B con la cabeza CTC y el KenLM para obtener transcripciones con rescoring léxico.
- Reconocimiento de emociones en llamadas o grabaciones: la cabeza MLP permite etiquetar el estado emocional del hablante a partir de las características del codificador, útil en análisis de calidad o atención al cliente.
- Reproducción de la entrada de competición Halo: investigadores que quieran replicar o auditar la submission del track ft-hf pueden cargar esta revisión fijada y verificar el sha256 del codificador.
- Evaluación comparativa de ASR en dominio real: los datasets retenidos (VoxPopuli, AMI SDM) permiten medir el rendimiento en audio acentuado y de campo lejano.
- Base para fine-tuning de ASR en inglés: al ser componentes congelados con licencia Apache-2.0, se pueden reutilizar como inicialización para tareas de transcripción específicas.
- Integración en el Space de demostración `gomyway/halo-voice-demo`: el repositorio se descarga en una revisión fijada, por lo que sirve como dependencia reproducible de la demo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 1,6 GB, lo que sugiere que el codificador y las cabezas caben en GPUs consumer, pero no se documenta el consumo real.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: probable por el tamaño del repositorio (1,6 GB), pero no confirmado en la documentación.
- Opciones de despliegue: PyTorch (librería declarada); el pipeline VoiceEdge y el Space de demostración son los puntos de integración documentados. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gomyway/halo-voice-voiceedge-ears | No disponible (repo 1,6 GB) | No disponible | No disponible | Apache-2.0 | Hugging Face, 0 descargas |
| OpenMOSS-Team/MOSS-Audio-4B-Thinking | 4B (codificador de audio) | No disponible | No disponible | Apache-2.0 | Hugging Face |
| gomyway/VoiceEdge | No disponible | No disponible | No disponible | Apache-2.0 | GitHub |

La comparativa se limita a los componentes declarados en la tabla de licencias del propio repositorio; no hay datos de rendimiento publicados para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Repositorio de artefactos congelados: no contiene entrenamiento propio ni documentación de hiperparámetros, por lo que su comportamiento depende íntegramente de los componentes VoiceEdge y MOSS-Audio-4B.
- Idiomas: los datasets de entrenamiento y evaluación son mayoritariamente en inglés; no se declara soporte multilingüe.
- Riesgo de alucinación: no evaluado en la información disponible; el uso de KenLM de 3-gramas mitiga errores léxicos pero no garantiza fidelidad semántica.
- Sesgos: no documentados; los datasets de evaluación incluyen audio acentuado y de campo lejano, pero no se reportan métricas por subgrupo.
- Licencia: Apache-2.0 permite uso comercial y redistribución de los componentes propios, pero la tabla de licencias advierte de que el dataset `tatsu-lab/alpaca_eval` (usado como fuente de prompts de evaluación en VoiceBench) es cc-by-nc-4.0 y no permite uso comercial ni redistribución; su uso se limita a evaluación retenida.
- Dependencia de terceros: el cerebro se entrenó con salidas de DeepSeek-V4-Pro (licencia MIT), lo que condiciona los términos de uso de los modelos derivados.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; es un artefacto de competición sin adopción verificada.
- No se documentan requisitos de hardware, latencia ni formato de entrada de audio.

## Enlaces

- Hugging Face: https://huggingface.co/gomyway/halo-voice-voiceedge-ears
- Repositorio VoiceEdge: https://github.com/gomyway/VoiceEdge
- Framework Halo: https://github.com/whitecircle/halo
- Writeup de la submission: https://github.com/gomyway/halo/blob/voice/competition/SUBMISSION.md
- Space de demostración: https://huggingface.co/spaces/gomyway/halo-voice-demo
- Codificador MOSS-Audio-4B-Thinking: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-4B-Thinking
- Rescorer Qwen3: https://huggingface.co/gomyway/halo-voice-qwen3-rescorer
- Cerebro Qwen3-8B: https://huggingface.co/gomyway/halo-voice-qwen3-8b-brain
- Dataset de entrenamiento: https://huggingface.co/datasets/gomyway/halo-voice-training-data
- TTS Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
