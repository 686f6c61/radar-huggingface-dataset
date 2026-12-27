# Chakresh777/grace-layout-tagger

## Resumen

Grace layout tagger es un modelo encoder de etiquetado de estructura pensado para la aplicacion de dictado Grace. Su tarea concreta es identificar en texto dictado en ingles las marcas de formato que el hablante indica de forma implicita o explicita: inicios de parrafo, elementos de lista y autocorrecciones. El autor lo publica como `Chakresh777/grace-layout-tagger` y lo distribuye en formato GGUF bajo licencia Apache 2.0.

Se trata de un encoder ModernBERT de 94 millones de pesos, entrenado a partir del tagger de limpieza de Hex (`model-cleanup-tagger-3`), con diseno de encoder y tokenizador heredados de Ettin (jhu-clsp). El modelo no es un generador de texto: clasifica o etiqueta secuencias, por lo que su uso esperado es como componente auxiliar de un pipeline de postprocesado de transcripciones.

Es relevante porque cubre una tarea poco habitual en modelos abiertos (segmentacion estructural de dictado) con un peso muy reducido (94,8 millones de parametros, repo de 0,1 GB) y una licencia permisiva, lo que permite ejecutarlo en CPU o GPU de consumo como paso intermedio de una aplicacion de reconocimiento de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (heredada de Ettin, jhu-clsp) |
| Parametros totales | 94.837.320 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (según la model card, cada peso ocupa 8 bits; archivo `layout-2.gguf`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (unica variante publicada) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 94 millones de pesos. La model card indica que el diseno de encoder y el tokenizador provienen de Ettin (jhu-clsp), publicados bajo licencia MIT. El modelo deriva del tagger de limpieza de Hex (`model-cleanup-tagger-3`), liberado como Apache 2.0; la model card senala que Hex no detalla los datos de entrenamiento de su modelo original.

El entrenamiento adicional de Grace layout tagger se realizo con texto de licencias permisivas, incluyendo el archivo de GitHub de Common Pile. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Tampoco se detalla la cabeza de clasificacion ni el esquema exacto de etiquetas por token o por secuencia.

## Capacidades

- Etiquetado de estructura de texto dictado en ingles: deteccion de parrafos, elementos de lista y autocorrecciones.
- Clasificacion sobre secuencias de texto (encoder), no generacion libre de texto.
- Dependiente del tokenizador heredado de Ettin.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Postprocesado de transcripciones de dictado: insertar saltos de parrafo donde el hablante marca un cambio de tema, a partir de las etiquetas emitidas por el modelo sobre la transcripcion.
- Conversion de dictado en listas: detectar enumeraciones habladas ("en primer lugar", "segundo", etc.) y etiquetar cada elemento como item de lista antes de aplicar formato final.
- Deteccion de autocorrecciones: marcar fragmentos donde el usuario corrige una palabra o frase previa, para que la aplicacion elimine el texto descartado antes de mostrarlo.
- Integracion en aplicaciones de productividad con dictado: como paso previo al guardado en un editor o nota, mejorando la legibilidad sin intervencion manual.
- Generacion de documentos estructurados desde notas de voz: encadenar ASR + tagger de layout para obtener listas y parrafos en Markdown o HTML.
- Procesado por lotes de archivos de dictado: el bajo tamano (94,8 millones de parametros, repo de 0,1 GB) permite ejecutarlo en CPU o GPU de consumo para limpiar grandes volumenes de transcripciones.
- Investigacion sobre segmentacion textual: como punto de partida para experimentos de etiquetado estructural de habla en ingles con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: con pesos de 8 bits y 94,8 millones de parametros, el peso del modelo ronda los 95 MB; considerando buffers y estado de ejecucion, el consumo es inferior a 1 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no requiere A100, H100 ni similares.
- Compatibilidad con GPU de consumo: si, cabe en RTX 3050/4060 y superiores, y tambien en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF (Ollama, LM Studio); para vLLM o TGI no se documenta soporte especifico de este modelo en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Por el tamano del modelo se espera ejecucion en milisegundos por secuencia en GPU de consumo y en decenas o cientos de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Grace layout tagger (Chakresh777) | 94,8 M | No disponible | Etiquetado de layout en dictado en ingles | Apache 2.0 | GGUF en Hugging Face |
| Hex model-cleanup-tagger-3 | No disponible | No disponible | Limpieza de texto dictado | Apache 2.0 | Repositorio de Hex (GitHub) |
| Ettin (jhu-clsp) | No disponible | No disponible | Encoder base (diseno y tokenizador) | MIT | Hugging Face / JHU CLSP |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de funcionamiento en castellano u otros idiomas.
- La model card no documenta la longitud maxima de contexto, por lo que no es posible garantizar el comportamiento en transcripciones largas.
- Al derivar de un modelo cuyo entrenamiento original no fue detallado por Hex, no se conocen sesgos ni la distribucion exacta de los datos de entrenamiento.
- Es un modelo de etiquetado, no un generador: no debe esperarse que produzca texto corregido ni explicaciones; requiere un postprocesado que aplique las etiquetas.
- No se publican benchmarks ni evaluaciones de calidad, por lo que el rendimiento real en produccion debe validarse con datos propios.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los componentes heredados (Hex, Apache 2.0; Ettin, MIT) antes de redistribuir el modelo.
- Riesgo de alucinacion: no aplica como generador de texto, pero si puede etiquetar de forma erronea parrafos, listas o autocorrecciones en entradas ambiguas.

## Enlaces

- Hugging Face: https://huggingface.co/Chakresh777/grace-layout-tagger
- Repositorio de Hex: https://github.com/anomalyco/hex
