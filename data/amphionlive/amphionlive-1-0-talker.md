# AmphionLive/AmphionLive-1.0-Talker

## Resumen

AmphionLive-1.0-Talker es el componente de síntesis de voz en streaming del sistema AmphionLive-1.0, un agente de interacción por voz full-duplex de código abierto desarrollado por el equipo AmphionTeam. Su función es convertir en habla, en tiempo real, el texto generado por el componente Thinker (el modelo de lenguaje del sistema) durante llamadas de voz bidireccionales. No es un modelo de lenguaje generalista, sino una pieza especializada de un pipeline de voz.

El modelo se ha obtenido mediante fine-tuning a partir de Dots TTS SOAR con condicionamiento de voz de referencia fija, e incorpora un núcleo tipo transformer (Talker core) almacenado en BF16, junto con un vocoder y un codificador de hablante que conservan su precisión original FP32. El paquete incluye tokenizer, configuración y estadísticas de normalización latente. Cuenta con aproximadamente 2.198 millones de parámetros (2,2B) y un tamaño de repositorio de 14 GB.

Su relevancia radica en que forma parte de un stack completo de voz full-duplex publicado bajo licencia Apache 2.0, lo que permite desplegar agentes conversacionales por voz de extremo a extremo sin depender de APIs propietarias. Se publica junto a cuatro checkpoints Thinker (0.6B, 1.7B, 4B y 9B) y un encoder Nemotron en streaming, y se acompaña de un paper (arXiv:2612.13684) y de la documentación de despliegue en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Núcleo Talker tipo transformer (derivado de Dots TTS SOAR) con vocoder y codificador de hablante; componente de síntesis de voz de un sistema full-duplex |
| Parametros totales | 2.198.091.778 (~2,2B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (el Talker opera sobre texto generado por el Thinker; no se especifica ventana propia) |
| Tipos de cuantizacion | BF16 (núcleo Talker), FP32 (vocoder y codificador de hablante), NF4 opcional para proyecciones de atención y MLP del Talker con cómputo BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors en BF16; artefactos FP32 originales en SOURCE_MANIFEST.json) |

## Arquitectura y entrenamiento

El Talker es un componente de síntesis de voz en streaming que recibe el texto generado por el Thinker y lo convierte en audio durante la llamada. Se ha fine-tuneado a partir de Dots TTS SOAR con condicionamiento de voz de referencia fija, lo que permite mantener una identidad de voz consistente. El paquete separa el núcleo del modelo (BF16) del vocoder y el codificador de hablante (FP32), e incluye tokenizer, configuración del modelo y estadísticas de normalización latente. El despliegue se realiza junto a un encoder Nemotron en streaming y uno de los cuatro checkpoints Thinker.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset (más allá de la referencia al dataset EmiliaDuplex), ni si se aplicaron técnicas de RLHF o DPO. El sistema completo se documenta en el paper "AmphionLive: An Open-Source Full-Duplex Voice Interaction Agent" (arXiv:2612.13684). El repositorio incluye `export.json` con checksums de la exportación y `SOURCE_MANIFEST.json` con los artefactos FP32 originales, lo que facilita la trazabilidad de la conversión de precisión.

## Capacidades

- Síntesis de voz en streaming: convierte texto en habla en tiempo real durante llamadas full-duplex.
- Condicionamiento de voz de referencia fija: mantiene una identidad de voz coherente entre turnos.
- Integración en un pipeline full-duplex: trabaja conjuntamente con el Thinker (generación de texto) y un encoder Nemotron en streaming.
- Soporte de cuantización NF4 en las proyecciones de atención y MLP del Talker para reducir memoria, manteniendo cómputo BF16.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible (no es una capacidad del componente Talker).
- Modo thinking, visión o audio de entrada: no disponible para este componente.

## Casos de uso

- Agentes de voz full-duplex: el Talker convierte en habla las respuestas del Thinker durante una conversación simultánea de ida y vuelta, lo que permite construir asistentes telefónicos o de atención por voz con latencia de streaming.
- Atención al cliente automatizada: integrado con un Thinker de 1.7B o 4B, puede gestionar conversaciones multi-turno manteniendo una voz de referencia consistente, adecuado para líneas de soporte con identidad de marca fija.
- Sistemas de accesibilidad: lectura en voz alta en tiempo real de texto generado por el modelo de lenguaje para usuarios con discapacidad visual, con salida de audio continua.
- Demostraciones y prototipos de investigación en interacción por voz: el stack completo (encoder + Thinker + Talker) permite reproducir experimentos de voz full-duplex de extremo a extremo bajo licencia Apache 2.0.
- Integración en aplicaciones de asistente personal: el Talker puede servir como capa de salida de voz en asistentes domésticos o de escritorio que ya cuenten con un LLM, aprovechando el condicionamiento de voz fija.
- Despliegue en servidores con GPU única: con perfiles medidos en una A100 80 GB (desde 13,1 GiB en BF16 para el checkpoint 0.6B hasta 28,4 GiB para el 9B), es viable alojar el servidor de voz completo en una sola GPU para entornos de producción moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí incluye mediciones de memoria de despliegue del servidor de voz completo en una NVIDIA A100 80 GB (una sesión, caché del Thinker de 8.192 slots, un Talker compartido en proceso, una fila DiT de 64 patches, subtítulos en vivo desactivados):

