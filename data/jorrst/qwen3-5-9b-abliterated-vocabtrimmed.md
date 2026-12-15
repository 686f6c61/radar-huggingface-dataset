# Jorrst/Qwen3.5-9B-Abliterated-VocabTrimmed

## Resumen

Jorrst/Qwen3.5-9B-Abliterated-VocabTrimmed es un modelo de lenguaje derivado de la familia Qwen3.5, con aproximadamente 9.000 millones de parámetros, publicado por el usuario Jorrst en Hugging Face bajo licencia Apache 2.0. El nombre indica dos modificaciones sobre el modelo base: "Abliterated", un proceso de ablación de direcciones de rechazo (habitual en la comunidad para reducir las negativas del modelo a responder), y "VocabTrimmed", un recorte del vocabulario del tokenizador y de las matrices de embedding asociadas.

La model card publicada es mínima: solo contiene la declaración de licencia Apache 2.0, sin descripción de arquitectura, datos de entrenamiento, idiomas ni benchmarks. Esto limita seriamente la evaluación técnica del modelo a partir de la información disponible. Es relevante para desarrolladores que buscan variantes afinadas de Qwen3.5 con menor huella de vocabulario o con comportamiento menos restrictivo, pero debe tratarse con cautela en producción dado el escaso soporte documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 (detalles no disponibles) |
| Parametros totales | Aproximadamente 9B (según el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Por el nombre del repositorio se deduce que parte de un modelo Qwen3.5 de unos 9.000 millones de parámetros y que se le aplicaron dos intervenciones: una ablación de direcciones de activación (técnica habitual para eliminar comportamientos de rechazo) y un recorte del vocabulario con ajuste de las matrices de embedding y de la capa de salida.

No hay detalles sobre cómo se realizó el recorte de vocabulario (qué tokens se eliminaron, si se reentrenó la capa de salida o si se recortaron filas directamente) ni sobre el método de ablación empleado. Sin esta información, no es posible verificar la integridad del modelo ni reproducir el proceso.

## Capacidades

- Generación de texto y razonamiento: capacidades heredadas del modelo base Qwen3.5, no documentadas en la model card.
- Código y matemáticas: presumiblemente heredadas del base, sin confirmación documental.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo pensamiento, visión, audio): no disponible.

## Casos de uso

- Experimentación en investigación sobre ablación de rechazo: el modelo sirve para estudiar cómo afecta la eliminación de direcciones de rechazo al comportamiento del modelo en tareas sensibles, comparándolo con el base.
- Evaluación de recorte de vocabulario: útil para medir el impacto del recorte de vocabulario en perplejidad, cobertura léxica y calidad de generación en distintos idiomas.
- Prototipado en entornos con restricciones de memoria: un modelo de 9B con vocabulario reducido puede ocupar menos memoria en la capa de embedding, lo que facilita pruebas en GPUs de gama media.
- Fine-tuning comunitario: como punto de partida para ajustes posteriores en dominios específicos, siempre que se valide antes la calidad del modelo recortado.
- Comparativas de robustez: para analizar si el recorte de vocabulario degrada el rendimiento en idiomas con alfabetos no latinos o en dominios con vocabulario técnico.
- Pruebas de seguridad y alineamiento: para estudiar el efecto de la ablación sobre la tasa de respuestas dañinas y calibrar mecanismos de moderación externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa para un modelo de ~9B, en FP16 se requerirían aproximadamente 18-20 GB de VRAM; en cuantización de 8 bits, unos 10-12 GB; en 4 bits, unos 6-8 GB. Estas cifras son estimaciones generales, no datos del autor.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar compatibilidad con A100, H100, L40S y, en cuantización agresiva, con RTX 4090 o RTX 3090.
- Compatibilidad con GPU de consumo: no confirmada; dependerá de la cuantización disponible, que no se documenta.
- Opciones de despliegue: no disponible. No se indica si existen pesos en GGUF, si es compatible con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jorrst/Qwen3.5-9B-Abliterated-VocabTrimmed | ~9B | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen3.5-9B (base oficial) | ~9B | no disponible en esta ficha | Apache 2.0 (según familia Qwen) | Hugging Face |
| Otras variantes comunitarias de Qwen3.5 | ~9B | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento del modelo evaluado ni de comparativas publicadas por el autor, por lo que la comparación se limita a parámetros y licencia.

## Limitaciones y advertencias

- Documentación mínima: la model card solo declara la licencia; no hay información sobre arquitectura, datos, idiomas ni evaluación.
- Riesgo de degradación por el recorte de vocabulario: eliminar tokens puede provocar errores de tokenización en idiomas no latinos, símbolos técnicos o vocabulario especializado.
- Riesgo de alucinación: no evaluado; la ablación de rechazo puede aumentar la probabilidad de respuestas inventadas o inseguras.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin validación comunitaria: 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de pruebas independientes.
- Caveat para producción: no se recomienda su uso en producción sin una evaluación propia exhaustiva y sin verificar la integridad de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Jorrst/Qwen3.5-9B-Abliterated-VocabTrimmed
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
