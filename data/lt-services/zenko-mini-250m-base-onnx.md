# LT-services/Zenko-mini-250m-base-onnx

## Resumen
Zenko mini 250M Base (ONNX) es la exportación en formato ONNX del modelo base bilingüe francés/inglés Zenko mini 250M Base, desarrollado por LT Services. Se trata de un modelo de tipo base, es decir, continúa texto y no sigue instrucciones, por lo que su uso está orientado a tareas de generación de texto libre, fine-tuning posterior o experimentación con modelos pequeños.

El paquete incluye dos grafos: uno en float32 (1,3 GB) y otro cuantizado dinámicamente a int8 (329 MB), que permite ejecutar el modelo con ONNX Runtime sin dependencia de PyTorch. El modelo emplea una arquitectura de la familia Qwen 3.5 (etiqueta qwen3_5_text) con 22 capas y un vocabulario de 98.304 tokens, y está pensado para despliegues ligeros y entornos con recursos limitados.

Su relevancia radica en ofrecer un modelo de 250 millones de parámetros, con licencia Apache 2.0 y exportación ONNX verificada frente al modelo original en transformers, lo que facilita su integración en aplicaciones donde no se quiere cargar un stack de PyTorch completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.5 (qwen3_5_text), 22 capas, 4 cabezas KV, dimensión de cabeza 64 |
| Parámetros totales | 250M (según nombre del modelo; cifra exacta no disponible en la información) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | float32 (1,3 GB) e int8 dinámico (329 MB, un escalar por canal para matrices y embeddings) |
| Idiomas soportados | Francés (fr) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 18), con caché key/value explícita; también disponible el modelo original en transformers |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura transformer de la familia Qwen 3.5 con 22 capas y una caché key/value de 4 cabezas por capa con dimensión de cabeza de 64, lo que da una dimensión de caché de 256 por capa. La exportación ONNX expone la caché KV como entradas y salidas (`past_key_values.{0..21}.key/value` y `present.{0..21}.key/value`) con la misma nomenclatura que las exportaciones de Optimum, lo que facilita la integración con runtimes existentes. El vocabulario tiene 98.304 tokens y el grafo usa opset 18.

No se han proporcionado en la información disponible detalles sobre los datos de entrenamiento (número de tokens, composición del dataset, técnicas de alineación como RLHF o DPO). La verificación de la exportación indica que el grafo float32 reproduce los mismos logits que el modelo original en transformers (diferencia máxima aproximada de 1e-4) y los mismos 40 tokens en modo greedy en todas las pruebas; el grafo int8 genera texto similar pero su salida greedy diverge del original tras algunos tokens, comportamiento habitual en pesos de 8 bits.

## Capacidades
- Generación de texto autoregresiva con caché key/value, en modo base (continuación de texto, no instrucciones).
- Bilingüe francés/inglés.
- Ejecución en ONNX Runtime sin PyTorch, con grafos float32 e int8.
- Soporte de decodificación greedy y, según la model card, uso de muestreo para texto más variado.
- Punto de partida para fine-tuning o ajuste bilingüe posterior.
- No dispone (en esta exportación base) de instrucciones, tool calling, capacidades de agente, visión ni audio documentadas.

## Casos de uso
- Autocompletado de texto bilingüe en editores o herramientas internas: el modelo continúa texto en francés o inglés con una huella de memoria muy reducida gracias al grafo int8 de 329 MB.
- Generación de textos de plantilla en aplicaciones ligeras: redacción de descripciones, resumen o continuaciones en un servidor sin GPU dedicada, usando ONNX Runtime.
- Prototipado e investigación de fine-tuning de modelos pequeños: servir como checkpoint base Apache 2.0 para experimentar con ajuste a dominios concretos antes de escalar.
- Despliegue en dispositivos edge o entornos embebidos: el formato ONNX permite ejecutarlo en runtimes ligeros (CPU, ARM) sin cargar PyTorch.
- Benchmarking comparativo de cuantización int8 frente a float32: el repositorio incluye ambos grafos para medir calidad y latencia en el propio entorno de producción.
- Generación controlada en pipelines de datos sintéticos: continuar prefijos controlados en francés o inglés para construir datasets de texto.
- Filtros o preprocesado lingüístico en aplicaciones francófonas: el bilingüismo fr/en y el tamaño reducido lo hacen adecuado para tareas auxiliares de procesado de texto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,3 GB para el grafo float32 y unos 330 MB de pesos para el int8 (más memoria de activaciones y caché KV, que crece con el contexto).
- GPU recomendadas: cualquier GPU comercial con al menos 2 GB de VRAM libre; en la práctica cabe en GPUs de gama baja como GTX 1650 o superiores, así como en A100/H100 si se buscan cargas masivas.
- Sí cabe en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares con holgura.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), y compatibilidad con el modelo original en transformers/vLLM/llama.cpp es no disponible para esta exportación concreta.
- Latencia y throughput estimados: no disponibles; el autor solo documenta fidelidad numérica y divergencia del modo greedy tras algunos tokens en int8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Zenko mini 250M Base (ONNX) | 250M | No disponible | fr, en | Apache 2.0 | ONNX (float32/int8) |
| Zenko mini 250M Base (original) | 250M | No disponible | fr, en | Apache 2.0 | transformers |
| SmolLM2-135M | 135M | No disponible en esta ficha | en (principalmente) | Apache 2.0 | transformers/GGUF/ONNX |
| Qwen 2.5 0.5B | 500M | No disponible en esta ficha | multilingüe | Apache 2.0 | transformers/GGUF |

La comparativa con alternativas es aproximada: no hay datos de benchmarks publicados para Zenko mini en la información disponible que permitan comparar rendimiento numérico.

## Limitaciones y advertencias
- Modelo base: no sigue instrucciones; no debe usarse directamente como asistente conversacional sin fine-tuning.
- La cuantización int8 introduce divergencia en la generación greedy respecto al modelo original tras algunos tokens.
- Solo francés e inglés; no hay soporte documentado para español ni otros idiomas.
- Riesgo de alucinación inherente a un modelo de 250M parámetros y a su entrenamiento no detallado en la información disponible.
- Longitud de contexto no especificada; no se debe asumir una ventana amplia.
- Licencia Apache 2.0 permite uso comercial, pero el autor no documenta restricciones adicionales; se recomienda verificar el modelo base.
- Sesgos: no hay datos publicados sobre sesgos en la información disponible; el entrenamiento bilingüe puede reflejar sesgos de los corpus utilizados.
- La exportación ONNX incluye la caché KV como entrada/salida manual; un uso incorrecto de `position_ids` o de la caché produce salidas incorrectas.

## Enlaces
- [Repositorio Hugging Face LT-services/Zenko-mini-250m-base-onnx](https://huggingface.co/LT-services/Zenko-mini-250m-base-onnx)
- [Modelo base LT-services/Zenko-mini-250m-base](https://huggingface.co/LT-services/Zenko-mini-250m-base)
- No hay más enlaces (papers, blogs, repos o demos) en la información disponible.
