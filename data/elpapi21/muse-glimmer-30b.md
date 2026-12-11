# Elpapi21/Muse-Glimmer-30B

## Resumen

Muse Glimmer-30B es un modelo de lenguaje causal multimodal de aproximadamente 29,6 mil millones de parámetros desarrollado por Meta Superintelligence Lab y publicado bajo licencia Apache 2.0. Está diseñado específicamente para tareas agénticas autónomas ejecutadas en hardware de consumo, sin necesidad de infraestructura en la nube ni acceso a red. Combina razonamiento multi-paso, uso fiable de herramientas, comprensión multimodal y recuperación ante fallos en un único modelo.

La arquitectura es un transformer causal denso con atención híbrida (patrón local-local-local-global con ventana deslizante de 2048 tokens), GQA con ratio 16:1 y un codificador de percepción ViT-G/14 de unos 1,8 mil millones de parámetros para entrada de imágenes. El contexto alcanza 131.072 tokens o más, y el vocabulario es de 202.048 tokens.

Su relevancia actual radica en la optimización para despliegue local: mediante cuantización a 4 bits el modelo cabe en 24-32 GB de VRAM con degradación mínima (0,2%-1,0% en 15 benchmarks), e incorpora decodificación especulativa con un drafter DFlash que multiplica por 3,1 la velocidad en una RTX 5090. La fecha de corte de conocimiento es el 4 de enero de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14) |
| Parámetros totales | ~29,6B (incluye codificador visual de ~1,8B); 29.776.626.688 según safetensors |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072+ tokens |
| Tipos de cuantización | Full precision, K-Quant-Dynamic (objetivo 32 GB VRAM), K-Quant-17GB (objetivo 24 GB VRAM) |
| Idiomas soportados | Entrenado en más de 100 idiomas (lista específica no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo emplea un transformer causal denso de 52 capas con dimensión oculta de 6656, FFN SwiGLU con dimensión intermedia de 19.968 y 32 cabezas de consulta frente a 2 de clave-valor (GQA 16:1) con dimensión de cabeza 128. La atención sigue un patrón repetido [Local, Local, Local, Global] con ventana deslizante de 2048 tokens y atención con compuertas (gated attention). La codificación posicional es RoPE con theta 500.000, aplicada solo en las capas locales. El codificador de percepción es un ViT-G/14 de 50 capas, anchura 1536 y parche de 14, con hasta 4096 tokens visuales por imagen.

Los datos de entrenamiento provienen de contenido multimodal de fuentes públicas, datos de terceros e información de productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta. El modelo es un destilado de Muse Spark. La model card no detalla el número de tokens de entrenamiento ni si se aplicaron etapas explícitas de RLHF o DPO. Como innovaciones destacables, incorpora decodificación especulativa mediante un drafter DFlash de 5 capas que predice bloques de 16 tokens en una sola pasada, verificado en paralelo por el modelo principal, y un modo de esfuerzo de razonamiento controlable que permite ajustar la relación calidad-velocidad.

## Capacidades

- Generación de texto y razonamiento multi-paso sobre horizontes largos, manteniendo planes coherentes en flujos de trabajo extendidos.
- Comprensión multimodal de entrada: acepta texto e imágenes intercalados (capturas de pantalla, gráficos, documentos) mediante el codificador de percepción; la salida es solo texto.
- Uso fiable de herramientas y function calling con esquemas precisos a lo largo de flujos prolongados.
- Recuperación ante fallos: diagnostica errores de llamadas a herramientas y reintenta en lugar de detenerse.
- Finalización de tareas agénticas de extremo a extremo, incluida escritura y depuración de código.
- Compatibilidad con scaffolds de orquestación agéntica como OpenClaw y Hermes Agent.
- Esfuerzo de razonamiento controlable para equilibrar calidad y velocidad.
- Capacidades multilingües sobre más de 100 idiomas.
- Decodificación especulativa integrada para acelerar la generación manteniendo la calidad de salida.

## Casos de uso

- Agentes autónomos locales de escritorio: el modelo puede orquestar llamadas a herramientas del sistema operativo y recuperarse de fallos sin conexión a red, aprovechando su ventana de 131.072 tokens para mantener el estado de la tarea.
- Automatización de soporte técnico multi-turno: gestiona conversaciones largas con contexto extenso e interpreta capturas de pantalla o documentos adjuntos por el usuario gracias al codificador visual.
- Generación y depuración de código en pipelines de CI/CD: su soporte de tool calling y su rendimiento en SWE-Bench lo hacen adecuado para resolver issues y escribir parches dentro de scaffolds agénticos.
- Análisis de documentos y gráficos: extrae información de informes con tablas y figuras combinando entrada de imagen con razonamiento textual en una sola pasada.
- Investigación asistida (DeepSearch): resuelve consultas que requieren múltiples pasos de búsqueda y síntesis sobre resultados intermedios.
- Despliegue en estaciones de trabajo con GPU de consumo: con cuantización K-Quant-17GB cabe en 24 GB de VRAM, permitiendo prototipado agéntico en una RTX 4090 o similar sin costes de nube.
- Asistentes de accesibilidad o automatización de interfaz: interpreta capturas de pantalla para navegar aplicaciones y ejecutar acciones mediante herramientas.

## Benchmarks y rendimiento

La model card menciona evaluación en DeepSearch QA, MCP-Atlas, τ3-Bench y SWE-Bench, pero no publica cifras numéricas de resultados en la información disponible.

Datos de velocidad de generación (K-Quant-17GB con drafter DFlash cuantizado, batch size 1, decodificación greedy):

| GPU | Sin especulación (tok/s) | Con DFlash (tok/s) | Aceleración |
|---|---|---|---|
| Nvidia RTX 5090 | 74,9 | 233,4 | 3,1x |
| Apple M4 Max | 23,7 | 37,8 | 1,5x |
| Apple M5 Max | 26,6 | 50,2 | 1,8x |

Degradación por cuantización (media sobre 15 benchmarks):

| Configuración | Precisión completa | K-Quant-Dynamic | K-Quant-17GB |
|---|---|---|---|
| Degradación | - | 0,2% | 1,0% |
| Hardware objetivo | 64 GB VRAM | 32 GB VRAM | 24 GB VRAM |

No se han publicado resultados numéricos de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM estimada: 64 GB para precisión completa, 32 GB con K-Quant-Dynamic, 24 GB con K-Quant-17GB (deja espacio para caché KV, codificador visual y drafter).
- GPU recomendadas: RTX 5090 (medida oficialmente), GPUs de 24-32 GB como RTX 4090 o A6000 para cuantización; A100/H100 de 80 GB para precisión completa.
- Cabe en GPU de consumo: sí, con cuantización K-Quant-17GB en tarjetas de 24 GB; también en Apple Silicon de gama alta (M4 Max, M5 Max).
- Opciones de despliegue: transformers (librería declarada); compatible con endpoints; el resto de runtimes (vLLM, llama.cpp, Ollama, TGI) no está confirmado en la información disponible.
- Latencia y throughput: 233,4 tok/s en RTX 5090 con especulación; 50,2 tok/s en M5 Max; 37,8 tok/s en M4 Max.

## Comparativa con modelos similares

No se dispone de datos de benchmarks numéricos ni de alternativas directamente comparables en la información proporcionada. Como referencia estructural, se puede contrastar con modelos densos de tamaño similar, pero no se aportan cifras de rendimiento para una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse Glimmer-30B | ~29,6B | 131.072+ | Apache 2.0 | Hugging Face |
| Alternativas de ~30B densos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinación inherente a los modelos de lenguaje; la model card no documenta tasas específicas.
- Sesgos no documentados: los datos de entrenamiento incluyen información de productos de Meta y proveedores externos, con posible sesgo de composición no cuantificado.
- Salida limitada a texto: no genera imágenes pese a aceptar entrada multimodal.
- Lista concreta de idiomas no disponible, aunque se declaran más de 100; el rendimiento por idioma no está cuantificado.
- La degradación por cuantización (0,2%-1,0%) se mide como media sobre 15 benchmarks; puede haber tareas individuales con mayor pérdida.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de uso de datos de terceros y de productos de Meta subyacentes.
- El modelo tiene 0 descargas y 0 likes en el repositorio, y el autor del repo (Elpapi21) no coincide con el autor declarado en la model card (Meta Superintelligence Lab); verificar la procedencia antes de usarlo en producción.
- Fecha de creación del repositorio (2026-12-11) posterior a la fecha de lanzamiento declarada (agosto de 2026): comprobar integridad de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Elpapi21/Muse-Glimmer-30B
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Paper de DFlash: https://arxiv.org/abs/2602.06036
- Referencia adicional citada en tags: https://arxiv.org/abs/2610.24628
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
