# iBinh/whisper-tiny-GGUF

## Resumen

`iBinh/whisper-tiny-GGUF` es una conversión al formato GGUF del modelo `openai/whisper-tiny`, el miembro más pequeño de la familia Whisper de OpenAI para reconocimiento automático del habla (ASR). Lo publica el usuario iBinh con el objetivo declarado de servir como copia de despliegue para "FEIT Bot", y el autor indica explícitamente que no ha entrenado ni comprimido el modelo: los ficheros proceden de repositorios públicos de Hugging Face.

El modelo resuelve la transcripción de voz a texto en un entorno de recursos muy limitados. Whisper-tiny es un transformer encoder-decoder de aproximadamente 39 millones de parámetros, diseñado para ejecutarse en CPU o en GPU de gama baja mediante `whisper.cpp`. Su relevancia práctica es la de un artefacto listo para usar con el ecosistema GGML/whisper.cpp en aplicaciones de dictado, subtitulado o asistentes de voz embebidos, no la de un modelo con mejoras propias respecto al original.

Al tratarse de una derivación sin fine-tuning ni evaluación publicada, la ficha describe las características heredadas de `openai/whisper-tiny` y marca como no disponible cualquier dato específico de esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), con encoder de audio y decoder autoregresivo |
| Parametros totales | ~39 millones (heredado de openai/whisper-tiny; no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper-tiny original: ventana de audio de 30 s por chunk) |
| Tipos de cuantizacion | f16 (único indicado en los tags); no se listan otras variantes en el repo |
| Idiomas soportados | No disponible en la model card; Whisper-tiny original es multilingüe (99 idiomas según OpenAI) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF / GGML (librería whisper.cpp); tamano del repo 0.1 GB |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper-tiny: un encoder que procesa espectrogramas log-Mel de 80 canales en ventanas de 30 segundos y un decoder que genera tokens de texto de forma autoregresiva, con tokens especiales para idioma, tarea (transcribir/traducir) y marcas de tiempo. No hay innovaciones añadidas en esta conversión: el autor declara que no ha entrenado ni recomprimido el modelo, solo ha empaquetado los pesos en GGUF para consumo con `whisper.cpp`.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, número de tokens, composición de datos ni si hubo RLHF/DPO en el modelo original. Tampoco se documenta el proceso de conversión (herramienta empleada, versión de whisper.cpp, verificación de calidad numérica). Cualquier afirmación sobre entrenamiento debe remitirse a la documentación de `openai/whisper-tiny`, no a esta model card.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en el pipeline `automatic-speech-recognition`.
- Traducción de voz a inglés (capacidad heredada de Whisper, si el decoder expone la tarea `translate`).
- Generación de marcas de tiempo por segmento (heredado de Whisper; no verificado en esta conversión).
- Soporte de audio multilingüe según el modelo base (no confirmado en la model card de esta derivación).
- Ejecución en CPU y GPU mediante `whisper.cpp` gracias al formato GGUF.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión ni modo de pensamiento.

## Casos de uso

- Dictado en aplicaciones de escritorio: integrar el GGUF en una herramienta local que transcriba pulsaciones de voz a texto; el tamaño de ~39 M de parámetros permite ejecución en CPU sin GPU dedicada.
- Subtitulado de vídeos cortos: generar transcripciones con marcas de tiempo para clips de menos de 30 segundos por chunk, usando `whisper.cpp` en un pipeline de postproducción.
- Asistentes de voz embebidos: desplegar en dispositivos con poca memoria (Raspberry Pi, mini-PC) para comandos de voz de baja latencia donde no se requiere alta precisión.
- Transcripción de notas de voz en apps móviles: procesar audio localmente para evitar enviar datos a servicios en la nube.
- Prototipado y pruebas de pipelines ASR: usar esta copia como baseline ligero en pruebas de integración de `whisper.cpp` antes de escalar a modelos `small`, `medium` o `large`.
- Automatización de actas de reuniones breves: transcribir fragmentos de audio en un backend que luego pase el texto a un LLM para resumen; el modelo pequeño actúa como primer eslabón rápido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 0.1 GB en f16, por lo que la inferencia cabe holgadamente en menos de 1 GB de memoria (CPU o GPU).
- GPU recomendadas: cualquier GPU consumer sirve; no se requiere A100/H100. Incluso RTX 3060 o integradas son suficientes.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de memoria libre; también en CPU.
- Opciones de despliegue: `whisper.cpp` (librería declarada), `llama.cpp` con soporte de audio (según versión), y bindings de whisper.cpp para Python/Node. No se indica compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| iBinh/whisper-tiny-GGUF | ~39 M | 30 s por chunk (heredado) | Apache-2.0 | Hugging Face (este repo) |
| openai/whisper-tiny | ~39 M | 30 s por chunk | Apache-2.0 | Hugging Face (modelo base) |
| openai/whisper-base | ~74 M | 30 s por chunk | Apache-2.0 | Hugging Face |
| openai/whisper-small | ~244 M | 30 s por chunk | Apache-2.0 | Hugging Face |

La única diferencia relevante frente a `openai/whisper-tiny` es el formato (GGUF frente a safetensors/PyTorch). Frente a `whisper-base` o `whisper-small`, este modelo ofrece menor tamaño y menor coste de cómputo a cambio de menor precisión, que no se cuantifica aquí por falta de benchmarks publicados.

## Limitaciones y advertencias

- Es una copia no verificada: el autor declara no haber entrenado ni recomprimido el modelo; no se documenta validación numérica frente al original.
- Precisión limitada: al derivar de Whisper-tiny, la calidad en acentos, ruido de fondo e idiomas poco representados es inferior a la de modelos mayores; no se aportan métricas en esta ficha.
- Riesgo de alucinación en ASR: Whisper puede generar texto plausible en silencios o audio ininteligible; conviene aplicar filtros de confianza y detección de silencio.
- Idiomas no confirmados: la model card no lista idiomas; debe consultarse la del modelo base antes de asumir cobertura multilingüe.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda conservar el fichero LICENSE y revisar la licencia del modelo base.
- Sin mantenimiento ni soporte: 0 descargas y 0 likes en el momento de la consulta; el repositorio es una copia personal.
- No apto para producción crítica sin validación propia, dado que no hay tests ni evaluación publicados.

## Enlaces

- Hugging Face: https://huggingface.co/iBinh/whisper-tiny-GGUF
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Repositorio whisper.cpp (referencia del formato GGML/GGUF): https://github.com/ggerganov/whisper.cpp
- Paper original de Whisper (referencia): https://arxiv.org/abs/2212.04356
