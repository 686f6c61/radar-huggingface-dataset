# canbingol/Qwen3.5-0.8B-tr-qa-pairs1k-tokenizer

## Resumen

`canbingol/Qwen3.5-0.8B-tr-qa-pairs1k-tokenizer` es un tokenizer derivado del tokenizer oficial de Qwen/Qwen3.5-0.8B, publicado por el usuario canbingol. No es un modelo de lenguaje completo: es un artefacto de tokenizacion que amplia el vocabulario original con 1000 tokens adicionales obtenidos mediante mineria de candidatos sobre un corpus de pares pregunta-respuesta en turco (estrategia "pairs+words" con `merge_append`). El objetivo es reducir el numero de tokens necesarios para representar texto turco en tareas de QA, mejorando la eficiencia de entrenamiento e inferencia.

La relevancia practica es acotada pero concreta: el turco es un idioma aglutinante y morfologicamente rico, y los tokenizers entrenados predominantemente en ingles y chino lo fragmentan de forma ineficiente. El autor reporta una reduccion del 16,47 % en tokens por cada 1000 caracteres sobre el corpus de QA turco, manteniendo sin cambios el rendimiento sobre `wiki_en`. Esto lo convierte en un componente util para quien vaya a hacer fine-tuning o SFT del modelo base Qwen3.5-0.8B en turco y quiera recortar coste de contexto y de computo.

