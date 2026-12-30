# ambitionmagician/drbrentallenjensen-chocolate

## Resumen
drbrentallenjensen-chocolate es un modelo de generacion de texto especializado en chocolate y confiteria historica, publicado por ambitionmagician bajo la linea "Deep Archives" atribuida a Brent Allen Jensen (Radical Blueprinting Research). Se construye como un ajuste fino LoRA de Qwen/Qwen2.5-1.5B-Instruct sobre textos de dominio publico de reposteria y chocolateria de epoca, principalmente procedentes de Project Gutenberg, y se distribuye cuantizado en formato GGUF Q4_K_M.

El modelo busca responder consultas sobre tecnicas tradicionales de elaboracion de chocolate (atemperado, molienda, conchado, moldeado y terminologia historica) utilizando el vocabulario y los metodos de las fuentes originales en lugar de resumenes modernos. Con 1.543.714.304 parametros completos, una ventana de contexto heredada de Qwen2.5-1.5B-Instruct (hasta 32.768 tokens segun la documentacion del modelo base, no detallada en la model card) y licencia Apache-2.0, resulta relevante como ejemplo de ajuste fino de bajo coste orientado a un nicho documental concreto y de despliegue local sencillo.

Su interes practico es limitado fuera del dominio: el autor reporta una mejora medida en un examen cerrado de 50 preguntas (F1 de 0,133 a 0,310 y 39 victorias de 50 frente al modelo base), pero no se publican benchmarks generales ni comparativas con modelos de la misma categoria.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-1.5B-Instruct), ajuste fino LoRA con adaptadores q/v, r=8, alpha=16, fusionados y cuantizados |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Biblioteca | gguf |
| Tarea (pipeline) | text-generation |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Tamano del repositorio | 1,0 GB |
| Fecha de creacion / actualizacion | 2026-12-01 / 2026-12-30 |
| Descargas / likes | 497 / 0 |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer denso de 1,5 mil millones de parametros, y se obtiene mediante un ajuste fino LoRA restringido a los adaptadores de atencion q/v con rango 8 y alpha 16. Los adaptadores se fusionan con los pesos base y el resultado se cuantiza a GGUF Q4_K_M. No se indica si se aplico alguna fase posterior de alineamiento (RLHF, DPO) sobre el ajuste fino; solo se documenta la herencia del modelo base instruct.

Los datos de entrenamiento son textos de dominio publico sobre confiteria y chocolate, con enfasis en literatura de epoca (se mencionan Project Gutenberg y "period cookery"). No se especifica el numero de tokens, la composicion exacta del corpus ni la mezcla de datos. La principal innovacion metodologica declarada es el diseno del examen de evaluacion: se reservo el ultimo 15% de cada libro fuente antes de iniciar el entrenamiento, de modo que ninguna respuesta del examen estuviera presente en el conjunto de entrenamiento. Segun el autor, el ajuste fino eleva el F1 de 0,133 (base) a 0,310 (ajustado) en 50 preguntas retenidas y gana 39 de 50 comparaciones cara a cara contra el modelo base.

## Capacidades
- Generacion de texto conversacional en ingles, con soporte declarado de multi-turno (etiqueta conversational).
- Respuestas sobre tecnicas historicas de chocolate y confiteria: atemperado, molienda, conchado, moldeado, medidas y terminologia de epoca.
- Recuperacion de vocabulario tecnico historico y metodos descritos en fuentes de dominio publico.
- Ajuste fino de dominio que, segun la model card, supera al modelo base en todas las categorias del examen cerrado.
- Compatibilidad con endpoints y despliegue estandar de GGUF.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue no disponible: el modelo declara unicamente ingles.

