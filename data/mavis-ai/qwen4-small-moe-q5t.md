# mavis-ai/Qwen4-Small-MoE-Q5T

## Resumen

Qwen4-Small-MoE-Q5T es una cuantización de tipo Q5T del modelo multimodal Qwen4-35B-A3B, desarrollada por mavis-ai para su sistema cognitivo local R.E.V.I.S. sobre Apple silicon. El modelo base, obra del equipo Qwen de Alibaba, es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, que combina 30 capas Gated DeltaNet con 10 capas de Qwen Sparse Attention y añade una tabla de embeddings de n-gramas de 20.000 millones de parámetros y un módulo MTP de 2.000 millones para decodificación especulativa.

Esta variante no es un fine-tune: es una derivación cuantizada sin datos de calibración (data-free) de los pesos BF16 oficiales, redistribuida bajo licencia Apache 2.0. Los expertos enrutados se almacenan como tensores con codificación trellis de 5 bits por peso, mientras que el resto de matrices lineales del modelo de texto usan cuantización afín de 8 bits con grupo de 64. El resultado ocupa 24,23 GB en lugar de los aproximadamente 70 GB de los pesos BF16, lo que lo hace viable en equipos Mac de gama alta.

La peculiaridad principal es que el modelo **no funciona en mlx-lm, mlx-vlm, transformers ni vLLM**. Requiere el motor de inferencia propio de R.E.V.I.S. v1.3.5 o superior sobre macOS 27, y necesita además un repositorio separado con la tabla de n-gramas (Q8 o BF16) colocado junto al directorio del modelo. Con 617 descargas y creado en diciembre de 2026, es un artefacto muy específico para un ecosistema cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention, cada una seguida de mezcla de expertos |
| Parametros totales | 35B en el modelo base; 16.199.817.107 en los safetensors de este repo (expertos trellis + lineales 8-bit); más 20B de tabla n-grama (repo aparte) y 2B de MTP |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido, de 256 totales) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | Q5T: expertos enrutados trellis 5 bits; resto de lineales 8-bit afín grupo 64; router, gates, normas y torre de visión en BF16; caché KV en 8 bits en runtime |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (trellis-coded), más tokenizer tiktoken y ficheros de configuración |

Otros datos técnicos: tamaño oculto 2048, tamaño intermedio de experto 512, vocabulario 248320, 40 capas totales. Tamaño del repo 25,4 GB; pesos 24,23 GB (22,6 GiB). Borrador MTP incluido: 1,14 GB. Tabla n-grama: 160.003.584 filas de 128 valores, leída en la capa 2.

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que alterna capas de atención lineal (Gated DeltaNet, 30 capas) con capas de atención dispersa (Qwen Sparse Attention, 10 capas). Cada capa va seguida de un bloque MoE con 256 expertos enrutados, de los que se activan 8 por token más 1 experto compartido, con tamaño intermedio de 512. Esta combinación busca reducir el coste de atención en contextos largos (hasta 1.048.576 tokens) manteniendo capacidad de modelado.

La innovación más destacable es la tabla de embeddings de n-gramas de 20.000 millones de parámetros (bigramas y trigramas) leída en la capa 2, que actúa como memoria léxica masiva. El módulo MTP (Multi-Token Prediction) de 2.000 millones se usa como borrador para decodificación especulativa, acelerando la generación. Esta variante Q5T no aplica ningún entrenamiento ni calibración: es una transformación puramente de compresión sobre los pesos BF16 de la revisión `c06f0c19d9411aba77f8d5948f69ae825c7161cb`, con reajuste por mínimos cuadrados de escalas y sesgos en los lineales 8-bit.

## Capacidades

- Generación de texto multimodal: acepta texto, imágenes y vídeo como entrada (pipeline `image-text-to-text`).
- Razonamiento y matemáticas: capacidad inferida del modelo base, sin benchmarks publicados en esta ficha.
- Generación de código: soportada por el modelo base, sin datos específicos disponibles.
- Tool calling / function calling: no documentado explícitamente en la información disponible.
- Agentes multi-paso: el modelo está diseñado para R.E.V.I.S., un "Cognitive OS" orientado a IA multi-agéntica local, por lo que el soporte de agentes es un objetivo de diseño del ecosistema.
- Decodificación especulativa: incluye borrador MTP (`Qwen4-35B-A3B-Draft-Q8` + `ProposalHead`) para acelerar la inferencia.
- Capacidades multilingües: no disponibles.
- Modo thinking: no documentado en la información disponible.

## Casos de uso

