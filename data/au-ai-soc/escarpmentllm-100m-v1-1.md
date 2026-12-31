# au-ai-soc/EscarpmentLLM-100M-v1.1

## Resumen
EscarpmentLLM-100M-v1.1 es un checkpoint de investigación de tipo chat publicado por Australian AI Society (au-ai-soc) en Hugging Face y distribuido en formato MLX/SafeTensors. Es un modelo de lenguaje pequeño de 99.980.928 parámetros (aproximadamente 100M), con una arquitectura de tipo transformer recurrentizado con mezcla de expertos (MoE) y tokenizador propio de 16.384 entradas. Su contexto efectivo es de solo 512 tokens compartidos entre prompt, historial de conversación y respuesta, lo que lo identifica como un ejercicio de investigación sobre modelos muy compactos.

El modelo parte de un entrenamiento en inglés (libros y Wikipedia), seguido de una fase de continuación sobre pasajes australianos y una fase de ajuste supervisado con conversaciones, para terminar en una pasada de DPO (optimización directa de preferencias) sobre 4.120 pares construidos. Es relevante ahora como ejemplo reproducible de post-entrenamiento aplicado a un modelo de escala mínima: el propio autor documenta los resultados de DPO, las métricas de perplejidad y un fallo factual significativo, lo que lo convierte en un caso útil para estudiar metodologías de alineamiento y sus límites en modelos de 100M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con reutilización de bloques (8 bloques procesados dos veces), MoE con 8 expertos y experto compartido, tablas de n-gramas hasheadas (4 bigramas y 4 trigramas) |
| Parametros totales | 99.980.928 |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens (prompt, historial y respuesta comparten ventana) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (exportación FP32, 170 tensores); librería mlx |

## Arquitectura y entrenamiento
La arquitectura de V1.1 procesa cada token a través de los mismos ocho bloques transformer en dos pasadas, combinando atención con una mezcla de expertos que enruta cada token a dos de ocho expertos y a un experto compartido. Además, incorpora cuatro tablas de bigramas y cuatro de trigramas hasheadas que suministran características n-grama. El tokenizador es propio, en inglés y en minúsculas, con 16.384 entradas. El autor advierte que los tres checkpoints comparados (SA, DPO-SA y DPO-expanded) comparten esta arquitectura, por lo que la comparación no aísla el efecto de los expertos ni de las tablas n-grama.

El entrenamiento tuvo cuatro fases: pretraining en inglés desde cero durante 81.494 actualizaciones (333.799.424 tokens objetivo, libros y Wikipedia), continuación australiana con 832 actualizaciones (16.107 pasajes australianos y 130 pasajes de enseñanza), ajuste supervisado sobre 231.759 conversaciones y 44.519.966 tokens de respuesta durante 34.764 actualizaciones, y una pasada de DPO sobre 4.120 pares de preferencia (2.048 contrastes factuales australianos, 1.024 pares de relevancia, 1.024 pares de repetición y 24 pares basados en fallos revisados), con batch de 8, beta 0,1, tasa de aprendizaje pico de 0,000001 y semilla 42. Las etiquetas `dpo` y `mixture-of-experts` figuran en la ficha.

## Capacidades
- Generación de texto en inglés en modo conversacional, con ventana de 512 tokens.
- Ajuste por preferencias (DPO) para favorecer respuestas preferidas sobre pares de contraste.
- Manejo básico de diálogo multi-turno limitado por el tamaño de contexto: el runner eliminación de los intercambios más antiguos completos cuando se llena.
- Decodificación greedy en el script de referencia `scripts/chat_v11.py`, con límite de tokens configurable.
- Funciones de control de sesión: `/reset` para limpiar la conversación y `/quit` para salir.
- Escritura y ejecución en Mac con Apple silicon mediante MLX y Metal.
- Enrutamiento MoE con experto compartido para reducir cómputo por token.

No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni razonamiento explícito.

## Casos de uso
- Experimentos de investigación sobre alineamiento en modelos de escala muy reducida: reproducción del proceso SA a DPO con pares de preferencia y evaluación por perplejidad, como hace el propio autor.
- Estudio de técnicas de compresión y arquitecturas eficientes: el uso repetido de 8 bloques y el enrutamiento MoE con experto compartido permiten medir el impacto de la reutilización de capas en modelos de 100M.
- Investigación sobre tokenizadores propios en inglés: el vocabulario de 16.384 entradas y el tratamiento en minúsculas del tokenizador sirven para analizar el equilibrio entre longitud de secuencia y cobertura léxica.
- Desarrollo de runners locales en Apple silicon: el proyecto incluye un runner en Rust + MLX, útil para ilustrar el proceso de portabilidad de pesos y verificación de logits (los 16.384 logits de siguiente token coincidieron con el checkpoint de entrenamiento).
- Auditoría de fallos factuales y sesgos: el propio autor reporta que 39 preguntas factuales no obtuvieron coincidencia exacta con la respuesta de referencia y que la pregunta sobre Wollongong se respondió con Northern Territory en vez de New South Wales; sirve como caso de estudio de evaluación cualitativa rigurosa.
- Análisis de la interacción entre corpus australiano y sesgo geográfico: los pasajes australianos añadidos en la fase A1 (16.107) permiten estudiar cómo la continuación sobre un dominio limitado afecta a la coherencia factual.

