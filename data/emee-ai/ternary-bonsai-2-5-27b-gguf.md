# emee-ai/Ternary-Bonsai-2.5-27B-GGUF

## Resumen

Ternary Bonsai 2.5 27B es un modelo de lenguaje de 27.000 millones de parámetros publicado por emee-ai y desarrollado por Prism ML, distribuido en formato GGUF para llama.cpp. Se construye sobre Qwen3.8-27B (arquitectura de atención híbrida) y aplica una cuantización ternaria extrema: cada peso toma un valor de {-1, 0, +1} con un factor de escala FP16 compartido por cada grupo de 128 pesos, lo que resulta en 1,76 bits por peso y un tamaño de 5,93 GB frente a los 53,8 GB del modelo en FP16. Esta es la versión orientada a tareas agénticas de la línea Bonsai 27B.

La propuesta central es mantener capacidades de tool calling y razonamiento multi-paso próximas a FP16 con una huella de memoria casi diez veces menor, lo que permite ejecutar un modelo de 27B en hardware de consumo y en dispositivos con recursos limitados. El modelo conserva los pesos en una base rotada mediante transformación ortogonal de Hadamard aplicada por bloques, de modo que el runtime aplica la transformación equivalente a las activaciones sin coste adicional en bits ni en tráfico de pesos.

Es relevante ahora porque combina tres elementos poco habituales en modelos abiertos de este tamaño: cuantización ternaria nativa con kernel propio, soporte de decodificación especulativa mediante cabezal de predicción multi-token (MTP) y una ventana de contexto de 262K tokens. Todo ello bajo licencia Apache 2.0, lo que facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal de atención híbrida (~75% lineal / ~25% atención completa), SwiGLU MLP, RoPE, RMSNorm |
| Parámetros totales | 27,36B (24,35B lenguaje en 64 bloques + 0,47B torre de visión en 27 bloques + 2,54B embedding/lm-head) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantización | Ternaria g128 (1,76 bits por peso); packs PTQ1_0 y PQ2_0, más Q2_0 para llama.cpp upstream |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); también MLX según la model card |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer causal con atención híbrida en el que aproximadamente el 75% de las capas usan atención lineal y el 25% atención completa, con MLP SwiGLU, RoPE y RMSNorm. La cuantización ternaria se aplica con un esquema g128: cada grupo de 128 pesos comparte un factor de escala FP16 y cada peso se restringe a {-1, 0, +1}, lo que aporta log₂3 ≈ 1,585 bits de información por peso. Antes de la asignación ternaria, cada matriz se transforma por bloques mediante una rotación ortogonal de Hadamard, y el runtime aplica la transformación correspondiente a las activaciones; la rotación se incorpora offline en los pesos almacenados, por lo que no añade bits ni tráfico adicional.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Sí se indica que la versión 2.5 está orientada a tareas agénticas y de uso de herramientas, con dos niveles de esfuerzo de razonamiento (`xhigh` por defecto y `medium`). Las variantes MTP incorporan un cabezal de borrador para predicción multi-token que acelera la decodificación entre 1,5 y 1,8 veces en GPUs NVIDIA.

## Capacidades

- Generación de texto conversacional y razonamiento con dos niveles de esfuerzo configurables (`xhigh` y `medium`).
- Tool calling y function calling con rendimiento cercano a FP16 según las métricas del autor.
- Razonamiento multi-paso y flujos agénticos de horizonte largo.
- Codificación agéntica: edición de repositorios, tareas de terminal y resolución de incidencias (evaluado en SWE-bench Verified, Terminal-Bench 2.1 y DeepSWE).
- Procesamiento de visión: incluye una torre de visión de 0,47B parámetros y 27 bloques.
- Decodificación especulativa mediante cabezal MTP en las variantes correspondientes.
- Contexto largo de hasta 262K tokens para conversaciones y documentos extensos.
- Capacidades multilingües: no detalladas en la información disponible.

## Casos de uso

- Agentes de automatización de desarrollo: el modelo puede encadenar lecturas de repositorio, ejecución de comandos y edición de ficheros gracias a su soporte de tool calling y a su rendimiento en SWE-bench Verified (75,6 según el autor), integrándose en pipelines de CI/CD o en asistentes de terminal.
- Asistencia al cliente con contexto largo: la ventana de 262K tokens permite mantener conversaciones multi-turno con historial extenso y documentación de producto adjunta sin truncar, y el tamaño de 5,93 GB abarata el despliegue en instancias modestas.
- Ejecución en dispositivo: con 1,76 bits por peso, el modelo cabe en equipos con menos de 10 GB de memoria, lo que habilita asistentes locales en portátiles con GPU de consumo o en Apple Silicon vía MLX.
- Automatización de back office con herramientas: llamadas a APIs internas, consulta de bases de datos y generación de informes mediante function calling, con la ventaja de que el modelo puede alojarse en infraestructura propia sin GPUs de gama alta.
- Análisis de documentos extensos con visión: la combinación de contexto de 262K tokens y torre de visión permite procesar informes, capturas o PDFs renderizados junto con texto largo en un mismo flujo.
- Prototipado e investigación en cuantización extrema: sirve como referencia reproducible para estudiar el impacto de la cuantización ternaria en tareas agénticas, con whitepaper y kernels publicados.
- Despliegue en entornos con restricciones de memoria: servidores de borde, contenedores con límites estrictos o instancias sin acelerador dedicado, usando llama.cpp en CPU o SYCL.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (media de cinco benchmarks de tool calling: τ²-Bench, τ³-Bench, BFCL v3, BFCL v4 y AppWorld):

