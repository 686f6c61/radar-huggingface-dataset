# mradermacher/Siyakat-OCR-8B-Tahrir-GGUF

## Resumen

Siyakat-OCR-8B-Tahrir-GGUF es la version cuantizada en formato GGUF del modelo multimodal alperunlu/Siyakat-OCR-8B-Tahrir, un modelo de vision-lenguaje (VLM) especializado en OCR de documentos historicos otomanos, concretamente en escritura siyakat y tahrir. Lo desarrolla el autor alperunlu y lo cuantiza mradermacher, un conocido distribuidor de cuantizaciones GGUF para la comunidad open source.

El modelo resuelve un problema muy especifico: la transcripcion automatica de documentos administrativos y contables del Imperio Otomano, un dominio donde los OCR genericos fallan por la caligrafia, la tipografia y el vocabulario. Esta construido sobre Qwen3-VL, con 8.190.735.360 parametros totales, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso en proyectos de humanidades digitales y archivos historicos.

Su relevancia actual radica en que permite desplegar un OCR especializado en hardware de consumo gracias a las cuantizaciones GGUF (desde Q2_K de 3,4 GB hasta f16 de 16,5 GB), algo impensable con el modelo original en precision completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3-VL (transformer multimodal) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | tr (turco), ota (otomano) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

El modelo base es alperunlu/Siyakat-OCR-8B-Tahrir, construido sobre Qwen3-VL, una arquitectura de vision-lenguaje que combina un codificador visual con un modelo de lenguaje para tareas de comprension de imagen y texto. El modelo cuantizado conserva la arquitectura multimodal original y anade un modulo mmproj (multi-modal projection) que debe cargarse junto con los pesos del modelo para procesar imagenes.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La especializacion en siyakat y tahrir sugiere un entrenamiento o ajuste fino sobre corpus de documentos historicos otomanos, pero los detalles concretos no estan disponibles. Las cuantizaciones son estaticas (no hay versiones weighted/imatrix disponibles segun el autor de la cuantizacion).

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre documentos historicos otomanos en escritura siyakat y tahrir.
- Comprension de imagen y texto (vision-language): el modelo procesa imagenes de documentos junto con instrucciones textuales.
- Generacion de texto conversacional en turco y otomano.
- Capacidad multimodal mediante el modulo mmproj, necesario para el procesamiento de imagenes.
- Soporte de conversaciones multi-turno (tag conversational en los metadatos).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se dispone de informacion sobre tool calling, function calling, modo thinking ni capacidades de audio.

## Casos de uso

- Digitalizacion de archivos historicos otomanos: el modelo transcribe documentos administrativos y contables en escritura siyakat, un nicho donde los OCR genericos tienen tasas de error muy altas por la caligrafia y el vocabulario especificos.
- Proyectos de humanidades digitales: investigadores pueden procesar lotes de documentos historicos para construir corpus consultables, aprovechando que las cuantizaciones Q4_K_S (4,9 GB) caben en GPU de consumo.
- Archivistica y bibliotecas: digitalizacion de fondos otomanos con despliegue local mediante llama.cpp u Ollama, sin depender de servicios en la nube y preservando la confidencialidad de los fondos.
- Investigacion historica y economica: extraccion de datos contables de registros siyakat para estudios cuantitativos, con el modelo ejecutandose en estaciones de trabajo con GPU RTX 4090 o superiores.
- Educacion e investigacion academica: transcripcion asistida de manuscritos para estudiantes de otomano, usando cuantizaciones Q5_K_M o Q6_K para mayor fidelidad.
- Pipelines de preservacion documental: integracion del modelo en flujos de digitalizacion masiva con cuantizaciones Q8_0 (8,8 GB) para maximizar la calidad de transcripcion en servidores con GPU A100 o H100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 3,4 GB (Q2_K) hasta 16,5 GB (f16), mas el modulo mmproj (0,9 GB en Q8_0 o 1,3 GB en f16) y el overhead de contexto.
- Cuantizaciones recomendadas: Q4_K_S (4,9 GB) o Q4_K_M (5,1 GB) para un equilibrio calidad/velocidad; Q8_0 (8,8 GB) para maxima calidad.
- GPU de consumo: cabe en GPU con 8 GB o mas de VRAM usando cuantizaciones Q4 o Q5; con 12-16 GB se pueden usar Q6_K o Q8_0.
- GPU profesionales: A100, H100 o similares para despliegues de alta concurrencia o precision f16.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF y mmproj para modelos multimodales; el modelo base es compatible con transformers y endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la informacion proporcionada para establecer una comparativa rigurosa. Como referencia estructural, el modelo comparte base con Qwen3-VL (misma familia arquitectonica), pero no hay resultados publicados que permitan comparar rendimiento en OCR de documentos otomanos frente a alternativas como Qwen2.5-VL o modelos OCR especializados.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Siyakat-OCR-8B-Tahrir-GGUF | 8,19 B | no disponible | apache-2.0 | GGUF en Hugging Face |
| Qwen3-VL (familia base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas OCR otomano | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta especializado en siyakat y tahrir otomanos; su rendimiento fuera de ese dominio no esta documentado y probablemente sea limitado.
- Idiomas limitados a turco (tr) y otomano (ota); no hay soporte documentado para castellano ni otros idiomas.
- Riesgo de alucinacion en transcripciones: como todo modelo generativo aplicado a OCR, puede producir texto plausible pero incorrecto en caracteres ambiguos o documentos danados.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad; para documentos historicos se recomienda Q4_K_M o superior.
- El modulo mmproj es obligatorio para el procesamiento de imagenes; un despliegue que solo cargue los pesos del modelo no funcionara como VLM.
- No hay datos publicados de benchmarks, por lo que no se puede verificar el rendimiento real frente a alternativas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas en la informacion disponible.
- El repositorio tiene un tamano de 75,3 GB por incluir todas las cuantizaciones; la descarga debe hacerse seleccionando solo los archivos necesarios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Siyakat-OCR-8B-Tahrir-GGUF
- Modelo base: https://huggingface.co/alperunlu/Siyakat-OCR-8B-Tahrir
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Siyakat-OCR-8B-Tahrir-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
