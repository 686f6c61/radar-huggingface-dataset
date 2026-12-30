# Curren-Lumi-Project/curren-v2-small-gguf

## Resumen
Curren v2 small es un ajuste fino del modelo japonés Miwa-Keita/zenz-v3.2-small orientado a la conversión kana-kanji para el método de entrada japonés Mozlumi. Lo desarrollo Curren Lumi Project como un ajuste fino supervisado para añadir corrección de errores tipográficos en la escritura de entrada en romaji, manteniendo el formato de prompt del modelo base zenz v3. El resultado es un modelo pequeño, de aproximadamente 95 millones de parámetros, empaquetado en GGUF (Q5_K_M) para su uso con llama.cpp. Su relevancia es reciente porque se distribuye bajo licencia CC BY-SA 4.0 con pesos modificados y publicación en el Hub el 26 de diciembre de 2026, lo que facilita su integración en teclados y métodos de entrada japoneses autoalojados.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base zenz-v3.2-small; arquitectura no detallada en la información) |
| Parámetros totales | 95.058.432 |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q5_K_M (única cuantización publicada en el repositorio) |
| Idiomas soportados | Japonés (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura del modelo base Miwa-Keita/zenz-v3.2-small; se trata de un modelo de 95.058.432 parámetros (según los metadatos del Hub) orientado a tareas de conversión kana-kanji y corrección de errores en la entrada de texto. El ajuste fino lo realizó Curren Lumi Project sobre los pesos del modelo base, con el objetivo específico de corregir errores tipográficos en la entrada en romaji. No se proporcionan detalles sobre número de tokens de entrenamiento, composición del dataset, ni de si se utilizó RLHF o DPO.

Los datos de entrenamiento se derivan de una parte del dataset Miwa-Keita/zenz-v2.5-dataset. Según la model card, el componente de Wikipedia está bajo CC BY-SA 4.0, el componente de llm-jp-corpus-v3 está bajo ODC-BY y los términos de uso de Common Crawl. Para la preparación del entrenamiento se utilizó también una parte de datos de Mozc bajo licencia BSD 3-Clause. El formato de prompt es el mismo que el del modelo base zenz v3.

## Capacidades
- Conversión kana-kanji para japonés en el método de entrada Mozlumi.
- Corrección de errores tipográficos en la escritura de entrada en romaji.
- Generación de texto en japonés.
- Compatible con el formato de prompt del modelo base zenz v3.
- No se ha documentado soporte de tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso
- Integración en métodos de entrada japoneses: el modelo puede embeberse dentro del flujo de un IME como Mozlumi para convertir entradas en romaji o kana en kanji de forma local y con baja latencia, dado su tamaño de ~95M parámetros en GGUF Q5_K_M.
- Corrección de erratas en la escritura: al estar entrenado para corregir errores tipográficos en la entrada en romaji, puede aplicarse para desambiguar y corregir teclas pulsadas erróneamente sin que el usuario reescriba la entrada.
- Teclados y editores de texto en escritorio y móvil: por su reducido tamaño y su formato de pesos GGUF, puede ejecutarse en dispositivos con recursos limitados mediante llama.cpp.
- Búsqueda y validación de texto japonés: puede utilizarse como componente de conversión en aplicaciones que reciben texto de entrada en japonés y necesitan normalizar la transcripción a kanji.
- Localización de aplicaciones con entrada japonesa: desarrolladores de aplicaciones de mensajería o notas pueden incorporar un motor de conversión japonés autoalojado sin dependencias de servicios en la nube.
- Experimentación en NLP japonés: investigadores pueden usar el modelo como línea base de bajo coste para tareas de corrección ortográfica y normalización en japonés.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible con precisión; con ~95M parámetros y cuantización Q5_K_M, el archivo de pesos ocupa del orden de decenas de MB (el repositorio completo pesa 0,1 GB).
- GPU recomendadas: no disponibles específicamente; un modelo de este tamaño puede ejecutarse en CPU y en GPU de gama de entrada.
- Compatibilidad con consumer GPU: previsiblemente cabe en cualquier GPU de gama de consumo y en CPU, aunque la información no lo confirma explícitamente.
- Opciones de despliegue: llama.cpp (formato GGUF publicado); no se indican otras.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Curren v2 small (este modelo) | 95.058.432 | No disponible | CC BY-SA 4.0 | Hub Hugging Face, GGUF |
| Miwa-Keita/zenz-v3.2-small (base) | No disponible | No disponible | CC BY-SA 4.0 | Hub Hugging Face |
| Otros alternativas | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la información disponible otros modelos comparables de la misma tarea (conversión kana-kanji y corrección de erratas en japonés) con datos suficientes para una comparativa detallada.

## Limitaciones y advertencias
- Al estar entrenado para corregir erratas, puede convertir palabras raras o jerga en palabras comunes, pudiendo alterar la intención original del usuario.
- Hereda los sesgos y errores tanto del modelo base Miwa-Keita/zenz-v3.2-small como de los datos de entrenamiento.
- La licencia CC BY-SA 4.0 impone condiciones de atribución y compartición bajo la misma licencia, relevantes para uso comercial o redistribución.
- El alcance idiomático se limita al japonés (ja); no se documentan otros idiomas.
- No se dispone de información sobre longitud de contexto, arquitectura detallada ni benchmarks, lo que limita la evaluación de su rendimiento en producción.
- Solo se publica una cuantización (Q5_K_M) en GGUF, lo que restringe las opciones de optimización para distintos hardwares.

## Enlaces
- Hugging Face: https://huggingface.co/Curren-Lumi-Project/curren-v2-small-gguf
- Modelo base: https://huggingface.co/Miwa-Keita/zenz-v3.2-small
- Dataset: https://huggingface.co/datasets/Miwa-Keita/zenz-v2.5-dataset
- Repositorio Mozlumi: https://github.com/Curren-Lumi-Project/mozlumi
- Web de Curren (no relacionada con el modelo): https://www.currenwatches.com/, https://www.curren.ltd/, https://montres-curren.com/
