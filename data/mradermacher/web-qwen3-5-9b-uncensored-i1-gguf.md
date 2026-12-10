# mradermacher/Web-Qwen3.5-9B-Uncensored-i1-GGUF

## Resumen

Web-Qwen3.5-9B-Uncensored-i1-GGUF es una recopilación de cuantizaciones GGUF, generadas con imatrix, del modelo Web-Qwen3.5-9B-Uncensored desarrollado por master-is-six. El modelo base es un transformer denso de aproximadamente 8.950 millones de parámetros (8,95 B) derivado de la familia Qwen3.5 y especializado en desarrollo web (frontend, WebGL, three.js), con un proceso de abliteración y post-entrenamiento (SFT y RL) orientado a reducir los rechazos del modelo ("zero-refusal"). Esta ficha describe la versión cuantizada publicada por mradermacher, que es la que se distribuye en este repositorio.

El repositorio contiene únicamente pesos en formato GGUF (no safetensors), con un conjunto amplio de niveles de cuantización que abarcan desde IQ1_S (~3,0 GB) hasta Q6_K (~7,5 GB), además del fichero imatrix empleado para generarlas. El tamaño total del repositorio es de 112 GB, lo que refleja la suma de todas las variantes. La licencia declarada es Apache 2.0 y los idiomas indicados en la model card son inglés y chino.

La relevancia de esta publicación radica en que permite ejecutar un modelo de ~9 B especializado en web y con comportamiento "uncensored" en hardware de consumo mediante llama.cpp u otros runners compatibles con GGUF, a costa de una pérdida de calidad que depende del nivel de cuantización elegido. No se dispone de información sobre la longitud de contexto, los datos de entrenamiento ni resultados de benchmarks en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5; detalles de capas y atención no disponibles) |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (cuantizaciones i1 con imatrix) |
| Idiomas soportados | Ingles y chino (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye fichero imatrix de 0,1 GB para generar cuantizaciones propias) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de ~9 B de parámetros, presumiblemente con la arquitectura de la familia Qwen3.5, aunque la información proporcionada no detalla el número de capas, cabezas de atención, tipo de atención (estándar o lineal) ni la dimensión del estado oculto. La model card etiqueta el modelo como multimodal y como modelo de visión, y señala que los ficheros mmproj (proyector multimodal), si existen, se encuentran en el repositorio de cuantizaciones estáticas, no en este. No se especifican los tokens de entrenamiento, la composición del dataset ni el proceso exacto de alineación.

