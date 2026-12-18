# joamCriff123/zils-lite-l1218a

## Resumen

zils-lite-l1218a es un modelo de decisión ("decision body") de la familia d3-lite, publicado por el usuario joamCriff123 en Hugging Face y orientado al pool lite de la subred 127 de Zils. Se trata de un fine-tune del modelo base Qwen/Qwen3.5-0.8B, con 852.985.920 parámetros en los pesos completos según los metadatos del Hub, y se distribuye bajo licencia Apache-2.0 con un tamaño de repositorio de 1,7 GB.

El modelo se etiqueta con el pipeline `feature-extraction` y con los tags `decision-model`, `zils` y `d3-lite`, lo que indica que su propósito declarado no es la generación de texto general, sino la producción de representaciones o decisiones dentro de un sistema concreto de la subred Zils. La model card es mínima: apenas identifica el modelo base, la licencia y el pool al que pertenece, sin documentar datos de entrenamiento ni evaluación.

Su relevancia es limitada y muy específica: es un artefacto de un ecosistema niche (Zils subnet 127), con cero descargas y cero likes en el momento de la consulta, y sin información pública sobre su rendimiento. Resulta útil únicamente para quien participe en ese pool o quiera inspeccionar el fine-tune sobre Qwen3.5-0.8B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.5-0.8B; arquitectura interna no detallada) |
| Parámetros totales | 852.985.920 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen/Qwen3.5-0.8B, un transformer de aproximadamente 0,85 mil millones de parámetros. Los metadatos del Hub lo marcan como `custom_code`, lo que implica que la carga requiere código personalizado incluido en el repositorio y no basta con una clase estándar de transformers. No se proporciona información sobre el número de capas, dimensiones de atención, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa.

En cuanto al entrenamiento, la model card no documenta el número de tokens, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. El tag `base_model:finetune:Qwen/Qwen3.5-0.8B` confirma que es un ajuste fino del modelo base, pero se desconoce el procedimiento, los datos y los hiperparámetros empleados. El sufijo "l1218a" y la referencia al "subnet 127 lite pool" sugieren un entrenamiento orientado a una tarea de decisión específica del ecosistema Zils, sin más detalle público.

## Capacidades

- El pipeline declarado es `feature-extraction`, por lo que la capacidad principal es la extracción de representaciones o embeddings a partir de texto.
- Etiquetado como `decision-model`: se espera que produzca decisiones o puntuaciones dentro del sistema Zils, aunque no se especifica el formato de salida.
- No hay evidencia en la información disponible de soporte de tool calling o function calling.
- No hay evidencia de soporte para agentes o razonamiento multi-paso.
- Capacidades multilingües: no disponibles (el campo de idiomas está vacío).
- No se documentan capacidades especiales como modo de razonamiento, visión o audio.
- El tag `endpoints_compatible` indica que el modelo es compatible con los endpoints gestionados de Hugging Face.

## Casos de uso

- Extracción de características para el pool lite de Zils: el modelo se usaría como "decision body" dentro de la subred 127 para generar las representaciones o decisiones que el protocolo requiera, aprovechando que está entrenado específicamente para ese pool.
- Clasificación o puntuación de textos en pipelines propios: al estar etiquetado como `decision-model` y `feature-extraction`, puede integrarse como extractor de embeddings en un sistema de clasificación o ranking, siempre que se valide su comportamiento empíricamente.
- Prototipado de bajo coste sobre Qwen3.5-0.8B: con 852 millones de parámetros y pesos safetensors de 1,7 GB, sirve para experimentar con el base Qwen3.5-0.8B en tareas de representación sin necesidad de GPUs de gran tamaño.
- Investigación de fine-tunes comunitarios: útil para estudiar cómo se comporta un ajuste fino de un modelo de 0,8B en un dominio de decisión acotado, comparándolo con el base original.
- Integración vía endpoints de Hugging Face: el tag `endpoints_compatible` permite desplegarlo como endpoint gestionado para pruebas de integración en aplicaciones que consuman la API.
- Evaluación comparativa de modelos de decisión: puede emplearse como referencia en experimentos que comparen distintos "decision bodies" del ecosistema Zils dentro del mismo pool.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 852.985.920 parámetros, en FP16/BF16 se requieren aproximadamente 1,7 GB de pesos más overhead de activaciones; en cuantización de 8 bits, alrededor de 0,9 GB; en 4 bits, alrededor de 0,5 GB (estimaciones basadas en el tamaño de parámetros, no en mediciones publicadas).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM efectiva para FP16; no se dispone de datos de rendimiento específicos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4 GB o más (por ejemplo, GTX 1650, RTX 3050, RTX 4060 y superiores), aunque no hay pruebas publicadas que lo confirmen.
- Opciones de despliegue: transformers (librería declarada, con `custom_code`), endpoints gestionados de Hugging Face (tag `endpoints_compatible`). No hay información sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zils-lite-l1218a | 852.985.920 | no disponible | no disponible | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face |
| Otros "decision bodies" de Zils subnet 127 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas. El único comparable identificable es el modelo base Qwen/Qwen3.5-0.8B, del que este artefacto es un fine-tune; no se conocen benchmarks públicos de ninguno de los dos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay documentación sobre sesgos del fine-tune ni del base.
- Riesgo de alucinación: no evaluado; al ser un modelo de decisión/extracción de características, el riesgo relevante es el de decisiones erróneas o representaciones sesgadas, no la generación de texto.
- Limitaciones de contexto o idioma: se desconocen la longitud de contexto y los idiomas soportados (el campo de idiomas está vacío en el Hub).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card remite a los archivos LICENSE y NOTICE del repositorio para las atribuciones de los componentes upstream (Qwen3.5-0.8B), que deben respetarse.
- Requiere `custom_code`: la carga no es estándar y hay que confiar en el código incluido en el repositorio, lo que implica revisar su contenido antes de ejecutarlo en producción.
- Modelo sin tracción pública: 0 descargas y 0 likes en el momento de la consulta, sin benchmarks ni documentación de entrenamiento, por lo que su uso en producción exige una evaluación propia exhaustiva.
- La model card es mínima y no describe el formato de salida ni el protocolo de integración con Zils subnet 127.

## Enlaces

- Hugging Face: https://huggingface.co/joamCriff123/zils-lite-l1218a
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
