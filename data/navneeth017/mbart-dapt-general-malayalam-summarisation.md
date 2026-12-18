# Navneeth017/mbart-dapt-general-malayalam-summarisation

## Resumen

`mbart-dapt-general-malayalam-summarisation` es un modelo de resumen abstractivo en malayalam desarrollado por Navneeth017 (S. Navaneeth y colaboradores) y publicado en el marco de la conferencia SPELLL 2026. Parte de `facebook/mbart-large-50` y aplica un preentrenamiento adaptado al dominio (DAPT) con aproximadamente 145 millones de tokens en malayalam antes de un ajuste fino supervisado sobre un corpus de resumen de 39.743 documentos. El modelo resuelve una tarea de bajo recursos: generar resúmenes abstractivos en malayalam, un idioma con cobertura limitada en los grandes modelos multilingües.

Con 611 millones de parámetros y una arquitectura encoder-decoder de tipo transformer, el modelo se distribuye en formato safetensors con licencia MIT, lo que facilita su uso comercial e integración con la librería `transformers`. Su relevancia radica tanto en el resultado práctico (ROUGE-1 de 36,45 y BERTScore de 88,99 sobre un conjunto de test de 837 documentos) como en el hallazgo metodológico del artículo: ninguna de las variantes de DAPT evaluadas ofrece una mejora estadísticamente distinguible frente al control sin DAPT dentro de la misma familia de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50) |
| Parametros totales | 611.129.542 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el ejemplo de uso trunca la entrada a 512 tokens y limita la generación a 192 |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admite cuantización estándar vía bibliotecas de terceros) |
| Idiomas soportados | Malayalam (ml, código `ml_IN`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder de `facebook/mbart-large-50`, un transformer con 611 millones de parámetros entrenado originalmente por Meta sobre 50 idiomas. Sobre esa base se aplicó un DAPT general con unos 145 millones de tokens en malayalam, seguido de un ajuste fino supervisado para resumen abstractivo sobre el split de entrenamiento del artículo (39.743 documentos). El conjunto de test consta de 837 documentos reservados. La parte públicamente liberada de los datos es el dataset `Navneeth017/malayalam-abstractive-summarisation`.

La innovación metodológica del trabajo no es arquitectónica sino experimental: el artículo compara varias tratamientos de DAPT frente a un control sin DAPT y concluye, mediante bootstrap emparejado con intervalos de confianza del 95 %, que ninguna de las variantes documentadas produce una ganancia estadísticamente distinguible. Esto convierte al modelo en una referencia útil para investigar cuándo el DAPT aporta valor real en idiomas de bajos recursos. No se documentan técnicas adicionales como decodificación especulativa, atención lineal ni entrenamiento con RLHF o DPO.

## Capacidades

- Generación de resúmenes abstractivos en malayalam a partir de documentos en el mismo idioma.
- Decodificación configurable con búsqueda por haz (`num_beams`), control de longitud máxima y token forzado de idioma (`forced_bos_token_id` con `ml_IN`).
- Integración nativa con `transformers` mediante `AutoTokenizer` y `AutoModelForSeq2SeqLM`.
- Soporte multilingüe heredado de mBART-50 en la arquitectura base, aunque el ajuste fino y la evaluación se centran exclusivamente en malayalam.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, visión ni audio.

## Casos de uso

- Resumen de noticias en malayalam: el modelo puede condensar artículos periodísticos en malayalam en resúmenes de hasta 192 tokens, un caso de uso directo para medios digitales regionales que necesitan generar sinopsis automáticas.
- Síntesis de documentos administrativos: para organismos públicos que publican informes en malayalam, el modelo permite obtener resúmenes de referencia que un revisor humano valida después.
- Indexación y búsqueda semántica de corpus en malayalam: generar resúmenes cortos de documentos largos facilita la construcción de índices y metadatos para motores de búsqueda internos.
- Investigación en procesamiento de lenguas de bajos recursos: el modelo y su dataset asociado sirven como línea base reproducible para experimentos de DAPT, resumen y paráfrasis en malayalam.
- Preprocesado para pipelines de traducción o clasificación: reducir documentos extensos a resúmenes de 192 tokens disminuye el coste computacional de etapas posteriores que consumen texto en malayalam.
- Educación y accesibilidad: generar resúmenes de materiales didácticos o actas en malayalam para estudiantes y lectores que necesitan una visión rápida del contenido.
- Evaluación comparativa de técnicas de adaptación de dominio: al publicarse junto a un control sin DAPT, el modelo permite replicar el análisis estadístico del artículo en otros idiomas de bajos recursos.

## Benchmarks y rendimiento

Resultados publicados en el artículo (conjunto de test de 837 documentos):

| Metrica | Valor |
|---|---|
| ROUGE-1 | 36,45 |
| ROUGE-2 | 15,68 |
| ROUGE-L | 34,63 |
| chrF | 36,28 |
| BERTScore | 88,99 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos de resumen en malayalam, ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): en torno a 2,5 GB para los 611 millones de parámetros, más el overhead de activaciones y del tokenizador.
- En fp16/bf16: aproximadamente 1,2-1,5 GB de VRAM, lo que permite ejecución en GPU consumer como RTX 3060, RTX 4070 o RTX 4090.
- En cuantización de 8 bits: alrededor de 0,7-0,9 GB; en 4 bits, en torno a 0,4-0,6 GB, viable en GPUs con 4-6 GB o incluso en CPU con latencia mayor.
- GPUs de datacenter recomendadas para lotes grandes: A100, H100 o L4; para uso individual, cualquier GPU con al menos 4 GB de VRAM es suficiente.
- Opciones de despliegue: `transformers` (referencia del autor), vLLM y TGI para servir en producción, y llama.cpp u Ollama si se convierte a GGUF (no se proporciona conversión oficial).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en resumen malayalam | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mbart-dapt-general-malayalam-summarisation | 611 M | No disponible (ejemplo con 512 de entrada) | ROUGE-1 36,45; BERTScore 88,99 | MIT | Hugging Face |
| facebook/mbart-large-50 (base sin ajuste) | 611 M | 1024 tokens (modelo original) | No disponible | MIT | Hugging Face |
| Modelos multilingües genéricos (p. ej. mT5) | Variable | Variable | No disponible | Variable | Hugging Face |