Sí se documenta el pipeline de post-entrenamiento: el modelo ha pasado por SFT y RL, y ha sido sometido a abliteración (eliminación de la dirección de rechazo en el espacio de activaciones) para lograr un comportamiento "zero-refusal". La especialización declarada es en desarrollo web, frontend, WebGL y three.js. Las cuantizaciones de este repositorio se han generado con imatrix (matriz de importancia), lo que en la práctica de llama.cpp suele mejorar la calidad de los niveles bajos frente a cuantizaciones estáticas equivalentes, especialmente en IQ3_S y superiores.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Generación de código orientado a desarrollo web: HTML, CSS, JavaScript, frameworks frontend, WebGL y three.js.
- Comportamiento "uncensored" / "zero-refusal": el modelo está entrenado para no rechazar peticiones que un modelo alineado estándar rechazaría.
- Capacidad multimodal/visión declarada por el autor del modelo base, aunque los ficheros mmproj no están en este repositorio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Asistente de desarrollo frontend en local: el modelo puede generar componentes HTML/CSS/JS y resolver dudas de maquetación, ejecutándose en una estación de trabajo con GPU de consumo gracias a las cuantizaciones Q4_K_M (~5,8 GB) o Q5_K_M (~6,6 GB).
- Generación de escenas three.js y WebGL: dado su entrenamiento específico en estas tecnologías, es adecuado para producir esqueletos de escenas 3D, shaders y lógica de interacción en prototipos rápidos.
- Entornos con requisitos de contenido permisivo: para investigación sobre alineación, red-teaming o generación de contenido creativo sin filtros, el comportamiento zero-refusal evita bloqueos, con las advertencias legales y éticas correspondientes.
- Despliegue en hardware limitado: las variantes IQ2/IQ3 (3,3-4,6 GB) permiten ejecutar el modelo en GPUs de 6-8 GB o incluso en CPU con llama.cpp, útil para pruebas offline.
- Prototipado de chatbots bilingües inglés-chino: el modelo cubre ambos idiomas, útil para demos de atención al cliente en esos mercados.
- Generación de código en pipelines de revisión: puede integrarse como generador de parches o snippets en herramientas de CI, siempre con revisión humana, dado que no hay datos de benchmarks que garanticen su fiabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño del fichero GGUF, más overhead de contexto):
  - IQ1_S / IQ1_M: ~3,0-3,1 GB.
  - IQ2_XXS a IQ2_M: ~3,3-3,8 GB.
  - Q2_K_S a IQ3_M: ~3,9-4,6 GB.
  - IQ4_XS a Q4_1: ~5,4-5,9 GB.
  - Q5_K_S / Q5_K_M: ~6,4-6,6 GB.
  - Q6_K: ~7,5 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para las cuantizaciones Q4-Q6; GPUs de 8 GB (RTX 3060 Ti, RTX 4060) para IQ3/IQ4 bajas. Para A100/H100 el modelo es pequeño y se puede servir con mucho margen, aunque no es su caso de uso óptimo.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones indicadas; las de 3-4 GB caben incluso en GPUs de 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el repositorio está etiquetado como compatible con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Web-Qwen3.5-9B-Uncensored (i1-GGUF) | ~8,95 B | No disponible | Apache 2.0 | GGUF | Especializado en web, abliterado, cuantizaciones imatrix |
| Qwen3.5-9B (base, sin abliterar) | ~9 B (estimado) | No disponible | No disponible en esta ficha | Safetensors/GGUF | Referencia de la familia; comportamiento alineado estándar |
| Modelos GGUF de ~7-9 B de propósito general (p. ej., Llama 3.1 8B, Mistral 7B) | 7-8 B | 32 K-128 K (según modelo) | Licencias propias | GGUF | Mayor ecosistema y benchmarks públicos, pero sin especialización web ni abliteración |

Los datos de contexto y rendimiento de los modelos comparables no se han verificado en la información proporcionada; se indican solo como referencia de categoría.

## Limitaciones y advertencias

- La abliteración y el entrenamiento "zero-refusal" eliminan filtros de seguridad: el modelo puede generar contenido dañino, ilegal o NSFW. El uso en producción exige moderación externa y revisión legal.
- Riesgo elevado de alucinación en código y en afirmaciones factuales; no hay benchmarks que respalden su fiabilidad.
- No se dispone de longitud de contexto documentada; asumir ventanas cortas o medias y verificar antes de usarlo con documentos largos.
- Idiomas limitados a inglés y chino según la model card; el rendimiento en castellano no está garantizado.
- El modelo base es una derivación no oficial de Qwen3.5 publicada por un tercero (master-is-six); la procedencia de los datos de entrenamiento y el cumplimiento de las licencias de los modelos originales no están documentados.
- Las cuantizaciones IQ1/IQ2 degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o de baja calidad.
- El repositorio pesa 112 GB por acumulación de variantes; descargar solo el fichero necesario.
- Aunque la licencia declarada es Apache 2.0, conviene verificar las condiciones del modelo base antes de un uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Web-Qwen3.5-9B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored
- Cuantizaciones estáticas (incluye mmproj si existe): https://huggingface.co/mradermacher/Web-Qwen3.5-9B-Uncensored-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Web-Qwen3.5-9B-Uncensored-i1-GGUF
- Guía de uso de GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
