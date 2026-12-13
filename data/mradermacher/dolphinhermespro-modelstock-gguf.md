# mradermacher/DolphinHermesPro-ModelStock-GGUF

## Resumen

DolphinHermesPro-ModelStock-GGUF es la versión cuantizada en formato GGUF del modelo DolphinHermesPro-ModelStock, un merge de modelos creado por Kquant03 mediante mergekit (concretamente lazymergekit). El trabajo de cuantización lo ha realizado mradermacher, un conocido publicador de cuantizaciones GGUF en Hugging Face. El modelo resultante tiene 7.241.732.096 parámetros (aproximadamente 7,2 mil millones), lo que lo sitúa en la categoría de modelos de tamano medio optimizados para inferencia local.

El modelo original es un merge que combina, a tenor del nombre, linajes de tipo Dolphin (fine-tunes orientados a instrucciones y conversación sin censura) y Hermes (modelos ajustados para seguir instrucciones y soportar formato de chat). Al ser un merge, no se ha entrenado desde cero, sino que se han fusionado los pesos de modelos existentes para combinar capacidades. La licencia Apache 2.0 facilita su uso comercial.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de 7B en hardware de consumo mediante llama.cpp u Ollama, con cuantizaciones que van desde 2,8 GB (Q2_K) hasta 14,6 GB (f16). No obstante, la información publicada es muy escasa: no hay benchmarks, no se detalla la composición exacta del merge ni la longitud de contexto, por lo que muchas especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (merge de modelos, sin arquitectura propia documentada) |
| Parametros totales | 7.241.732.096 (aproximadamente 7,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también existe el modelo base en safetensors) |

## Arquitectura y entrenamiento

El modelo es un merge creado con mergekit y la variante lazymergekit, según las etiquetas de la model card. Esto implica que los pesos se han combinado mediante una técnica de fusión (probablemente SLERP, TIES o DARE, aunque no se especifica) a partir de modelos preexistentes. No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que el merge no entrena desde cero sino que hereda las características de los modelos fuente.

La model card del repositorio cuantizado no detalla la arquitectura interna más allá de la etiqueta "transformers". El recuento de parámetros (7,2B) sugiere una arquitectura tipo Llama o Mistral de 7B, pero no se confirma. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La cuantización la ha realizado mradermacher con su pipeline habitual (quantize_version 2, output_tensor_quantised 1, convert_type hf), e incluye tanto cuantizaciones estáticas como una variante con imatrix en un repositorio separado.

## Capacidades

- Generación de texto en inglés: el modelo está etiquetado únicamente para el idioma inglés.
- Conversación multi-turno: por su linaje Dolphin/Hermes, está orientado a seguir instrucciones y mantener diálogos.
- Razonamiento y respuesta a instrucciones: capacidades heredadas de los modelos fusionados, aunque no hay evaluación publicada.
- No se documenta soporte explícito de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles (solo inglés declarado).

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse en un portátil con GPU de consumo usando la cuantización Q4_K_M (4,5 GB), lo que permite desplegar un chatbot privado sin conexión a servicios en la nube.
- Prototipado rápido de aplicaciones de chat: gracias a su tamano de 7B y a las cuantizaciones ligeras (Q2_K de 2,8 GB), se puede integrar en entornos de desarrollo con recursos limitados para validar flujos conversacionales.
- Generación de texto creativo y redacción en inglés: su orientación a instrucciones y su origen en fine-tunes de tipo Dolphin lo hacen adecuado para tareas de escritura asistida, aunque sin garantías de calidad medida.
- Experimentación con merges de modelos: investigadores interesados en evaluar el efecto de fusiones pueden usar esta versión GGUF para comparar el comportamiento del merge frente a los modelos originales sin necesidad de convertir pesos.
- Inferencia en CPU: al estar en formato GGUF, puede ejecutarse con llama.cpp en CPU, lo que permite desplegarlo en servidores sin GPU para tareas de baja concurrencia.
- Educación y divulgación: sirve como ejemplo práctico de pipeline de cuantización (merge, conversión a GGUF, cuantización estática e imatrix) para quienes aprenden sobre el ecosistema de modelos abiertos.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantización, lo que permite medir el impacto de la compresión en la perplejidad y la calidad de salida en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3 GB (Q2_K) y 8 GB (Q8_0) aproximadamente, según la cuantización; la versión f16 requiere unos 15 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para las cuantizaciones altas; A100 o H100 no son necesarias para un modelo de 7B.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más para cuantizaciones Q4 y Q5; las cuantizaciones Q8_0 y f16 requieren 8-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; también se puede usar transformers con el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DolphinHermesPro-ModelStock-GGUF | 7,2B | no disponible | Apache 2.0 | GGUF | Merge sin benchmarks publicados |
| Mistral-7B-Instruct (referencia) | 7,2B | 32k (v0.2) | Apache 2.0 | safetensors, GGUF | Modelo base ampliamente evaluado |
| Llama-3.1-8B-Instruct (referencia) | 8B | 128k | Llama 3.1 Community | safetensors, GGUF | Requiere aceptar licencia |
| Qwen2.5-7B-Instruct (referencia) | 7,6B | 128k | Apache 2.0 | safetensors, GGUF | Multilingüe, con benchmarks públicos |

La comparación es aproximada: los modelos de referencia cuentan con documentación extensa y benchmarks publicados, mientras que este merge carece de evaluación formal. La ventaja principal del modelo es su licencia Apache 2.0 y la disponibilidad de cuantizaciones GGUF listas para usar; la desventaja es la ausencia de datos de rendimiento y de contexto documentado.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay métricas de MMLU, HumanEval, GSM8K ni ninguna otra, por lo que la calidad real es desconocida.
- Sesgos conocidos: al ser un merge de modelos de tipo Dolphin (orientados a contenido sin censura) y Hermes, puede heredar sesgos y una menor alineación de seguridad que modelos ajustados con RLHF más estricto.
- Riesgo de alucinación: no cuantificado; al no haber evaluación, no se puede estimar su tasa de alucinación.
- Limitación de idioma: solo se declara inglés; el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas que requieran ventanas largas sin riesgo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un merge conviene verificar las licencias de los modelos fuente originales, que no se detallan en la información disponible.
- Caveat para producción: la falta de documentación sobre el proceso de merge y de evaluación hace desaconsejable su uso en entornos productivos críticos sin una validación propia previa.
- El repositorio tiene muy pocas descargas (179) y un solo like, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/DolphinHermesPro-ModelStock-GGUF
- Modelo base: https://huggingface.co/Kquant03/DolphinHermesPro-ModelStock
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/DolphinHermesPro-ModelStock-i1-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#DolphinHermesPro-ModelStock-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
