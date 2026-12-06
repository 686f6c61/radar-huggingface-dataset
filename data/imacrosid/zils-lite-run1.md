# imacrosid/zils-lite-run1

## Resumen

zils-lite-run1 es un modelo publicado por el usuario imacrosid en Hugging Face, con un total de 852.985.920 parámetros (aproximadamente 0,85 mil millones) almacenados en formato safetensors. El autor lo describe como un "weight-average soup" (mezcla por promedio de pesos) de dos cuerpos d3-lite publicados, con proporciones 0,565 y 0,435, construido sobre el modelo padre `d3-lite-0.8b-v1`. La model card reporta métricas sobre un conjunto público de 754 casos: exactitud de 0,8143, Brier score de 0,2533 y skill de +0,6312.

El modelo está etiquetado con la arquitectura `qwen3_5` y requiere `custom_code`, lo que implica que su carga no es directa con transformers estándar sin el código personalizado del repositorio. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales, aunque la ausencia de documentación sobre datos de entrenamiento, idiomas y capacidades limita seriamente su evaluación rigurosa.

Por su tamaño y su naturaleza de "soup" sobre un modelo base no documentado, se trata de un artefacto experimental de nicho más que de un modelo de propósito general listo para producción. La información pública disponible es mínima y no permite verificar la composición del dataset, el proceso de alineación ni el comportamiento fuera del conjunto de evaluación reportado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según tag del repositorio); requiere custom_code |
| Parámetros totales | 852.985.920 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 8,5 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá del tag `qwen3_5` y de la necesidad de cargar código personalizado (`custom_code`). El método de construcción declarado es un promedio de pesos ("weight-average soup") entre dos cuerpos d3-lite publicados, con coeficientes 0,565 y 0,435, partiendo del padre `d3-lite-0.8b-v1`. Este tipo de mezcla por promedio de pesos suele emplearse para combinar especializaciones de modelos fine-tuneados sobre una misma base, aunque sin documentación sobre los checkpoints de origen no es posible verificar qué capacidades aporta cada componente.

No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO o SFT. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal. La única información cuantitativa de entrenamiento o evaluación es la métrica sobre el conjunto público de 754 casos (exactitud 0,8143, Brier 0,2533, skill +0,6312), que sugiere una tarea de clasificación binaria o probabilística, aunque la naturaleza exacta de la tarea no se explicita.

## Capacidades

- Generación de texto: no documentada explícitamente; el formato de pesos y la arquitectura sugieren capacidad de modelado de lenguaje, pero no hay confirmación en la model card.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Evaluación probabilística: la métrica Brier y skill reportadas indican que el modelo produce salidas calibradas para alguna tarea de predicción, pero la tarea concreta no se describe.

## Casos de uso

- Evaluación experimental de técnicas de model soup: el modelo sirve como ejemplo reproducible de promedio de pesos sobre una base de 0,85B, útil para investigadores que estudien la fusión de checkpoints y su efecto en calibración (Brier 0,2533).
- Clasificación probabilística de bajo coste: dado el tamaño reducido (852M parámetros) y las métricas de calibración reportadas, podría emplearse en tareas de scoring binario donde se requiera una probabilidad calibrada, siempre que se valide la tarea exacta sobre la que fue medido.
- Prototipado en entornos con recursos limitados: al caber en una GPU de consumo con cuantización adecuada, permite experimentar con la arquitectura qwen3_5 y el código personalizado sin infraestructura dedicada.
- Investigación sobre reproducibilidad de model soups: el repositorio documenta las proporciones de mezcla (0,565 / 0,435) y el padre, lo que facilita replicar el proceso y comparar con otras combinaciones.
- Base para fine-tuning específico de dominio: al ser un modelo pequeño con licencia Apache 2.0, puede adaptarse a tareas concretas mediante SFT sin restricciones comerciales, aunque requiere validar previamente su comportamiento base.
- Benchmarking de herramientas de carga con custom_code: útil para probar pipelines de despliegue que deban manejar arquitecturas no estándar y código personalizado en transformers.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto |
|---|---|---|
| Exactitud | 0,8143 | 754 casos públicos (seed) |
| Brier score | 0,2533 | 754 casos públicos (seed) |
| Skill | +0,6312 | 754 casos públicos (seed) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. No se dispone de comparaciones con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: con 852M parámetros en fp16 se requieren aproximadamente 1,7 GB solo para pesos; en fp32 unos 3,4 GB. El repositorio ocupa 8,5 GB, lo que sugiere posible presencia de múltiples formatos o checkpoints adicionales.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; una RTX 3060, RTX 4060 o superior es suficiente. Para fp32 se recomienda 8 GB o más.
- Cabe en GPU de consumo: sí, en la mayoría de GPU modernas de consumo con 6 GB o más.
- Opciones de despliegue: al requerir `custom_code` y arquitectura `qwen3_5`, la carga con vLLM, llama.cpp u Ollama no está garantizada sin conversión previa. Se recomienda transformers con `trust_remote_code=True` y verificar compatibilidad.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-lite-run1 | 852.985.920 | no disponible | Apache 2.0 | Hugging Face (104 descargas) |
| Qwen2.5-0.5B | ~494M | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente soportado |
| Qwen2.5-1.5B | ~1.540M | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente soportado |
| SmolLM2-1.7B | ~1.700M | 8.192 tokens | Apache 2.0 | Hugging Face, soporte en llama.cpp |

La comparativa es aproximada: no se dispone de benchmarks estándar de zils-lite-run1 que permitan una comparación de rendimiento directa con estos modelos. La principal diferencia es que zils-lite-run1 requiere código personalizado y no declara contexto ni idiomas, mientras que las alternativas tienen documentación completa y soporte en herramientas estándar.

## Limitaciones y advertencias

- Documentación mínima: la model card no especifica datos de entrenamiento, idiomas, contexto ni tarea exacta, lo que impide evaluar su idoneidad para producción.
- Requiere `custom_code`: la carga con `trust_remote_code=True` implica ejecutar código del autor, con el riesgo de seguridad asociado; auditar el código antes de usarlo en entornos sensibles.
- Riesgo de alucinación: no evaluado ni documentado; al ser un modelo pequeño, la tasa de alucinación en generación abierta probablemente sea alta, aunque no hay datos.
- Sesgos conocidos: no documentados; la ausencia de información sobre el dataset impide evaluar sesgos de género, idioma o dominio.
- Métricas sobre un conjunto reducido: las cifras reportadas (754 casos) no constituyen una validación robusta y podrían no generalizar.
- Compatibilidad limitada: la arquitectura `qwen3_5` con código personalizado puede no funcionar en vLLM, llama.cpp u Ollama sin conversión, lo que restringe el despliegue en producción.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe asumir la responsabilidad de validar el modelo y el código personalizado.
- Fecha de creación futura (2026-11-06): la marca temporal del repositorio es posterior a la fecha actual, lo que puede indicar un artefacto de prueba o un error de metadatos; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/imacrosid/zils-lite-run1
- Modelo padre referenciado: `d3-lite-0.8b-v1` (no se proporciona URL directa en la información disponible)
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
