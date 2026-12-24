# mradermacher/orca_mini_phi-4-GGUF

## Resumen

Orca Mini Phi-4 es un modelo de lenguaje conversacional en inglés obtenido mediante ajuste fino del modelo Phi-4 de 14.659.507.200 parámetros sobre los datasets Orca Mini (v1 y v8 en formato ShareGPT). El desarrollo del modelo base corresponde a pankajmathur, mientras que esta ficha describe la versión cuantizada en formato GGUF publicada por mradermacher, pensada para ejecución local en hardware de consumo mediante llama.cpp, Ollama y herramientas compatibles.

La relevancia de esta publicación reside en que permite ejecutar un modelo de unos 14,7 mil millones de parámetros en GPUs de gama de consumo o incluso en CPU, gracias a cuantizaciones que van desde 5,7 GB (Q2_K) hasta 15,7 GB (Q8_0). El modelo está orientado a tareas conversacionales y de razonamiento general, con licencia MIT que facilita su uso comercial y su integración en productos.

Los metadatos disponibles no indican la longitud de contexto, la arquitectura interna ni los idiomas soportados más allá del inglés declarado; estos datos se mantienen como «no disponible» en lugar de inferirse del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 14.659.507.200 |
| Parámetros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas); existe además un repositorio de cuantizaciones con imatrix en mradermacher/orca_mini_phi-4-i1-GGUF |
| Idiomas soportados | en (inglés) |
| Licencia | mit |
| Formato de pesos | GGUF (repositorio orientado a llama.cpp); el modelo base pankajmathur/orca_mini_phi-4 se distribuye en formato Hugging Face para transformers |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo: solo se indica que es un ajuste fino del modelo pankajmathur/orca_mini_phi-4, de 14.659.507.200 parámetros, y que la versión publicada aquí es una conversión a GGUF con cuantizaciones estáticas (convert_type: hf en los metadatos de la model card). No se especifican número de capas, dimensión de atención, tipo de transformer ni mecanismos concretos como atención lineal o decodificación especulativa.

En cuanto al entrenamiento, los metadatos declaran dos datasets: pankajmathur/orca_mini_v1_dataset y pankajmathur/orca_mini_v8_sharegpt_format. No se indica el número de tokens de entrenamiento, la composición del dataset, si se aplicó RLHF o DPO, ni el método específico de ajuste (por ejemplo, SFT). Tampoco hay información sobre innovaciones técnicas como etiquetas think o modos de razonamiento explícito.

## Capacidades

- Generación de texto conversacional en inglés, con formato de diálogo multi-turno según los formatos ShareGPT de los datasets de entrenamiento.
- Orientación a instrucciones y preguntas de propósito general (el modelo base es un ajuste de Phi-4 sobre datos Orca).
- No se declara soporte de tool calling ni function calling en la información disponible.
- No se declara soporte de agentes ni de razonamiento en varios pasos más allá de lo que permite el ajuste por instrucciones.
- Capacidades multilingües limitadas al inglés según los metadatos (solo se declara el código de idioma «en»).
- No se declaran capacidades especiales como visión, audio, modo thinking o etiquetas think.

## Casos de uso

