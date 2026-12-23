# Lucasgitguy-co/Ultimate-OCR-4-Autocorrect

## Resumen

Ultimate-OCR-4-Autocorrect es un modelo de vision-lenguaje especializado en OCR de escritura manuscrita que, en una sola pasada, transcribe la imagen y devuelve el texto con la ortografia, la gramatica y la puntuacion corregidas, ademas de suavizar frases torpes. Lo desarrolla el usuario Lucasgitguy-co como ajuste fino de su propio modelo Ultimate-OCR-4, y mantiene exactamente el mismo prompt y flujo de uso que el modelo base, por lo que los scripts existentes funcionan sin cambios.

Se construye sobre una arquitectura Qwen3.5 (etiqueta `qwen3_5` en el Hub) con unos 853 millones de parametros totales y un repositorio de 1,7 GB en formato safetensors. El ajuste se realizo con LoRA de rango 16 sobre las capas de lenguaje, fusionada posteriormente en los pesos, usando 4.850 ejemplos en una sola pasada. Su relevancia actual radica en que elimina la necesidad de encadenar un OCR y un modelo de correccion posterior: el propio modelo corrige mientras lee, con mejor chrF y menos errores en numeros que esa cascada.

La licencia es Apache 2.0 y el modelo esta orientado a bloques de pocas lineas o parrafos de notas manuscritas en ingles, no a paginas completas ni a transcripcion literal (para eso se recomienda el modelo base Ultimate-OCR-4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer multimodal image-text-to-text) con LoRA rango 16 fusionada en las capas de lenguaje |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; existen repositorios GGUF, MLX y OpenVINO |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); variantes GGUF, MLX y OpenVINO en repositorios separados |

## Arquitectura y entrenamiento

El modelo parte de Ultimate-OCR-4, que a su vez se basa en Qwen3.5, y aplica un ajuste fino supervisado con LoRA de rango 16 sobre las capas de lenguaje, fusionada en los pesos finales. El entrenamiento se ejecuto en una unica GPU Modal A10G con 4.850 ejemplos en una sola pasada. Los datos combinan 1.329 bloques GNHK de 2 a 4 lineas manuscritas consecutivas (vistos dos veces cada uno), 980 parrafos manuscritos de IAM y 1.212 campos de formulario FUNSD con sus etiquetas intactas (una cuarta parte de la mezcla, para preservar fechas, codigos y nombres de campo).

Los objetivos de entrenamiento son versiones corregidas de las transcripciones humanas generadas por Qwen3.5-9B en modo greedy con un prompt fijo: corregir ortografia, gramatica y puntuacion, reformular frases rotas manteniendo significado, orden de frases, nombres, numeros, fechas y codigos, y conservar elementos de lista y encabezados en lineas propias. Se aplicaron filtros de calidad: una reescritura se rechazaba si cambiaba algun numero, si desaparecia una palabra capitalizada en mitad de linea o si su longitud salia del rango 60-150% del original. De 2.659 textos, 2.461 conservaron la reescritura completa, 34 solo la pasada ortografica y 164 quedaron sin cambios. Qwen3.5-9B solo genero los objetivos; ninguno de sus pesos esta incluido en el modelo.

## Capacidades

- OCR de escritura manuscrita en ingles sobre bloques de 2 a 4 lineas o parrafos.
- Correccion ortografica, gramatica y de puntuacion en la misma pasada que la transcripcion.
- Reformulacion de frases torpes o rotas preservando el significado y el orden de las frases.
- Preservacion de nombres, numeros, fechas y codigos; preservacion de etiquetas de campos de formulario.
- Mantenimiento de listas y encabezados en lineas separadas.
- Procesamiento de campos de formulario impresos (FUNSD) sin alterar el texto.
- Compatibilidad con el mismo prompt y scripts que Ultimate-OCR-4.
- No dispone de tool calling, modo de razonamiento explicito ni capacidades de audio segun la informacion disponible.

## Casos de uso

- Digitalizacion de notas de reunion manuscritas: el modelo lee un bloque de 2 a 4 lineas y devuelve el texto ya corregido, evitando una segunda pasada de correccion y reduciendo el coste de pipeline en flujos de actas.
- Procesamiento de formularios y registros: al haberse entrenado con 1.212 campos FUNSD, conserva fechas, codigos y nombres de campo tal como aparecen, lo que lo hace adecuado para extraer datos estructurados de formularios escaneados.
- Archivado de cuadernos y diarios: para parrafos manuscritos de IAM, el modelo alcanza un chrF de 92,1 frente a la referencia corregida, lo que lo hace util en proyectos de preservacion documental en ingles.
- Generacion de subtitulos o transcripciones limpias a partir de fotos de pizarras y notas: la correccion integrada reduce el trabajo manual de revision posterior.
- Integracion en aplicaciones moviles o de escritorio mediante los repositorios GGUF, MLX y OpenVINO, que permiten ejecucion local en CPU, Apple Silicon o dispositivos Intel sin depender de la nube.
- Evaluacion comparativa de pipelines OCR: el modelo sirve como referencia de linea base frente a cascadas OCR + LLM, ya que la model card publica `evaluation.json`, `predictions.json` y `references.json` para reproducir la comparacion.
- Preprocesado para motores de busqueda o RAG sobre documentos manuscritos: al devolver texto corregido y con puntuacion, mejora la calidad de indexacion respecto a una transcripcion literal.

