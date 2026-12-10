# mondk/Haiku-Looped-1B

## Resumen

Haiku-Looped-1B es un modelo de lenguaje publicado en Hugging Face por el usuario mondk bajo licencia Apache 2.0. El identificador del repositorio y la etiqueta `lfm2` de Hugging Face sugieren que se trata de un modelo construido sobre la familia LFM2 (Liquid Foundation Models, de Liquid AI), aunque la model card publicada no contiene ninguna descripción, documentación técnica ni datos de entrenamiento. El nombre "Looped" apunta a una posible arquitectura con capas recurrentes o compartidas en bucle, pero no hay confirmación por parte del autor.

El modelo tiene 1.432.519.552 parámetros totales según los pesos en safetensors, lo que lo sitúa en la categoría de modelos de aproximadamente 1.400 millones de parámetros. El repositorio ocupa 2,9 GB y contiene únicamente pesos en formato safetensors. En el momento de la consulta no registra descargas ni "likes", y la model card se limita a la declaración de licencia, sin información sobre arquitectura, contexto, idiomas o proceso de entrenamiento.

Su relevancia actual es limitada: se trata de una publicación sin documentación, sin benchmarks y sin pipeline declarado, por lo que su evaluación rigurosa no es posible con la información disponible. Resulta útil únicamente como objeto de inspección técnica de los pesos o como base para experimentación, no como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la etiqueta `lfm2` sugiere base LFM2; sin confirmar) |
| Parametros totales | 1.432.519.552 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No hay información publicada sobre la arquitectura interna. La etiqueta `lfm2` en Hugging Face asocia el modelo a la familia LFM2 de Liquid AI, cuyos miembros combinan capas convolucionales y de atención con un diseño orientado a eficiencia en dispositivos de borde, pero la model card de este repositorio no confirma ni detalla dicha arquitectura. El sufijo "Looped" del nombre podría indicar un esquema de capas compartidas o recurrentes, sin que exista documentación que lo respalde.

Tampoco se dispone de datos sobre el corpus de entrenamiento (número de tokens, composición, proporción de código o multilingüe), ni sobre si se aplicaron fases de ajuste supervisado, RLHF o DPO. No se documentan innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento. Toda la información técnica debe considerarse no disponible hasta que el autor publique una model card completa.

## Capacidades

- Generación de texto: presumible por tratarse de un modelo de lenguaje, aunque no verificada ni documentada.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Inspección de pesos y análisis de arquitectura: cargar el modelo con `transformers` o `safetensors` para examinar la estructura de capas y verificar la hipótesis de capas en bucle o de base LFM2, dado que el repositorio incluye únicamente pesos.
- Experimentación académica con modelos de ~1.400 millones de parámetros: usar el modelo como punto de partida para fine-tuning supervisado en tareas acotadas, aprovechando que la licencia Apache 2.0 permite modificación y redistribución.
- Pruebas de cuantización: convertir los pesos a GGUF o a formatos de 4 y 8 bits para medir la degradación de calidad en un modelo de este tamaño, útil en investigación sobre compresión.
- Evaluación comparativa de modelos pequeños: incluirlo en un banco de pruebas junto a otros modelos de 1-2 mil millones de parámetros para medir perplejidad y capacidades básicas, siempre que se validen previamente sus capacidades reales.
- Base para destilación: emplearlo como modelo alumno en experimentos de destilación de conocimiento desde modelos mayores, dado su tamaño manejable y su licencia permisiva.
- Prototipado interno sin requisitos de producción: utilizar el modelo en entornos de desarrollo para probar pipelines de inferencia (vLLM, llama.cpp) antes de sustituirlo por un modelo documentado y validado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 2,9 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: en torno a 1,5-2 GB de pesos.
- VRAM estimada en cuantización de 4 bits: en torno a 0,8-1,2 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 8 GB (RTX 3060, RTX 4060, RTX 4070) para FP16; RTX 4090, A100 o H100 sobran para este tamaño y permiten lotes grandes.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de tarjetas con 6-8 GB o más, aunque no se ha verificado la compatibilidad real con los kernels de inferencia.
- Opciones de despliegue: llama.cpp, Ollama y vLLM si la arquitectura es compatible con los kernels existentes; al no documentarse la arquitectura, la compatibilidad no está garantizada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Documentacion | Disponibilidad |
|---|---|---|---|---|---|
| Haiku-Looped-1B | 1.432.519.552 | no disponible | Apache 2.0 | mínima (solo licencia) | Hugging Face, 0 descargas |
| LFM2-1.2B (Liquid AI) | ~1.200 millones | 32.768 tokens (según model card pública de la familia) | licencia LFM Open License | completa | Hugging Face |
| Llama 3.2 1B | ~1.240 millones | 131.072 tokens | Llama 3.2 Community License | completa | Hugging Face, amplia adopción |
| Qwen2.5-1.5B | ~1.540 millones | 32.768 tokens | Apache 2.0 | completa | Hugging Face, amplia adopción |

La comparación es aproximada: los datos de los modelos alternativos provienen de sus model cards públicas y pueden variar según la versión. Haiku-Looped-1B destaca únicamente por su licencia permisiva y su tamaño reducido, pero carece de la documentación, benchmarks y comunidad de las alternativas.

## Limitaciones y advertencias

- Ausencia total de model card técnica: no se documentan arquitectura, datos de entrenamiento, contexto ni idiomas, lo que impide evaluar su idoneidad para cualquier tarea.
- Riesgo elevado de alucinación y comportamiento impredecible: sin información sobre ajuste (RLHF/DPO) ni evaluación, no hay garantías de calidad en generación.
- Sesgos desconocidos: al no publicarse la composición del corpus, no es posible identificar sesgos de género, idioma, cultura o dominio.
- Compatibilidad de inferencia no verificada: la etiqueta `lfm2` sugiere una arquitectura que puede requerir versiones específicas de `transformers` o kernels propios; la carga con herramientas estándar podría fallar.
- Sin soporte comunitario: cero descargas y cero "likes" implican ausencia de issues, discusiones o correcciones por parte de terceros.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni asume responsabilidad sobre el comportamiento del modelo.
- No apto para producción sin validación previa: cualquier despliegue exigiría una evaluación propia exhaustiva de capacidades, seguridad y sesgos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mondk/Haiku-Looped-1B
- No se han encontrado papers, blogs, repositorios de código ni demos asociados en la información disponible.
