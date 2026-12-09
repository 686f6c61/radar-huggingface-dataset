# mradermacher/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X-i1-GGUF

## Resumen

Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X-i1-GGUF es una cuantización en formato GGUF del modelo DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X, publicada por el usuario mradermacher, conocido en Hugging Face por generar versiones cuantizadas de modelos de terceros. El repositorio no contiene un modelo entrenado desde cero, sino una conversión a GGUF con cuantizaciones ponderadas (weighted/imatrix) pensadas para su uso con llama.cpp y derivados.

El nombre del modelo indica un tamaño nominal de 26B, aunque el dato real de parámetros registrado en la ficha de Hugging Face es de 22.657.976 (unos 22,7 millones), lo que sugiere una discrepancia entre el nombre comercial y el conteo real de tensores. El repositorio ocupa aproximadamente 0,1 GB, un tamaño muy reducido para un modelo de 26B, lo que apunta a que el contenido real puede ser parcial o a una conversión incompleta.

La relevancia de esta ficha es limitada: se trata de una variante "uncensored" derivada de un modelo base no identificado en la información disponible, sin model card técnica propia, sin licencia declarada y sin datos de rendimiento. Se documenta aquí con las advertencias correspondientes sobre la falta de información verificable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 22.657.976 (según dato real de safetensors); el nombre del modelo indica 26B |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones ponderadas/imatrix) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base. La model card únicamente incluye metadatos de la conversión a GGUF (quantize_version 2, output_tensor_quantised 1, convert_type hf) y la lista de cuantizaciones generadas. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de alineación como RLHF o DPO.

La única información técnica relevante es que las cuantizaciones son ponderadas (weighted/imatrix), una técnica que ajusta la precisión de cada tensor según su importancia mediante una matriz de importancia calculada a partir de datos de calibración, lo que suele mejorar la calidad respecto a cuantizaciones uniformes a igual tamaño. No se especifica qué dataset de calibración se utilizó.

## Capacidades

- Generación de texto: capacidad esperada por tratarse de un modelo de lenguaje, aunque no se documenta explícitamente.
- Modo "uncensored": el nombre indica que se ha reducido o eliminado el filtrado de contenido, lo que implica respuestas sin las restricciones típicas de modelos alineados.
- Razonamiento y código: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso

- Experimentación con cuantizaciones extremas: el repositorio ofrece variantes desde IQ1_S hasta Q6_K, lo que permite estudiar el impacto de la compresión agresiva en la calidad de salida en entornos de investigación.
- Despliegue en hardware de gama baja: las cuantizaciones IQ2 e IQ3 permiten probar el modelo en equipos con poca VRAM o RAM, aunque con pérdida de calidad esperable.
- Pruebas de contenido sin filtros: para investigadores que estudian el comportamiento de modelos "uncensored" en tareas de generación abierta, con las cautelas éticas y legales correspondientes.
- Evaluación comparativa de cuantizaciones: útil para medir diferencias de perplejidad o calidad entre Q2_K, Q4_K_M y Q6_K sobre el mismo modelo base.
- Integración en pipelines con llama.cpp: el formato GGUF permite cargar el modelo en herramientas como llama.cpp, Ollama o text-generation-webui para pruebas locales.
- Docencia sobre cuantización: como ejemplo práctico de conversión HF a GGUF con cuantizaciones ponderadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión, ya que el conteo real de parámetros (22,7M) no concuerda con el nombre (26B). Si el modelo real fuese de 26B, las cuantizaciones Q4_K_M rondarían los 15-16 GB y las IQ2 los 7-8 GB; si el conteo real de 22,7M fuese correcto, cabría en cualquier GPU consumer.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no se puede confirmar por la discrepancia de parámetros; en el escenario de 26B, una RTX 4090 (24 GB) podría ejecutar Q4_K_M e inferiores.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-webui y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada modelos comparables de la misma categoría, y la falta de datos de arquitectura, licencia y rendimiento impide establecer una comparación rigurosa.

## Limitaciones y advertencias

- Discrepancia crítica de parámetros: el nombre indica 26B pero el dato real de safetensors es de 22.657.976 parámetros; el tamaño del repo (0,1 GB) es incompatible con un modelo de 26B, lo que sugiere que el repositorio puede estar incompleto o mal etiquetado.
- Licencia no declarada: no se especifica licencia, lo que impide conocer si se permite uso comercial. No se debe asumir ningún permiso.
- Modelo "uncensored": la ausencia de filtrado implica riesgo de generar contenido dañino, ofensivo o ilegal; no apto para producción sin moderación adicional.
- Sin model card técnica: no hay información sobre arquitectura, entrenamiento, sesgos o idiomas, lo que impide evaluar su calidad de forma rigurosa.
- Riesgo de alucinación: no cuantificado, pero esperable en modelos sin documentación de alineación.
- Posible modelo derivado de terceros sin trazabilidad clara del modelo base original.
- Sin datos de benchmarks: no se puede verificar su rendimiento frente a alternativas.
- Fecha de creación futura (2026-12-09): metadato anómalo que conviene verificar antes de confiar en el repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X-i1-GGUF
- Modelo base referenciado: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X
- Perfil del autor: https://huggingface.co/mradermacher