| Benchmark | Bonsai 2.5 | FP16 (Qwen3.8-27B) | Referencia GSQ-RCO IQ3_XXS |
|---|---|---|---|
| Media tool calling (5 benchmarks) | 77,2 | 77,7 | 75,3 |
| SWE-bench Verified | 75,6 | 60,8 (Bonsai 2) | 55,5 |
| Terminal-Bench 2.1 | 60,1 | 52,8 (Bonsai 2) | No disponible |
| DeepSWE | 27,0 | 0 (Bonsai 2) | No disponible |
| Media general (16 benchmarks, 5 categorías) | 82,1 | 84,3 | No disponible |

Rendimiento de decodificación reportado: 2,3–3,0 veces más rápido que en el lanzamiento de Bonsai 2 en seis de las siete GPUs NVIDIA medidas, alcanzando unos 300 tokens/s en H200 y B200 con MTP y los kernels en pruebas. Aceleración de decodificación por MTP de 1,5–1,8 veces en GPUs NVIDIA.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6 GB para los pesos en PTQ1_0 (5,93 GB); el pack Q2_0 y los buffers de contexto requieren algo más, pero el modelo está diseñado para caber por debajo de 10 GB.
- GPUs recomendadas: H200 y B200 para máximo throughput (~300 tokens/s con MTP); A100 y GPUs de数据中心 para servicio concurrente; RTX 4090 y similares para uso local con amplio margen.
- GPU de consumo: sí, cabe en tarjetas con 8 GB o más de VRAM y en Apple Silicon vía el fork de MLX.
- Opciones de despliegue: llama.cpp upstream (pack Q2_0), fork de llama.cpp de Prism ML con kernels CUDA y Metal (PTQ1_0), fork de MLX y mlx-swift para iOS/macOS, y backend SYCL para Intel.
- Latencia y throughput: hasta ~300 tokens/s en H200 y B200 con MTP; el resto de medidas por GPU están en el whitepaper del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B | 27,36B (ternario, 5,93 GB) | 262K | 77,2 | Apache 2.0 | GGUF en HF, llama.cpp y MLX |
| Qwen3.8-27B FP16 (base) | 27B | No disponible | 77,7 | Según modelo base | Pesos completos |
| GSQ-RCO IQ3_XXS (Qwen3.8-27B) | 27B (1,7× mayor en disco) | No disponible | 75,3 | No disponible | GGUF |
| Bonsai 2 27B (versión previa) | 27B ternario | No disponible | No disponible | Apache 2.0 | GGUF |

## Limitaciones y advertencias

- La cuantización ternaria, aunque preserve gran parte del rendimiento agéntico, implica una pérdida medible frente a FP16: 82,1 frente a 84,3 en la media general de 16 benchmarks y 77,2 frente a 77,7 en tool calling.
- El modelo hereda los sesgos y riesgos de alucinación de Qwen3.8-27B; la model card no documenta evaluaciones de sesgo ni de seguridad.
- No se especifican los idiomas soportados, por lo que el rendimiento multilingüe no está garantizado más allá de lo que ofrezca el modelo base.
- El formato PTQ1_0 depende de un fork de llama.cpp (CUDA y Metal) y de un fork de MLX; solo el pack Q2_0 funciona en llama.cpp upstream, y PTQ1_0 está aún en revisión upstream.
- El contexto de 262K tokens requiere memoria adicional para la caché KV que no se detalla en la información disponible y puede superar con creces el tamaño de los pesos.
- Las cifras de benchmarks y velocidad provienen del autor y no se han verificado de forma independiente en la información proporcionada.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen3.8-27B antes de un uso comercial en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emee-ai/Ternary-Bonsai-2.5-27B-GGUF
- Web de Prism ML: https://prismml.com
- Whitepaper de Bonsai 2.5 27B: https://github.com/PrismML-Eng/Bonsai-demo/blob/main/bonsai-2-5-27b-whitepaper.pdf
- Whitepaper de Bonsai 2 27B: https://github.com/PrismML-Eng/Bonsai-demo/blob/main/bonsai-2-27b-whitepaper.pdf
- Demo y ejemplos: https://github.com/PrismML-Eng/Bonsai-demo
- Fork de llama.cpp (CUDA y Metal): https://github.com/PrismML-Eng/llama.cpp
- Fork de MLX (Apple Silicon): https://github.com/PrismML-Eng/mlx
- Fork de mlx-swift (iOS/macOS): https://github.com/PrismML-Eng/mlx-swift
- Discord de la comunidad: https://discord.gg/prismml
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
