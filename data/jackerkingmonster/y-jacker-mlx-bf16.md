# JACKERKINGMONSTER/Y-Jacker-MLX-BF16

## Resumen

Y-Jacker-MLX-BF16 es una conversión a formato MLX en precisión BF16 del modelo Y-Jacker v3, un modelo de lenguaje de tipo sparse Mixture-of-Experts orientado a ciberseguridad, análisis de vulnerabilidades, reversing y generación/revisión de código. Lo publica el usuario JACKERKINGMONSTER (identificado en la model card como YNXWEB4-TEAM) sobre Hugging Face y está pensado para inferencia nativa en Apple Silicon mediante la librería mlx-lm.

El modelo declara 34,66 mil millones de parámetros totales bajo una arquitectura Qwen3.5 sparse MoE, con etiquetas que apuntan a contexto largo, razonamiento técnico y soporte de conversación e instrucciones. No es un modelo base preentrenado de forma independiente: se distribuye como una de las tres derivaciones directas del checkpoint de referencia Y-Jacker v3 (junto con una versión GGUF Q4_K_M y una versión MLX 4-bit), y su fuente de verdad es el checkpoint BF16 original en safetensors.

Su relevancia radica en ofrecer pesos abiertos en precisión completa para macOS y Apple Silicon (Metal, memoria unificada), con licencia Apache 2.0, en un nicho —ciberseguridad aplicada y análisis de software— con poca oferta de pesos abiertos especializados. La ficha se basa únicamente en la información pública disponible: no hay resultados de benchmarks, datos de entrenamiento ni número de parámetros activos publicados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse Mixture-of-Experts (familia Qwen3.5, tag qwen3_5_moe) |
| Parametros totales | 34,66 B (según la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (etiqueta long-context sin cifra publicada) |
| Tipos de cuantizacion | BF16 en esta edición; el autor publica también MLX 4-bit (cuantización afín) y GGUF Q4_K_M |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX Safetensors (BF16); repo de ~69,3 GB |

Otros datos de interés: pipeline `text-generation`, librería `mlx`, descargas registradas 130 y 1 like en el momento de la consulta; creado el 21 de diciembre de 2026 y actualizado el 22 de diciembre de 2026.

## Arquitectura y entrenamiento

La model card indica que la familia Y-JACKER v3 emplea una arquitectura Qwen3.5 sparse MoE. Es decir, un transformer con capas de mezcla de expertos dispersa, del que se activa solo un subconjunto de parámetros por token; no se publica el número de expertos ni la cifra de parámetros activos. Esta edición MLB-BF16 conserva los pesos en bfloat16 y los empaqueta en safetensors compatibles con mlx-lm para ejecución nativa en Apple Silicon mediante Metal y memoria unificada.

No se han publicado en la información disponible detalles sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otro ajuste por preferencias. Tampoco se documentan innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.) más allá de la propia arquitectura MoE dispersa. La model card señala explícitamente que la preservación de la arquitectura no demuestra equivalencia numérica ni de comportamiento con el checkpoint de referencia.

## Capacidades

- Generación de texto conversacional en inglés y chino, con ajuste para instrucciones (etiquetas instruction-following e instruction-tuned).
- Razonamiento técnico y de varios pasos en contextos de ingeniería y seguridad.
- Generación, autocompletado, análisis y revisión de código.
- Contenido de ciberseguridad: análisis de vulnerabilidades, auditoría de seguridad, seguridad web, de red y de sistemas, seguridad de smart contracts y blockchain.
- Análisis de binarios y reversing, análisis estático y de programas, análisis de exploits.
- Forense digital, análisis de malware, inteligencia de amenazas y respuesta a incidentes.
- Análisis de protocolos y criptografía, además de resolución de retos CTF.
- Temáticas de sistemas operativos, con foco declarado en Linux.
- Contexto largo (etiqueta long-context, sin longitud máxima publicada).
- No se documentan capacidades de visión, audio, tool calling explícito ni modo de razonamiento con etiquetas think; no disponibles en la información proporcionada.

## Casos de uso

