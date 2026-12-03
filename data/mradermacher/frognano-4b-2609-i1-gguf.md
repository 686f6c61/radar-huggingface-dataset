# mradermacher/FrogNano-4B-2609-i1-GGUF

## Resumen

FrogNano-4B-2609-i1-GGUF es la versión cuantizada con imatrix del modelo base microsoft/FrogNano-4B-2609, publicada por el usuario mradermacher. El modelo original, desarrollado por Microsoft, es un modelo de 4.326.350.848 parámetros (aproximadamente 4,3 mil millones) orientado a conversación y con capacidades de visión, según indica la model card al referirse a él como "vision model" y mencionar ficheros mmproj. Esta publicación concreta no contiene el modelo en precisión completa, sino una colección de cuantizaciones GGUF en formato i1 (imatrix), pensadas para ejecución local eficiente con llama.cpp y derivados.

El interés de esta ficha radica en que permite ejecutar un modelo de 4B con visión en hardware de consumo, con tamaños de fichero que van desde 2,1 GB en i1-Q2_K hasta 3,7 GB en i1-Q6_K. Las cuantizaciones i1 emplean una matriz de importancia (imatrix) generada a partir de datos de calibración, lo que en la práctica mejora la calidad respecto a cuantizaciones estáticas del mismo tamaño, especialmente en los niveles bajos y medios.

La licencia es Apache 2.0, lo que facilita su uso comercial, y el modelo está etiquetado únicamente para inglés. No se dispone de información sobre longitud de contexto, composición del dataset de entrenamiento ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base microsoft/FrogNano-4B-2609; etiquetado como conversational y vision) |
| Parametros totales | 4.326.350.848 (dato real de safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; más fichero imatrix |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base microsoft/FrogNano-4B-2609 en la documentación proporcionada. La model card de esta publicación se limita a describir el proceso de cuantización y no detalla si se trata de un transformer denso, un MoE, un modelo híbrido o cualquier otra variante. Tampoco se indica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

Lo que sí se documenta es el proceso de cuantización: mradermacher ha generado cuantizaciones ponderadas con imatrix (i1) a partir del modelo original, utilizando una matriz de importancia calculada sobre datos de calibración. La model card menciona que se trata de un modelo de visión y que los ficheros mmproj, necesarios para el procesamiento de imágenes, se encuentran en el repositorio estático hermano (mradermacher/FrogNano-4B-2609-GGUF). Esta publicación i1-GGUF no incluye dichos ficheros mmproj. El repositorio tiene un tamaño total de 39,2 GB, lo que refleja la suma de todas las variantes de cuantización publicadas.

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como "conversational" y orientado a diálogo multi-turno.
- Procesamiento de visión: la model card lo describe explícitamente como "vision model", con ficheros mmproj disponibles en el repositorio estático para habilitar la entrada de imágenes.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma de Hugging Face.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en inglés: con cuantizaciones de 2,7 a 2,9 GB (i1-Q4_K_S o i1-Q4_K_M) el modelo cabe en GPUs de consumo con 8 GB de VRAM, lo que permite desplegar un chatbot privado sin dependencia de la nube.
- Descripción y análisis de imágenes en local: al ser un modelo de visión, puede emplearse para tareas de image captioning o respuesta a preguntas sobre imágenes, siempre que se descargue el fichero mmproj del repositorio estático y se use un runtime compatible con visión (por ejemplo, llama.cpp con soporte multimodal).
- Prototipado rápido de aplicaciones de IA: el tamaño reducido (4B) y la licencia Apache 2.0 lo hacen adecuado para experimentar en entornos de desarrollo sin costes de licencia ni infraestructura dedicada.
- Procesamiento por lotes en CPU: las cuantizaciones más pequeñas (i1-Q2_K de 2,1 GB o i1-IQ3_S de 2,3 GB) permiten ejecución en CPU con memoria RAM moderada, útil para tareas de generación de texto no críticas donde la latencia no es un requisito estricto.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece una escala completa de cuantizaciones i1, lo que permite medir el impacto de la compresión en la calidad para un caso de uso concreto antes de fijar una versión en producción.
- Integración en pipelines de CI/CD para pruebas de modelos: al ser un GGUF ligero, puede incorporarse en tests automatizados que verifiquen el comportamiento del modelo ante cambios de prompt o de configuración, sin necesidad de GPUs de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB para i1-Q2_K, 2,7-2,9 GB para las variantes Q4, 3,3 GB para i1-Q5_K_M y 3,7 GB para i1-Q6_K, a los que hay que sumar el espacio para el contexto KV cache y, en su caso, el fichero mmproj para visión.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM puede ejecutar las cuantizaciones Q4 con contexto moderado; para contexto largo o visión conviene disponer de 12 GB o más. GPUs de datacenter como A100 o H100 no son necesarias para un modelo de este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (8/16 GB), RTX 4070, RTX 4090, entre otras; las cuantizaciones más pequeñas también funcionan en GPUs con 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF. Para visión es necesario un runtime con soporte multimodal y el fichero mmproj del repositorio estático. vLLM y TGI no están indicados en la información disponible para este formato.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| FrogNano-4B-2609-i1-GGUF (esta ficha) | 4,3B | no disponible | Apache 2.0 | GGUF (i1) | Cuantizaciones imatrix; visión vía mmproj externo |
| FrogNano-4B-2609-GGUF (estático) | 4,3B | no disponible | Apache 2.0 | GGUF (estático) | Mismo modelo base, cuantizaciones sin imatrix; incluye mmproj |
| microsoft/FrogNano-4B-2609 (base) | 4,3B | no disponible | Apache 2.0 | safetensors | Pesos originales en precisión completa |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo está etiquetado únicamente para inglés; su rendimiento en castellano u otros idiomas no está garantizado.
- Visión incompleta en este repositorio: los ficheros mmproj necesarios para el procesamiento de imágenes no están incluidos en esta publicación i1-GGUF y deben descargarse del repositorio estático.
- Degradación por cuantización: las variantes de 2 bits (i1-Q2_K) y 3 bits presentan pérdida de calidad respecto a las de 4-6 bits; la model card recomienda IQ3_XXS o IQ3_XS frente a Q3_K* y Q4_K_M como opción equilibrada.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad en la información disponible; como todo modelo generativo, puede producir contenido incorrecto.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Contexto: se desconoce la longitud máxima de contexto, lo que impide garantizar su comportamiento en conversaciones o documentos largos.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original en su repositorio de Microsoft.
- Producción: al ser una cuantización de terceros, no existe garantía de soporte ni de paridad exacta con el modelo original; para entornos críticos se recomienda validar la cuantización elegida con evaluaciones propias.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/mradermacher/FrogNano-4B-2609-i1-GGUF
- Modelo base: https://huggingface.co/microsoft/FrogNano-4B-2609
- Cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/FrogNano-4B-2609-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#FrogNano-4B-2609-i1-GGUF
- Peticiones de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- README de referencia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
