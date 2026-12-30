# AlgoDriveAI/Inferno-Exp-1.7

## Resumen

Inferno-Exp-1.7 es un modelo de lenguaje base de tipo decoder-only desarrollado por AlgoDriveAI, con 393.610.240 parámetros únicos y una ventana de contexto de 4.096 tokens. Se trata de la continuación de la línea de entrenamiento Deep400M iniciada con Inferno-Exp-1.6 y está especializado en aritmética y problemas matemáticos planteados en lenguaje natural, ámbito en el que alcanza un 85,70 % de precisión normalizada en ArithMark 3.0.

El modelo emplea una arquitectura transformer con atención grouped-query (GQA) de 16 cabezas de consulta y 4 de clave/valor, RoPE con base 10000 y bloques SwiGLU de anchura interna 2816. El vocabulario es de 32.064 tokens, basado en el tokenizador de Mistral con añadidos propios del entrenamiento, y los pesos de entrada y salida están atados. La versión publicada corresponde al checkpoint `32_indx.pt` en el paso 275.000.

Su relevancia actual radica en que ofrece un modelo pequeño, con licencia Apache 2.0 y pesos en abierto, orientado a tareas de razonamiento aritmético y continuación de texto, con una mejora de entre 2,6 y 4,6 puntos respecto a la versión anterior en los cinco benchmarks declarados. No obstante, es un modelo base sin ajuste por instrucciones ni plantilla de chat, y la implementación personalizada incluida no implementa caché KV, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA (16 cabezas Q / 4 KV, dimensión de cabeza 64), RoPE half-split, SwiGLU |
| Parametros totales | 393.610.240 (embeddings atados: 32.833.536 + 32 bloques: 360.775.680 + normalización final: 1.024) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos en float32; no se declaran versiones GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (float32); requiere `custom_code` y `trust_remote_code=True` |

Datos adicionales de arquitectura: 32 capas × anchura 1024, anchura interna de feed-forward 2816, vocabulario de 32.064 tokens con tokenizador de Mistral ampliado, embeddings de entrada y salida atados. El repositorio ocupa 1,6 GB.

## Arquitectura y entrenamiento

Inferno-Exp-1.7 es un transformer decoder-only de 32 capas y anchura 1024, con atención grouped-query de 16 cabezas de consulta y 4 de clave/valor (dimensión de cabeza 64), codificación posicional RoPE de cabeza completa con división a la mitad y base 10000, y bloques feed-forward SwiGLU con anchura interna 2816. Los pesos de la matriz de embedding y de la cabeza de salida están atados, por lo que el total de parámetros únicos asciende a 393.610.240. El checkpoint publicado corresponde a `32_indx.pt`, paso 275.000, índice de época 1, y se exporta desde un entrenador propio de AlgoDriveAI.

El conjunto de entrenamiento declarado es AlgoDriveAI/SLM_v6, aunque la model card no detalla el número de tokens ni la composición del dataset. No se menciona el uso de RLHF, DPO ni ninguna otra fase de alineación posterior al preentrenamiento, lo que concuerda con su naturaleza de modelo base. La innovación técnica destacable es la evaluación específica de continuación aritmética sobre ArithMark 3.0, un benchmark de problemas matemáticos en lenguaje natural, junto con una implementación personalizada de Transformers que valida la carga estricta de tensores y compara los logits con el entrenador original.

Una limitación técnica relevante es que la implementación incluida no implementa caché KV: la generación relee el contexto completo en cada paso, lo que reduce el rendimiento en secuencias largas. El proceso de exportación verifica la carga de tensores, compara logits con el entrenador y puntúa el modelo exportado en ArithMark.

## Capacidades

- Generación de texto por continuación (modelo base, sin plantilla de chat ni ajuste por instrucciones).
- Razonamiento aritmético y resolución de problemas matemáticos en lenguaje natural, su especialidad declarada (85,70 % en ArithMark 3.0).
- Continuación de texto en inglés con coherencia notable para su tamaño, según el autor.
- Capacidades de razonamiento de sentido común y conocimiento general limitadas: HellaSwag 33,68 %, ARC-Easy 51,60 %, ARC-Challenge 34,04 % y PIQA 64,47 % en modo zero-shot.
- Sin soporte declarado de tool calling, function calling, agentes ni razonamiento multi-paso.
- Sin capacidades multimodales (visión, audio) ni modo de pensamiento explícito.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Generación de problemas aritméticos y ejercicios de matemáticas: el modelo puede continuar enunciados de problemas y proponer soluciones, aprovechando su entrenamiento específico y su 85,70 % en ArithMark 3.0.
- Investigación sobre modelos de lenguaje pequeños: su tamaño (393,6 M de parámetros) y su licencia Apache 2.0 lo hacen adecuado como banco de pruebas para experimentos de preentrenamiento y evaluación en aritmética.
- Evaluación de técnicas de cuantización y destilación: al publicarse en float32 y con una implementación propia, sirve como referencia para medir el impacto de la cuantización en tareas matemáticas.
- Prototipado de sistemas de tutoría aritmética en inglés: puede integrarse en un pipeline de generación condicionada por prompt para producir explicaciones paso a paso de operaciones básicas.
- Filtrado y puntuación de continuaciones: su capacidad de continuación de texto permite usarlo como modelo de scoring para clasificar o priorizar respuestas candidatas en tareas de razonamiento aritmético.
- Educación e investigación en entornos con recursos limitados: al caber en GPUs de consumo, puede desplegarse en laboratorios sin infraestructura de gran escala para experimentos de generación de texto en inglés.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (todos marcados como `verified: false`, salvo la verificación de ArithMark durante la exportación):