No se dispone de comparativas publicadas frente a otros modelos específicos de resumen en malayalam en la información proporcionada.

## Limitaciones y advertencias

- El artículo concluye que el DAPT no aporta una mejora estadísticamente distinguible frente al control sin DAPT; el valor del modelo debe evaluarse con cautela frente a un simple ajuste fino de mBART-50.
- El modelo está especializado exclusivamente en malayalam; su uso en otros idiomas no está validado y puede degradar la calidad.
- Riesgo de alucinación inherente a los modelos generativos de resumen: puede introducir información no presente en el documento fuente, por lo que se recomienda revisión humana en contextos críticos.
- La longitud de contexto efectiva no está documentada de forma explícita; el ejemplo oficial trunca a 512 tokens, lo que limita el resumen de documentos muy extensos.
- El dataset público es solo una porción del corpus de entrenamiento (39.743 documentos), lo que dificulta la replicación exacta.
- Licencia MIT: permite uso comercial sin restricciones, pero se recomienda citar el artículo según indica el autor.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No se documentan sesgos específicos del modelo; los sesgos del corpus de entrenamiento en malayalam no han sido analizados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Navneeth017/mbart-dapt-general-malayalam-summarisation
- Dataset asociado: https://huggingface.co/datasets/Navneeth017/malayalam-abstractive-summarisation
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Artículo (SPELLL 2026, Springer): https://doi.org/10.1007/978-3-032-47180-2_15
