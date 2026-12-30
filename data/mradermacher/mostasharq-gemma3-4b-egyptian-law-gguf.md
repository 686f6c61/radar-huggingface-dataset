# mradermacher/MostasharQ-Gemma3-4B-Egyptian-Law-GGUF

## Resumen

MostasharQ-Gemma3-4B-Egyptian-Law-GGUF es una coleccion de cuantizaciones en formato GGUF generadas por el usuario mradermacher a partir del modelo MostasharQ-Gemma3-4B-Egyptian-Law, publicado por theg4br en Hugging Face. El nombre del modelo base indica que se trata de un ajuste fino de Gemma 3 de 4.000 millones de parametros orientado al dominio juridico egipcio, aunque la model card disponible no aporta detalles sobre el proceso de entrenamiento, el dataset ni los idiomas soportados. El repositorio GGUF se creo el 30 de diciembre de 2026 y ocupa 1,4 GB, lo que resulta coherente con pesos cuantizados de un modelo de 4B.

El valor practico de este repositorio es permitir la ejecucion del modelo base en hardware de consumo mediante llama.cpp, Ollama u otros motores compatibles con GGUF, sin necesidad de GPU de gama alta. La informacion publicada se limita a la lista de cuantizaciones disponibles; no hay licencia declarada, pipeline, idiomas ni resultados de evaluacion en la ficha de Hugging Face, por lo que cualquier evaluacion de calidad debe realizarse directamente sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la model card (el nombre indica Gemma 3, transformer) |
| Parametros totales | no disponible (el nombre indica 4B; el recuento de parametros no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible (el nombre sugiere arabe egipcio y probablemente ingles, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | GGUF (static quants, convert_type: hf) |

## Arquitectura y entrenamiento

La model card del repositorio GGUF no describe la arquitectura ni el entrenamiento: solo indica que son cuantizaciones estaticas de `theg4br/MostasharQ-Gemma3-4B-Egyptian-Law`, generadas con `quantize_version: 2` y `output_tensor_quantised: 1` a partir de pesos en formato Hugging Face. El nombre del modelo base apunta a Gemma 3 de 4.000 millones de parametros como arquitectura subyacente, y el sufijo "Egyptian-Law" sugiere un ajuste fino sobre texto legal egipcio, pero no hay informacion en la fuente sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas.

No se dispone de detalles sobre la tokenizacion, el tipo de atencion, la ventana de contexto efectiva ni la existencia de modos de razonamiento en el modelo base.

## Capacidades

- Generacion de texto en el dominio del modelo base; al estar orientado al ambito juridico egipcio, se espera capacidad para responder consultas legales en arabe, aunque no esta documentado.
- Capacidades de codigo, matematicas, vision y tool calling: no disponibles en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidad especial: el repositorio ofrece una amplia familia de cuantizaciones (desde Q2_K hasta x-f16) para adaptar la huella de memoria a distintos entornos.

## Casos de uso

- Despliegue local de un asistente juridico en arabe para despachos o estudiantes: las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar el modelo en un portatil con GPU de 8-16 GB o en CPU, sin depender de servicios en la nube.
- Prototipado rapido de aplicaciones de consulta legal en Egipcio: usar GGUF con llama.cpp u Ollama facilita iterar sobre prompts y evaluar respuestas antes de invertir en infraestructura mayor.
- Investigacion sobre ajuste fino de modelos abiertos pequenos para dominios juridicos: este repo permite comparar el comportamiento del ajuste de 4B frente a su base Gemma 3 en tareas de derecho egipcio.
- Sistemas embebidos o entornos sin GPU: la cuantizacion Q3_K_S o Q2_K reduce el tamano del modelo por debajo del GB en algunos casos, habilitando ejecucion en dispositivos con poca memoria.
- Evaluacion comparativa de cuantizaciones: la lista de variantes (x-f16 hasta Q2_K) permite medir el impacto de la cuantizacion en la calidad de respuestas legales, algo util para decidir el compromiso precision/memoria.
- Generacion de borradores o resumenes de textos legales en flujos internos: integrado via llama.cpp u Ollama en un pipeline de procesamiento documental, el modelo puede servir como primer filtro para clasificar o resumir contenido juridico en egipcio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Para un modelo de 4B en GGUF, las cuantizaciones Q4_K_M suelen situarse en el entorno de 2,5-3 GB, Q5_K_M en 3-3,5 GB, Q8_0 en 4-5 GB y x-f16 en 8-9 GB; estas cifras son estimaciones generales de la categoria y no estan verificadas en la fuente.
- GPU recomendadas: no disponibles en la fuente. En la practica, un modelo de 4B cuantizado puede ejecutarse en RTX 3060/4060 con 8 GB o superiores; para x-f16 conviene una GPU con mas de 10 GB.
- Compatibilidad con GPU de consumo: probable en tarjetas con 8 GB o mas para cuantizaciones de 4-5 bits; no confirmado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y otros motores compatibles con GGUF. vLLM y TGI pueden soportar GGUF, pero la fuente no lo confirma.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mradermacher/MostasharQ-Gemma3-4B-Egyptian-Law-GGUF | 4B segun nombre (no verificado) | no disponible | no disponible | Hugging Face (GGUF) |
| theg4br/MostasharQ-Gemma3-4B-Egyptian-Law (modelo base) | 4B segun nombre (no verificado) | no disponible | no disponible | Hugging Face |
| Gemma 3 4B (modelo base original) | 4B | no disponible en esta ficha | Gemma Terms of Use (segun nombre, no verificado) | Hugging Face, Kaggle |

No se dispone de datos de benchmarks ni de otros modelos concretos de derecho egipcio para comparar en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no declara licencia del modelo base ni del repositorio GGUF: antes de cualquier uso comercial es imprescindible verificar la licencia de `theg4br/MostasharQ-Gemma3-4B-Egyptian-Law` y, por extension, las restricciones de Gemma 3 si aplica.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de calidad; un ajuste especifico en derecho egipcio puede presentar alucinaciones en normativa, fechas o articulos de ley.
- La longitud de contexto no esta documentada; asumir la de Gemma 3 4B sin verificar puede provocar errores en documentos legales largos.
- Los idiomas soportados no estan declarados: no se puede garantizar buen rendimiento fuera del arabe egipcio o el ingles.
- Al tratarse de cuantizaciones, las versiones de baja precision (Q2_K, Q3_K_S) pueden degradar significativamente la calidad de las respuestas legales.
- El recuento de descargas y likes es cero en el momento de consulta: el modelo carece de validacion comunitaria publica.

## Enlaces

- Hugging Face (repositorio GGUF): https://huggingface.co/mradermacher/MostasharQ-Gemma3-4B-Egyptian-Law-GGUF
- Modelo base referenciado en la model card: https://huggingface.co/theg4br/MostasharQ-Gemma3-4B-Egyptian-Law
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
