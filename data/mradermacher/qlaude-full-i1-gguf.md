# mradermacher/Qlaude-full-i1-GGUF

## Resumen

Qlaude-full-i1-GGUF es una colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo lahyk/Qlaude-full, un fine-tuning LoRA sobre una base Gemma (según las etiquetas de la model card) orientado a tareas de programación y conversación. El paquete incluye cuantizaciones con imatrix (prefijo i1) en un rango que va desde IQ1_S (7,3 GB) hasta Q6_K (25,3 GB), lo que permite desplegar el modelo en hardware muy diverso, desde estaciones de trabajo con poca VRAM hasta servidores con GPU de datacenter.

El modelo subyacente cuenta con 30.697.345.596 parámetros (aproximadamente 30,7 mil millones) según los pesos en safetensors del repositorio base. Esto lo sitúa en la categoría de modelos de tamaño medio-grande, comparable a Gemma 2 27B o Qwen2.5 32B en orden de magnitud. La model card del cuantizador indica que se trata de un modelo de visión, con archivos mmproj disponibles en el repositorio estático hermano, y menciona capacidades de coding y conversación, además de etiquetas de idioma ruso, inglés y chino.

La relevancia de esta ficha radica en que el repositorio original lahyk/Qlaude-full no proporciona información detallada sobre arquitectura, contexto, datos de entrenamiento ni benchmarks, por lo que la ficha se limita a documentar lo que sí está disponible: el tamaño real de parámetros, las cuantizaciones ofrecidas, el formato y las advertencias de licencia. Es, por tanto, un artefacto de despliegue más que una ficha de modelo con garantías de rendimiento verificadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma, según etiquetas de la model card); detalles no disponibles |
| Parámetros totales | 30.697.345.596 (≈30,7 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; además de un archivo imatrix para generar cuantizaciones propias |
| Idiomas soportados | inglés (declarado en la model card); etiquetas adicionales de ruso y chino, sin garantía de calidad |
| Licencia | other (no se especifican términos concretos; ver limitaciones) |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |
| Tamaño del repositorio | 334,8 GB (incluye todas las cuantizaciones) |
| Rango de tamaños de cuantización | 7,3 GB (IQ1_S) a 25,3 GB (Q6_K) |
| Modelo base | lahyk/Qlaude-full |
| Descargas | 4.360 |
| Creado / actualizado | 2026-11-28 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base lahyk/Qlaude-full. Las etiquetas de la model card indican que se trata de un fine-tuning LoRA sobre una base Gemma, lo que sugiere una arquitectura transformer decoder-only con las innovaciones propias de la familia Gemma (atención con RoPE, normalización RMSNorm, activaciones GeGLU, etc.), pero no se confirma ni el número de capas, ni la dimensión oculta, ni el número de cabezas de atención. El recuento de parámetros (30,7 B) es el único dato estructural verificable.

Tampoco se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card del cuantizador no incluye esta información, y la del modelo base no se ha proporcionado. Las etiquetas mencionan "coding", "lora", "conversational" y los idiomas ruso, inglés y chino, lo que sugiere un entrenamiento orientado a código y conversación multilingüe, pero sin datos cuantitativos. El proceso de cuantización sí está documentado: se han generado cuantizaciones con imatrix (i1), que emplean una matriz de importancia calculada sobre un corpus de calibración para mejorar la calidad de las cuantizaciones de baja precisión, un método habitual en el ecosistema llama.cpp.

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como "conversational" y se presenta como adecuado para diálogo multi-turno.
- Generación de código: la etiqueta "coding" indica un fine-tuning orientado a programación, aunque no se especifican lenguajes ni benchmarks.
- Capacidades de visión: la model card del cuantizador indica explícitamente "This is a vision model", con archivos mmproj disponibles en el repositorio estático. No se detalla el tipo de tareas visuales soportadas.
- Multilingüismo: inglés declarado oficialmente; ruso y chino aparecen como etiquetas, sin garantía de calidad ni cobertura.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo "thinking" o razonamiento extendido: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente de programación en local: con la cuantización i1-Q4_K_M (18,8 GB) el modelo puede ejecutarse en una GPU de 24 GB (RTX 4090, A10G) y emplearse como asistente de código en el IDE mediante un servidor compatible con la API de OpenAI, aprovechando la etiqueta "coding" del fine-tuning.
- Chat conversacional multi-turno en estaciones de trabajo: las cuantizaciones i1-Q4_K_S (17,9 GB) o i1-IQ4_XS (16,8 GB) permiten desplegar un chatbot local con contexto conversacional, adecuado para prototipos y entornos con requisitos de privacidad.
- Procesamiento de documentos con componente visual: al ser un modelo de visión con archivos mmproj, puede emplearse para tareas de comprensión de imágenes o documentos escaneados, siempre que se valide la calidad real del componente visual, no documentada.
- Despliegue en servidores con GPU de datacenter: las cuantizaciones Q5_K_M (21,9 GB) y Q6_K (25,3 GB) caben en una A100 40 GB o H100 y ofrecen la máxima calidad dentro del paquete GGUF para inferencia con llama.cpp o vLLM (si soporta el formato).
- Experimentación e investigación: el archivo imatrix incluido permite generar cuantizaciones propias con calibración específica para un dominio concreto, útil para investigadores que quieran adaptar la precisión a su corpus.
- Evaluación comparativa de cuantizaciones: el amplio rango de cuantizaciones (23 variantes) permite estudiar el impacto de la precisión en tareas de código y conversación, desde IQ1_S hasta Q6_K, en un mismo modelo.
- Inferencia en CPU o hardware modesto: las cuantizaciones IQ2 e IQ3 (8,8-16,7 GB) permiten ejecución en CPU con llama.cpp, aunque con degradación de calidad notable en los niveles más bajos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del cuantizador no incluye métricas de MMLU, HumanEval, GSM8K ni similares, y la del modelo base no se ha proporcionado. No se deben asumir rendimientos concretos sin datos verificados.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según tamaño de cuantización más overhead de contexto y KV cache):
  - IQ1_S (7,3 GB): ~8-9 GB de VRAM.
  - IQ2_M (11,0 GB): ~12-13 GB.
  - IQ3_M (14,5 GB): ~16-17 GB.
  - IQ4_XS (16,8 GB): ~18-19 GB.
  - Q4_K_M (18,8 GB): ~20-21 GB.
  - Q5_K_M (21,9 GB): ~23-24 GB.
  - Q6_K (25,3 GB): ~27-28 GB.
