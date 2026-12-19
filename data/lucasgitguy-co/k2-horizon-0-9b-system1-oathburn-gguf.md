# Lucasgitguy-co/K2-Horizon-0.9B-System1-oathburn-GGUF

## Resumen

K2-Horizon-0.9B-System1-oathburn-GGUF es la distribucion en formato GGUF del modelo K2-Horizon-0.9B-System1-oathburn, un modelo de lenguaje de aproximadamente 1.078 millones de parametros (en torno a 0,9B) desarrollado por el usuario Lucasgitguy-co. Se trata de un fine-tune de K2-Horizon-0.9B-System1 al que se le han eliminado los mecanismos de rechazo (refusals) mediante la herramienta Oathburn, un proceso de "abliteration" que busca que el modelo no decline peticiones por politicas de seguridad.

El modelo esta orientado a generacion de texto conversacional en ingles y se presenta como un modelo "system 1" y "no-thinking", es decir, sin modo de razonamiento explicito ni cadenas de pensamiento internas. Su relevancia practica es limitada pero concreta: es un modelo muy pequeno, con licencia Apache 2.0, que cabe en GPUs de consumo y puede ejecutarse con llama.cpp u Ollama, lo que lo hace util para experimentacion local con modelos desinhibidos y para pruebas de despliegue en entornos con recursos escasos.

La informacion publicada es escasa: no se detallan datos de entrenamiento, arquitectura interna ni resultados de benchmarks, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta. La ficha refleja esa falta de datos de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de generacion de texto; detalles internos no publicados) |
| Parametros totales | 1.078.285.824 (aprox. 0,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (0,67 GB) y Q8_0 (1,15 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (convertido desde bf16 con convert_hf_to_gguf.py, commit ad9d9e8) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base K2-Horizon-0.9B-System1: no se especifica si emplea atencion estandar o alguna variante, ni el numero de capas, cabezas o dimension del estado oculto. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF, DPO o similar. Lo unico que se indica es que el modelo es un fine-tune de K2-Horizon-0.9B-System1 y que se le aplico Oathburn para eliminar los rechazos.

El proceso de conversion a GGUF se realizo con el script convert_hf_to_gguf.py de llama.cpp (commit ad9d9e8) y la cuantizacion con llama-quantize (Homebrew llama.cpp 1.2.0), sin matriz de importancia (importance matrix). El autor verifico ambos prompts de una prueba de humo (uno normal y otro que el modelo original rechazaba) con llama-completion 1.2.0. La etiqueta "system-1" y "no-thinking" indica que el modelo no emplea modo de razonamiento explicito ni etiquetas think.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline text-generation, tag conversational).
- Modelo "system 1" sin modo de razonamiento explicito ni cadenas de pensamiento.
- Respuestas sin rechazos por politicas de seguridad tras el proceso de abliteration con Oathburn (tags abliterated, uncensored, decensored).
- Compatible con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Experimentacion local con modelos desinhibidos: el modelo cabe en GPUs de consumo con la cuantizacion Q4_K_M (0,67 GB) y se ejecuta con llama-cli u Ollama, lo que permite probar el efecto de la abliteration en un entorno controlado.
- Pruebas de despliegue en recursos escasos: al ser un modelo de ~0,9B en GGUF, sirve para validar pipelines de inferencia con llama.cpp o endpoints compatibles antes de escalar a modelos mayores.
- Generacion de texto en ingles para tareas de baja complejidad: completado de frases, respuestas cortas conversacionales o generacion de borradores donde no se requiere razonamiento profundo.
- Evaluacion comparativa de tecnicas de abliteration: util como caso de estudio para medir el impacto de Oathburn en la tasa de rechazos y en la calidad de las respuestas frente al modelo base.
- Prototipado de asistentes conversacionales sin filtros: en entornos de investigacion donde se necesita un modelo que no decline peticiones para estudiar comportamientos o construir datasets.
- Pruebas de integracion con Ollama: el modelo se puede lanzar con `ollama run hf.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-oathburn-GGUF:Q4_K_M`, lo que facilita validar flujos de trabajo locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,67 GB con Q4_K_M y 1,15 GB con Q8_0 (tamano de los ficheros GGUF); el consumo real depende del contexto y del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores. Tambien puede ejecutarse en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna de consumo.
- Opciones de despliegue: llama.cpp (llama-cli, llama-completion), Ollama (`ollama run hf.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-oathburn-GGUF:Q4_K_M`), y endpoints compatibles segun el tag endpoints_compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, se puede comparar con otros modelos de ~1B en GGUF, pero no hay datos de rendimiento para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| K2-Horizon-0.9B-System1-oathburn-GGUF | 1.078.285.824 | no disponible | apache-2.0 | GGUF | no disponible |
| Alternativas de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el proceso de abliteration puede alterar el comportamiento del modelo de formas no documentadas.
- Riesgo de alucinacion: no evaluado; al ser un modelo de ~0,9B sin datos de benchmarks, el riesgo de alucinacion es presumiblemente alto, pero no hay mediciones publicadas.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es un fine-tune con abliteration cuyas implicaciones legales o eticas no estan documentadas por el autor.
- Caveats para produccion: el repositorio registra 0 descargas y 0 likes, no hay benchmarks ni datos de entrenamiento, y la cuantizacion se hizo sin matriz de importancia; no se recomienda su uso en produccion sin una evaluacion propia. El modelo esta disenado para no rechazar peticiones, lo que implica riesgos de contenido inapropiado o danino.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-oathburn-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1
- Modelo intermedio (oathburn): https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-oathburn
- Herramienta Oathburn: https://github.com/Oathbreaker-AI/oathburn
