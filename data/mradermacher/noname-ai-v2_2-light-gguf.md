# mradermacher/noname-ai-v2_2-light-GGUF

## Resumen

`mradermacher/noname-ai-v2_2-light-GGUF` es el conjunto de cuantizaciones GGUF estáticas del modelo base `huskyhong/noname-ai-v2_2-light`, publicado por el usuario mradermacher el 7 de abril de 2025 y actualizado el 30 de diciembre de 2026. No se trata de un modelo nuevo, sino de una redistribución en formatos cuantizados orientados a inferencia local con llama.cpp y herramientas compatibles, lo que amplía el acceso al modelo original a equipos sin GPU de gama alta.

El modelo base declara 1.836.828.672 parámetros (aproximadamente 1,84 mil millones), ciudadanía lingüística limitada al inglés y licencia Apache 2.0. La relevancia de esta publicación radica en que ofrece trece variantes GGUF desde Q2_K (0,9 GB) hasta f16 (3,8 GB), cubriendo un rango que va desde despliegues en portátiles modestos hasta entornos con memoria suficiente para pesos sin pérdida. El repositorio completo ocupa 17,3 GB por la suma de todas las variantes.

La escasa información pública sobre el modelo original (sin pipeline declarado, sin documentación de arquitectura ni benchmarks) hace que esta ficha se limite a describir lo verificable: especificaciones de tamaño, cuantizaciones disponibles y consideraciones prácticas de despliegue.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base para transformers; detalles de arquitectura no publicados) |
| Parametros totales | 1.836.828.672 (aproximadamente 1,84 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base está en formato transformers |

## Arquitectura y entrenamiento

No se dispone de información pública sobre la arquitectura interna del modelo base `huskyhong/noname-ai-v2_2-light`: ni el tipo de transformer, ni el número de capas, ni la dimensión de las cabezas de atención, ni la longitud de contexto nativa están documentados en la ficha disponible. La única referencia estructural es el recuento de parámetros (1.836.828.672) y la indicación de que el modelo base es compatible con la librería transformers.

Tampoco hay datos sobre el proceso de entrenamiento: número de tokens, composición del dataset, técnicas de alineamiento (RLHF, DPO, etc.) o innovaciones técnicas. La model card de esta publicación se limita a describir las cuantizaciones GGUF generadas por mradermacher a partir del modelo base, sin entrar en detalles del entrenamiento original. Existe además un repositorio hermano con cuantizaciones ponderadas por imatrix (`i1-GGUF`) que, según el autor, suelen ofrecer mejor calidad que las cuantizaciones estáticas de tamaño similar.

## Capacidades

- Generación de texto en inglés, como única capacidad documentada explícitamente por los metadatos (idioma `en`).
- No hay documentación sobre razonamiento, matemáticas, generación de código ni capacidades técnicas específicas.
- No se menciona soporte de tool calling ni function calling.
- No se menciona soporte para agentes ni razonamiento multi-paso.
- No se menciona soporte multimodal (visión, audio) ni modo de razonamiento extendido.
- Compatibilidad de endpoints declarada por la etiqueta `endpoints_compatible`, lo que sugiere que el modelo puede servirse mediante _endpoints_ de Hugging Face.
- Compatible con el ecosistema GGUF: llama.cpp, Ollama y servidores derivados que carguen ficheros GGUF.

## Casos de uso

- Prototipado local en portátil: con las variantes Q4_K_S o Q4_K_M (1,3 GB) el modelo cabe en memoria de cualquier portátil moderno, lo que permite experimentar con generación de texto en inglés sin depender de la nube.
- Servicio de inferencia en CPU: las cuantizaciones Q4 permiten ejecutar el modelo con llama.cpp en servidores sin GPU, adecuado para entornos donde el coste de GPU no se justifica para tareas de baja demanda.
- Evaluación comparativa de cuantizaciones: el abanico de 12 variantes permite analizar la degradación de calidad entre tipos de cuantización (por ejemplo, Q2_K frente a Q8_0) para decidir el punto de equilibrio tamaño/calidad en un despliegue.
- Integración en pipelines de transformación de texto: el tamaño reducido (1-2 GB) y la licencia Apache 2.0 facilitan empotrar el modelo en tareas de reescritura, resumen o clasificación en inglés dentro de aplicaciones existentes.
- Despliegue en entornos de CI/CD: al caber en contenedores Docker ligeros con memoria moderada, puede usarse para tareas auxiliares como generación de mensajes de commit o documentación en inglés durante la integración continua.
- Base para ajuste fino ligero: los pesos con licencia permisiva y tamaño de 1,84 mil millones de parámetros permiten experimentar con LoRA o QLoRA en GPUs de consumo para especializar el modelo en un dominio concreto.
- Investigación de reproducibilidad: al publicar tanto el modelo base como las cuantizaciones estáticas y las imatrix, el repositorio sirve como caso de estudio de cómo comparar métodos de cuantización para modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia, según la cuantización, basada en el tamaño de los ficheros GGUF: Q2_K requiere aproximadamente 0,9 GB de pesos más overhead de contexto; Q4_K_M, aproximadamente 1,3 GB; Q8_0, 2,1 GB; f16, 3,8 GB. Las cuantizaciones Q4 y Q5 caben en CPU con RAM habitual (8-16 GB) sin GPU dedicada.
- GPU recomendadas: el modelo es tan pequeño que cualquier GPU con más de 4 GB de VRAM puede ejecutar las variantes Q4-Q8 (por ejemplo, RTX 3060, RTX 4060, GTX 1660, Tesla T4). Con f16 se recomienda una GPU con 6-8 GB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB, A100, H100 si se busca rendimiento alto).
- Caben sobradamente en GPUs de consumo: incluso en iGPU moderna (Apple Silicon, AMD APU) las variantes Q4 funcionan con llama.cpp.
- Opciones de despliegue: llama.cpp (nativo para GGUF), Ollama (importando el GGUF mediante Modelfile), llamafile, servidores compatibles con OpenAI como llama-cpp-server o vLLM en su soporte experimental de GGUF, entre otros.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la cuantización. En una GPU de consumo moderna con Q4_K_M se esperan decenas de tokens por segundo, pero no hay datos publicados por el autor.
- La cuantización f16 está marcada por el autor como "overkill" para este tamaño; conviene usar Q8_0 si se busca máxima calidad sin perder apenas precisión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| noname-ai-v2_2-light (cuantizaciones mradermacher) | 1,84 mil millones | no disponible | Apache 2.0 | GGUF estático y GGUF imatrix | Modelo base con documentación muy escasa; únicamente inglés |
| Qwen2.5-1.5B (referencia de la categoría) | 1,54 mil millones | 32K | Apache 2.0 | GGUF, safetensors | Documentación completa y benchmarks publicados; multilingüe |
| Llama 3.2 1B (referencia de la categoría) | 1,24 mil millones | 128K | Llama 3.2 Community License | GGUF, safetensors | Well documentado, restricciones de licencia para uso comercial de gran escala |
| Gemma 2 2B (referencia de la categoría) | 2,6 mil millones | 8K | Gemma Terms of Use | GGUF, safetensors | Buen rendimiento en tareas generales; términos de uso con restricciones |

