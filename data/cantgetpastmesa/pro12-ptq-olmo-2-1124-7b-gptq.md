# cantgetpastmesa/pro12-ptq-OLMo-2-1124-7B-gptq

## Resumen

Este repositorio contiene una colección de checkpoints cuantizados con GPTQ del modelo OLMo-2-1124-7B, desarrollado originalmente por el Allen Institute for AI (Ai2). Se trata de pesos de solo cuantización (weight-only, W*b*A16) generados como material experimental para un estudio comparativo de cuantización post-entrenamiento en LLMs densos y Mixture-of-Experts, realizado en el curso de Procesamiento de Lenguaje Natural de la Universidad de los Andes en 2026. El autor del repositorio es el usuario cantgetpastmesa.

El modelo base OLMo-2-1124-7B es un transformer denso de 7 mil millones de parámetros, publicado bajo licencia Apache 2.0 y entrenado principalmente sobre datos en inglés, con soporte declarado para inglés y español. El interés de estos checkpoints reside en que ofrecen múltiples configuraciones de cuantización (de 2 a 8 bits, con distintos tamaños de grupo y semillas de calibración) sobre un mismo modelo base, lo que permite reproducir y auditar experimentos de compresión de pesos.

La relevancia es fundamentalmente metodológica y educativa: no se trata de un modelo afinado ni de un lanzamiento de producción, sino de artefactos de investigación que ilustran cómo GPTQ y RTN producen cuadrículas de cuantización idénticas bajo ciertas condiciones (cuantizador asimétrico min-max por grupos, sin act-order y con un solo bloque por capa). El formato de pesos es personalizado, no estándar de transformers, y requiere el código del repositorio asociado para su carga.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base OLMo-2-1124-7B) |
| Parámetros totales | 7B (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | GPTQ weight-only: W2g32, W3g64, W4g64 (semillas 0, 1, 2), W8g128 |
| Idiomas soportados | en, es |
| Licencia | apache-2.0 |
| Formato de pesos | `quant.safetensors` (enteros empaquetados, escalas fp16, zero-points uint8) + `meta.json`; formato personalizado, no GGUF ni safetensors estándar de transformers |

## Arquitectura y entrenamiento

El modelo subyacente es OLMo-2-1124-7B, un transformer denso de 7B parámetros del Allen Institute for AI. Los checkpoints de este repositorio no reentrenan el modelo: aplican cuantización post-entrenamiento GPTQ de solo pesos sobre el commit `7df9a82518afdecae4e8c026b27adccc8c1f0032` del modelo base. El cuantizador es asimétrico min-max por grupos, sin act-order y con un solo bloque por capa, lo que hace que la cuadrícula de escalas y zero-points coincida exactamente con la de RTN para los mismos bits y tamaño de grupo. El enrutador de MoE (no aplicable aquí al ser denso), el `lm_head` y los embeddings se mantienen en bf16.

La calibración emplea 128 secuencias de 2.048 tokens extraídas de la validación de The Pile (`mit-han-lab/pile-val-backup`), con la semilla controlando la selección de secuencias. Se ofrecen seis configuraciones: 2 bits con grupo 32 (2,23 GB), 3 bits con grupo 64 (2,73 GB), 4 bits con grupo 64 en tres semillas distintas (3,54 GB cada una) y 8 bits con grupo 128 (6,63 GB). La variación de semilla en la configuración de 4 bits permite estudiar la sensibilidad del proceso de calibración. No se documentan en la información disponible detalles sobre el dataset de preentrenamiento del modelo base, ni sobre fases de RLHF o DPO.

## Capacidades

- Generación de texto en inglés y español, heredadas del modelo base OLMo-2-1124-7B.
- Razonamiento y conocimiento general propios de un modelo denso de 7B parámetros.
- Generación de código y matemáticas según las capacidades del modelo base (no verificadas en esta información).
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a inglés y español según los tags del repositorio.
- No se declaran capacidades de visión, audio ni modo thinking.

## Casos de uso

- Investigación en cuantización post-entrenamiento: reproducir el estudio comparativo entre GPTQ y RTN usando las seis configuraciones y las tres semillas de 4 bits para medir la varianza introducida por la calibración.
- Evaluación de degradación por bits: comparar la perplejidad y las métricas de evaluación (inglés/español) entre W2g32, W3g64, W4g64 y W8g128 sobre el mismo modelo base para trazar curvas de calidad frente a tamaño.
- Despliegue en entornos con memoria restringida: la configuración de 2 bits (2,23 GB) permite ejecutar un modelo de 7B en GPUs de consumo con VRAM limitada, a costa de una pérdida de calidad que debe medirse.
- Docencia y formación: servir como ejemplo práctico de implementación de GPTQ con cuantizador asimétrico min-max y de gestión de checkpoints personalizados en un curso de PLN.
- Auditoría de formatos de cuantización: estudiar el formato `quant.safetensors` con enteros empaquetados, escalas fp16 y zero-points uint8 por grupo como alternativa a formatos estándar como GGUF o GPTQ de AutoGPTQ.
- Reproducibilidad de experimentos: el repositorio incluye `src/evaluar.py` y `src/cola_eval.py` para replicar los resultados del artículo asociado, lo que facilita la verificación independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,23 GB para W2g32, 2,73 GB para W3g64, 3,54 GB para W4g64 y 6,63 GB para W8g128, correspondientes al tamaño de los pesos cuantizados; hay que sumar la memoria del modelo base en bf16 para las capas no cuantizadas (embeddings, `lm_head`) y el overhead de activaciones.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, las configuraciones de 2 a 4 bits caben en GPUs de consumo tipo RTX 3060/4060/4090, mientras que la de 8 bits requiere al menos 8-10 GB de VRAM efectiva.
- Cabe en GPU de consumo: sí, al menos las configuraciones de 2, 3 y 4 bits, siempre que se disponga de memoria suficiente para el modelo base en bf16.
- Opciones de despliegue: el formato es personalizado y requiere el código del repositorio (`load_quantized` de `inc_rtn_gptq`); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (OLMo-2-1124-7B GPTQ) | 7B | no disponible | GPTQ W2-W8, formato propio | Apache 2.0 | Hugging Face, 0 descargas |
| allenai/OLMo-2-1124-7B (base) | 7B | no disponible | bf16 | Apache 2.0 | Hugging Face, modelo oficial |
| Otros GPTQ de modelos 7B (p. ej. Llama 3.1 8B GPTQ) | 7-8B | variable | GPTQ W4 | licencia del modelo base | amplia disponibilidad |

La comparación con alternativas cuantizadas de la misma categoría no está disponible en la información proporcionada más allá del modelo base. La diferencia principal frente a checkpoints GPTQ estándar es el formato personalizado y la ausencia de integración con librerías de inferencia convencionales.

## Limitaciones y advertencias

- El formato de pesos es personalizado y no se carga con `transformers` de forma estándar; requiere el código del repositorio y descarga además el modelo base en bf16.
- La cuantización a 2 y 3 bits introduce degradación de calidad no cuantificada en esta información; debe evaluarse antes de cualquier uso en producción.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación por la comunidad.
- Los sesgos del modelo base (entrenado principalmente en inglés) se heredan y no se documentan mitigaciones específicas.
- Riesgo de alucinación inherente al modelo base, no evaluado en esta información.
- El soporte de español está declarado en los tags pero no se aportan métricas que lo respalden.
- Uso comercial permitido por la licencia Apache 2.0, pero la falta de benchmarks y de soporte de herramientas estándar desaconseja su uso en producción sin una evaluación previa.
- No se documentan limitaciones de contexto ni de idioma más allá de los dos idiomas declarados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cantgetpastmesa/pro12-ptq-OLMo-2-1124-7B-gptq
- Modelo base: https://huggingface.co/allenai/OLMo-2-1124-7B
- Código, resultados y artículo: https://github.com/cantgetpastmesa/pro12_ptq
- Dataset de calibración: https://huggingface.co/datasets/mit-han-lab/pile-val-backup
