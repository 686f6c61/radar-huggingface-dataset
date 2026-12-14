# ggufvault/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF

## Resumen

Qwen3-TTS-12Hz-1.7B-VoiceDesign es un modelo de síntesis de voz (text-to-speech) desarrollado por el equipo Qwen (Alibaba). Este repositorio concreto es la versión cuantizada en formato GGUF publicada por ggufvault, que permite ejecutar el modelo de forma local mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI. El modelo base resuelve la generación de audio hablado a partir de texto con control de diseño de voz (voice design), es decir, la posibilidad de especificar características de la voz generada.

La arquitectura declarada es `Qwen3TTSForConditionalGeneration` (tipo `qwen3_tts`), con aproximadamente 1.733 millones de parámetros según los metadatos del Hub (la model card cita 1,92B). El repositorio incluye únicamente una cuantización estática K-Quant en Q8_0 de 1,85 GB, generada con llama.cpp. La licencia es Apache 2.0, lo que facilita el uso comercial y la integración en productos.

La relevancia de esta ficha radica en que empaqueta un modelo TTS de 1,7B en un único archivo GGUF de menos de 2 GB, ejecutable en hardware de consumo. No obstante, la información pública disponible sobre el modelo base (idiomas, contexto, benchmarks, datos de entrenamiento) es muy limitada en los metadatos proporcionados, por lo que muchos campos se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3TTSForConditionalGeneration (`qwen3_tts`) |
| Parámetros totales | 1.733.157.888 (metadatos Hub); 1,92B según model card |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa `-c 8192`) |
| Tipos de cuantización | Q8_0 (único archivo publicado); la model card menciona también Q6_K, Q5_K_M y Q4_K_M como métodos soportados, pero no se incluyen archivos |
| Idiomas soportados | no disponibles (la etiqueta `multilingual` aparece en los tags) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Q8_0); el modelo base original presumiblemente en safetensors, no confirmado |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3-TTS y emplea la arquitectura `Qwen3TTSForConditionalGeneration`, orientada a la generación condicional de audio a partir de texto. El nombre del modelo incluye "12Hz", que sugiere una tasa de tokens de audio de 12 Hz en el codificador o tokenizador de audio, aunque no se detalla en la información disponible. El repositorio GGUF es una conversión estática K-Quant realizada con llama.cpp; no se aportan datos sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO o técnicas de decodificación especulativa).

No se dispone de información sobre innovaciones técnicas específicas del modelo base más allá de la propia tarea de TTS y del control de diseño de voz. Tampoco se documenta si el modelo emplea un codificador de audio neuronal, un vocoder separado o un esquema de tokens discretos. Todos estos detalles se consideran no disponibles.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto de entrada, con control de diseño de voz (voice design) según el nombre del modelo.
- Soporte multilingüe declarado mediante la etiqueta `multilingual`, aunque no se especifican los idiomas concretos.
- Formato de prompt ChatML (`<|im_start|>` / `<|im_end|>`), lo que permite integrarlo en pipelines conversacionales.
- Soporte de tool calling / function calling según el formato documentado en la model card (bloque `<tools>` y `<tool_call>`), aunque su utilidad real en un modelo TTS es dudosa y probablemente heredada del formato genérico.
- Ejecución local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatible con endpoints OpenAI (etiqueta `endpoints_compatible`).
- No se documentan capacidades de visión, audio de entrada, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Generación de audiolibros y narración: el modelo puede convertir texto largo en voz sintética con características de voz configurables, adecuado para producción de contenido narrado en local sin depender de APIs externas.
- Asistentes de voz para aplicaciones: integrado en un pipeline con llama.cpp u Ollama, permite generar respuestas habladas en tiempo cuasi real en hardware de consumo, útil para prototipos de asistentes conversacionales.
- Accesibilidad: conversión de texto a voz para lectores de pantalla o aplicaciones de accesibilidad, con la ventaja de ejecutarse en local y preservar la privacidad del contenido leído.
- Diseño de voces para videojuegos y animación: la funcionalidad de voice design permite generar variantes de voz para personajes sin grabar locuciones, agilizando la preproducción.
- Doctrina y formación interna: generación de material audio para cursos o pódcasts corporativos a partir de documentación existente, con despliegue en servidores propios.
- Pruebas de integración en pipelines de CI: al ser un GGUF de 1,85 GB, se puede incluir en tests automatizados de aplicaciones que consumen TTS, verificando la integración sin coste de API.
- Investigación en TTS: servir como baseline cuantizado para comparar calidad de síntesis frente a modelos mayores o no cuantizados en entornos con VRAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB según la model card (archivo de 1,85 GB más margen para KV-cache).
- GPU recomendadas: cualquier GPU con al menos 3 GB de VRAM efectiva; se beneficia de offload completo (`-ngl 99`) en CUDA, Metal o Vulkan.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090, así como en Apple Silicon con Metal.
- Opciones de despliegue: llama.cpp (CLI y servidor compatible con OpenAI), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- Latencia y throughput: no disponibles; dependen del hardware y de la longitud del texto a sintetizar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-VoiceDesign (GGUF, este repo) | ~1,7B | no disponible | Apache 2.0 | GGUF Q8_0 | Hugging Face (ggufvault) |
| Qwen3-TTS-12Hz-1.7B-VoiceDesign (base) | ~1,7B | no disponible | Apache 2.0 | safetensors (presumible) | Hugging Face (Qwen) |
| Otras alternativas TTS open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- La información pública del modelo base es muy escasa: no se documentan idiomas, contexto, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad antes de desplegarlo.
- Al ser un modelo TTS, existe riesgo de generar audio con artefactos, prosodia incorrecta o pronunciación errónea en textos con nombres propios, siglas o idiomas no cubiertos.
- Riesgo de uso indebido para suplantación de voz o deepfakes; conviene aplicar medidas de consentimiento y verificación en producción.
- Solo se publica la cuantización Q8_0; no hay versiones más pequeñas (Q4_K_M, Q5_K_M) pese a que la model card las menciona, lo que limita el despliegue en hardware con menos de 2,5 GB disponibles.
- El pipeline declarado en el Hub es `text-generation`, no `text-to-speech`, lo que puede provocar que algunas herramientas no detecten correctamente la tarea real del modelo.
- El soporte de tool calling documentado parece heredado del formato genérico de Qwen y no está claro que sea funcional en un modelo TTS.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base antes de un despliegue downstream.
- No se documentan sesgos específicos, pero al ser un modelo multilingüe entrenado con datos desconocidos, es probable que presente sesgos de pronunciación y cobertura desigual entre idiomas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de características de cuantización de llama.cpp: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
- Análisis de cuantizaciones GGUF (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