El repositorio tiene un tamano de 0.0 GB, cero descargas y cero likes en el momento de la consulta, y fue creado el 12 de diciembre de 2026. Se distribuye bajo licencia Apache 2.0, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer (BPE sobre vocabulario de Qwen3.5-0.8B, con 1000 tokens anadidos) |
| Parametros totales | no disponible (el artefacto es un tokenizer, no un modelo de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-0.8B, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (no aplica a un tokenizer) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ficheros de tokenizer de Hugging Face (`tokenizer.json`, `vocab`, `merges`, `tokenizer_config.json`; requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El artefacto es un tokenizer construido sobre el vocabulario del tokenizer de Qwen/Qwen3.5-0.8B. El autor aplica mineria de candidatos sobre un corpus de QA en turco combinando dos fuentes ("both": pares y palabras), con los parametros `min_gain=2` y `max_en_regression=0`, y fusiona los nuevos tokens mediante la operacion `merge_append`. El resultado es un vocabulario extendido en 1000 entradas respecto al original. No se especifica el tamano del corpus de QA empleado, el numero de documentos ni el proceso de validacion mas alla de las metricas reportadas.

Las metricas del bucle de optimizacion que reporta el autor son las siguientes: sobre el corpus `qa`, se pasa de 311,9 a 260,6 tokens por cada 1000 caracteres (reduccion del 16,47 %); sobre `wiki_en`, se mantiene en 159,6 tokens por 1000 caracteres (0,00 % de variacion). Se reportan aproximadamente 51 tokens muertos de cada 1000 en la configuracion final. La restriccion `max_en_regression=0` indica que el proceso rechaza candidatos que degraden la tokenizacion en ingles, lo que explica la ausencia de regresion en `wiki_en`. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, ya que no aplica a un tokenizer.

## Capacidades

- Tokenizacion de texto turco e ingles con un vocabulario ampliado en 1000 tokens respecto al tokenizer original de Qwen3.5-0.8B.
- Reduccion medida del 16,47 % en tokens por 1000 caracteres sobre corpus de QA en turco.
- Preservacion del comportamiento del tokenizer base en ingles (0,00 % de variacion sobre `wiki_en`).
- Compatibilidad con el pipeline de `transformers` mediante `AutoTokenizer` y `trust_remote_code=True`.
- Preparado para flujos de FVT/SFT sobre el modelo base Qwen/Qwen3.5-0.8B, previo `resize` de la matriz de embeddings y warmup de los nuevos IDs.
- No incluye capacidades de generacion, razonamiento, codigo, vision, tool calling ni agentes: es exclusivamente un componente de tokenizacion.

## Casos de uso

- Fine-tuning en turco sobre Qwen3.5-0.8B: sustituir el tokenizer base por este artefacto antes del SFT reduce la longitud de las secuencias turcas en torno a un 16 %, lo que permite aumentar el tamano de batch efectivo o reducir el coste de computo por epoch con el mismo presupuesto de VRAM.
- Sistemas de QA extractivo y generativo en turco: al comprimir la representacion del texto de entrada, se libera ventana de contexto para incluir mas documentos de recuperacion en pipelines RAG orientados a turco.
- Ajuste de la matriz de embeddings: tras cargar el tokenizer, se debe redimensionar la capa de embeddings del modelo base y ejecutar un warmup de los 1000 IDs nuevos para que el modelo aprenda representaciones utiles antes del entrenamiento principal.
- Evaluacion de eficiencia de tokenizacion: el artefacto sirve como referencia para medir el impacto de la expansion de vocabulario sobre corpus turcos concretos, comparando tokens por 1000 caracteres frente al tokenizer original.
- Procesamiento de corpus bilingues turco-ingles: al no degradar `wiki_en`, puede emplearse en pipelines que mezclan documentos en ambos idiomas sin penalizar la rama inglesa.
- Investigacion sobre morfologia aglutinante: permite experimentar con la ganancia marginal de anadir tokens especificos de sufijos y palabras turcas frente a un vocabulario generico, con una metrica de referencia ya publicada por el autor.

## Benchmarks y rendimiento

| Corpus | Base (tok/1k) | Best (tok/1k) | Variacion |
|---|---|---|---|
| qa (turco) | 311,9 | 260,6 | -16,47 % |
| wiki_en | 159,6 | 159,6 | 0,00 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas reportadas son de eficiencia de tokenizacion.

## Requisitos de hardware

- Al ser un tokenizer, no requiere VRAM para su uso aislado; el consumo es de CPU y memoria RAM, del orden de megabytes.
- El coste real de hardware aparece al integrarlo con el modelo base Qwen3.5-0.8B para fine-tuning o inferencia; no se especifican requisitos en la informacion disponible.
- GPU recomendadas para el entrenamiento asociado: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo para inferencia del modelo base de 0,8B en cuantizaciones de 4 y 8 bits, si bien no se aportan cifras concretas.
- Opciones de despliegue: compatible con `transformers` mediante `AutoTokenizer`; no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Tokenizer | Base | Tokens anadidos | Idiomas | Licencia | Descargas |
|---|---|---|---|---|---|
| canbingol/Qwen3.5-0.8B-tr-qa-pairs1k-tokenizer | Qwen3.5-0.8B | 1000 | tr, en | Apache 2.0 | 0 |
| Tokenizer original de Qwen/Qwen3.5-0.8B | - | 0 | multilingue (no detallado) | Apache 2.0 | no disponible |

No se dispone de informacion sobre otros tokenizers turcos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un tokenizer, no un modelo de lenguaje: no genera texto ni resuelve tareas por si mismo.
- El corpus de QA turco empleado para la mineria no esta documentado en tamano, dominio ni procedencia, lo que impide evaluar su representatividad.
- Se reportan aproximadamente 51 tokens muertos de cada 1000, es decir, entradas del vocabulario que no se activan en la practica; conviene revisarlas antes de un entrenamiento serio.
- La ganancia del 16,47 % esta medida sobre el propio corpus de QA usado en la optimizacion, por lo que puede no trasladarse a otros dominios del turco (legal, medico, tecnico).
- Requiere `trust_remote_code=True` en la carga, lo que implica ejecutar codigo del autor; debe auditarse antes de usarlo en produccion.
- Al anadir tokens nuevos, la matriz de embeddings del modelo base debe redimensionarse y someterse a warmup; omitir este paso degrada el rendimiento del fine-tuning.
- No hay evidencia de validacion externa, descargas ni adopcion por terceros; el artefacto es experimental.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece ninguna garantia sobre calidad o idoneidad.

## Enlaces

- Hugging Face: https://huggingface.co/canbingol/Qwen3.5-0.8B-tr-qa-pairs1k-tokenizer
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
