# mradermacher/Vigalpaca-French-7B-ties-GGUF

## Resumen

Vigalpaca-French-7B-ties-GGUF es la versión cuantizada en formato GGUF del modelo jpacifico/Vigalpaca-French-7B-ties, un merge de modelos de 7.241.732.096 parámetros (aproximadamente 7,24 mil millones) orientado a conversación en francés e inglés. El trabajo de cuantización lo firma mradermacher, un conocido publicador de cuantizaciones GGUF para la comunidad de llama.cpp, y se distribuye bajo licencia Apache 2.0.

El modelo original es un merge construido con mergekit mediante la técnica TIES (Trim, Elect Sign, Merge), que combina varios modelos afinados sobre el modelo base Mistral-7B para producir un modelo de chat bilingüe con énfasis en francés. La model card original lo etiqueta como "french-alpaca", lo que sugiere que parte del entrenamiento se hizo con datos tipo Alpaca traducidos al francés.

Esta versión GGUF es relevante porque permite ejecutar un modelo de 7B en hardware de consumo mediante llama.cpp, Ollama o interfaces compatibles con GGUF, con un abanico de cuantizaciones desde 2,8 GB (Q2_K) hasta 14,6 GB (f16). El repositorio ocupa 63,9 GB en total al incluir todas las variantes. No se han publicado resultados de benchmarks en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Mistral-7B; no confirmado explícitamente en la información disponible) |
| Parámetros totales | 7.241.732.096 (7,24B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Mistral-7B soporta 32.768 tokens, pero no se confirma para este merge) |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (según metadatos); francés implícito por el nombre y las etiquetas "french" / "french-alpaca" |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base original en safetensors |
| Tamaño del repositorio | 63,9 GB (todas las cuantizaciones) |
| Descargas | 130 |
| Fecha de creación | 2024-12-28 |

## Arquitectura y entrenamiento

El modelo subyacente es un merge TIES (Trim, Elect Sign, Merge) generado con mergekit a partir de varios modelos afinados sobre una base de 7B (previsiblemente Mistral-7B, dado el tamaño y la familia de merges de la época). La técnica TIES reduce la interferencia entre los parámetros de los modelos fusionados mediante el recorte de pesos de baja magnitud y la elección de signo por consenso, lo que suele producir merges más estables que una media simple.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO. Las etiquetas "french" y "french-alpaca" indican que el ajuste se orientó a instrucciones y conversación en francés, probablemente con datos traducidos del formato Alpaca. Esta versión concreta no reentrena el modelo: solo aplica cuantización estática a los pesos originales en safetensors, sin cuantizaciones ponderadas ni imatrix (el autor indica que no están disponibles en el momento de la publicación).

## Capacidades

- Generación de texto y conversación multi-turno en francés e inglés.
- Seguimiento de instrucciones en formato chat (etiquetas de rol tipo Alpaca/chat).
- Razonamiento básico y respuesta a preguntas.
- Generación de código y tareas de escritura, heredadas del modelo base de 7B.
- Capacidades multilingües limitadas: el foco es francés e inglés; otros idiomas no están garantizados.
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento explícito (thinking mode), visión ni audio.
- No se documenta soporte de agentes ni razonamiento multi-paso estructurado.

## Casos de uso

- Asistente conversacional en francés para atención al cliente: el modelo puede mantener diálogos multi-turno y responder en francés de forma natural, adecuado para prototipos y despliegues locales sin coste de API.
- Generación de textos y borradores en francés: redacción de correos, resúmenes y contenido editorial, aprovechando el ajuste sobre datos tipo Alpaca en francés.
- Traducción asistida francés-inglés: útil para pre-traducción o borradores que un humano revisa después, dado el bilingüismo del merge.
- Chatbot educativo o de soporte interno: desplegable en local con llama.cpp u Ollama para entornos con requisitos de privacidad, sin enviar datos a la nube.
- Experimentación e investigación en merges: sirve como caso de estudio de la técnica TIES y de la calidad de merges de 7B en francés, comparando cuantizaciones.
- Generación de código en pequeños proyectos: el modelo hereda capacidades de código del base de 7B, suficiente para autocompletado y snippets en entornos con recursos limitados.
- Despliegue en hardware de consumo: con Q4_K_M (4,5 GB) cabe en GPUs de 8 GB, lo que permite prototipado rápido en portátiles con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: Q2_K ~2,8 GB; Q4_K_M ~4,5 GB; Q5_K_M ~5,2 GB; Q6_K ~6,0 GB; Q8_0 ~7,8 GB; f16 ~14,6 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB para cuantizaciones altas; A100/H100 solo si se busca throughput alto o f16.
- Cabe en GPU de consumo: sí, desde 4 GB (Q2_K) hasta 8 GB (Q4_K_M/Q5_K_M) en tarjetas como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, interfaces compatibles con GGUF (endpoints_compatible según metadatos), y servidores tipo llama-cpp-python.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Vigalpaca-French-7B-ties-GGUF | 7,24B | no disponible | Apache 2.0 | GGUF | Merge TIES con foco francés; cuantizaciones estáticas |
| Mistral-7B-Instruct-v0.2 (GGUF) | 7,24B | 32.768 tokens | Apache 2.0 | GGUF | Base de referencia; mejor documentado y con benchmarks públicos |
| CroissantLLM / otros 7B franceses | ~7B | variable | variable | safetensors/GGUF | Alternativas específicas para francés; no disponibles en esta búsqueda |

La comparación con benchmarks no es posible porque no hay datos publicados para este merge. Frente a Mistral-7B-Instruct, la ventaja es el ajuste específico al francés; la desventaja es la falta de documentación y evaluación pública.

## Limitaciones y advertencias

- No hay benchmarks publicados: la calidad real del merge frente a otros modelos de 7B no está verificada.
- Riesgo de alucinación inherente a modelos de 7B, especialmente en tareas factuales y matemáticas complejas.
- Idiomas: el foco es francés e inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto no documentada para este merge; no asumir 32K sin verificación.
- Las cuantizaciones bajas (Q2_K, Q3_K_S) degradan notablemente la calidad; el autor recomienda Q4_K_M o superiores.
- No se documenta soporte de tool calling ni de agentes; no apto para pipelines que dependan de function calling sin validación previa.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base subyacente y los modelos fusionados podrían tener condiciones adicionales no reflejadas en la model card; conviene verificar la cadena de licencias.
- Repositorio de 63,9 GB: descargar solo la cuantización necesaria para evitar consumo innecesario de disco.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/Vigalpaca-French-7B-ties-GGUF
- Modelo base original: https://huggingface.co/jpacifico/Vigalpaca-French-7B-ties
- Página de descargas del autor: https://hf.tst.eu/model#Vigalpaca-French-7B-ties-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfico de comparación de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
