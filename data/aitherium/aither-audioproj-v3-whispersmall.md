# Aitherium/Aither-AudioProj-v3-WhisperSmall

## Resumen

Aither-AudioProj-v3-WhisperSmall es un paquete de adaptadores de proyección acústica (audio projectors) en formato GGUF desarrollado por Aitherium para su familia de modelos Aither. No es un modelo de lenguaje independiente: son proyecciones de etapa 1 que alinean las representaciones de un codificador Whisper-Small congelado (`d_model=768`, `n_mels=80`) con el espacio de embeddings de distintos modelos base de la familia (AitherZeal-35B, AitherGale-95B y AitherBonsai-27B), habilitando entrada de audio en esos modelos.

El repositorio contiene tres adaptadores `.audioproj.gguf` de entre 48 y 88 MiB, cada uno con dimensiones de entrada, ocultas y de salida específicas para su arquitectura objetivo (`qwen4`, `nemochonk`, `qwen35_dense`), más el codificador `whisper-small-q8_0.gguf` (255,40 MiB). El paquete está pensado para usarse con el runtime `awzeal-d` / `awzeal-core` del propio autor, que carga el codificador Whisper, la proyección acústica y el modelo base de forma conjunta.

Su relevancia es acotada pero específica: permite convertir modelos de texto de la familia Aither en modelos multimodales audio-texto sin reentrenar el backbone, mediante proyecciones ligeras verificadas con paridad numérica frente al runtime CUDA (`mean_cos_parity = 1.0000`). Es material de investigación e integración, no un producto listo para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector acústico (audio projector) sobre codificador Whisper-Small congelado; `stack_swiglu`, frecuencia de 12,5 Hz |
| Parametros totales | 46.153.728 (metadatos del Hub, conjunto del repo); por adaptador: 50.377.696 B (Zeal), 75.555.808 B (Gale), 92.341.216 B (Bonsai); codificador Whisper-Small: 267.808.736 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base al que se empareja) |
| Tipos de cuantizacion | f16 para los `.audioproj.gguf`; q8_0 para `whisper-small-q8_0.gguf` |
| Idiomas soportados | no disponible |
| Licencia | Etiqueta del repo: `orrl-1.0` (license: other); la model card declara Apache-2.0 para los proyectores y `whisper-small-q8_0.gguf`, con la licencia Mistral 5 Ecosystem Open-Weight License aplicable a los pesos base de AitherGale |
| Formato de pesos | GGUF (`.audioproj.gguf` y `whisper-small-q8_0.gguf`) |

## Arquitectura y entrenamiento

Cada adaptador es una proyección de etapa 1 que transforma las embeddings acústicas de Whisper-Small (dimensión 768) al espacio de representación del modelo base correspondiente. Las dimensiones documentadas son `768→3072→2048` para AitherZeal-35B (`qwen4`), `768→4096→3072` para AitherGale-95B (`nemochonk`) y `768→4096→5120` para AitherBonsai-27B (`qwen35_dense`). La proyección emplea `stack_swiglu` y opera a 12,5 Hz sobre las salidas del codificador Whisper, que permanece congelado.

El entrenamiento se realizó contra embeddings de voz multivoz codificados en vivo en CUDA mediante `whisper-small-q8_0.gguf`. La model card reporta métricas de validación disjunta: MSE de 0,000016 (Zeal), 0,000074 (Gale) y 0,000041 (Bonsai), con similitud coseno de 0,8197, 0,8038 y 0,8076 respectivamente, y paridad CUDA verificada en `libawzeal_whisper.so` (`max_err` entre 2,2e-5 y 4,6e-5). No se documenta el volumen de datos de entrenamiento ni la composición del dataset. La model card indica explícitamente que se trata de proyectores de etapa 1 alineados a embeddings; el ajuste fino conjunto AudioVision LoRA de etapa 2 para seguimiento de instrucciones sobre tokens intercalados de audio y visión se gestiona por separado.

## Capacidades

- Proyección de embeddings acústicos de Whisper-Small al espacio latente de modelos base Aither (Zeal-35B, Gale-95B, Bonsai-27B).
- Entrada de audio en pipelines audio-texto cuando se empareja con un modelo base compatible y el runtime `awzeal-d`.
- Verificación de paridad numérica frente al runtime CUDA (`libawzeal_whisper.so`), con `cuda_ready=true` en el codificador.
- No incluye generación de texto propia: la generación la realiza el modelo base emparejado.
- No hay soporte documentado de tool calling, agentes, visión ni modo de razonamiento en este paquete (la visión se menciona solo como parte del modelo todo-en-uno AitherBits-4B-v3-Omni, no de este repo).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Transcripción y comprensión de voz en local: emparejando el adaptador con AitherZeal-35B y `whisper-small-q8_0.gguf` en `awzeal-d`, se puede alimentar audio directamente al modelo base para tareas de dictado o resumen de reuniones, aprovechando que el codificador Whisper-Small cabe en GPU de consumo.
- Asistentes de voz en estación de trabajo: con el adaptador de AitherZeal-35B (`768→3072→2048`, 48 MiB) se añade entrada de audio a un modelo MoE de 35B pensado para GPU de 12-32 GB, sin cargar un pipeline ASR separado.
- Investigación en alineación multimodal: los proyectores permiten estudiar cómo se alinean embeddings acústicos con espacios latentes de LLM, con métricas de validación disjunta y paridad CUDA documentadas para reproducibilidad.
- Evaluación de paridad numérica en runtimes propios: los SHA-256 y los valores `max_err` publicados sirven como referencia para validar implementaciones de `libawzeal_whisper.so` en CUDA.
- Integración en pipelines de voz para modelos de 95B: el adaptador de AitherGale-95B (`768→4096→3072`, 72 MiB) habilita entrada de audio en despliegues de mayor escala, sujeto a la licencia del modelo base.
- Prototipado de modelos ómnibus: como componente de etapa 1 previo al ajuste fino LoRA de etapa 2 (AudioVision), para equipos que quieran construir seguimiento de instrucciones sobre tokens de audio y visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de reconstrucción de la proyección (MSE, similitud coseno, norma y paridad CUDA), no evaluaciones de tareas como ASR, MMLU o similares.

