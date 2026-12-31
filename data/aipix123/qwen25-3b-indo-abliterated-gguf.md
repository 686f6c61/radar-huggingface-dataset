# aipix123/qwen25-3b-indo-abliterated-gguf

## Resumen

`aipix123/qwen25-3b-indo-abliterated-gguf` es una conversión a formato GGUF de un ajuste fino derivado de Qwen2.5-3B-Instruct, publicado por el usuario `aipix123`. El nombre del repositorio indica dos modificaciones respecto al modelo base: un ajuste orientado al indonesio ("indo") y una técnica de "abliteration", que consiste en eliminar direcciones de activación asociadas al rechazo para reducir las negativas del modelo a peticiones sensibles. El entrenamiento y la conversión a GGUF se realizaron con Unsloth, según la model card.

El modelo tiene 3.085.938.688 parámetros (aproximadamente 3,09 mil millones), lo que lo sitúa en la categoría de modelos pequeños aptos para ejecución local en hardware de consumo. El repositorio ocupa 1,9 GB e incluye un único archivo cuantizado en Q4_K_M, además de un Modelfile para Ollama. Está pensado para inferencia con llama.cpp y con el ecosistema Ollama.

Su relevancia es limitada pero concreta: ofrece una variante sin censura y orientada al indonesio de un modelo de 3B, útil para experimentación con modelos locales en ese idioma. No obstante, el repositorio no publica licencia, idiomas declarados, benchmarks ni detalles del dataset de ajuste, por lo que su evaluación rigurosa queda pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, según tags del repositorio) |
| Parametros totales | 3.085.938.688 (aproximadamente 3,09B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado) |
| Idiomas soportados | No disponibles (el nombre sugiere ajuste al indonesio; no confirmado en metadatos) |
| Licencia | No disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo deriva de Qwen2.5-3B-Instruct, un transformer decoder-only denso de la familia Qwen2.5 de Alibaba. Según la model card, fue ajustado y convertido a GGUF mediante Unsloth. El nombre del repositorio indica un ajuste fino supervisado (el archivo se llama `Qwen2.5-3B-Instruct-abliterated-SFT.Q4_K_M.gguf`) con abliteration aplicada, una técnica que identifica y suprime direcciones en el espacio de activaciones responsables de los comportamientos de rechazo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre hiperparámetros del ajuste. Tampoco se documenta qué parte del ajuste corresponde al indonesio y qué parte a la abliteration. La model card solo menciona que el entrenamiento fue "2x faster" con Unsloth, sin más detalles técnicos.

## Capacidades

- Generación de texto conversacional en el estilo del modelo base Qwen2.5-3B-Instruct.
- Razonamiento y matemáticas básicas, heredadas del modelo base (no verificadas en esta variante).
- Generación de código, presumiblemente heredada del modelo base.
- Reducción de rechazos ante peticiones sensibles gracias a la abliteration (comportamiento esperado, no documentado con pruebas).
- Posible soporte de indonesio mejorado respecto al base (inferido del nombre, no confirmado).
- Compatibilidad con llama.cpp mediante `llama-cli` y con Ollama mediante el Modelfile incluido.
- Soporte de plantillas de chat con la opción `--jinja` de llama.cpp.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Experimentación local con modelos sin censura: el modelo permite probar respuestas a peticiones que el Qwen2.5-3B-Instruct original rechazaría, útil para investigación sobre alineación y seguridad en entornos controlados.
- Procesamiento de texto en indonesio en local: si el ajuste cumple lo que sugiere el nombre, puede emplearse para tareas de generación y resumen en indonesio en máquinas sin GPU dedicada, gracias a la cuantización Q4_K_M de 1,9 GB.
- Prototipado de chatbots conversacionales: el formato GGUF y el Modelfile de Ollama permiten desplegar un asistente conversacional en un portátil con unos pocos GB de RAM.
- Evaluación de técnicas de abliteration: investigadores pueden comparar las respuestas de esta variante con las del Qwen2.5-3B-Instruct original para medir el efecto de la supresión de direcciones de rechazo.
- Generación de texto asistida en pipelines de llama.cpp: la integración con `llama-cli --jinja` facilita su uso como componente de scripts de generación por lotes.
- Base para ajustes posteriores: al ser un modelo de 3B en GGUF, sirve como punto de partida para experimentos de fine-tuning con Unsloth en recursos limitados (aunque para reentrenar haría falta el modelo en formato safetensors, no incluido aquí).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2 a 2,5 GB con la cuantización Q4_K_M publicada (archivo de 1,9 GB más overhead de contexto).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; también funciona en CPU.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3050, RTX 3060, RTX 4060 o superiores; incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (`llama-cli -hf aipix123/qwen25-3b-indo-abliterated-gguf --jinja`), Ollama (Modelfile incluido), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| aipix123/qwen25-3b-indo-abliterated-gguf | 3,09B | No disponible | No disponible | GGUF (Q4_K_M) | Ajuste indo + abliteration, sin benchmarks |
| Qwen2.5-3B-Instruct (base) | 3,09B | 32.768 tokens (según documentación pública de Qwen) | Apache 2.0 (según documentación pública de Qwen) | Safetensors, GGUF | Modelo oficial con benchmarks publicados |
| Llama 3.2 3B Instruct | 3,21B | 128.000 tokens (según documentación pública de Meta) | Llama 3.2 Community License | Safetensors, GGUF | Alternativa oficial de Meta con soporte multilingüe |

La comparativa se basa en datos públicos de los modelos base; no se dispone de benchmarks de esta variante concreta para medir el impacto del ajuste en indonesio o de la abliteration.

## Limitaciones y advertencias

- La abliteration reduce los rechazos, lo que aumenta el riesgo de generar contenido dañino, sesgado o inapropiado; no debe desplegarse en producción sin filtros adicionales.
- No se publica licencia: el uso comercial es incierto y depende de la licencia del modelo base Qwen2.5-3B-Instruct (Apache 2.0 según la documentación oficial de Qwen), pero el repositorio no la declara.
- No hay benchmarks ni evaluación de calidad: el ajuste al indonesio y la abliteration pueden degradar el rendimiento general respecto al modelo base.
- Riesgo de alucinación propio de un modelo de 3B, agravado por la falta de evaluación.
- La longitud de contexto no está documentada en el repositorio; se desconoce si se mantiene la del modelo base.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.
- Solo se ofrece una cuantización (Q4_K_M), lo que limita el equilibrio entre calidad y tamaño.
- No se incluyen pesos en safetensors, por lo que no es directamente reentrenable desde este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aipix123/qwen25-3b-indo-abliterated-gguf
- Unsloth (herramienta de entrenamiento y conversión): https://github.com/unslothai/unsloth
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
