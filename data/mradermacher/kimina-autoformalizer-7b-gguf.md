# mradermacher/Kimina-Autoformalizer-7B-GGUF

## Resumen

Kimina-Autoformalizer-7B es un modelo de lenguaje de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) especializado en la autoformalización de enunciados matemáticos en lenguaje natural a código formal verificable, desarrollado originalmente por el equipo de Project Numina. Esta ficha corresponde a la versión cuantizada en formato GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo se distribuye bajo licencia Apache 2.0 y está etiquetado para uso conversacional en inglés. Su relevancia radica en que la autoformalización es una tarea clave para conectar el razonamiento matemático en lenguaje natural con asistentes de demostración formal como Lean, lo que permite verificar automáticamente demostraciones generadas por IA.

La versión GGUF ofrece 12 niveles de cuantización distintos, desde Q2_K (3,1 GB) hasta f16 (15,3 GB), lo que facilita su despliegue en un rango amplio de GPUs, desde tarjetas de gama media con 6-8 GB de VRAM hasta estaciones de trabajo con 24 GB o más.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica variante en la información disponible) |
| Parámetros totales | 7.615.616.512 (aproximadamente 7,6 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado a partir de safetensors del modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base project-numina/Kimina-Autoformalizer-7B más allá de que se trata de un transformer de aproximadamente 7,6 mil millones de parámetros. No se especifican datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

La versión publicada por mradermacher es una cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf) del modelo original en formato Hugging Face, convertida a GGUF para su uso con llama.cpp y ecosistemas compatibles. No se han publicado cuantizaciones ponderadas o con imatrix en el momento de la consulta.

## Capacidades

- Generación de texto en inglés con orientación conversacional (etiqueta "chat").
- Autoformalización de enunciados matemáticos: traducción de problemas en lenguaje natural a representaciones formales verificables.
- Razonamiento matemático orientado a la formalización.
- Uso conversacional multi-turno (etiqueta "conversational").
- Compatible con endpoints de inferencia estándar (etiqueta "endpoints_compatible").
- No se dispone de información sobre soporte de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Autoformalización de problemas matemáticos para Lean: el modelo convierte enunciados en lenguaje natural a declaraciones formales en Lean, lo que permite verificar demostraciones generadas por otros sistemas de IA o por humanos.
- Construcción de datasets de entrenamiento formal: se puede usar para generar pares (enunciado informal, formalización) que alimenten modelos de demostración automática.
- Asistencia en investigación matemática: investigadores pueden introducir conjeturas o teoremas en lenguaje natural y obtener una formalización inicial que luego refinan manualmente.
- Integración en pipelines de verificación: el modelo puede formar parte de un flujo donde un LLM general propone una demostración y Kimina-Autoformalizer produce la declaración formal para que un verificador como Lean la compruebe.
- Educación matemática asistida: generación de formalizaciones de ejercicios para plataformas de aprendizaje que enseñan lógica y demostración formal.
- Evaluación de sistemas de razonamiento: como componente de benchmarks que miden la capacidad de traducir problemas matemáticos a formato verificable.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones GGUF, puede ejecutarse en equipos con GPU de consumo para experimentación sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: desde aproximadamente 3,1 GB (Q2_K) hasta 15,3 GB (f16), pasando por 4,8 GB (Q4_K_M, recomendada) y 8,2 GB (Q8_0).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100. Para cuantizaciones Q4_K_M o Q5_K_M basta una GPU de 8 GB; para Q8_0 o f16 se recomienda 12-16 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB para cuantizaciones Q2_K a Q4_K_M, y en tarjetas de 12-24 GB para cuantizaciones superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; también es posible usar el modelo base en formato Hugging Face con transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kimina-Autoformalizer-7B (GGUF) | 7,6 B | No disponible | Apache 2.0 | GGUF | Especializado en autoformalización matemática |
| project-numina/Kimina-Autoformalizer-7B | 7,6 B | No disponible | Apache 2.0 | Safetensors (HF) | Modelo base sin cuantizar |
| Otros modelos de autoformalización | No disponible | No disponible | No disponible | No disponible | No se dispone de información sobre alternativas comparables en la documentación proporcionada |

No se dispone de información suficiente para establecer una comparativa detallada con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- El modelo está etiquetado únicamente para inglés; su rendimiento en otros idiomas, incluido el castellano, no está documentado y probablemente sea inferior.
- La longitud de contexto no está especificada, lo que dificulta planificar su uso en tareas con entradas largas.
- No se han publicado benchmarks que permitan evaluar su precisión en autoformalización frente a alternativas.
- Riesgo de alucinación inherente a los modelos de lenguaje: las formalizaciones generadas pueden ser sintácticamente válidas pero semánticamente incorrectas, por lo que se recomienda validación con un verificador formal.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), el modelo base y los datos de entrenamiento originales pueden tener condiciones adicionales no reflejadas en esta ficha.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K) degradan la calidad; se recomienda Q4_K_M o superior para uso en producción.
- No hay cuantizaciones ponderadas o con imatrix disponibles en el momento de la consulta, lo que puede afectar la calidad relativa de las cuantizaciones pequeñas.
- El repositorio ocupa 68,1 GB en total debido a la inclusión de todas las cuantizaciones; descargar solo el archivo deseado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Kimina-Autoformalizer-7B-GGUF
- Modelo base: https://huggingface.co/project-numina/Kimina-Autoformalizer-7B
- Página de descargas del cuantizador: https://hf.tst.eu/model#Kimina-Autoformalizer-7B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