## Benchmarks y rendimiento
| Checkpoint | Respuesta preferida en primer lugar | Perplejidad de respuesta | Perplejidad en respuestas factuales |
|---|---:|---:|---:|
| SA (supervisado) | 329/512 | 11,16949 | 45,33931 |
| DPO-SA (128 actualizaciones) | 331/512 | 11,16956 | 45,92007 |
| DPO-expanded (515 actualizaciones, publicado) | 342/512 | 11,23542 | 49,19297 |

La perplejidad se midió sobre 2.327.782 tokens de respuesta en 10.677 conversaciones de validación; el subconjunto factual comprende 379 tokens de respuesta en 39 conversaciones. La coincidencia exacta de respuestas generadas con la referencia fue 0 de 39 preguntas factuales, con decodificación greedy y límite de 32 tokens nuevos. Los pares se puntuaron comparando log-probabilidades sumadas de dos respuestas con token de fin incluido; la longitud de la respuesta puede influir en la medida. El autor indica que estos resultados son sobre pares construidos y no establecen preferencia usuario sobre respuestas generadas.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: pesos FP32 de 99.980.928 parámetros, aproximadamente 400 MB en disco según el tamaño del repositorio (0,4 GB); la ocupación en memoria dependerá del runner y de los buffers de MLX.
- GPU recomendadas: no disponible; el flujo oficial asume Apple silicon (Macs con Metal).
- Cabe en GPU de consumidor por tamaño de pesos, aunque solo está soportado en el runner descrito para Apple silicon.
- Opciones de despliegue documentadas: runner propio en Rust + MLX (`rust-mlx/build.sh --features v11`) y script Python `scripts/chat_v11.py`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| EscarpmentLLM-100M-v1.1 | 99.980.928 | 512 | Transformer recurrente + MoE + n-gramas | no disponible | Hugging Face (MLX/SafeTensors) |
| EscarpmentLLM-100M (V1) | no disponible en la información | no disponible | misma arquitectura según la ficha | no disponible | Hugging Face |
| Alternativas de ~100M (por ejemplo, SmolLM-family) | no disponible | no disponible | no disponible | no disponible | no disponible |

En la información proporcionada solo consta el modelo V1 original y el modelo comparado SA/DPO del mismo proyecto; no hay cifras de terceros para comparar.

## Limitaciones y advertencias
- Ventana de contexto muy corta (512 tokens compartidos entre prompt, historial y respuesta): las conversaciones largas pierden contexto y el runner elimina intercambios antiguos.
- Solo inglés y tokenizador en minúsculas; no se documenta soporte multilingüe.
- Elevada propensión a inventar hechos: el autor informa de que ninguna de las 39 respuestas generadas coincidió con la referencia y de un error explícito sobre Wollongong (ubicado en Northern Territory en lugar de New South Wales).
- Puede repetirse y misrepresentar comunidades; el autor declara que no puede hablar en nombre de pueblos aborígenes ni de las poblaciones de las islas del Estrecho de Torres, y que los registros de entrenamiento no establecen aval comunitario.
- El DPO se ejecutó sobre pares construidos; las métricas de preferencia y la perplejidad empeorada en respuestas factuales (de 45,33931 a 49,19297) indican un compromiso entre alineamiento y precisión factual.
- La licencia no está disponible, por lo que no se puede asumir uso comercial permitido.
- Requiere Mac con Apple silicon, Xcode, Metal, CMake, Rust estable ≥1.99 y Python 3; el bundle necesita el tokenizador y el runner específicos de V1.1.
- No apto para producción: es un checkpoint de investigación de 100M con contexto de 512 tokens y sin exponent de cuantización documentado.

## Enlaces
- [Hugging Face: au-ai-soc/EscarpmentLLM-100M-v1.1](https://huggingface.co/au-ai-soc/EscarpmentLLM-100M-v1.1)
- [Modelo V1 original](https://huggingface.co/au-ai-soc/EscarpmentLLM-100M)
- [Datos de evaluación](https://huggingface.co/au-ai-soc/EscarpmentLLM-100M-v1.1/blob/main/evaluation.json)
- [Checksums](https://huggingface.co/au-ai-soc/EscarpmentLLM-100M-v1.1/blob/main/checksums.json)
- [Repositorio GitHub del proyecto](https://github.com/ausaisoc/modelTrainingSample/tree/589578a6058620546eb0ec90d44c2498d22b7d62)
- [Dataset Project Gutenberg](https://huggingface.co/datasets/manu/project_gutenberg)
- [Dataset Wikipedia](https://huggingface.co/datasets/wikimedia/wikipedia)
- Dataset Smol-Smoltalk: no disponible el enlace completo en la información proporcionada (referencia `HuggingFaceTB/smol-smoltalk`)