## Benchmarks y rendimiento

Conjunto de prueba: 200 bloques de las paginas de test de GNHK y 150 parrafos de IAM que contienen lineas del split de test de IAM (escritores no vistos en entrenamiento). La referencia es la version corregida por Qwen3.5-9B de la transcripcion humana. chrF es una medida de coincidencia de n-gramas de caracteres de 0 a 100, mayor es mejor.

| Sistema | chrF vs referencia corregida | chrF vs transcripcion original | Desajuste de numeros |
|---|---:|---:|---:|
| Ultimate-OCR-4, sin correccion | 85,6 | 87,7 | 9,1% |
| Cascada: Ultimate-OCR-4 + Qwen3.5-9B | 88,6 | 84,0 | 9,1% |
| Ultimate-OCR-4-Autocorrect | 90,5 | 88,6 | 7,4% |

| Subconjunto | Sin correccion | Cascada | Autocorrect |
|---|---:|---:|---:|
| Bloques GNHK (200), chrF vs referencia corregida | 80,3 | 84,6 | 85,5 |
| Parrafos IAM (150), chrF vs referencia corregida | 87,3 | 89,9 | 92,1 |

En campos de formulario impresos (200 campos FUNSD) el modelo obtiene un CER del 3,34% frente al 3,49% de Ultimate-OCR-4. La model card advierte de que la cascada corrige mas errores ortograficos individuales (86% de las palabras cambiadas por Qwen3.5-9B frente al 62% de Autocorrect), pero Autocorrect queda mas cerca de las referencias porque lee mejor y altera menos lo que ya era correcto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 853 millones de parametros en precision completa (fp16/bf16) se situa en torno a 1,7 GB de pesos mas el coste de la torre de vision y las activaciones, aunque la model card no publica cifras.
- GPU recomendadas: el entrenamiento se realizo en una Modal A10G; no se especifican GPU recomendadas para inferencia.
- Cabe en GPU de consumo: si, por el tamano del modelo (sub-1B), aunque no hay confirmacion en la model card.
- Opciones de despliegue: transformers (flujo principal con `mirage_ocr.py`), GGUF, MLX y OpenVINO mediante los repositorios publicados; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.
- Dependencias indicadas: `torch==2.14.0`, `torchvision==0.29.0`, `transformers==5.25.0` y `pillow`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ultimate-OCR-4-Autocorrect | 852.985.920 | no disponible | OCR manuscrito + autocorreccion en una pasada | Apache 2.0 | Hugging Face, GGUF, MLX, OpenVINO |
| Ultimate-OCR-4 | no disponible | no disponible | OCR manuscrito literal | Apache 2.0 | Hugging Face |
| Qwen3.5-9B | 9B (aproximado por el nombre) | no disponible | LLM general usado como generador de objetivos y en la cascada | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos OCR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay indicacion de capacidades multilingues.
- Puede misleer escritura dificil y convertir un error de lectura en una palabra incorrecta con apariencia segura: la model card cita "Took part in the show and told" en lugar de "Took part in show and tell" y "1/17" en lugar de "11/17".
- Las referencias de evaluacion las genero Qwen3.5-9B, que favorece su propio estilo de redaccion, por lo que las metricas miden parcialmente la cercania al estilo de Qwen; conviene comparar tambien con la transcripcion original (tercera columna de la tabla).
- La cascada corrige mas errores ortograficos individuales que este modelo (86% frente a 62% de las palabras cambiadas).
- Esta pensado para bloques de pocas lineas o parrafos; no se recomienda para paginas completas ni para transcripcion literal (para eso existe Ultimate-OCR-4).
- El conjunto de datos IAM es solo para investigacion no comercial y no se redistribuye; los datos de entrenamiento derivados de IAM pueden arrastrar esa restriccion en contextos comerciales, aunque la licencia del modelo es Apache 2.0.
- La model card no documenta sesgos especificos, longitud de contexto ni cuantizaciones disponibles.
- El modelo tiene 59 descargas y 0 likes en el Hub, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect
- Modelo base Ultimate-OCR-4: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-GGUF
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-MLX
- Variante OpenVINO: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-OpenVINO
- Qwen3.5-9B (generador de objetivos): https://huggingface.co/Qwen/Qwen3.5-9B
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/ultimate-ocr-v4
- Dataset GNHK page-level: https://huggingface.co/datasets/radhakrishnadeshpande/gnhk-pagelevel
- Dataset IAM paragraph: https://huggingface.co/datasets/vklinhhh/iam_paragraph
- Dataset FUNSD: https://huggingface.co/datasets/nielsr/funsd