| Adaptador | Objetivo | Dims (in→hid→llm) | Tamano | Val MSE | Val cos | Val norm | Paridad CUDA |
|---|---|---|---|---|---|---|---|
| AitherZeal-35B-v3-WhisperSmall-AudioProj | qwen4 | 768→3072→2048 | 48,04 MiB | 0,000016 | 0,8197 | 1,010 | 1,0000 (max_err 3,7e-5) |
| AitherGale-95B-v3-WhisperSmall-AudioProj | nemochonk | 768→4096→3072 | 72,06 MiB | 0,000074 | 0,8038 | 0,939 | 1,0000 (max_err 4,6e-5) |
| AitherBonsai-27B-v3-WhisperSmall-AudioProj | qwen35_dense | 768→4096→5120 | 88,06 MiB | 0,000041 | 0,8076 | 0,940 | 1,0000 (max_err 2,2e-5) |
| whisper-small-q8_0.gguf | whisper (n_mels=80) | d_model=768 | 255,40 MiB | codificador congelado | — | — | cuda_ready=true |

## Requisitos de hardware

- VRAM estimada para el paquete de audio: alrededor de 0,5 GB en total (repo de 0,5 GB), sumando el codificador Whisper-Small q8_0 (255,40 MiB) y el adaptador elegido (48-88 MiB); a esto se añade la VRAM del modelo base emparejado.
- GPU recomendadas: el codificador y los adaptadores caben en cualquier GPU de consumo; la model card menciona RTX 5090 y GPUs de 12-32 GB para el modelo base AitherZeal-35B, y H100/Blackwell para los modelos de mayor escala de la familia.
- Cabe en GPU de consumo: sí, el componente de audio por sí solo; el modelo base determina el requisito real.
- Opciones de despliegue: runtime `awzeal-d` / `awzeal-core` del autor, invocando `--whisper-gguf` y `--audio-proj` junto a `--model`. No se documenta compatibilidad con llama.cpp, vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles para este paquete; la model card cita cifras de throughput para otros modelos de la familia (por ejemplo, 148-179 tok/s en RTX 5090 para AitherZeal-35B), no para el proyector acústico.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (proyectores acústicos GGUF para LLM) en la información disponible. Como referencia interna de la familia, la model card menciona AitherBits-4B-v3-Omni como modelo todo-en-uno con voz, visión y texto, pero no ofrece datos comparativos de rendimiento frente a este paquete.

## Limitaciones y advertencias

- No es un modelo independiente: requiere un modelo base compatible y el runtime `awzeal-d`; no funciona de forma aislada.
- Alcance limitado a etapa 1: los proyectores solo alinean embeddings acústicos; el seguimiento de instrucciones sobre audio (etapa 2, AudioVision LoRA) no está incluido.
- Licencia: la etiqueta del repositorio indica `orrl-1.0` (license: other), mientras que la model card declara Apache-2.0 para los proyectores y el codificador Whisper; además, el emparejamiento con AitherGale-95B arrastra la Mistral 5 Ecosystem Open-Weight License con obligación de atribución. Esta discrepancia entre etiqueta y model card debe verificarse antes de uso comercial.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe del pipeline de audio.
- Riesgo de alucinación: depende íntegramente del modelo base emparejado; el proyector no añade mecanismos de mitigación.
- Compatibilidad de runtime restringida: no hay evidencia de soporte en llama.cpp, vLLM, TGI u Ollama; la integración documentada es exclusivamente con `awzeal-core`.
- Advertencia de la propia model card sobre otros artefactos de la familia (por ejemplo, evitar variantes `PTQ1_0` para codificación diaria en AitherGale): conviene revisar la documentación del modelo base antes de desplegar.
- Datos de entrenamiento no documentados (volumen, composición, voces), lo que limita la evaluación de sesgos acústicos y de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/Aither-AudioProj-v3-WhisperSmall
- Runtime awzeal-core (GitHub): https://github.com/Aitherium/awzeal-core
- Modelo todo-en-uno AitherBits-4B-v3-Omni: https://huggingface.co/Aitherium/AitherBits-4B-v3-Omni
- Modelo base AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- Modelo base AitherZeal-35B-Engineer-v1-Mixed: https://huggingface.co/Aitherium/AitherZeal-35B-Engineer-v1-Mixed
- Modelo base AitherCore Anima 14B: https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32
- Modelo base AitherApex-552B-1214-MixedV3-Hadamard: https://huggingface.co/Aitherium/AitherApex-552B-1214-MixedV3-Hadamard
- Blog de Aitherium sobre Anima: https://blog.aitherium.com/blog/sleep-wake-spine-consolidation-and-world-model-halting/
- Aither Model Forge: https://app.aitherium.com/forge/models
