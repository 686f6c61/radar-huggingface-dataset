# aangelakis/STOMA-VoxCPM2-M2-LoRA

## Resumen

STOMA-VoxCPM2-M2-LoRA es un adaptador LoRA para el modelo de síntesis de voz VoxCPM2 de OpenBMB, desarrollado por el usuario aangelakis. El adaptador especializa el modelo base en la voz de un hablante masculino concreto (denominado M2) del corpus de voz en griego STOMA, de modo que el modelo pueda generar audio en griego con esa identidad vocal específica.

Se trata de un adaptador de bajo rango (rank 8, alpha 16) que modifica únicamente el modelo de lenguaje y el transformer de difusión del modelo base, sin tocar el proyector. El repositorio contiene solo los pesos del adaptador; es imprescindible descargar también el modelo base openbmb/VoxCPM2 para poder usarlo. El modelo está orientado a text-to-speech en griego moderno y se distribuye bajo licencia Apache-2.0.

Su relevancia es acotada pero clara: demuestra un flujo de trabajo reproducible de adaptación de un TTS neuronal a un hablante concreto con recursos muy modestos (una única RTX 4070 Ti de 12 GB), y publica una evaluación de inteligibilidad con Whisper que permite comparar el adaptador frente al modelo base y frente a grabaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre VoxCPM2 (modelo base de text-to-speech con LM y diffusion transformer) |
| Parametros totales | No disponible (solo se publican los hiperparámetros del LoRA: rank 8, alpha 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Griego (código `el`) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (pesos de adaptador LoRA para la librería `voxcpm`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre VoxCPM2, un sistema de síntesis de voz que combina un modelo de lenguaje y un transformer de difusión (DiT) para generar audio. El LoRA se configuró con `enable_lm: true`, `enable_dit: true` y `enable_proj: false`, es decir, se adaptan el LM y el DiT pero no el proyector. Los hiperparámetros son rank 8, alpha 16 y dropout 0.0.

El entrenamiento utilizó 667 clips de audio en griego del hablante M2 del corpus STOMA, con duraciones de 3 a 30 segundos y un total aproximado de 1,02 horas. El audio se remuestreó a 16 kHz (la tasa del codificador AudioVAE), aunque el modelo genera salida a 48 kHz. Se empleó una tasa de aprendizaje de 1e-4, weight decay de 0.01, warm-up de 100 pasos y `max_batch_tokens: 4096`, todo ello en una única RTX 4070 Ti de 12 GB. El checkpoint publicado corresponde al paso 1500 de un plan de 2000 pasos.

El preprocesamiento del texto normalizó espacios y mapeó letras latinas visualmente similares a letras griegas (por ejemplo, "H" u "O") a sus equivalentes griegos, dejando intactos los extranjerismos y siglas reales (BBC, Facebook, etc.). La validación se hizo con sesiones de grabación completas reservadas (aproximadamente el 5% de los grupos de sesión), de modo que ninguna frase de validación comparte sesión con el entrenamiento.

## Capacidades

- Síntesis de voz (text-to-speech) en griego moderno con la voz del hablante M2.
- Generación de audio a 48 kHz a partir de texto griego.
- Adaptación de identidad vocal mediante LoRA, con posibilidad de activar, desactivar o cambiar el adaptador en tiempo de ejecución (`load_lora`, `unload_lora`, `set_lora_enabled`).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es un modelo exclusivamente TTS.
- Capacidad multilingüe limitada al griego; no se reporta soporte de otros idiomas.

## Casos de uso

- Audiolibros y narración en griego: el adaptador permite generar pasajes largos con una voz masculina coherente a partir de texto griego, usando el modelo base para la prosodia y el adaptador para fijar la identidad vocal.
- Locuciones para contenidos educativos o divulgativos en griego: útil para producir narraciones de cursos, vídeos o materiales accesibles con una voz estable y consistente a lo largo de múltiples clips.
- Prototipado de asistentes de voz en griego: integrable en una pipeline TTS para probar interfaces conversacionales en griego antes de invertir en grabaciones profesionales.
- Generación de avisos y mensajes automatizados: locuciones para sistemas de información pública, transporte o atención telefónica en griego, siempre etiquetadas como audio sintético.
- Investigación en síntesis de voz de bajos recursos: el adaptador sirve como referencia reproducible de ajuste LoRA sobre un TTS neuronal con menos de 12 GB de VRAM.
- Evaluación comparativa de inteligibilidad: útil como punto de partida para experimentos de ASR sobre voz sintética en griego, dado que el autor publica métricas CER/WER con Whisper.
- Doblaje o postproducción de bajo presupuesto: generación de voces en off para vídeos en griego con una identidad vocal concreta, con la advertencia de etiquetar el audio como generado por IA.

## Benchmarks y rendimiento

Evaluación de inteligibilidad sobre 40 frases de validación del hablante, transcritas con `openai/whisper-large-v3-turbo` sin ajuste y puntuadas tras minúsculas, eliminación de acentos y puntuación:

| Sistema | CER | WER |
|---|---|---|
| Grabaciones reales (suelo del evaluador) | 2,45% | 8,52% |
| Modelo base VoxCPM2 | 2,09% | 7,23% |
| Este adaptador (paso 1500) | 2,07% | 6,91% |

El autor advierte de que la muestra es pequeña y que diferencias de unas décimas están dentro del ruido. Puntuar por debajo de las grabaciones reales indica que el transcriptor no comete más errores con la voz sintética que con las grabaciones, no que la salida sea mejor que la humana. No se realizó prueba formal de escucha; solo se reporta inteligibilidad.

## Requisitos de hardware

- El adaptador se entrenó en una única RTX 4070 Ti de 12 GB, lo que indica que el ajuste LoRA es viable en GPU de consumo.
- La inferencia requiere cargar el modelo base VoxCPM2 además del adaptador; el autor no publica cifras de VRAM para inferencia.
- No se dispone de datos sobre GPU recomendadas (A100, H100, etc.) ni sobre latencia o throughput.
- Opciones de despliegue: la librería `voxcpm` (con `VoxCPM.from_pretrained` y `lora_weights_path`), `huggingface_hub` para la descarga y `soundfile` para guardar el audio. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- En Windows puede aparecer un error de `torch.compile` o Triton; el autor recomienda pasar `optimize=False` a `VoxCPM.from_pretrained`.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Notas |
|---|---|---|---|---|
| STOMA-VoxCPM2-M2-LoRA | Adaptador LoRA sobre VoxCPM2 | Griego | Apache-2.0 | Voz masculina M2 del corpus STOMA; requiere modelo base |
| openbmb/VoxCPM2 | Modelo base TTS | No disponible | Apache-2.0 | Modelo base sobre el que se aplica el adaptador |
| Otros TTS multilingües (p. ej. XTTS, Bark) | Modelos TTS completos | Multilingüe | Variable | No se dispone de comparación directa en la información proporcionada |

No se han publicado comparativas formales con otros adaptadores o modelos TTS en la información disponible.

## Limitaciones y advertencias

- Entrenado con habla leída de un solo hablante y una sola configuración de grabación; no se ha probado con otros estilos, emociones o condiciones ruidosas.
- La pronunciación de números, abreviaturas y nombres extranjeros puede ser poco fiable; se recomienda escribir los números como palabras.
- Las entradas muy cortas (una sola palabra) no se vieron en entrenamiento (clips de 3 a 30 s) y pueden ser menos estables.
- La calidad y el ancho de banda del audio dependen en gran medida del decodificador de VoxCPM2; el adaptador solo modifica el LM y el DiT.
- Riesgo de alucinación y de artefactos en la síntesis, no cuantificado en la model card.
- La licencia Apache-2.0 permite uso comercial, pero el modelo reproduce la voz de una persona real grabada para STOMA; el autor pide uso respetuoso y prohíbe su uso para suplantación, fraude o desinformación.
- El audio generado debe etiquetarse como generado por IA.
- El corpus STOMA está bajo CC-BY-4.0 y requiere atribución.
- El checkpoint publicado es el paso 1500 de un plan de 2000, por lo que no es la versión final prevista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aangelakis/STOMA-VoxCPM2-M2-LoRA
- Modelo base VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Dataset STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- Artículo del corpus STOMA (Language Resources and Evaluation, 2026): doi 10.1007/s10579-026-09973- (referencia bibliográfica citada en la model card; no se proporciona URL directa)
