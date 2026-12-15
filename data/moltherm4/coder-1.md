# moltherm4/coder-1

## Resumen

Zoo Coder-1 es un modelo de generación de texto especializado en programación, distribuido en el repositorio de Hugging Face `moltherm4/coder-1` y atribuido en su model card a Zoo AI (Zoo Labs Foundation Inc, organización sin ánimo de lucro 501(c)(3)). Según la documentación del autor, se construye sobre la arquitectura Qwen3-Coder-30B-A3B-Instruct, con tecnología A3B y destilación de conocimiento desde un modelo profesor de 480.000 millones de parámetros, y se distribuye principalmente en formato GGUF cuantizado.

El modelo se presenta como una solución orientada a empresa para tareas de desarrollo de software: autocompletado de código, revisión, detección y corrección de errores y refactorización. Su propuesta de valor se basa en ofrecer capacidad de nivel 30B con una huella de memoria reducida mediante cuantización GGUF, con una longitud de contexto nativa declarada de 32.768 tokens extensible a 128K.

Es relevante mencionar que el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, el tamaño del repo es de 48,5 GB y la model card contiene afirmaciones que no se acompañan de artefactos verificables (por ejemplo, el enlace de licencia apunta a `zooai/coder-1`, una organización distinta de la que aloja el repositorio). Todo lo que sigue debe leerse como información declarada por el autor, no verificada de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE derivada de Qwen3-Coder-30B-A3B-Instruct (declarada por el autor) |
| Parametros totales | 30B (declarado, nomenclatura "30B-A3B") |
| Parametros activos | 3B (declarado, nomenclatura "A3B") |
| Longitud de contexto | 32.768 tokens nativos, extensible a 128K (declarado) |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S/M/L, Q4_K_S/M, Q5_K_S/M, Q6_K, variantes IQ |
| Idiomas soportados | No disponible (la model card no lista idiomas naturales; sí lista lenguajes de programación) |
| Licencia | Apache 2.0 (con términos de uso adicionales de Zoo AI según la model card) |
| Formato de pesos | GGUF (la model card indica "Format: GGUF quantized models"); el repo declara `library_name: transformers` y 48,5 GB de tamaño |

## Arquitectura y entrenamiento

La model card describe el modelo como una construcción sobre Qwen3-Coder-30B-A3B-Instruct, una arquitectura de mezcla de expertos (MoE) con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que explica la nomenclatura "30B-A3B". El autor añade que el modelo incorpora "destilación de 480B", es decir, conocimiento destilado desde un modelo profesor de 480.000 millones de parámetros. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento.

Tampoco se detallan innovaciones técnicas concretas más allá de la propia arquitectura MoE heredada y la cuantización GGUF. La model card menciona "A3B technology" y "GGUF quantization" como rasgos diferenciales, pero no aporta detalles de implementación (por ejemplo, esquema de enrutamiento de expertos, atención lineal, decodificación especulativa o estrategia de destilación). Cualquier afirmación sobre el proceso de entrenamiento más allá de lo citado debe considerarse no disponible.

## Capacidades

- Generación de código en Python, JavaScript/TypeScript, Java, C++, Go, Rust, Swift, Kotlin, C#, Ruby, SQL, Shell, HTML/CSS, React y Vue, entre más de 50 lenguajes de programación según la model card.
- Autocompletado de código con sugerencias sensibles al contexto.
- Detección y corrección de errores con explicaciones detalladas.
- Refactorización de código con aplicación de buenas prácticas.
- Comprensión de patrones arquitectónicos complejos (declarado).
- Revisión de código ("code review") mediante el método `review` mostrado en los ejemplos de la model card.
- Generación de texto general (pipeline `text-generation`).
- No se documenta soporte explícito de tool calling, function calling, modo agente, razonamiento multi-paso, visión, audio ni modo "thinking" en la información disponible.
- Capacidades multilingües en lenguas naturales: no disponible.

## Casos de uso

- Autocompletado en IDE: el modelo puede integrarse como backend de un plugin de editor para sugerir código a partir de firmas de función y contexto inmediato, aprovechando su ventana de 32.768 tokens para incluir imports y definiciones relevantes del proyecto.
- Revisión de código en pipelines de CI/CD: con el método de revisión expuesto en la model card, puede analizar diffs o ficheros completos y señalar malas prácticas o errores antes de fusionar una pull request.
- Corrección automática de bugs: el ejemplo `fix` de la model card muestra la corrección de un algoritmo de búsqueda binaria con errores; es aplicable a tareas de reparación de funciones aisladas con explicación del cambio.
- Generación de tests unitarios: a partir de una función y su firma, el modelo puede producir casos de prueba, aprovechando su conocimiento de múltiples lenguajes y frameworks.
- Asistente de documentación técnica: generación de docstrings, comentarios y documentación de API a partir del código fuente, con temperatura baja (0,2-0,4 según las recomendaciones del autor).
- Prototipado en dispositivos con recursos limitados: las variantes Q2_K (~2 GB) y Q3_K_M (~2,5 GB) permiten ejecutar el modelo en equipos de borde o portátiles sin GPU dedicada mediante llama.cpp u Ollama.
- Despliegue en servidores de producción con la variante Q4_K_M (~3,2 GB), recomendada por el autor como equilibrio entre calidad y tamaño, sirviendo una API compatible con el endpoint `/v1/completions` mostrado en la model card.

