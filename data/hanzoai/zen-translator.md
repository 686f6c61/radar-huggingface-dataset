# hanzoai/zen-translator

## Resumen
Zen Translator (edición Hanzo AI) es un modelo de traducción hablada de código abierto desarrollado por Hanzo AI junto con la Zoo Labs Foundation, derivado por ajuste fino (finetune) del modelo canónico `zenlm/zen-translator`. Resuelve el problema de la traducción multilingüe de voz a voz: recibe audio y genera audio traducido en un idioma destino, cubriendo más de 100 pares de idiomas según la model card. Esta variante concreta, publicada en el repositorio `hanzoai/zen-translator` el 1 de enero de 2027, está pensada para la distribución empresarial y agéntica en Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`.

El repositorio contiene únicamente pesos de traducción de voz (`flow.pt`, `hift.pt` y `llm.pt`) junto con los ficheros de tokenizador y configuración, con un tamaño total de 2,6 GB. La arquitectura se describe como "Zen Speech Translation" y combina el módulo de flujo de CosyVoice2, un vocoder HiFT y un modelo de lenguaje. Según el propio autor, para traducción de texto pura hay que usar el preset Translate del dominio sobre `zenlm/zen-pro`, no este repositorio.

Su relevancia radica en que propone una alternativa Apache 2.0 de traducción de voz con pesos abiertos y acceso vía API compatible con el formato de OpenAI, orientada a despliegues de agentes conversacionales multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen Speech Translation (flujo CosyVoice2 + vocoder HiFT + LLM) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se reporta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés declarado en la etiqueta `language: en`; la model card menciona más de 100 pares de idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`flow.pt`, `hift.pt`, `llm.pt`) más tokenizador y configuración |

## Arquitectura y entrenamiento
El modelo se presenta como un sistema de traducción de voz con tres artefactos diferenciados: `flow.pt` (flujo generativo de CosyVoice2), `hift.pt` (vocoder neuronal HiFT para síntesis de la señal de audio) y `llm.pt` (componente de lenguaje). El repositorio incluye además los ficheros de tokenizador y configuración, con un tamaño total de 2,6 GB. Esta separación en flujo, vocoder y LLM corresponde a una arquitectura típica de traducción de voz end-to-end basada en modelos generativos de audio condicionados por texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la aplicación de RLHF/DPO ni innovaciones técnicas específicas del proceso de entrenamiento. Lo único documentado es que `hanzoai/zen-translator` es un ajuste fino de `zenlm/zen-translator` para la distribución de Hanzo AI y su plataforma de API.

## Capacidades
- Traducción de voz (speech-to-speech) entre más de 100 pares de idiomas, según la model card.
- Generación de audio traducido mediante el vocoder HiFT.
- Procesamiento de traducción condicionado por componente LLM (`llm.pt`).
- Acceso vía API compatible con endpoints de chat completions de OpenAI en `api.hanzo.ai`.
- Integración con `hanzo-engine` y el ecosistema Hanzo Cloud.
- Traducción de texto disponible a través del preset Translate de `zenlm/zen-pro`, no en este repositorio.
- No se documenta soporte de tool calling, agentes, visión ni otras modalidades.

## Casos de uso
- Atención al cliente multilingüe por voz: el modelo permitiría traducir en tiempo real intervenciones de clientes y agentes en más de 100 pares de idiomas, integrándose en centralitas o asistentes conversacionales que necesitan atender llamadas en varios idiomas.
- Localización de contenidos de audio: podcasts, videollamadas o formaciones grabadas podrían traducirse de voz a voz manteniendo el contenido oral en el idioma destino, sin pasar por una etapa separada de transcripción y síntesis.
- Asistentes agénticos desplegados en Hanzo Cloud: el modelo se expone mediante una API compatible con OpenAI en `api.hanzo.ai`, lo que facilita integrarlo en pipelines de agentes que ya consumen ese formato de endpoint.
- Traducción para soporte telefónico empresarial: la distribución `hanzo-engine` sugiere un uso orientado a despliegues gestionados, útil para centralizar la traducción de llamadas entrantes en organizaciones internacionales.
- Investigación en traducción de voz: al liberarse los pesos `flow.pt`, `hift.pt` y `llm.pt` bajo Apache 2.0, investigadores pueden analizar y adaptar el sistema completo de traducción hablada.
- Sistemas de interpretación en directo para eventos o reuniones: el soporte amplio de pares de idiomas lo hace apto para pruebas de interpretación simultánea o diferida en entornos controlados.
- Doblaje automatizado de clips cortos: combinando el flujo y el vocoder HiFT se podrían traducir fragmentos de audio a un idioma destino conservando la naturalidad de la voz generada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- El repositorio ocupa 2,6 GB, por lo que la inferencia en precisión original podría caber en GPUs de consumo con suficiente memoria (por ejemplo, RTX 4080/4090 de 16-24 GB), aunque no se documentan requisitos oficiales.
- No se especifican cifras de VRAM por cuantización ni existen versiones GGUF publicadas.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño del checkpoint, GPUs profesionales como A100 o H100 permitirían holgura, pero es una inferencia, no un dato del autor.
- Opciones de despliegue: la model card cita integración con `hanzo-engine` y acceso vía `api.hanzo.ai` con un endpoint compatible con OpenAI chat completions. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible: la información proporcionada no incluye modelos comparables de traducción de voz en cuanto a parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias
- El repositorio es experimental: la tarjeta lo describe como "Experimental voice translation weights" y contiene solo pesos más configuración, no un pipeline de inferencia listo para producción.
- La etiqueta `language: en` declara únicamente inglés, lo que entra en tensión con la reivindicación de "más de 100 pares de idiomas"; no queda documentado qué idiomas están efectivamente cubiertos con calidad.
- No está claro el proceso de integración: no se detalla cómo combinar `flow.pt`, `hift.pt` y `llm.pt`, ni qué dependencias (por ejemplo, CosyVoice2) se necesitan.
- Riesgo de alucinación o artefactos en el audio generado: no se reportan evaluaciones automáticas ni humanas en la información disponible.
- Para traducción de texto, la model card indica explícitamente que hay que usar `zenlm/zen-pro`; este repositorio no sirve para ese propósito.
- No se detalla el sesgo por idioma ni la calidad para idiomas de bajos recursos.
- Licencia Apache 2.0: permite uso comercial, pero deben revisarse `LICENSE` y `NOTICE` del repositorio.
- No se han documentado benchmarks, pruebas de robustez ni métricas de calidad que respalden el despliegue en producción.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/hanzoai/zen-translator
- Modelo base: https://huggingface.co/zenlm/zen-translator
- Preset de traducción de texto: https://huggingface.co/zenlm/zen-pro
- Colección Zen Translator: https://huggingface.co/collections/zenlm/zen-translator-spoken-translation
- Web del proyecto: https://zenlm.io
- Documentación: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Consola/API: https://console.hanzo.ai
- API: https://api.hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