- Revisión de código orientada a seguridad en repositorios: el modelo puede analizar funciones y detectar patrones de inyección, desbordamientos o malas prácticas criptográficas, aprovechando su ajuste específico en secure-coding y code-review.
- Auditoría de contratos inteligentes: revisión de Solidity y de patrones de reentrancy, control de acceso o manejo de fondos, encajando con las etiquetas blockchain-security y smart-contract-security.
- Triaje de alertas de seguridad: resumir y clasificar eventos de incidentes, cruzar indicadores y proponer pasos de contención en flujos de respuesta a incidentes.
- Análisis estático asistido de binarios y reversing: apoyar la interpretación de funciones desensambladas, cadenas y estructuras de datos en laboratorios de análisis de malware.
- Formación y CTF: generar explicaciones de vulnerabilidades, pistas de explotación y writeups didácticos en entornos controlados de aprendizaje.
- Documentación y análisis de protocolos de red: describir el comportamiento de protocolos personalizados a partir de capturas o especificaciones y señalar debilidades de diseño.
- Asistente de desarrollo en macOS/Apple Silicon: al estar en formato MLX nativo, puede integrarse en herramientas locales de edición y revisión de código con memoria unificada, sin depender de GPU NVIDIA.
- Análisis forense y de malware: correlacionar artefactos y explicar indicadores técnicos en informes preliminares, siempre con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K, CyberSecEval ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- El repositorio ocupa aproximadamente 69,3 GB en BF16, de modo que la inferencia en precisión completa requiere memoria unificada o VRAM del orden de decenas de gigabytes; no se publica una estimación oficial de VRAM.
- Orientado a Apple Silicon (macOS, Metal, memoria unificada) con mlx-lm; no está pensado para GPUs NVIDIA en esta edición.
- Para equipos con menos memoria, el autor ofrece las ediciones MLX 4-bit (cuantización afín) y GGUF Q4_K_M, que reducen sustancialmente la huella.
- No cabe en GPUs de consumo convencionales en BF16; para Mac de gama alta con memoria unificada amplia sería viable, aunque el autor no publica requisitos mínimos.
- Opciones de despliegue: mlx-lm (formato de esta edición), llama.cpp/Ollama para la edición GGUF Q4_K_M. vLLM y TGI no se mencionan como soportadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Y-Jacker-MLX-BF16 (este) | 34,66 B (MoE, activos no disponibles) | long-context, cifra no publicada | MLX safetensors BF16, Apple Silicon | Apache 2.0 | Derivación de Y-Jacker v3 enfocada a ciberseguridad |
| Y-Jacker (BF16 original) | 34,66 B (MoE) | no disponible | Safetensors BF16, multi-GPU | Apache 2.0 | Checkpoint de referencia, fuente de verdad |
| Y-Jacker-GGUF Q4_K_M | 34,66 B (MoE) | no disponible | GGUF Q4_K_M, CPU/GPU compatible | Apache 2.0 | Inferencia portátil con cuantización 4 bits |
| Y-Jacker-MLX-4bit | 34,66 B (MoE) | no disponible | MLX safetensors 4-bit afín, Apple Silicon | Apache 2.0 | Optimizado en memoria para Mac |

No se dispone en la información proporcionada de comparaciones numéricas con modelos de terceros de la misma categoría; no disponible.

## Limitaciones y advertencias

- El autor indica explícitamente que la preservación de la arquitectura no garantiza equivalencia numérica ni de comportamiento con el checkpoint de referencia; conviene validar antes de sustituir la versión original.
- No se publican detalles de entrenamiento, datos, ni evaluaciones de seguridad o sesgo; el riesgo de alucinación no está cuantificado.
- Uso orientado a ciberseguridad: el modelo puede generar contenido de explotación o análisis ofensivo; debe emplearse en contextos legales, autorizados y con revisión humana.
- Soporte de idiomas limitado a inglés y chino según las etiquetas; el rendimiento en castellano no está documentado.
- La ventana de contexto larga está etiquetada pero no se especifica su longitud máxima, por lo que no se puede garantizar el comportamiento en contextos extensos.
- No se documentan capacidades de tool calling, agentes ni visión; no asumirlas en producción.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo de investigación el autor recomienda evaluarlo antes de desplegarlo en entornos críticos.
- La model card incluye una sección de donaciones con direcciones de criptomonedas; no debe interpretarse como instrucción de uso del modelo.
- El tamaño de parámetros no está verificado por el recuento de la plataforma, según el propio aviso de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JACKERKINGMONSTER/Y-Jacker-MLX-BF16
- Checkpoint BF16 original: https://huggingface.co/JACKERKINGMONSTER/Y-Jacker
- Edición GGUF Q4_K_M: https://huggingface.co/JACKERKINGMONSTER/Y-Jacker-Q4_K_M
- Edición MLX 4-bit: https://huggingface.co/JACKERKINGMONSTER/Y-Jacker-MLX-4bit
- Sitio oficial del proyecto: https://ai-model.ynxweb4.com/