- Asistentes locales en Mac de gama alta: el modelo está empaquetado para R.E.V.I.S. sobre Apple silicon, de modo que un usuario puede ejecutar un MoE de 35B con contexto de 1M tokens sin conexión a la nube, aprovechando la cuantización Q5T para reducir el peso a 24 GB.
- Procesamiento de documentos largos con imágenes: gracias a la ventana de 1.048.576 tokens y a la entrada de imagen y vídeo, puede resumir contratos, informes o manuales extensos con figuras intercaladas en una sola pasada.
- Análisis de vídeo y transcripción visual: la torre de visión en BF16 y la entrada de vídeo permiten describir escenas, extraer texto de fotogramas o responder preguntas sobre material audiovisual.
- Pipelines multi-agente locales: integrado en R.E.V.I.S., puede actuar como motor de razonamiento de agentes que coordinan tareas en el escritorio del usuario, con la decodificación especulativa del MTP reduciendo la latencia por token.
- Generación asistida de código en entorno de desarrollo local: con contexto largo puede mantener repositorios completos en memoria y responder consultas sobre ellos, aunque el tool calling no está documentado.
- Investigación en cuantización: sirve como caso de estudio de compresión trellis de 5 bits sobre MoE con decodificación especulativa, útil para quienes estudian técnicas de cuantización extrema sin calibración.
- Prototipado de asistentes con memoria léxica: la tabla de n-gramas de 20B puede aprovecharse para tareas de recuperación léxica o corrección, aunque su uso está atado al motor R.E.V.I.S.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que las cifras de KLD y velocidad se midieron con la tabla n-grama Q8, pero no incluye los valores numéricos en el extracto proporcionado.

## Requisitos de hardware

- VRAM/espacio unificado estimado: 24,23 GB para los pesos del modelo, más 23,04 GB (tabla n-grama Q8) o 40,96 GB (tabla BF16), más caché KV en 8 bits. En total, entre 47 y 65 GB de memoria unificada solo para pesos y tabla.
- GPU recomendadas: Apple silicon con memoria unificada de 64 GB o más (M-series Max/Ultra). No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no en el sentido habitual; requiere Apple silicon de gama alta y el motor R.E.V.I.S. No funciona en CUDA.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.5 o superior sobre macOS 27 o posterior. No compatible con vLLM, llama.cpp, Ollama, TGI, transformers ni mlx-lm/mlx-vlm.
- Latencia y throughput: no disponibles; la model card indica que se midieron con la tabla Q8 pero no publica cifras en el extracto.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-Small-MoE-Q5T (este) | 35B (+20B n-grama +2B MTP) | 3B | 1.048.576 | Apache 2.0 | Solo R.E.V.I.S. en macOS 27+ |
| Qwen4-35B-A3B (base) | 35B (+20B n-grama +2B MTP) | 3B | 1.048.576 | Apache 2.0 | Pesos BF16, ecosistema estándar |
| Otros MoE de ~35B con 3B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks para comparar rendimiento con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: no funciona en mlx-lm, mlx-vlm, transformers ni vLLM; solo en R.E.V.I.S. v1.3.5+ sobre macOS 27+, lo que limita enormemente su portabilidad.
- Dependencia externa obligatoria: sin un repositorio de tabla n-grama (Q8 o BF16) colocado junto al directorio, la carga se rechaza con el código `unsupportedProfile`. Una tabla colocada dentro del directorio del modelo tampoco se lee.
- Requisito de memoria elevado: pesos más tabla n-grama suman entre 47 y 65 GB, lo que excluye equipos con menos de 64 GB de memoria unificada.
- Cuantización sin calibración: al ser data-free, la pérdida de calidad frente al BF16 no está cuantificada en la información disponible; puede haber degradación en tareas sensibles.
- Sesgos conocidos: no documentados en la información disponible; hereda los del modelo base Qwen4-35B-A3B.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede producir contenido plausible pero falso, especialmente en contextos muy largos.
- Idiomas soportados: no disponibles, lo que impide garantizar cobertura multilingüe.
- Licencia: Apache 2.0 permite uso comercial, pero mavis-ai no reclama propiedad sobre el modelo y los derechos subyacentes permanecen con el equipo Qwen.
- Uso en producción: atado a un motor propietario y a una versión concreta de macOS; cualquier cambio en R.E.V.I.S. o en el formato trellis puede romper la compatibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mavis-ai/Qwen4-Small-MoE-Q5T
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla n-grama Q8 (estándar): https://huggingface.co/mavis-ai/Qwen4-Small-NGram-Q8
- Tabla n-grama BF16: https://huggingface.co/mavis-ai/Qwen4-Small-NGram
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X de mavis-ai: https://x.com/mavis_ai_jp