| Checkpoint | BF16 pico GPU (GiB) | BF16 pico RAM host (GiB) | NF4 Talker pico GPU (GiB) | NF4 Talker pico RAM host (GiB) |
|---|---:|---:|---:|---:|
| 0.6B (checkpoint anterior) | 13,1 | 19,2 | 11,2 | 19,1 |
| 1.7B | 15,2 | 19,4 | 13,3 | 19,4 |
| 4B | 19,9 | 19,2 | 18,0 | 19,4 |
| 9B | 28,4 | 20,4 | 26,5 | 20,4 |

Estimaciones de solo pesos del backbone Thinker (excluyen componentes compartidos, adaptadores, cabezas y buffers de ejecución):

| Backbone Thinker | Pesos BF16 o FP16 (GiB) | Pesos FP32 (GiB) |
|---|---:|---:|
| 0.6B | 1,11 | 2,22 |
| 1.7B | 3,20 | 6,41 |
| 4B | 7,49 | 14,98 |
| 9B | 16,68 | 33,36 |

## Requisitos de hardware

- VRAM estimada: el servidor de voz completo medido requiere entre 13,1 GiB (checkpoint 0.6B, BF16) y 28,4 GiB (checkpoint 9B, BF16) en una A100 80 GB; con cuantización NF4 del Talker baja a 11,2–26,5 GiB.
- RAM de host: pico medido entre 19,1 y 20,4 GiB según configuración.
- GPU recomendadas: NVIDIA A100 80 GB para las mediciones publicadas; por los picos de memoria, una GPU de 24 GB podría alojar configuraciones de 0.6B–4B con NF4, aunque no se documenta explícitamente.
- ¿Cabe en GPU consumer? No confirmado en la información disponible; los picos medidos (≥11,2 GiB) sugieren que configuraciones pequeñas podrían caber en GPUs de 16–24 GB, pero no hay validación publicada.
- Opciones de despliegue: servidor GPU propio del proyecto AmphionLive (guía en `model_serving/README.md`), con descarga vía `hf download` y configuración en `config/model.yaml` (`dots_path`, `talker_bridge: false`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se documentan picos de memoria, no métricas de latencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de síntesis de voz, y no se dispone de datos de benchmarks que permitan una comparación rigurosa. El propio modelo deriva de Dots TTS SOAR (dots-studio/dots.tts-soar, Apache 2.0), que sería la referencia más directa, pero no se aportan métricas comparativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: el Talker solo sintetiza voz a partir del texto del Thinker; requiere el resto del stack AmphionLive para funcionar.
- Idiomas soportados no especificados: no se puede garantizar cobertura multilingüe sin validación adicional.
- Dependencia de configuración: requiere emparejarse con un encoder Nemotron en streaming y uno de los cuatro checkpoints Thinker; el ajuste `talker_bridge: false` es obligatorio según la model card.
- Memoria: los picos medidos corresponden a un perfil concreto (una sesión, caché de 8.192 slots, una fila DiT); más sesiones concurrentes, cachés mayores o subtítulos en vivo elevan el consumo, por lo que hay que reservar margen.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al ser un componente de voz, los riesgos se trasladan desde el Thinker y desde la calidad del texto de entrada.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los artefactos derivados de Dots TTS SOAR y del vocoder/codificador de hablante incluidos.
- Precisión mixta: el núcleo está en BF16 y el vocoder/codificador en FP32; conversiones adicionales pueden afectar a la calidad de audio y no están documentadas.
- Estado del proyecto: el modelo se publicó en noviembre de 2026 y se actualizó en diciembre de 2026, con 70 descargas y 6 likes; el ecosistema es joven y la documentación de producción es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Repositorio y documentación: https://github.com/AmphionTeam/AmphionLive
- Guía de servicio GPU: https://github.com/AmphionTeam/AmphionLive/blob/main/model_serving/README.md#the-checkpoint
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Todos los checkpoints: https://huggingface.co/AmphionLive
- Checkpoint Thinker 0.6B: https://huggingface.co/AmphionLive/AmphionLive-1.0-0.6B
- Checkpoint Thinker 1.7B: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B
- Checkpoint Thinker 4B: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B
- Checkpoint Thinker 9B: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B
- Paper (arXiv:2612.13684): https://arxiv.org/abs/2612.13684
- Paper en Hugging Face: https://huggingface.co/papers/2612.13684
- Modelo base Dots TTS SOAR: https://huggingface.co/dots-studio/dots.tts-soar
- Revisión FP32 original: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker/tree/728a2898160910ff22a4bd8df27fbe0ae32ad033
- Vídeo de demostración: https://github.com/user-attachments/assets/015eff0a-51cc-449b-afa2-a86dda7dd1e7?raw=1
