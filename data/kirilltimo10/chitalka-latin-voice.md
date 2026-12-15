# KirillTimo10/chitalka-latin-voice

## Resumen

Chitalka-latin-voice es un modelo de síntesis de voz (text-to-speech) basado en StyleTTS 2, desarrollado por KirillTimo10 para la aplicación «Читалка» (Chitalka). El modelo genera voz con pronunciación de latín clásico y ha sido ajustado (fine-tuning) sobre grabaciones propias del autor a partir de un modelo StyleTTS 2 preentrenado en LibriTTS. Se distribuye en formato ONNX (cuatro grafos: text, duration, denoise y decoder) para ejecución sobre CPU mediante ONNX Runtime, con un tamaño de repositorio de aproximadamente 0,2 GB.

El modelo resuelve la necesidad de una voz sintética en latín clásico dentro de una aplicación concreta de lectura, no como un modelo de propósito general. Su relevancia es limitada fuera de ese contexto: las condiciones de uso restringen explícitamente su empleo a la aplicación «Читалка» y prohíben presentar la voz generada como una grabación real o suplantar al autor. No es un modelo de lenguaje ni un transformer de texto: es un sistema TTS de dos etapas (codificador de texto con PL-BERT y difusión de estilo con decoder a 24 kHz).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 (PL-BERT para fonemas + difusión de estilo ADPM2/Karras + decoder neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; no gestiona contexto conversacional) |
| Tipos de cuantizacion | float16 en disco para decoder/duration/denoise, convertidos a float32 en carga; text.onnx sin cuantización especificada |
| Idiomas soportados | latín clásico (la) |
| Licencia | other (licencia personalizada «chitalka-latin-voice») |
| Formato de pesos | ONNX (text.onnx, duration.onnx, denoise.onnx, decoder.onnx) + ficheros auxiliares (noise.bin, ref_s.bin, roomtone.f32, symbols.json, config.json) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura StyleTTS 2 de Yinghao Aaron Li y colaboradores (código MIT). El pipeline se divide en cuatro componentes exportados a ONNX: un codificador de texto basado en PL-BERT que convierte fonemas en representaciones, un predictor de duración (`duration.onnx`), un módulo de difusión de estilo (`denoise.onnx`, con muestreador ADPM2 y programación Karras) y un decoder que produce audio a 24 kHz (`decoder.onnx`). Los pesos de decoder, duration y denoise se almacenan en float16 y se convierten a float32 al cargar; las capas idénticas de PL-BERT se escriben una sola vez para reducir el tamaño.

El entrenamiento parte de un modelo StyleTTS 2 preentrenado sobre LibriTTS (H. Zen et al., Google, CC BY 4.0) y se ajusta con grabaciones de texto latino del propio autor. No se dispone de datos sobre número de tokens, horas de audio, composición del dataset, ni sobre el uso de técnicas de alineamiento o RLHF/DPO; estos detalles no están documentados en la model card. El autor indica que el audio resultante no difiere de la exportación original de 641 MB.

## Capacidades

- Síntesis de voz (text-to-speech) en latín clásico a 24 kHz.
- Conversión de texto a fonemas mediante PL-BERT.
- Predicción de duración de fonemas para control del ritmo.
- Modelado de estilo y prosodia mediante difusión (ADPM2/Karras).
- Inclusión de ruido de sala (`roomtone.f32`) y estilo de referencia (`ref_s.bin`) para naturalidad.
- Ejecución en CPU mediante ONNX Runtime (sin requisito de GPU).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada ni generación de texto.

## Casos de uso

- Lectura de textos latinos en la aplicación «Читалка»: el modelo está diseñado específicamente para sintetizar voz de latín clásico dentro de esa aplicación, con los cuatro grafos ONNX cargados en ONNX Runtime sobre CPU.
- Audiolibros o materiales didácticos de latín: al generar voz a 24 kHz con pronunciación clásica, puede emplearse para narrar pasajes de autores latinos en contextos educativos, siempre que se respete la restricción de uso en «Читалка».
- Apoyo a estudiantes de latín: permite escuchar la pronunciación reconstruida de textos clásicos, útil para practicar fonética y prosodia.
- Integración en pipelines de lectura accesible: al ejecutarse en CPU vía ONNX, puede incrustarse en aplicaciones de escritorio o servidores sin GPU para convertir texto latino en audio bajo demanda.
- Generación de material de práctica de pronunciación: el ajuste sobre grabaciones del autor permite producir muestras consistentes de un mismo hablante para ejercicios de escucha.
- Prototipado de TTS con StyleTTS 2 en ONNX: el repositorio sirve como ejemplo de exportación de StyleTTS 2 a ONNX con cuantización float16 y deduplicación de capas PL-BERT, reutilizable como referencia técnica.
- No es adecuado para atención al cliente, generación de código, agentes ni tareas de razonamiento: no es un modelo de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas (MOS, WER, RTF) ni comparaciones con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para ejecución en CPU con ONNX Runtime.
- GPU recomendadas: no disponible; no se documenta uso de GPU.
- Cabe en GPU consumer: sí, en principio, al ser un modelo de ~0,2 GB en disco y pesos float16 convertidos a float32 en carga, pero no hay datos de consumo de memoria en ejecución.
- Opciones de despliegue: ONNX Runtime (CPU), con los cuatro grafos text.onnx, duration.onnx, denoise.onnx y decoder.onnx más los ficheros auxiliares. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chitalka-latin-voice | StyleTTS 2 ONNX (TTS) | no disponible | no aplica | other (solo «Читалка») | Hugging Face |
| StyleTTS 2 (original) | TTS | no disponible | no aplica | MIT (código) | GitHub |
| LibriTTS (modelo base) | TTS | no disponible | no aplica | CC BY 4.0 | OpenSLR |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a tipo, licencia y disponibilidad; no hay métricas de calidad ni de latencia para contrastar.

## Limitaciones y advertencias

- Licencia restrictiva: el uso está limitado exclusivamente a la aplicación «Читалка»; no se permite uso comercial general ni redistribución fuera de ese contexto.
- Prohibición de suplantación: no se puede presentar la voz generada como una grabación real de lectura ni usarla para hacerse pasar por Kirill.
- El audio es sintético: la model card advierte explícitamente de que la voz generada no es una grabación real.
- Cobertura lingüística mínima: solo latín clásico; no hay soporte para otros idiomas ni para variantes de latín.
- Sin datos de calidad: no hay benchmarks, métricas de MOS ni evaluación de inteligibilidad; el rendimiento real es desconocido.
- Sin datos de entrenamiento: se desconoce el volumen de audio de ajuste, la composición del dataset y si hubo validación objetiva.
- Riesgo de alucinación en TTS: no aplica en el sentido de generación de texto, pero sí existe riesgo de pronunciación incorrecta o artefactos en fonemas no vistos durante el ajuste.
- Dependencia de ONNX Runtime: el despliegue está atado a este runtime y a los ficheros auxiliares (symbols.json, config.json, noise.bin, ref_s.bin, roomtone.f32); no hay pesos en safetensors ni GGUF.
- Sesgos: no documentados; al estar ajustado sobre grabaciones de un único hablante, la voz refleja sus características y no representa diversidad de hablantes.

## Enlaces

- Hugging Face: https://huggingface.co/KirillTimo10/chitalka-latin-voice
- StyleTTS 2 (código, MIT): https://github.com/yl4579/StyleTTS2
- LibriTTS (dataset/modelo base, CC BY 4.0): https://www.openslr.org/60/
