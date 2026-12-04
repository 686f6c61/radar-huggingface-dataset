# eaddario/Inkling-2-Mini-DKL

## Resumen

Inkling-2-Mini-DKL es una cuantización experimental GGUF del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario eaddario bajo licencia Apache 2.0. La variante aplica una técnica denominada "degrade-one Delta-KL", un método de cuantización que, según la nomenclatura del autor, degrada selectivamente un componente del modelo y mide la divergencia KL resultante para guiar la asignación de precisión por capa. El repositorio se encuentra en estado de subida incompleta en el momento de la consulta, por lo que la model card completa aún no está disponible.

El modelo base Inkling-2-Mini cuenta con 26.070.385.152 parámetros (aproximadamente 26.000 millones), según los datos de safetensors del repositorio. El tamaño total del repositorio es de 244,5 GB, lo que sugiere la presencia de múltiples archivos GGUF con distintos niveles de cuantización, aunque el desglose exacto de los mismos no está disponible en la información proporcionada.

La relevancia de esta ficha es limitada por la escasez de datos publicados: se trata de un artefacto experimental con cero descargas y cero likes, sin benchmarks ni documentación técnica detallada. Se documenta aquí lo que puede verificarse a partir de los metadatos y del contenido parcial de la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, sin confirmar) |
| Parámetros totales | 26.070.385.152 (~26,1 mil millones) |
| Parámetros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base thinkingmachines/Inkling-2-Mini en la documentación proporcionada. El repositorio derivado es una cuantización, no un modelo entrenado desde cero, por lo que su "entrenamiento" se limita al proceso de calibración y cuantización.

La técnica declarada es "degrade-one Delta-KL": una metodología de cuantización que, por el nombre, implica degradar un componente individual del modelo y medir la divergencia KL entre la distribución de salida original y la degradada, con el objetivo de identificar qué capas o tensores son más sensibles a la pérdida de precisión. El dataset de calibración empleado es eaddario/imatrix-calibration. No se especifican el número de tokens de calibración, la composición del dataset, ni si hubo ajuste fino posterior (RLHF/DPO). No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional (pipeline declarado: text-generation).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingües: limitadas al inglés según el campo language.
- Razonamiento, código, matemáticas, visión, tool calling, agentes o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue local de inferencia en inglés: al estar en formato GGUF, el modelo puede ejecutarse con llama.cpp u Ollama en hardware de consumo, siempre que el nivel de cuantización elegido quepa en la VRAM disponible.
- Evaluación de técnicas de cuantización: investigadores interesados en comparar la metodología Delta-KL frente a cuantizaciones estándar (Q4_K_M, Q5_K_M, etc.) pueden usar este repositorio como punto de partida experimental.
- Prototipado de chatbots en inglés: el pipeline text-generation y la naturaleza conversacional permiten integrarlo en aplicaciones de chat de baja latencia en entornos con GPU modesta.
- Reproducción de experimentos de calibración: el dataset eaddario/imatrix-calibration permite replicar el proceso de cuantización y medir el impacto de la degradación selectiva.
- Servicio de generación de texto autoalojado: con licencia Apache 2.0, puede desplegarse en infraestructura propia sin restricciones de uso comercial derivadas de la licencia.
- Base para futuras cuantizaciones: dado que el modelo base tiene ~26 mil millones de parámetros, este repositorio sirve como referencia de tamaños GGUF para planificar requisitos de almacenamiento y memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión, ya que no se detallan los niveles de cuantización. Como referencia orientativa para un modelo de ~26 mil millones de parámetros en GGUF: Q4_K_M requeriría aproximadamente 15-17 GB de VRAM; Q8_0, en torno a 27-28 GB; FP16, unos 52 GB. Estas cifras son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: no disponibles en la documentación. Por tamaño, un modelo de 26B en cuantización Q4 podría caber en una RTX 4090 (24 GB) o en una A100/H100 para precisiones mayores.
- Cabe en GPU de consumo: probablemente en RTX 4090 y GPUs con 24 GB o más para cuantizaciones de 4 bits; no confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todos los casos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (cuantizaciones Delta-KL de ~26B parámetros) ni datos de rendimiento del modelo base que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Repositorio incompleto: la model card indica "Upload in progress...", por lo que los archivos pueden estar parcialmente subidos y el modelo podría no ser funcional en su totalidad.
- Artefacto experimental: la etiqueta "experimental" y la ausencia de benchmarks impiden validar la calidad de la cuantización frente a alternativas estándar.
- Sin adopción verificable: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en producción.
- Idioma limitado al inglés: no se declaran capacidades multilingües.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan medidas de mitigación.
- Sesgos: no documentados por el autor.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base (thinkingmachines/Inkling-2-Mini) podría tener condiciones adicionales que no se detallan; conviene verificar la licencia del modelo original antes de un despliegue comercial.
- Sin garantías de soporte ni mantenimiento por parte del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eaddario/Inkling-2-Mini-DKL
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de calibración: https://huggingface.co/datasets/eaddario/imatrix-calibration