Nota: los modelos de referencia citados se incluyen a modo comparativo por tamaño y licencia; no se dispone de datos de benchmarks del modelo analizado para hacer comparaciones cuantitativas de rendimiento.

## Limitaciones y advertencias

- El modelo base no cuenta con documentación técnica pública (arquitectura, contexto, datos de entrenamiento), lo que dificulta evaluar sus capacidades antes de desplegarlo.
- Riesgo de alucinación: no hay información sobre alineamiento, guardarraíles o evaluación de fiabilidad; en un modelo de 1,84 mil millones de parámetros sin documentación, el riesgo de respuestas incorrectas es alto.
- Restricción idiomática: los metadatos declaran únicamente inglés; no hay evidencia de calidad en castellano u otros idiomas.
- Longitud de contexto desconocida: no se puede garantizar el comportamiento del modelo en conversaciones o documentos largos; las herramientas GGUF suelen leer el `n_ctx` embebido, pero si el autor no lo documenta conviene probarlo con contexto reducido antes de confiar en ventanas grandes.
- La licencia Apache 2.0 del repositorio de cuantizaciones aplica al artefacto de cuantización; el modelo base también declara Apache 2.0, pero conviene verificar en el repositorio original que no existan restricciones adicionales no reflejadas en los metadatos del Hub.
- Validez del modelo: con solo 174 descargas y 0 likes, no hay señal de comunidad ni reportes de calidad en producción; no se recomienda su uso en entornos críticos sin evaluación previa.
- Las cuantizaciones Q2_K y Q3_K_M están marcadas por el autor con calidad inferior o "lower quality" y no son recomendables para aplicaciones sensibles a la precisión.
- El autor advierte que las cuantizaciones realizadas con imatrix (repositorio `i1-GGUF`) suelen ser de mejor calidad que las estáticas para un tamaño similar; si la calidad es prioritaria, conviene considerar ese repositorio alternativo.

## Enlaces

- Repositorio Hugging Face (cuantizaciones GGUF estáticas): https://huggingface.co/mradermacher/noname-ai-v2_2-light-GGUF
- Modelo base: https://huggingface.co/huskyhong/noname-ai-v2_2-light
- Repositorio de cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/noname-ai-v2_2-light-i1-GGUF
- Página de resumen de cuantizaciones del autor: https://hf.tst.eu/model#noname-ai-v2_2-light-GGUF
- Preguntas frecuentes y solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Guía de uso de ficheros GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Análisis de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor (nethype GmbH): https://www.nethype.de/
