# AndrPixel/gemma-4-26B-A4B-it-qat-q4_0-GGUF-mirror

## Resumen

Este repositorio es un espejo no oficial (mirror) byte a byte del archivo `gemma-4-26B_q4_0-it.gguf` publicado por Google en el repositorio `google/gemma-4-26B-A4B-it-qat-q4_0-gguf`, en la revisión `d1c082be9cf3c8a514acf63b8761f4b41935842e`. El autor del espejo, AndrPixel, declara explícitamente que no modifica el archivo y que el SHA-256 coincide con el original: `3eca3b8f6d7baf218a7dd6bba5fb59a56ee25fe2d567b6f5f589b4f697eca51d`. No se trata, por tanto, de un modelo nuevo ni de un ajuste fino, sino de una copia de conveniencia para pruebas de la aplicación «Мой сервер с ИИ».

El modelo subyacente es Gemma 4 en su variante 26B-A4B, una arquitectura de mezcla de expertos (MoE) con aproximadamente 25.233 millones de parámetros totales y alrededor de 4.000 millones de parámetros activos por token, según se deduce de la nomenclatura A4B del nombre. La variante `it` indica ajuste por instrucciones y `qat-q4_0` señala un proceso de entrenamiento consciente de cuantización (QAT) que produce pesos de 4 bits en formato GGUF, lo que explica que el repositorio ocupe solo 14,4 GB pese al tamaño paramétrico.

La relevancia de esta ficha es doble: por un lado, documenta las características técnicas del modelo Gemma 4 26B-A4B en su distribución cuantizada oficial de Google; por otro, advierte de que el repositorio indexado es un espejo de terceros, con cero descargas y cero likes en el momento de la consulta, y sin model card técnica propia más allá de la declaración de procedencia. Toda la información de arquitectura, entrenamiento y rendimiento del modelo original no está disponible en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), según nomenclatura A4B del modelo base; detalles no disponibles |
| Parametros totales | 25.233.142.046 (25,23 mil millones) |
| Parametros activos | Aproximadamente 4 mil millones, inferido del sufijo A4B; no confirmado en la documentación |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q4_0 (entrenamiento consciente de cuantización, QAT), formato GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`gemma-4-26B_q4_0-it.gguf`) |
| Tamano del repositorio | 14,4 GB |
| SHA-256 del archivo | `3eca3b8f6d7baf218a7dd6bba5fb59a56ee25fe2d567b6f5f589b4f697eca51d` |
| Revision del original | `d1c082be9cf3c8a514acf63b8761f4b41935842e` |
| Fecha de creacion | 2026-12-12 |

## Arquitectura y entrenamiento

La documentación disponible no describe la arquitectura interna del modelo. El nombre `gemma-4-26B-A4B` indica una mezcla de expertos con 26 mil millones de parámetros totales y 4 mil millones activos por token, patrón habitual en la familia Gemma 4 para reducir el coste de inferencia manteniendo capacidad. El sufijo `it` corresponde a un ajuste por instrucciones, y `qat-q4_0` indica que el modelo fue sometido a entrenamiento consciente de cuantización para producir pesos de 4 bits con la menor pérdida posible de calidad.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas específicas como decodificación especulativa o atención lineal. La model card del espejo se limita a declarar la copia byte a byte y a remitir al repositorio original de Google para autoría y licencia.

## Capacidades

- Generación de texto conversacional: el sufijo `it` y la etiqueta `conversational` del repositorio indican ajuste para diálogo multi-turno.
- Razonamiento y matemáticas: capacidades probables por la familia Gemma 4, pero no confirmadas en la documentación disponible.
- Generación de código: no confirmada en la documentación.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; la model card del espejo está redactada en ruso e inglés, pero no declara idiomas del modelo.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integración con infraestructura de inferencia tipo Hugging Face Endpoints.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: el archivo GGUF q4_0 de 14,4 GB permite ejecutar el modelo con llama.cpp u Ollama en GPUs con 16-24 GB de VRAM, útil para prototipado sin conexión.
- Pruebas de aplicaciones de servidor de IA: el espejo declara explícitamente que sirve para testear la aplicación «Мой сервер с ИИ», por lo que encaja en entornos de validación de infraestructura de inferencia.
- Chat conversacional autoalojado: al ser un modelo ajustado por instrucciones y con etiqueta `conversational`, puede emplearse en asistentes internos donde la privacidad impide usar APIs en la nube.
- Evaluación comparativa de cuantizaciones: al ser una copia verificable por SHA-256, resulta útil como referencia reproducible en experimentos que comparen q4_0 QAT frente a otras cuantizaciones del mismo modelo.
- Integración en pipelines de CI para verificación de artefactos: el hash publicado permite comprobar la integridad de descargas en sistemas de distribución de modelos.
- Investigación sobre eficiencia de MoE: con 25,23 mil millones de parámetros totales y unos 4 mil millones activos, es adecuado para estudiar el equilibrio entre calidad y coste computacional en arquitecturas dispersas.
- Base para ajuste fino ligero: la licencia Apache 2.0 facilita derivados, aunque la cuantización q4_0 no es el punto de partida óptimo para entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14-16 GB con la cuantización q4_0 incluida, más overhead de contexto KV; el archivo pesa 14,4 GB.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB) con contexto moderado, A100 40 GB y H100 80 GB para despliegues con contexto largo o mayor concurrencia.
- GPU de consumo: cabe en RTX 4090 y, ajustando el contexto, en RTX 4080; en GPUs de 12 GB requeriría offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere soporte en Hugging Face Endpoints. vLLM y TGI no se confirman para este formato concreto en la documentación disponible.
- Latencia y throughput: no disponibles. Al tratarse de un MoE con unos 4 mil millones de parámetros activos, se espera un throughput superior al de un modelo denso de 26 mil millones, pero no hay cifras publicadas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B it QAT q4_0 (este espejo) | 25,23 mil millones | ~4 mil millones (inferido) | No disponible | Apache 2.0 | GGUF q4_0 |
| Gemma 4 26B-A4B it (original sin cuantizar) | 25,23 mil millones | ~4 mil millones (inferido) | No disponible | Apache 2.0 | Safetensors, presumiblemente |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparativa de rendimiento rigurosa.

## Limitaciones y advertencias

- El repositorio es un espejo no oficial: no lo publica Google y no debe citarse como fuente primaria del modelo.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación independiente del espejo.
- La model card no aporta información técnica sobre arquitectura, entrenamiento, contexto o idiomas; toda esa documentación debe consultarse en el repositorio original de Google.
- La cuantización q4_0 introduce pérdida de precisión frente a los pesos originales, aunque el proceso QAT mitiga parte del efecto; no se han publicado métricas de degradación.
- Riesgo de alucinación: no cuantificado en la documentación disponible, pero inherente a los modelos de lenguaje de esta escala.
- Sesgos conocidos: no documentados en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial y derivados con atribución, pero debe verificarse el archivo LICENSE de la revisión original citada.
- El nombre del archivo incluye la cadena `q4_0-it` en un orden distinto al del identificador del repositorio (`it-qat-q4_0`); conviene verificar el hash SHA-256 antes de usarlo en producción.
- No se garantiza la disponibilidad futura del espejo ni su sincronización con revisiones posteriores del original.

## Enlaces

- Espejo en Hugging Face: https://huggingface.co/AndrPixel/gemma-4-26B-A4B-it-qat-q4_0-GGUF-mirror
- Repositorio original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf
- Revisión concreta del original: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf/tree/d1c082be9cf3c8a514acf63b8761f4b41935842e
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
