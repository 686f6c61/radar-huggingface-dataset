# AeroxLabs/Aerova-Nova-2.5B-GGUF

## Resumen

Aerova Nova es un modelo de lenguaje causal de 7B parámetros especializado en texto biomédico, desarrollado por AeroxLabs. Se distribuye como un fine-tuning (o adaptación) del modelo BioMistral-7B-SLERP, que a su vez deriva de la familia Mistral, y se ha entrenado con literatura científica procedente de NCBI PubMed. Su objetivo es cubrir tareas de generación de texto médico y biológico, respuesta a preguntas biomédicas y exploración de conocimiento científico, en un formato GGUF pensado para inferencia local con el ecosistema llama.cpp.

El modelo se publica bajo licencia MIT, lo que facilita su uso comercial y su modificación, y declara soporte para ocho idiomas (inglés, español, alemán, portugués, ruso, francés, árabe y chino). El repositorio ocupa 2,7 GB y contiene únicamente pesos cuantizados en GGUF, con 99 descargas y 3 likes en el momento de la consulta, lo que lo sitúa como un proyecto de nicho y de reciente creación (agosto de 2026, actualizado en octubre de 2026).

Es relevante ahora porque ofrece una alternativa abierta y ligera para experimentación en NLP biomédico sin depender de APIs propietarias, aunque su naturaleza de modelo de investigación implica que no debe emplearse como sustituto del criterio clínico profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Causal Language Model); derivado de BioMistral-7B-SLERP (familia Mistral) |
| Parametros totales | 7.241.732.096 (7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (valor usado en los ejemplos de la model card; no se especifica el máximo oficial) |
| Tipos de cuantizacion | GGUF (el repositorio contiene pesos cuantizados; no se detallan los niveles Q4_K_M, Q5_K_M, etc.) |
| Idiomas soportados | en, es, de, pt, ru, fr, ar, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp / llama-cpp-python); el repo no incluye safetensors |

## Arquitectura y entrenamiento

Aerova Nova es un modelo de lenguaje causal basado en BioMistral-7B-SLERP, que a su vez es una variante de Mistral-7B adaptada al dominio biomédico. La model card no detalla la arquitectura interna más allá de "Causal Language Model", por lo que se asume la estructura transformer decoder-only típica de Mistral, con atención de ventana deslizante y posible uso de Grouped Query Attention, aunque estos extremos no se confirman en la información disponible.

El entrenamiento se apoya en el dataset NCBI PubMed, una fuente de literatura biomédica a gran escala. No se especifica el número de tokens utilizados, la composición exacta del dataset, ni si hubo etapas de RLHF, DPO o instrucción supervisada. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La información sobre el proceso de adaptación es, por tanto, mínima y se limita a indicar el modelo base y la fuente de datos.

## Capacidades