## Casos de uso
- Consulta historica de recetas y metodos: el modelo responde preguntas sobre como trabajaba un chocolatero del siglo XIX (atemperado, conchado, moldeado) usando la terminologia de las fuentes originales, lo que resulta util para investigadores de historia de la alimentacion.
- Digitalizacion y enriquecimiento de fondos documentales: sirve para generar resumenes, glosarios o fichas de recetas procedentes de libros de epoca en Project Gutenberg, apoyandose en su ajuste sobre ese tipo de corpus.
- Reconstruccion de terminologia de oficio: permite resolver dudas sobre nombres historicos de utillaje, ingredientes y unidades que han desaparecido de la bibliografia moderna, en un asistente local de consulta.
- Apoyo a museos y exposiciones de historia gastronomica: puede alimentar demos interactivas en las que el visitante pregunta por tecnicas de confiteria antigua, con despliegue local en hardware modesto.
- Prototipado de asistentes de nicho en local: con un unico archivo GGUF Q4_K_M de aproximadamente 1 GB, es adecuado para pruebas de concepto en un portatil sin GPU dedicada mediante Ollama o llama.cpp.
- Linea base para experimentos de ajuste fino: su receta LoRA (q/v, r=8, alpha=16) y su metodologia de examen con retencion del 15% final de cada fuente sirven como plantilla reproducible para otros dominios documentales.
- Comparacion de estilos historicos frente a recetas modernas: util en docencia para contrastar el vocabulario y los supuestos de epoca con la practica actual, siempre con verificacion posterior.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de evaluacion son los del examen cerrado propio del autor:

| Metrica | Modelo base (Qwen2.5-1.5B-Instruct) | drbrentallenjensen-chocolate |
|---|---|---|
| F1 en examen cerrado (50 preguntas) | 0,133 | 0,310 |
| Comparaciones cara a cara ganadas | 11 de 50 (derivado de 39 victorias del ajustado) | 39 de 50 |
| Categorias del examen con ventaja | No disponible | Todas |

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,8-1,2 GB en Q4_K_M (el repositorio ocupa 1,0 GB), mas la memoria de la cache KV segun la longitud de contexto utilizada.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien cabe en A100 y H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna; tambien es viable en CPU con llama.cpp u Ollama.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-chocolate`), llama.cpp, y otros servidores compatibles con GGUF; no se documenta publicacion en formato safetensors para vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-chocolate | 1,54 B | No disponible en la ficha (heredado del base) | F1 0,310 en examen cerrado propio (50 preguntas) | Apache-2.0 | Hugging Face (GGUF), Ollama |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 B | No disponible en la informacion proporcionada | F1 0,133 en el mismo examen cerrado | Apache-2.0 | Hugging Face, Ollama, multiples formatos |
| drbrentallenjensen-candy | No disponible | No disponible | No disponible | No disponible (linea Deep Archives, probablemente Apache-2.0) | Mencionado en la model card |
| drbrentallenjensen-old-recipes | No disponible | No disponible | No disponible | No disponible (linea Deep Archives, probablemente Apache-2.0) | Mencionado en la model card |

## Limitaciones y advertencias
- Riesgo de alucinacion: al ser un modelo de 1,5 B ajustado sobre literatura historica, puede inventar cantidades, temPERaturas o terminologia cuando no dispone del dato; el autor recomienda verificar cualquier informacion relevante contra fuentes primarias modernas.
- Contenido historico no apto como consejo profesional: los metodos, ingredientes y supuestos de epoca pueden no cumplir las normas sanitarias actuales; no debe usarse como asesoramiento alimentario o profesional vigente.
- Sesgos: el corpus proviene exclusivamente de textos de dominio publico en ingles, con la perspectiva y los sesgos propios de la literatura de confiteria de epoca; el modelo no contempla practicas no occidentales ni fuentes contemporaneas.
- Idioma: solo ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Contexto y cuantizacion: no se documenta la longitud de contexto efectiva tras el ajuste; la unica cuantizacion disponible es Q4_K_M, con la perdida de precision asociada.
- Evaluacion limitada: el unico dato de rendimiento proviene de un examen propio de 50 preguntas, sin comparacion con modelos de terceros ni benchmarks publicos; no permite extrapolar capacidades generales.
- Licencia: Apache-2.0 permite uso comercial, pero deben mantenerse los avisos de licencia y atribucion correspondientes.
- Metadatos: el modelo figura con 0 likes y 497 descargas, y la model card mezcla la figura del autor con material promocional de una tienda externa; conviene tratar la procedencia y el mantenimiento como no verificados.
- Entorno de produccion: no se ofrecen garantias de soporte, versionado ni actualizaciones; el modelo base Qwen2.5-1.5B-Instruct tiene sus propias limitaciones de razonamiento que el ajuste de nicho no corrige.

## Enlaces
- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-chocolate
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Tienda del autor (mencionada en la model card): https://drbrentallenjensen.gumroad.com
- Modelos citados en la linea Deep Archives: drbrentallenjensen-candy, drbrentallenjensen-old-recipes, drbrentallenjensen-woodwork (sin URL directa en la informacion proporcionada)
- Project Gutenberg (fuente de los textos de dominio publico): https://www.gutenberg.org
