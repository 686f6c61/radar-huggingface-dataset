# ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF

## Resumen

Esta ficha corresponde a una cuantización GGUF del modelo Qwen3-TTS-12Hz-1.7B-CustomVoice, un modelo de texto a voz (TTS) de la familia Qwen3 desarrollado por Qwen (Alibaba). El repositorio, publicado por el usuario ggufvault, no contiene los pesos originales sino conversiones estáticas a formato GGUF en cuatro niveles de cuantización (Q8_0, Q6_K, Q5_K_M y Q4_K_M), generadas con llama.cpp para facilitar su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base resuelve el problema de la síntesis de voz con capacidades de "custom voice", es decir, generación de audio hablado controlable. La variante de 12 Hz hace referencia a la frecuencia de tokens de audio del modelo, y su tamaño de aproximadamente 1.7-1.9 mil millones de parámetros lo sitúa en la gama de modelos TTS ejecutables en hardware de consumo. La licencia Apache 2.0 del modelo base se hereda en esta cuantización, lo que permite uso comercial sin restricciones.

Es relevante ahora porque las cuantizaciones GGUF de modelos TTS permiten integrar síntesis de voz en pipelines locales y privados, sin depender de APIs en la nube, con requisitos de memoria inferiores a 2,5 GB según el nivel de cuantización elegido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3TTSForConditionalGeneration (qwen3_tts) |
| Parametros totales | 1.733.157.888 (metadatos del Hub); la model card indica 1,92B |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible (los ejemplos usan 8192 tokens) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estáticos vía llama.cpp) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3TTSForConditionalGeneration, la clase de modelo de la familia Qwen3-TTS orientada a generación condicional de audio a partir de texto. El sufijo "12Hz" indica que el modelo trabaja con tokens de audio a una tasa de 12 por segundo, un ritmo bajo que reduce la longitud de las secuencias de audio y, por tanto, el coste computacional de la generación. La variante "CustomVoice" sugiere soporte para voz personalizada o clonación de locutores, aunque la model card de la cuantización no detalla el mecanismo exacto.

Sobre el entrenamiento del modelo base no se proporcionan datos en la información disponible: no se especifican el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas como RLHF o DPO. La contribución de ggufvault se limita a la conversión estática a K-quants mediante llama.cpp, un proceso que comprime los pesos en BF16 a formatos de 4 a 8 bits manteniendo la fidelidad del audio según las notas del propio repositorio.

## Capacidades

- Síntesis de texto a voz (TTS) con tokens de audio a 12 Hz
- Generación de voz personalizada ("custom voice"), según la denominación del modelo base
- Formato de prompt ChatML con etiquetas de sistema, usuario y asistente
- Plantilla de prompt con tool calling / function calling incluida en la model card (aunque su utilidad real en un modelo TTS no está documentada)
- Despliegue local mediante llama.cpp, Ollama, LM Studio, Jan, KoboldCpp y Open WebUI
- Cuatro niveles de cuantización para ajustar calidad frente a memoria

Nota: al tratarse de una cuantización de terceros, la model card no documenta capacidades específicas como soporte multilingüe, control prosódico o clonación zero-shot; esas características corresponden al modelo base y no se detallan en la información disponible.

## Casos de uso

- Narración de contenidos en local: generación de audio para vídeos, podcasts o audiolibros sin enviar texto a servicios externos, aprovechando que el modelo cabe en menos de 2 GB de VRAM con Q4_K_M.
- Asistentes de voz privados: integración en pipelines de asistente conversacional donde la síntesis de voz debe ejecutarse on-premise por privacidad, usando llama-server como backend.
- Prototipado de aplicaciones con voz: pruebas rápidas de interfaces habladas en LM Studio u Ollama sin configurar infraestructura de GPU en la nube.
- Accesibilidad: lectores de pantalla o herramientas de lectura de documentos que requieren TTS offline y de bajo coste computacional.
- Agentes con salida hablada: combinación con un LLM local de texto que genera respuestas y este modelo las convierte en audio, todo dentro del mismo ecosistema llama.cpp u Ollama.
- Integración en servidores de bajo consumo: despliegue en máquinas sin GPU dedicada gracias a que la inferencia GGUF funciona también en CPU (Metal, CUDA, Vulkan según la model card).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al ser un modelo TTS, las métricas habituales (MMLU, HumanEval, GSM8K) no son aplicables; las evaluaciones relevantes serían MOS (Mean Opinion Score), WER de inteligibilidad o similitud de locutor, y no constan en la model card.

## Requisitos de hardware

- Q8_0: archivo de 1,85 GB, ~2,5 GB de RAM/VRAM mínima
- Q6_K: archivo de 1,51 GB, ~2,1 GB de RAM/VRAM mínima
- Q5_K_M: archivo de 1,35 GB, ~2,0 GB de RAM/VRAM mínima
- Q4_K_M: archivo de 1,20 GB, ~1,8 GB de RAM/VRAM mínima (recomendado por la model card)
- Cabe con holgura en GPUs de consumo: RTX 3060 de 12 GB, RTX 4060 de 8 GB, RTX 4090 e incluso GPUs de 4 GB con offload parcial; también ejecutable solo en CPU
- Regla sugerida por la model card: elegir el nivel de cuantización cuyo tamaño más 1-2 GB de headroom para el KV-cache quepa en la VRAM disponible
- Despliegue: llama.cpp (llama-cli y llama-server con API compatible con OpenAI), Ollama (`ollama run hf.co/ggufvault/...:Q4_K_M`), LM Studio, Jan, KoboldCpp y Open WebUI
- Latencia y throughput: no disponibles

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-CustomVoice (base, Qwen) | 1,73-1,92B | BF16/safetensors | apache-2.0 | Pesos originales, máxima fidelidad |
| Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF (esta ficha) | 1,73-1,92B | GGUF (Q4_K_M a Q8_0) | apache-2.0 | Despliegue local con llama.cpp/Ollama |
| Modelos TTS ligeros alternativos (Piper, Kokoro) | <1B | onnx/GGUF | variables | Menor tamaño, sin ecosistema ChatML/Qwen |

La comparación cuantitativa de calidad de audio entre estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización de terceros (ggufvault), no el repositorio oficial de Qwen; la calidad de la conversión depende del proceso de cuantización y no ha sido validada por el equipo original de Qwen.
- La model card incluye una plantilla de tool calling heredada de la familia Qwen3, pero no documenta su funcionamiento real en un modelo TTS; no debe asumirse soporte de agentes.
- No se especifican idiomas soportados, capacidades de clonación de voz ni calidad prosódica: consultar la model card del modelo base antes de uso en producción.
- Riesgo de artefactos de audio por la cuantización a 4 bits (Q4_K_M, ~4,85 bits por peso), especialmente en sonidos complejos; para máxima fidelidad usar Q8_0.
- Sesgos y riesgo de alucinación: no aplicables directamente a un modelo TTS, aunque el modelo puede malpronunciar palabras fuera de distribución; no hay datos disponibles.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base por si existen restricciones adicionales sobre la voz o los datos de entrenamiento.
- Descarga cero y sin likes en el momento de la ficha: repositorio muy nuevo y sin adopción verificada por la comunidad.

## Enlaces

- Repositorio GGUF cuantizado: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Descarga directa Q4_K_M: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF/resolve/main/Qwen3-TTS-12Hz-1.7B-CustomVoice-Q4_K_M.gguf