- Generación de texto biomédico y científico en inglés y otros siete idiomas declarados.
- Respuesta a preguntas biomédicas (biomedical question answering).
- Completado de texto científico y exploración de conocimiento médico.
- Generación de lenguaje específico de dominio (medicina y biología).
- Investigación en NLP biomédico y experimentación educativa.
- Inferencia local y privada mediante llama.cpp y llama-cpp-python.
- Base para fine-tuning posterior en tareas biomédicas especializadas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- **Respuesta a preguntas biomédicas en investigación**: el modelo puede responder consultas sobre mecanismos fisiológicos, como el transporte de oxígeno por la hemoglobina, usando su conocimiento derivado de PubMed; es adecuado para prototipos de asistentes de literatura científica.
- **Generación de resúmenes de artículos científicos**: con una ventana de 4096 tokens, puede procesar fragmentos de abstracts o secciones de papers y generar resúmenes orientados a revisión bibliográfica.
- **Completado de texto científico en entornos educativos**: útil para estudiantes que necesitan generar borradores de descripciones biológicas o médicas, siempre con revisión humana.
- **Prototipado de sistemas de NLP biomédico**: sirve como base para experimentar con pipelines de extracción de entidades, clasificación o generación en dominios médicos antes de invertir en modelos mayores.
- **Inferencia local y privada en entornos sanitarios**: al distribuirse en GGUF y con licencia MIT, puede ejecutarse en estaciones de trabajo sin enviar datos a la nube, lo que facilita pruebas con datos sensibles en fase de investigación.
- **Fine-tuning sobre tareas clínicas específicas**: al ser un modelo abierto y ligero, puede adaptarse con datasets propios (por ejemplo, notas clínicas anonimizadas) para tareas concretas de generación o extracción.
- **Exploración multilingüe de literatura biomédica**: permite generar texto en español, alemán, francés, portugués, ruso, árabe y chino, útil para proyectos de divulgación científica multilingüe, aunque el rendimiento puede variar entre idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: al tratarse de un modelo de 7B en GGUF, una cuantización de 4 bits requiere aproximadamente 4-5 GB de VRAM; una de 8 bits, en torno a 8 GB; y en FP16, unos 14-15 GB. El repositorio ocupa 2,7 GB, lo que sugiere una cuantización agresiva (probablemente Q4 o similar), aunque no se detalla el nivel exacto.
- **GPU recomendadas**: para inferencia completa en GPU, una RTX 3090 o RTX 4090 (24 GB) permite cargar el modelo con margen; una RTX 3060 de 12 GB puede ejecutar cuantizaciones de 4-8 bits. En entornos profesionales, A100 o H100 no son necesarias para este tamaño, pero ofrecen mayor throughput.
- **Consumer GPU**: sí, cabe en GPUs de consumo con 8 GB o más de VRAM si se usa cuantización de 4 bits; con 6 GB puede requerir offloading parcial a CPU.
- **Opciones de despliegue**: llama.cpp, llama-cpp-python, y por extensión herramientas compatibles con GGUF como Ollama o text-generation-webui. No se documenta soporte nativo para vLLM o TGI en la información disponible.
- **Latencia y throughput**: no disponibles. La model card solo indica que el modelo está diseñado para inferencia local eficiente con llama.cpp, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Aerova Nova | 7B | 4096 (usado en ejemplos) | MIT | GGUF | Fine-tuning biomédico de BioMistral-7B-SLERP |
| BioMistral-7B | 7B | 4096 (típico en Mistral) | Apache 2.0 (según modelo base) | safetensors, GGUF | Modelo base biomédico de referencia |
| Mistral-7B | 7B | 8192 (original) | Apache 2.0 | safetensors, GGUF | Modelo generalista, no especializado en biomedicina |
| Meditron-7B | 7B | 4096 (aprox.) | Llama 2 (restrictiva) | safetensors | Especializado en medicina, basado en Llama 2 |

La comparativa se basa en características generales de los modelos citados; no se dispone de datos de rendimiento comparativo para Aerova Nova. La licencia MIT de Aerova Nova es más permisiva que la de Meditron-7B y comparable a la de Mistral-7B, lo que facilita su uso comercial.

## Limitaciones y advertencias

- **Riesgo de alucinación médica**: el propio autor advierte que el modelo puede generar hechos médicos incorrectos, incompletos o desactualizados, así como interpretaciones erróneas de la literatura científica.
- **No apto para decisiones clínicas**: no debe usarse como sustituto de profesionales médicos ni como base única para diagnóstico o tratamiento.
- **Sesgos**: no se documentan sesgos específicos, pero al entrenarse con PubMed puede heredar sesgos de la literatura publicada (por ejemplo, infrarrepresentación de ciertas poblaciones o enfermedades).
- **Limitaciones de contexto**: la ventana de 4096 tokens es moderada; documentos largos requerirán truncamiento o segmentación.
- **Rendimiento multilingüe desigual**: el autor indica que el rendimiento puede variar entre idiomas, especialmente con terminología biomédica especializada; el inglés es probablemente el idioma mejor cubierto.
- **Licencia MIT**: permite uso comercial, pero el modelo base BioMistral-7B-SLERP puede tener condiciones adicionales (Apache 2.0 en Mistral); conviene verificar la compatibilidad de licencias en producción.
- **Formato único GGUF**: no se ofrecen pesos en safetensors, lo que limita el fine-tuning directo con transformers sin conversión previa.
- **Madurez del proyecto**: con 99 descargas y 3 likes, es un modelo de nicho sin validación externa ni benchmarks publicados; su uso en producción requiere evaluación propia.

## Enlaces

- [Hugging Face: AeroxLabs/Aerova-Nova-2.5B-GGUF](https://huggingface.co/AeroxLabs/Aerova-Nova-2.5B-GGUF)
- [Modelo base: BioMistral/BioMistral-7B-SLERP](https://huggingface.co/BioMistral/BioMistral-7B-SLERP)
- [Dataset: NCBI PubMed](https://huggingface.co/datasets/ncbi/pubmed)
- [Documentación de llama-cpp-python](https://github.com/abetlen/llama-cpp-python)
- [LinkedIn de AeroxLabs](https://www.linkedin.com/company/aeroxlabs)