- Asistente de chat local en estaciones de trabajo sin GPU dedicada: con la cuantización Q4_K_M (9,0 GB) o Q2_K (5,7 GB) puede ejecutarse con llama.cpp u Ollama en CPU y GPU de gama media para prototipado de asistentes conversacionales en inglés.
- Generación de respuestas a instrucciones en aplicaciones de escritorio: al distribuirse como GGUF y con licencia MIT, permite integrar un asistente embebido en herramientas locales sin depender de servicios en la nube.
- Estudio e investigación de ajustes Orca sobre Phi-4: el repositorio ofrece 11 variantes de cuantización estática para comparar degradación de calidad entre Q2_K y Q8_0 en tareas conversacionales.
- Procesamiento por lotes de textos en inglés en entornos con recursos limitados: la disponibilidad de cuantizaciones de 6 a 12 GB permite elegir el compromiso entre tamaño y calidad en servidores pequeños o contenedores.
- Evaluación comparativa de cuantizaciones GGUF: la model card enlaza gráficas de perplejidad por tipo de cuantización (ikawrakow) y análisis de Artefact2, útiles para decidir qué cuantización desplegar en producción.
- Base para ajuste fino posterior de modelos locales en inglés: al partir de un modelo conversacional ya ajustado y bajo licencia permisiva, sirve como punto de partida para experimentos de especialización en dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización (tamaño de archivo, más overhead de contexto y KV cache): Q2_K, 5,7 GB; Q3_K_S, 6,6 GB; Q3_K_M, 7,3 GB; Q3_K_L, 7,9 GB; IQ4_XS, 8,2 GB; Q4_K_S, 8,5 GB; Q4_K_M, 9,0 GB; Q5_K_S, 10,3 GB; Q5_K_M, 10,5 GB; Q6_K, 12,1 GB; Q8_0, 15,7 GB.
- GPU recomendadas: cualquiera con 8 GB o más puede utilizar cuantizaciones Q3/Q4 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070), y con 16 GB o más (RTX 4080, RTX 4090) se pueden usar Q5_K_M, Q6_K o Q8_0 con margen para contexto. No hay datos específicos de benchmarks en A100 o H100, pero por tamaño serían adecuadas.
- Compatibilidad con GPU de consumo: sí, el formato GGUF y las cuantizaciones Q2_K a Q4_K_M permiten ejecutarlo en tarjetas de consumo de 6 a 12 GB; con 24 GB se puede desplegar Q8_0 sin problemas.
- Opciones de despliegue: llama.cpp, Ollama (vía importación de GGUF), LM Studio y cualquier runtime GGUF compatible. El modelo base en formato Hugging Face puede cargarse con transformers; el repositorio GGUF no está pensado para servidores basados en safetensors como vLLM o TGI salvo conversión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/orca_mini_phi-4-GGUF | 14.659.507.200 | no disponible | MIT | GGUF | Ficha actual; 11 cuantizaciones estáticas + variantes imatrix |
| pankajmathur/orca_mini_phi-4 | 14.659.507.200 | no disponible | no disponible | formato HF | Modelo base del repositorio GGUF |
| Phi-4 (Microsoft) | ~14,7 mil millones | no disponible en esta información | MIT (según el modelo base) | safetensors, GGUF | Modelo original que da origen a la cadena de ajustes; no comparado en benchmarks aquí |
| Modelos GGUF de ~14B en la colección de mradermacher | ~14B | variable | MIT u otras | GGUF | Alternativas disponibles en el mismo perfil de autor, sin datos concretos de comparación |

La información disponible no incluye resultados de benchmarks ni comparativas cerradas con modelos de la misma categoría, por lo que la comparación se limita a parámetros, licencia y formato de disponibilidad.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está verificado y podría ser bajo.
- No hay datos publicados de benchmarks, por lo que la calidad real en tareas de razonamiento, código o matemáticas no está cuantificada.
- Los metadatos no indican la longitud de contexto; conviene verificar el modelo base antes de desplegarlo en casos que necesiten ventanas largas.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base (pankajmathur/orca_mini_phi-4) y de origen (Phi-4) para asegurar que no existen restricciones adicionales hereditarias.
- Riesgo de alucinación: cualquier modelo de esta escala puede generar contenido incorrecto; al no haber datos de evaluación no se puede dimensionar la tasa de error.
- Las cuantizaciones de menor tamaño (Q2_K, Q3_K_M marcada como «lower quality») degradan la calidad de forma significativa; para producción se recomienda al menos Q4_K_M o superior, o las variantes imatrix.
- Los repositorios GGUF no se cargan directamente en frameworks que esperan safetensors; evitar desplegar con vLLM/TGI sin conversión previa.
- Sesgos conocidos: no disponible; no se documenta la composición del dataset ni posibles sesgos derivados de los datos Orca.

## Enlaces

- [Repositorio Hugging Face de esta ficha](https://huggingface.co/mradermacher/orca_mini_phi-4-GGUF)
- [Modelo base pankajmathur/orca_mini_phi-4](https://huggingface.co/pankajmathur/orca_mini_phi-4)
- [Cuantizaciones con imatrix](https://huggingface.co/mradermacher/orca_mini_phi-4-i1-GGUF)
- [Lista de descargas y vista general](https://hf.tst.eu/model#orca_mini_phi-4-GGUF)
- [Dataset pankajmathur/orca_mini_v1_dataset](https://huggingface.co/datasets/pankajmathur/orca_mini_v1_dataset)
- [Dataset pankajmathur/orca_mini_v8_sharegpt_format](https://huggingface.co/datasets/pankajmathur/orca_mini_v8_sharegpt_format)
- [README de referencia de TheBloke para uso de GGUF](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
- [Peticiones de cuantización de mradermacher](https://huggingface.co/mradermacher/model_requests)
- [Análisis de cuantizaciones de Artefact2](https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9)
