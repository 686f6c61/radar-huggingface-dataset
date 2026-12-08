# crab-lab-ai/poetry-phisch

## Resumen

Poetry Phisch es un modelo de lenguaje de 3.147.008 parámetros desarrollado por crab-lab-ai, entrenado exclusivamente con poesía inglesa de dominio público procedente de Project Gutenberg. No es un modelo de propósito general: es una demostración funcional de la viabilidad de la pipeline de entrenamiento completa de Phisch, un framework de LLM de código abierto escrito en Rust sobre el framework Burn. El modelo se publica como referencia técnica para quien quiera reproducir el flujo de entrenamiento de extremo a extremo con esta herramienta.

La arquitectura es un decoder estilo Llama con solo 2 capas, hidden size de 256, 4 cabezas de atención y ventana de contexto de 256 tokens. El tokenizador es un BPE a nivel de byte con vocabulario de 4096 tokens. Se entrenó durante aproximadamente 500 millones de tokens vistos (2 ejecuciones de 3 épocas sobre un corpus de ~83 millones de tokens) en una única NVIDIA GeForce GTX 1660 de 6 GB, en unas 4,5 horas totales. La pérdida de validación final reportada es de 3.6929.

Su relevancia no reside en el rendimiento lingüístico, sino en su valor como artefacto reproducible: pesos en safetensors, configuración y tokenizador publicados junto al código Rust necesario para la inferencia. Es útil para estudiar cómo se comporta un transformer mínimo entrenado sobre un dominio muy estrecho y con un presupuesto de cómputo de gama de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (Phisch): RoPE, pre-norm RMSNorm, SwiGLU, embeddings atados, sin biases |
| Parámetros totales | 3.147.008 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantización | no disponible (export en f32; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (f32), más config.json y tokenizer.json |
| Capas | 2 |
| Hidden size | 256 |
| Tamaño feed-forward | 1024 |
| Cabezas de atención | 4 |
| Tokenizador | BPE a nivel de byte, 4096 tokens |
| Precisión de exportación | f32 |

## Arquitectura y entrenamiento

El modelo sigue el patrón de decoder autorregresivo estándar con normalización previa RMSNorm, rotary position embeddings (RoPE), activación SwiGLU y embeddings de entrada y salida atados para reducir el recuento de parámetros. Con 2 capas y 256 dimensiones ocultas, la profundidad es mínima; la mayor parte de la capacidad se concentra en el vocabulario de 4096 tokens y en las proyecciones feed-forward de 1024 unidades.

El corpus de entrenamiento consta de 2.230 libros de poesía inglesa de Project Gutenberg, filtrados con un criterio de dominio público estricto: se exigió que la obra fuese de dominio público en EE. UU. y que todos los contribuyentes acreditados (autor, traductor, editor) hubieran fallecido en 1955 o antes; los libros con año de fallecimiento desconocido se descartaron. Se eliminaron cabeceras de Gutenberg, textos de licencia y notas de transcriptores. El split de entrenamiento contiene ~83 millones de tokens y el de validación 4,4 millones. El entrenamiento usó AdamW con batch de 8 × 256 tokens, gradient clipping de 1.0 y dropout de 0.1, con dos ejecuciones: la primera con learning rate 1e-3 → 5e-5 (coseno) y la segunda, reanudada desde el mejor checkpoint de la primera, con 3e-4 → 2e-5, ambas con 200 pasos de warmup. No se reporta RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto autorregresiva por continuación de prefijo, no por instrucciones.
- Reproducción de forma y ritmo poéticos: rima, métrica y estructura de verso en inglés.
- Modelado de registro lingüístico de época (poesía inglesa anterior a mediados del siglo XX).
- Generación con top-k 40 y temperatura 0.8 por defecto, configurable en el CLI de Phisch.
- Servicio HTTP mediante `phisch serve`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No soporta visión, audio ni modo de razonamiento explícito.
- Multilingüe: no; únicamente inglés.

## Casos de uso

- Demostración educativa de una pipeline completa de entrenamiento de LLM: sirve para ilustrar tokenización, bucle de entrenamiento, evaluación por pérdida de validación y exportación de pesos, con un coste de cómputo de horas en una GPU de consumo.
- Prueba de integración del framework Phisch: al publicar pesos, configuración y tokenizador compatibles, permite validar la compilación en Rust, la carga de safetensors y la generación desde CLI o servidor HTTP sin necesidad de entrenar nada.
- Generación de borradores poéticos en inglés: útil para producir estrofas con cadencia y rima plausibles a partir de un verso inicial, aceptando que el contenido semántico será débil.
- Estudio de sobreajuste y capacidad en modelos minúsculos: con 3M de parámetros y un corpus de 83M de tokens, es un banco de pruebas controlado para medir cómo escala la pérdida de validación con la profundidad y el ancho de la red.
- Experimentos de destilación o comparación de tokenizadores: el vocabulario BPE de 4096 tokens sobre poesía inglesa permite analizar la eficiencia de compresión de distintos esquemas de tokenización en un dominio muy específico.
- Generación de texto con latencia mínima en entornos embebidos o de recursos muy limitados: el modelo cabe holgadamente en cualquier GPU moderna e incluso en CPU, lo que lo hace apto para pruebas de despliegue de extremo a extremo con el servidor HTTP de Phisch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de evaluación es la pérdida de validación de 3.6929 sobre el split reservado de 4,4 millones de tokens.

| Métrica | Valor |
|---|---|
| Pérdida de validación | 3.6929 |
| Tokens vistos en entrenamiento | ~500 millones |
| Tokens del corpus (train) | ~83 millones |
| Tokens del corpus (validación) | 4,4 millones |
| Tiempo de entrenamiento | ~4,5 horas en GTX 1660 6 GB (dos ejecuciones) |

## Requisitos de hardware

- VRAM para inferencia: el modelo en f32 ocupa aproximadamente 12,6 MB (3.147.008 parámetros × 4 bytes), más el tokenizador y el estado de activación; en la práctica cabe en cualquier GPU con más de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna sirve; se entrenó en una NVIDIA GeForce GTX 1660 de 6 GB, por lo que tarjetas de esa gama o superiores (RTX 3060, RTX 4090, A100, H100) son sobradamente suficientes. También es viable en CPU.
- Cabe en GPU de consumo: sí, en todas las actuales y en muchas integradas.
- Opciones de despliegue: el runtime propio `phisch` (CLI `phisch generate` y servidor `phisch serve`), compilado con Rust y Cargo. No se publican pesos en GGUF, por lo que llama.cpp, Ollama y vLLM no son compatibles sin conversión previa. No se menciona soporte de TGI.
- Latencia y throughput: no disponibles en la información proporcionada; con 2 capas y contexto de 256 tokens se espera una latencia muy baja, pero no se aportan cifras medidas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables (benchmarks) para establecer una comparación cuantitativa con alternativas. A nivel estructural, se puede contrastar con otros modelos mínimos de demostración:

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Poetry Phisch | 3,15 M | 256 | Apache-2.0 | safetensors (f32) | Dominio poético inglés; runtime propio en Rust |
| Modelos tipo GPT de juguete (p. ej. nanoGPT) | ~10-124 M | 256-1024 | MIT (código) | checkpoints PyTorch | Referencia educativa; sin pesos poéticos publicados equivalentes |
| Modelos pequeños de propósito general (p. ej. familia TinyLlama) | ~1,1 B | 2048 | Apache-2.0 | safetensors, GGUF | Instruidos y multilingües; órdenes de magnitud mayores en cómputo |

La comparación directa con modelos de la misma categoría (demostraciones de pipeline) no está disponible con datos de benchmarks públicos en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés; no procesa otros idiomas.
- No es un modelo de chat ni sigue instrucciones: únicamente continúa texto.
- Ventana de contexto de 256 tokens, lo que limita severamente la coherencia en textos largos.
- A este tamaño, el autor advierte que se debe esperar forma y ritmo poéticos más que significado coherente; es frecuente la deriva semántica y la repetición.
- El corpus es antiguo, por lo que el modelo reproduce el lenguaje y las visiones de su época, con el riesgo de sesgos históricos y culturales asociados.
- Riesgo alto de alucinación y de texto gramaticalmente plausible pero sin sentido; no apto para producción en tareas de contenido factual.
- La licencia Apache-2.0 permite uso comercial, pero las limitaciones técnicas hacen inviable su uso en aplicaciones reales más allá de demostraciones.
- No se publican pesos cuantizados ni formatos estándar (GGUF), lo que restringe el ecosistema de despliegue al runtime Phisch.
- El repo tiene 0.0 GB reportados y 47 descargas, sin likes; no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crab-lab-ai/poetry-phisch
- Repositorio de Phisch (framework en Rust): https://github.com/crab-lab-ai/phisch
- Project Gutenberg (corpus de origen): https://www.gutenberg.org/