| Benchmark | Inferno-Exp-1.6 | Inferno-Exp-1.7 | Cambio (puntos) |
|---|---:|---:|---:|
| ArithMark 3.0 (acc_norm \| acc) | 83,10 % | 85,70 % \| 85,60 % | +2,60 |
| HellaSwag (acc_norm, 0-shot) | 29,80 % | 33,68 % | +3,88 |
| ARC-Easy (acc_norm, 0-shot) | 47,01 % | 51,60 % | +4,59 |
| ARC-Challenge (acc_norm, 0-shot) | 30,12 % | 34,04 % | +3,92 |
| PIQA (acc_norm, 0-shot) | 60,45 % | 64,47 % | +4,02 |

Notas del autor: el resultado de ArithMark se verificó durante la exportación; las cuatro puntuaciones de lenguaje son evaluaciones de entrenamiento sobre el conjunto completo registradas en el paso 275.000, no una nueva ejecución post-exportación. La versión anterior usaba tamaño de lote 16 en la evaluación de lenguaje; esta usa 8. El autor calcula un Open SLM Intelligence Index de 32,02 con su fórmula local, sin que sea una clasificación oficial de leaderboard.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 1,6 GB solo de pesos, más el estado de la activación y la relectura completa del contexto en cada paso (sin caché KV), lo que aumenta el consumo en secuencias largas.
- Cabe en GPUs de consumo: cualquier tarjeta con 4 GB o más de VRAM debería poder ejecutarlo en float32; en T4 (Colab) el autor indica que funciona, y en CPU también es viable aunque más lento.
- GPUs recomendadas: T4, RTX 3060 o superiores para uso interactivo; A100/H100 no son necesarios dado el tamaño.
- Opciones de despliegue: Transformers 4.57.6 con `trust_remote_code=True` (implementación propia incluida), más una demo Gradio para Colab. No se declaran soporte para vLLM, llama.cpp, Ollama ni TGI, y la ausencia de versiones GGUF impide el despliegue directo en llama.cpp.
- Latencia y throughput: no disponibles. El autor advierte de que la generación sin caché KV relee el contexto en cada paso, por lo que el rendimiento decae con la longitud de la secuencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inferno-Exp-1.7 | 393,6 M | 4.096 | ArithMark 85,70 %; HellaSwag 33,68 %; PIQA 64,47 % | Apache 2.0 | Hugging Face, pesos float32 |
| Inferno-Exp-1.6 | 393,6 M (misma línea) | No disponible | ArithMark 83,10 %; HellaSwag 29,80 %; PIQA 60,45 % | Apache 2.0 | Hugging Face |
| Otros modelos de ~400 M comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada solo permite comparar con la versión anterior de la misma línea. No se dispone de datos de modelos externos de tamaño o tarea similares en la información disponible.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones ni plantilla de chat: no responde a instrucciones en el sentido conversacional y requiere prompts de continuación.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Ventana de contexto limitada a 4.096 tokens.
- Riesgo de alucinación propio de un modelo de 393 M de parámetros: los resultados en HellaSwag (33,68 %) y ARC-Challenge (34,04 %) indican conocimiento general y razonamiento de sentido común muy limitados.
- La implementación personalizada no incluye caché KV, lo que penaliza el rendimiento en generación y puede hacer inviable su uso en producción con secuencias largas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor del modelo; debe auditarse antes de desplegar.
- Los resultados de lenguaje son evaluaciones de entrenamiento en el paso 275.000, no una ejecución independiente post-exportación, y están marcados como no verificados.
- Solo se publican pesos en float32; no hay versiones cuantizadas oficiales, lo que limita el despliegue en entornos con herramientas que requieran GGUF.
- La licencia Apache 2.0 permite uso comercial, pero no se han publicado evaluaciones de seguridad, sesgos ni robustez.
- El tamaño del repositorio (1,6 GB) y la ausencia de versiones cuantizadas dificultan el despliegue en dispositivos con poca memoria.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/AlgoDriveAI/Inferno-Exp-1.7)
- [Inferno-Exp-1.6](https://huggingface.co/AlgoDriveAI/Inferno-Exp-1.6)
- [Dataset AlgoDriveAI/SLM_v6](https://huggingface.co/datasets/AlgoDriveAI/SLM_v6)
- [AxiomicLabs/Arithmark-3.0](https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0)
- [Google Colab](https://colab.research.google.com/)
