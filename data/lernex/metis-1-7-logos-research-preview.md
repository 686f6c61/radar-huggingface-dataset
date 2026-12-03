# Lernex/Metis-1.7-Logos-Research-Preview

## Resumen

Metis-1.7 Logos Research Preview es un modelo de lenguaje de 12.271.272.960 parámetros totales desarrollado por Lernex, un laboratorio que entrena modelos desde cero. Se publica como vista previa de investigación: no es la versión pulida de Metis-1.7, sino el resultado directo del entrenamiento, publicado para mostrar tanto los aciertos como los fallos de la arquitectura. Deriva del modelo base Lernex/Metis-1.7-Logos-Base mediante ajuste fino y aprendizaje por refuerzo que entrena conjuntamente el razonamiento (modo thinking) y las respuestas directas.

La arquitectura es híbrida: combina capas Mamba-3 con atención comprimida (CSA) y un mecanismo de mezcla de expertos (MoE) que aplica dos pasadas por el mismo stack de capas a cada token, dejando que el router decida cuántos expertos necesita la segunda pasada (de ninguno a dieciséis por capa). Incluye además una memoria externa de 50.000 millones de valores ternarios que se consulta desde los últimos tokens y que no ocupa VRAM: reside en RAM del sistema o en SSD.

El dato crítico de esta vista previa es su ventana de contexto nominal de 1.048.576 tokens, que en la práctica solo mantiene coherencia hasta unos 4.096 tokens debido a un fallo de entrenamiento en las capas CSA de la atención. El propio autor lo documenta abiertamente: el modelo rinde por debajo de Metis-1.6 Logos en casi todos los benchmarks (37,20 frente a 56,54 en una media de 37 pruebas de texto) y razona entre tres y cuatro veces menos. Es relevante ahora porque expone una arquitectura novedosa bajo licencia Apache 2.0 y con transparencia poco habitual sobre sus limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Mamba-3 + atención comprimida (CSA) + MoE con doble pasada por token |
| Parametros totales | 12.271.272.960 (12,27 B) |
| Parametros activos | No disponible (el router selecciona de 0 a 16 expertos por capa en la segunda pasada) |
| Longitud de contexto | 1.048.576 tokens nominales; coherencia efectiva limitada a ~4.096 tokens por un fallo de entrenamiento en las capas CSA |
| Tipos de cuantizacion | BF16 (este repo), FP8 y NVFP4 (repos separados) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo parte de Metis-1.7-Logos-Base y se somete a ajuste fino y aprendizaje por refuerzo que entrena de forma conjunta el razonamiento explícito y las respuestas directas. La arquitectura combina capas Mamba-3 (modelo de espacio de estados) con atención comprimida, y aplica cada token dos veces por el mismo stack de capas; en la segunda pasada el router decide cuántos expertos activar por capa, entre ninguno y dieciséis. Dispone de una memoria de 50.000 millones de valores ternarios consultada a partir de los últimos tokens, almacenada fuera de la GPU (en RAM del sistema o en SSD), lo que reduce la presión sobre la VRAM.

La innovación principal es esa memoria externa ternaria y el enrutado variable de expertos en la segunda pasada. Sin embargo, el entrenamiento presenta un defecto documentado: un fallo en las capas CSA de la atención impide que vean más allá de unos 4.096 tokens, de modo que la ventana de 1.048.576 tokens no es funcional en la práctica. El informe técnico del autor detalla el origen del problema. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset.

## Capacidades

- Generación de texto conversacional multi-turno, con modo de razonamiento (thinking) y modo de respuesta directa entrenados conjuntamente.
- Razonamiento paso a paso (chain-of-thought) y resolución de problemas matemáticos, aunque con menor profundidad que Metis-1.6 Logos.
- Uso de herramientas (tool calling / function calling), etiquetado explícitamente en el modelo.
- Soporte para flujos agénticos y razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Memoria externa ternaria de 50.000 millones de valores consultada desde los últimos tokens, sin consumo de VRAM.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Investigación de arquitecturas híbridas Mamba-3 + atención comprimida: el modelo permite reproducir y estudiar el comportamiento de una arquitectura poco común, incluido el fallo de las capas CSA, gracias a su publicación abierta y a su informe técnico.
- Experimentación con memoria externa fuera de GPU: útil para probar técnicas de recuperación de memoria ternaria en RAM o SSD sin ampliar la VRAM del sistema.
- Evaluación de enrutado MoE variable: permite analizar cómo el router decide el número de expertos en la segunda pasada y su impacto en coste y calidad.
- Prototipos de asistentes conversacionales de contexto corto: adecuado para diálogos por debajo de ~4.096 tokens donde la ventana efectiva es suficiente.
- Pruebas de tool calling en pipelines de agentes: el modelo soporta function calling y puede integrarse en orquestadores para validar flujos de llamadas a herramientas.
- Estudio comparativo de razonamiento: sirve como referencia de un modelo que razona con menos tokens (10.620 en AIME 2025 frente a 32.424 de Metis-1.6 Logos) para analizar la relación entre longitud de razonamiento y precisión.
- Base para ajuste fino propio: al estar bajo Apache 2.0 y en safetensors, puede servir de punto de partida para experimentos internos de fine-tuning.

