# hamtaai/chatterbox-orus

## Resumen
Chatterbox Persian (Orus) es un ajuste fino mediante LoRA del modelo TTS `ramin-mahmoodi/Chatterbox-Persian-Expressive`, publicado por el usuario `hamtaai` en Hugging Face. El modelo está orientado a síntesis de voz (text-to-speech) en persa (`fa`) para un único hablante, y se distribuye en la librería `chatterbox`.

Se apoya en la arquitectura Chatterbox de Resemble AI (componentes `ve`, `s3gen`, `conds` y tokenizer) y añade un adaptador LoRA de rango 32 entrenado junto con los módulos `text_emb` y `text_head`. El repositorio incluye tanto el adaptador LoRA como los pesos T3 fusionados en un único fichero `t3_finetuned_merged.safetensors` (2,3 GB en total).

Su relevancia es limitada pero concreta: ofrece una vía reproducible para clonar o ajustar voz persa con un único hablante sobre un motor TTS abierto, sin necesidad de reentrenar el modelo completo. No hay datos publicados de descargas ni likes, y la licencia no está especificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en Chatterbox (ResembleAI); ajuste fino LoRA sobre T3 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Persa (`fa`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (LoRA + `t3_finetuned_merged.safetensors`) |

## Arquitectura y entrenamiento
El modelo parte de `ramin-mahmoodi/Chatterbox-Persian-Expressive`, a su vez basado en los componentes del motor `ResembleAI/chatterbox`: codificador de voz (`ve`), generador `s3gen`, condicionantes (`conds`) y tokenizer. Sobre esta base se ha aplicado un ajuste fino LoRA de rango 32 en la configuración estándar de `chatterbox-finetuning` con `is_lora=True`, añadiendo módulos `text_emb` y `text_head` entrenados.

El entrenamiento se realizó sobre un dataset persa de un único hablante (`hamtaai/tts`). No se especifica el número de horas de audio, el régimen de entrenamiento, el uso de RLHF/DPO ni innovaciones técnicas adicionales. El repositorio incluye dos artefactos: el adaptador LoRA en `new_lang_adapter/` y los pesos T3 fusionados en `t3_finetuned_merged.safetensors`, que sustituyen a `t3_cfg.safetensors`.

## Capacidades
- Síntesis de voz (text-to-speech) en persa para un único hablante.
- Ajuste fino LoRA aplicable mediante `chatterbox-finetuning`.
- Integración con el pipeline estándar de Chatterbox (ve, s3gen, conds, tokenizer).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión.
- No se documentan modos de pensamiento (etiquetas think), audio de entrada ni multilingüismo más allá del persa.

## Casos de uso
- Narración de contenidos persas: generar audio a partir de texto en persa con una voz coherente de un solo hablante, usando el pipeline Chatterbox y los pesos fusionados.
- Prototipos de asistentes de voz en persa: integrar el TTS en un pipeline ASR+LLM+TTS para respuestas habladas con la voz ajustada.
- Audiolibros y podcasts: sintetizar capítulos completos con un único timbre consistente, aprovechando que el modelo está entrenado sobre una sola voz.
- Accesibilidad: convertir artículos y documentación persa en audio para usuarios con discapacidad visual.
- Localización de contenidos: doblar vídeos cortos o tutoriales en persa con la voz ajustada.
- Investigación en TTS persa: servir como punto de partida reproducible para experimentar con LoRA de rango 32 sobre Chatterbox y comparar variantes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible en la model card; el repo ocupa 2,3 GB, lo que sugiere un consumo moderado en inferencia, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable por el tamaño del repo, pero no confirmado en la documentación.
- Opciones de despliegue: librería `chatterbox` (referenciada como `library_name`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible: no se han proporcionado datos de modelos comparables ni métricas del modelo base.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hamtaai/chatterbox-orus | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| ramin-mahmoodi/Chatterbox-Persian-Expressive | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| ResembleAI/chatterbox | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias
- Licencia no especificada: no se puede confirmar el uso comercial; verificar los términos del modelo base `ResembleAI/chatterbox` y de `ramin-mahmoodi/Chatterbox-Persian-Expressive`.
- Entrenado para un único hablante: la variabilidad de voces es limitada.
- Solo persa (`fa`): no hay soporte multilingüe documentado.
- Sin métricas de calidad (MOS, WER) ni benchmarks publicados; el rendimiento real no está verificado.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria.
- No se documentan requisitos de hardware ni procesos de cuantización.
- Riesgo de artefactos y alucinaciones auditivas propio de los modelos TTS, no evaluado en la model card.

## Enlaces
- Hugging Face: https://huggingface.co/hamtaai/chatterbox-orus
- Modelo base: https://huggingface.co/ramin-mahmoodi/Chatterbox-Persian-Expressive
- Motor base Chatterbox: https://huggingface.co/ResembleAI/chatterbox
