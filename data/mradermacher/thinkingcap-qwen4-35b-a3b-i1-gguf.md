# mradermacher/ThinkingCap-Qwen4-35B-A3B-i1-GGUF

## Resumen

ThinkingCap-Qwen4-35B-A3B-i1-GGUF es una recopilación de cuantizaciones GGUF generadas por mradermacher a partir del modelo base bottlecapai/ThinkingCap-Qwen4-35B-A3B. El modelo base es un derivado de la familia Qwen4 con arquitectura MoE (mezcla de expertos), orientado a un razonamiento eficiente en tokens ("token-efficient", "efficient-thinking") y con capacidades de visión según indica la model card del cuantizador. Este repositorio no contiene pesos originales, sino versiones comprimidas en formato GGUF listas para su uso con llama.cpp y herramientas compatibles.

La relevancia de esta ficha radica en que permite ejecutar un modelo de gran tamaño (56.376.690.560 parámetros totales según safetensors) en hardware de consumo mediante cuantizaciones que van desde ~20,8 GB (IQ1_S) hasta ~52 GB (Q6_K). El uso de cuantizaciones con imatrix (i1) busca preservar la calidad del modelo original a tamaños reducidos, lo que lo hace atractivo para despliegues locales y entornos con VRAM limitada.

El modelo se distribuye bajo licencia Apache 2.0 y está etiquetado como compatible con endpoints y orientado a conversación. La información pública disponible sobre el modelo base es escasa, por lo que muchos detalles técnicos (contexto, dataset de entrenamiento, benchmarks) se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) según nomenclatura A3B del nombre; detalles no disponibles |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_M, i1-Q3_K_S, i1-IQ3_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | inglés (según model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero imatrix incluido) |

## Arquitectura y entrenamiento

La arquitectura concreta del modelo base no está documentada en la información disponible. El nombre "Qwen4-35B-A3B" sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 35 mil millones de parámetros nominales y alrededor de 3 mil millones activos por token, aunque el recuento real de safetensors asciende a 56.376.690.560 parámetros totales, lo que puede deberse a la inclusión de capas adicionales, embeddings o componentes multimodales. La model card del cuantizador menciona que se trata de un modelo de visión, lo que implicaría un codificador visual adicional, aunque los ficheros mmproj (si existen) se alojan en el repositorio estático.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otros ajustes de alineación. Las etiquetas "token-efficient" y "efficient-thinking" indican un diseño orientado a reducir el coste computacional del razonamiento, probablemente mediante modos de pensamiento condensados, pero no se detalla el mecanismo técnico. Las cuantizaciones i1 emplean ficheros imatrix generados por el cuantizador para mejorar la fidelidad respecto a cuantizaciones estáticas.

## Capacidades

- Generación de texto conversacional y razonamiento de múltiples pasos, según las etiquetas del modelo.
- Razonamiento eficiente en tokens ("efficient-thinking"), orientado a reducir la longitud de las cadenas de pensamiento.
- Capacidades de visión según la model card del cuantizador (ficheros mmproj en el repositorio estático).
- Soporte de conversación multi-turno.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés confirmado; resto no disponible.
- Modo de pensamiento explícito con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local de un modelo de gran tamaño en estaciones de trabajo con GPU de consumo: las cuantizaciones i1-Q4_K_M (37 GB) o i1-Q4_K_S (35,3 GB) permiten ejecutar el modelo en GPUs con 48 GB o mediante offloading parcial en GPUs de 24 GB.
- Prototipado de asistentes conversacionales en inglés: el modelo está etiquetado como conversacional y compatible con endpoints, lo que facilita su integración en servidores de inferencia tipo llama.cpp server.
- Investigación sobre eficiencia de razonamiento: las etiquetas "token-efficient" y "efficient-thinking" lo hacen adecuado para estudiar cómo varía la calidad del razonamiento según la cuantización aplicada.
- Evaluación de cuantizaciones con imatrix: el repositorio incluye el fichero imatrix y múltiples niveles de cuantización, lo que permite comparar la degradación de calidad entre IQ1_S y Q6_K en tareas concretas.
- Experimentación con modelos multimodales en local: si se descargan los ficheros mmproj del repositorio estático, puede emplearse para tareas de descripción de imágenes o preguntas visuales, siempre que la VRAM lo permita.
- Entornos con restricciones de VRAM extrema: las cuantizaciones IQ1_S (20,8 GB) e IQ2_XXS (22,8 GB) permiten probar el modelo en GPUs de 24 GB, asumiendo la pérdida de calidad que el propio autor advierte ("for the desperate").
- Fine-tuning o destilación sobre las salidas del modelo: al ser Apache 2.0, es posible usar sus respuestas como datos de entrenamiento para modelos más pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~21 GB (i1-IQ1_S) y ~52 GB (i1-Q6_K) solo para los pesos; añadir overhead de contexto KV cache (no cuantificado por defecto en llama.cpp).
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX 6000 Ada para cuantizaciones altas (Q5_K_M, Q6_K) sin offloading. Para cuantizaciones Q4 (35-37 GB) se requiere GPU de 48 GB o reparto entre varias GPUs.
- ¿Cabe en GPU de consumo? Sí, en RTX 3090/4090 (24 GB) solo con cuantizaciones IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S o IQ2_M, con calidad reducida y contexto limitado. En GPUs de 32 GB (p. ej. RTX 5090 si dispone de esa VRAM) cabrían IQ3_XS/IQ3_M.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, koboldcpp y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-i1-GGUF | 56,4 B totales | no disponible | Apache 2.0 | GGUF | Cuantizaciones imatrix, visión |
| mradermacher/ThinkingCap-Qwen4-35B-A3B-GGUF | 56,4 B totales | no disponible | Apache 2.0 | GGUF | Cuantizaciones estáticas, incluye mmproj |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 56,4 B totales | no disponible | Apache 2.0 | safetensors | Modelo base original |
| Qwen4-35B-A3B (familia base) | ~35 B nominales | no disponible | no disponible | no disponible | Referencia nominal del nombre; datos no confirmados |

## Limitaciones y advertencias

- El repositorio es una recopilación de cuantizaciones, no el modelo original; la calidad depende del nivel elegido y de la técnica imatrix.
- Las cuantizaciones IQ1 e IQ2 están marcadas por el autor como de baja calidad ("for the desperate", "mostly desperate"); no son recomendables para producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas para este modelo.
- Sesgos conocidos: no disponibles; al no documentarse el dataset de entrenamiento, no es posible evaluar sesgos de forma rigurosa.
- Idiomas: solo inglés confirmado; el rendimiento en castellano u otros idiomas no está verificado.
- Contexto máximo no documentado; planificar despliegues con margen y validar empíricamente.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y de los posibles componentes de terceros (codificador visual, tokenizador).
- El tamaño del repositorio (697,8 GB) implica descargas muy pesadas; se recomienda descargar solo el fichero de cuantización necesario.
- La model card del cuantizador menciona visión, pero los ficheros mmproj no están en este repositorio; hay que acudir al repositorio estático.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ThinkingCap-Qwen4-35B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/ThinkingCap-Qwen4-35B-A3B-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#ThinkingCap-Qwen4-35B-A3B-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