## Benchmarks y rendimiento

| Benchmark | Metis-1.7 Logos Research Preview | Metis-1.6 Logos |
|---|---|---|
| Media de 37 benchmarks de texto | 37,20 | 56,54 |
| Tokens de razonamiento en AIME 2025 (media por problema) | 10.620 | 32.424 |

No se han publicado en la información disponible resultados desglosados por benchmark individual (MMLU, HumanEval, GSM8K, etc.); solo la media agregada de 37 pruebas de texto y el dato de longitud de razonamiento en AIME 2025.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 24,5 GB solo para pesos (12,27 B parámetros × 2 bytes), más overhead de activaciones y caché.
- El repo ocupa 36,2 GB, lo que incluye pesos y artefactos adicionales.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para BF16 sin cuantizar; en FP8 o NVFP4 el requisito baja y podría caber en GPUs de 24 GB como la RTX 4090, aunque no se confirman cifras exactas.
- La memoria externa ternaria de 50.000 millones de valores no consume VRAM: reside en RAM del sistema o en SSD, por lo que conviene disponer de RAM abundante o almacenamiento rápido.
- Opciones de despliegue: transformers con custom_code (requerido por la arquitectura), y variantes FP8 y NVFP4 publicadas por el autor. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (media 37 benchmarks texto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Metis-1.7 Logos Research Preview | 12,27 B | 1.048.576 nominales / ~4.096 efectivos | 37,20 | Apache 2.0 | Hugging Face (BF16, FP8, NVFP4) |
| Metis-1.6 Logos | No disponible | No disponible | 56,54 | No disponible | No disponible en la información |
| Metis-1.7 Logos Base | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto efectiva de ~4.096 tokens pese a los 1.048.576 nominales: un fallo de entrenamiento en las capas CSA impide al modelo recordar información anterior una vez superado ese umbral, tanto en prompts como en su propio razonamiento.
- Rendimiento inferior a Metis-1.6 Logos en casi todos los benchmarks (37,20 frente a 56,54 de media), por lo que no debe considerarse una mejora generacional.
- Razonamiento menos profundo: consume entre tres y cuatro veces menos tokens de pensamiento, lo que se traduce en menor precisión en tareas complejas.
- Es una vista previa de investigación, no un modelo listo para producción; el propio autor advierte de que muestra los fallos además de los aciertos.
- Riesgo de alucinación: no se documentan evaluaciones específicas de factualidad.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles, lo que limita la evaluación multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero la calidad limitada y el fallo de contexto desaconsejan su uso en producción sin validación previa.
- Requiere transformers con custom_code; no se confirma compatibilidad con otros motores de inferencia habituales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lernex/Metis-1.7-Logos-Research-Preview
- Modelo base: https://huggingface.co/Lernex/Metis-1.7-Logos-Base
- Variante FP8: https://huggingface.co/Lernex/Metis-1.7-Logos-Research-Preview-FP8
- Variante NVFP4: https://huggingface.co/Lernex/Metis-1.7-Logos-Research-Preview-NVFP4
- Informe técnico: https://huggingface.co/Lernex/Metis-1.7-Logos-Research-Preview/blob/main/Metis-1.7-technical-report.pdf
- Repositorio Dromos: https://github.com/lernex/dromos
- Sitio de Lernex: https://lernex.com
- X (Twitter) de Lernex: https://x.com/Lernex_ai
- Colección Metis-1.7: https://huggingface.co/collections/Lernex/metis-17-logos-research-preview-6b09f7f008e24bb8c284fb80