- GPU recomendadas:
  - RTX 4090 (24 GB): IQ4_XS, Q4_K_S, Q4_K_M y Q5_K_S con contexto moderado; Q5_K_M y Q6_K requieren reducir contexto o usar offloading parcial.
  - A100 40 GB / H100 80 GB: todas las cuantizaciones, incluidas Q6_K, con contexto amplio.
  - RTX 3090 (24 GB): mismo perfil que la 4090, con menor throughput.
  - GPU de 16 GB (RTX 4080, A4000): IQ3_M o IQ4_XS con contexto reducido.
- ¿Cabe en consumer GPU? Sí: las cuantizaciones IQ1 a Q4 caben en GPUs de 16-24 GB; las IQ1/IQ2 también en GPUs de 12 GB con contexto corto.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), LM Studio, y servidores compatibles con la API de OpenAI mediante llama.cpp server. vLLM y TGI no soportan GGUF de forma nativa para este modelo sin conversión; no disponible confirmación de soporte.
- Latencia y throughput estimados: no disponibles. Dependen fuertemente del hardware, la cuantización y la longitud de contexto; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qlaude-full-i1-GGUF (este) | 30,7 B | no disponible | other | GGUF | Fine-tuning LoRA sobre base Gemma; cuantizaciones imatrix; visión según model card |
| Gemma 2 27B (Google) | 27 B | 8.192 tokens | Gemma Terms of Use | safetensors, GGUF | Modelo base oficial; benchmarks publicados; sin fine-tuning de código específico |
| Qwen2.5 32B (Alibaba) | 32,5 B | 131.072 tokens | Apache 2.0 (mayoría de variantes) | safetensors, GGUF | Fuerte en código y multilingüismo; benchmarks publicados |
| Llama 3.3 70B (Meta) | 70 B | 128.000 tokens | Llama 3.3 Community License | safetensors, GGUF | Mayor tamaño y contexto; requiere hardware superior |

La comparación es aproximada: no se dispone de benchmarks de Qlaude-full que permitan una comparación de rendimiento rigurosa con estos modelos. La principal diferencia es la licencia "other" sin términos claros, frente a licencias conocidas como Apache 2.0 o Llama Community License, lo que supone un riesgo adicional para uso comercial.

## Limitaciones y advertencias

- Licencia "other" sin términos especificados: no se puede confirmar si el uso comercial está permitido. Es imprescindible contactar con el autor del modelo base (lahyk) antes de cualquier despliegue en producción.
- Ausencia de benchmarks: no hay datos verificados de rendimiento en código, matemáticas o conversación; la calidad real del fine-tuning es desconocida.
- Idiomas: solo el inglés está declarado oficialmente; ruso y chino aparecen como etiquetas sin garantía. El castellano no está declarado, por lo que su rendimiento es incierto.
- Riesgo de alucinación: inherente a los modelos de 30 B sin datos de alineación documentados; no se dispone de información sobre RLHF/DPO.
- Contexto desconocido: no se ha publicado la longitud de contexto, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Cuantizaciones de muy baja precisión (IQ1, IQ2): la propia model card advierte de calidad degradada ("for the desperate", "mostly desperate", "very low quality"); no son adecuadas para producción.
- Componente visual no verificado: la model card indica que es un modelo de visión, pero no se documentan tareas, resolución ni calidad; los archivos mmproj están en el repositorio estático, no en este.
- Repositorio de 334,8 GB: la descarga completa es costosa; conviene descargar solo la cuantización necesaria.
- Fecha de creación futura (2026-11-28): metadato anómalo que sugiere posibles inconsistencias en la publicación; conviene verificar la integridad de los archivos.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/Qlaude-full-i1-GGUF
- Modelo base: https://huggingface.co/lahyk/Qlaude-full
- Cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/Qlaude-full-GGUF
- Página de descarga del cuantizador: https://hf.tst.eu/model#Qlaude-full-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
