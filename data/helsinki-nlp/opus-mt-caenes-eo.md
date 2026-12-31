# Helsinki-NLP/opus-mt-caenes-eo

## Resumen

El modelo `Helsinki-NLP/opus-mt-caenes-eo`, publicado por el grupo de investigación Helsinki-NLP (Universidad de Helsinki), es un modelo de traducción automática neuronal de tipo MarianMT que traduce de forma multilingüe desde catalán, inglés y español hacia esperanto. Forma parte del proyecto OPUS-MT, orientado a liberar modelos de traducción entrenados con datos paralelos abiertos y de alta calidad.

Se trata de un transformer encoder-decoder con 76.939.521 parámetros, diseñado específicamente para tareas de traducción (pipeline `translation`) y entrenado con datos paralelos de Tatoeba y validado con FLORES-200. Es relevante porque cubre una combinación poco habitual de lenguas fuente (tres idiomas distintos) hacia una lengua planificada concreta (esperanto), y lo hace bajo licencia permisiva (Apache 2.0 / CC-BY 4.0), lo que facilita su integración en aplicaciones reales.

El modelo se distribuye en formato safetensors con un tamaño de repositorio de 0,2 GB, lo que lo sitúa en el rango de modelos ligeros, adecuados para despliegue tanto en CPU como en GPU consumer. El contexto y la arquitectura están pensados para frases o párrafos cortos, no para documentos extensos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder MarianMT |
| Parametros totales | 76.939.521 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | eo, en, es, ca |
| Licencia | Apache-2.0 OR CC-BY-4.0 |
| Formato de pesos | safetensors |
| Pipeline | translation |
| Tamano del repo | 0,2 GB |
| Descargas | 100 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MarianMT, un transformer encoder-decoder estándar diseñado para traducción automática neuronal. Cuenta con 76,9 millones de parámetros totales y se maneja con las clases `MarianMTModel` y `MarianTokenizer` de la librería `transformers`. Al ser multilingüe, el mismo modelo recibe textos en catalán, inglés o español y produce siempre esperanto como salida destino.

Los datos de entrenamiento provienen de Tatoeba como corpus paralelo, con FLORES-200 como conjunto de desarrollo. El número de pares de frases es de 672.931 para ca-eo, 4.677.945 para es-eo y 5.000.000 para eo-en. No se especifica en la información disponible si se aplicó RLHF, DPO u otra fase de alineación posterior al entrenamiento supervisado.

## Capacidades

- Traducción automática de catalán a esperanto.
- Traducción automática de español a esperanto.
- Traducción automática de inglés a esperanto.
- Manejo multilingüe en un único modelo (tres lenguas fuente, una lengua destino).
- Procesamiento por lotes de frases (batch translation) con padding y truncado.
- Ejecución en CPU y GPU mediante `transformers`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de visión, audio ni proceso de razonamiento tipo thinking.

## Casos de uso

- Traducción de contenido multilingüe a esperanto: un sitio web con versiones en catalán, español e inglés puede normalizar sus textos a esperanto con un único modelo, simplificando la gestión de una versión común para la comunidad esperantista.
- Documentación técnica para comunidades esperantistas: organismos o proyectos que mantienen documentación en catalán o español pueden traducirla a esperanto de forma automática, aprovechando que el modelo cubre ambas lenguas fuente.
- Localización de aplicaciones: un desarrollador que quiera ofrecer una interfaz en esperanto puede integrar el modelo en un pipeline de traducción por lotes de las cadenas de texto en catalán, español o inglés.
- Investigación en lenguas planificadas: el modelo sirve como base para estudiar la calidad de la traducción automática hacia esperanto y comparar resultados con otras arquitecturas.
- Traducción de contenidos de foros o comunidades: moderadores de comunidades multilingües pueden traducir hilos de discusión en catalán, español o inglés a esperanto para unificar el contenido.
- Pregeneración de corpus paralelos: el modelo permite generar automáticamente tandas de frases traducidas a esperanto como primer paso para construir corpus paralelos de mayor tamaño.
- Herramientas educativas de esperanto: aplicaciones de aprendizaje que muestren equivalentes en esperanto de frases en catalán, español o inglés.

## Benchmarks y rendimiento

Evaluación sobre FLORES (métricas BLEU y ChrF++):

| Par de idiomas | BLEU | ChrF++ |
|---|---:|---:|
| spa-epo | 16,25 | 49,10 |
| cat-epo | 21,43 | 51,37 |
| eng-epo | 26,42 | 58,23 |

No se han publicado en esta ficha resultados comparativos con otros modelos similares más allá de los datos proporcionados por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita, aunque por el número de parámetros (76,9 M) y el tamaño del repositorio (0,2 GB), la inferencia en precisión completa cabe cómodamente en menos de 1 GB de memoria.
- GPU recomendadas: cualquier GPU moderna con al menos 1-2 GB de VRAM es suficiente; no requiere GPU de gama alta como A100 o H100.
- Cabe en GPU consumer: sí, en GPUs básicas como GTX 1650, RTX 3060, RTX 4090 o inferiores.
- Opciones de despliegue: `transformers` (PyTorch) en CPU o GPU. No se especifican conversiones a otros formatos en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-caenes-eo | 76.939.521 | eo, en, es, ca | no disponible | Apache-2.0 / CC-BY-4.0 | Hugging Face |
| Modelos OPUS-MT equivalentes (en-eo, es-eo, ca-eo) | no disponible en la informacion proporcionada | pares bilingües | no disponible | Apache-2.0 / CC-BY-4.0 | Hugging Face |

No se dispone de otros modelos comparables con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de traducción de ámbito relativamente limitado: sólo traduce hacia esperanto desde catalán, español o inglés; no soporta la dirección inversa ni otros idiomas.
- La longitud de contexto no está documentada; en la práctica, MADAMTN traduce por segmentos, por lo que es esperable una degradación en textos largos o sin segmentar.
- Riesgo de alucinación inherente a la traducción neuronal; conviene revisar traducciones sensibles (legales, médicas) antes de publicarlas.
- Sesgos derivados de los datos de entrenamiento (Tatoeba), que pueden estar más orientados a frases cortas y a determinadas variedades dialectales.
- Rendimiento menor en español→esperanto (BLEU 16,25) que en inglés→esperanto (BLEU 26,42), lo que debe tenerse en cuenta al priorizar idiomas.
- Licencia Apache 2.0 y también CC-BY 4.0; se puede usar bajo los términos de cualquiera de las dos, por lo que es apto para uso comercial, pero conviene atribuir al proyecto OPUS-MT.
- No soporta tool calling, agentes ni procesos de razonamiento avanzado.
- No hay datos de cuantización ni de conversión a GGUF en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-caenes-eo
- Artículo de referencia (Democratizing neural machine translation with OPUS-MT): https://doi.org/10.1007/s10579-023-09704-w
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC-BY 4.0: https://creativecommons.org/licenses/by/4.0/