## Benchmarks y rendimiento

Los únicos datos disponibles son los declarados en la model card, sin comparación con otros modelos ni metodología detallada:

| Benchmark | Resultado declarado |
|---|---|
| HumanEval | 89,2 % |
| MBPP | 78,5 % |
| CodeContests | 42,3 % |
| Apps | 67,8 % |

No se han publicado en la información disponible resultados comparativos frente a modelos similares, ni detalles sobre el harness de evaluación, número de muestras o configuración de decodificación empleada.

## Requisitos de hardware

- VRAM estimada según las tallas declaradas por el autor para cada cuantización GGUF: Q2_K ~2 GB, Q3_K_M ~2,5 GB, Q4_K_M ~3,2 GB, Q5_K_M ~4 GB, Q6_K ~5 GB. Estas cifras corresponden al peso de los ficheros; la VRAM real de inferencia es superior por el contexto KV y overhead del runtime.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB de VRAM para las variantes Q4_K_M y superiores, y en 4 GB para Q2_K/Q3_K_M, siempre que el contexto utilizado no sea muy largo.
- GPU recomendadas: no disponible de forma explícita en la información; por tamaño de pesos, tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090 o A100/H100 son suficientes para las variantes cuantizadas, pero el autor no publica recomendaciones.
- Opciones de despliegue mencionadas: Ollama (`ollama pull zoo/coder-1`), Zoo Desktop, Zoo Node API en el puerto 2000 con endpoint compatible con `/v1/completions`, y la librería Python `zoo` (`CoderModel.load`). El repo declara `library_name: transformers`, por lo que también sería desplegable con la pila de Transformers si los pesos están en safetensors, aunque el tamaño de 48,5 GB sugiere pesos sin cuantizar o múltiples variantes.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zoo Coder-1 (moltherm4/coder-1) | 30B totales / 3B activos (declarado) | 32.768 nativos, 128K extensible | Apache 2.0 con términos adicionales | Repo con 0 descargas, 0 likes |
| Qwen3-Coder-30B-A3B-Instruct | 30B totales / 3B activos | No disponible en esta ficha | No disponible en esta ficha | Modelo base declarado por el autor |
| Alternativas de código de ~30B (por ejemplo, familia Qwen2.5-Coder) | No disponible en la información proporcionada | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base declarado (Qwen3-Coder-30B-A3B-Instruct) y a la categoría general de modelos de código de ~30B. No hay datos suficientes en la información proporcionada para comparar rendimiento, contexto o licencia frente a alternativas concretas.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y la model card contiene afirmaciones no verificables de forma independiente (destilación desde 480B, benchmarks sin metodología). Tratar los resultados como declarados por el autor.
- El enlace de licencia de la model card apunta a `huggingface.co/zooai/coder-1`, una organización distinta de `moltherm4`, lo que introduce ambigüedad sobre la titularidad y los términos adicionales de uso.
- La licencia Apache 2.0 se acompaña de "additional Zoo AI usage terms" no detallados; revisar el fichero LICENSE antes de uso comercial.
- No se documenta el soporte de idiomas naturales ni la calidad en lenguas distintas del inglés.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso; no asumir estas capacidades en producción.
- La ventana de contexto extendida a 128K es una afirmación del autor sin detalles de cómo se logra (RoPE scaling, YaRN u otro) ni de la degradación esperada.
- Riesgo de alucinación en generación de código no verificado: como todo modelo de código, las sugerencias deben pasar por tests y revisión humana.
- Sesgos conocidos: no disponible.
- El tamaño del repo (48,5 GB) no coincide con las tallas GGUF declaradas (2-6 GB), lo que sugiere que el repo contiene múltiples variantes o pesos adicionales; verificar el contenido antes de descargar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/moltherm4/coder-1
- Organización declarada en la model card: https://huggingface.co/zooai
- Espacios declarados: https://huggingface.co/spaces/zooai
- Web de Zoo AI: https://zoo.ngo/
- Documentación: https://docs.zoo.ngo
- GitHub: https://github.com/zooai
- Discord: https://discord.gg/zooai
- Contacto: support@zoo.ngo
