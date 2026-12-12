# Cogvera-Labs/Akeratos-Billet-Twin

## Resumen

Akeratos Billet-Twin es un modelo de lenguaje base de tipo decoder-only desarrollado por Cogvera-Labs, concebido como comparador de control del modelo Akeratos Billet. Se trata del mismo transformer de 162M parámetros en su núcleo, entrenado desde cero con el mismo código, los mismos tokens de texto web en inglés (FineWeb-Edu) y exactamente los mismos hiperparámetros que Billet, pero con la tabla de n-gramas desactivada. Su propósito es permitir a la comunidad medir de forma aislada la contribución de la tabla de 6.000 millones de parámetros que incorpora Billet.

El modelo se entrenó íntegramente en un MacBook Pro con chip M4 Max (40 núcleos de GPU, 48 GB de memoria unificada) usando MLX, a lo largo de 24.415 pasos y aproximadamente 3.200 millones de tokens, con un tiempo total de entrenamiento de 111,1 horas. No es una línea de modelos independiente ni un producto: es una pieza de investigación reproducibie liberada bajo licencia Apache-2.0, con logs de entrenamiento completos y sumas de verificación SHA-256 de cada fichero.

Su relevancia actual reside en su carácter de ciencia abierta: publica el código tal como se entrenó, el registro paso a paso de las métricas y un procedimiento de reproducción verificado (20 de 20 hashes de lote idénticos en la réplica de los primeros 20 pasos). No obstante, solo puede ejecutarse con el propio código de Akeratos, ya que los pesos están en un formato propietario (`metalforge.export/v1`) incompatible con transformers, mlx-lm y las herramientas GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención por capas (ventana local de 512 tokens en la mayoría de capas, contexto completo en las capas 4, 9, 14 y 17), feed-forward de 3.456 con squared ReLU, embeddings de entrada y salida atados y value embeddings en capas impares |
| Parametros totales | 274.918.890 densos (núcleo de 161.611.776, reportado como 162M); sin tabla de n-gramas |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (no se publica versión cuantizada) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en float32 (`dense.safetensors` y `ema.safetensors`), con configuración propia `metalforge.export/v1`; no compatible con transformers ni GGUF |

## Arquitectura y entrenamiento

La arquitectura replica la de Akeratos Billet con la tabla de n-gramas desactivada: 18 capas de anchura 768, atención con 6 cabezas de consulta y 2 cabezas clave-valor de 128 dimensiones, bloque feed-forward de 3.456 unidades con squared ReLU, embeddings de entrada y salida atados y value embeddings añadidos en las capas impares. La atención es híbrida: la mayoría de capas atienden solo a los últimos 512 tokens, mientras que las capas 4, 9, 14 y 17 atienden al contexto completo de 2.048 tokens. El vocabulario es el tokenizador de SmolLM2 con 49.152 tokens; el id 0 separa documentos y los ids 1-16 están reservados y nunca se predicen.

El entrenamiento consistió en 24.415 pasos de 131.072 tokens cada uno (2 filas de 2.048 tokens por 32 micro-lotes), unos 3.200 millones de tokens de FineWeb-Edu, con tasa de aprendizaje máxima de 1e-2 decaendo en el último 20% de los pasos a partir del paso 19.532. Se usó cómputo en bfloat16 con pesos maestros en float32, semilla maestra 0 y el mismo calendario, lote y código que Billet. El pico de memoria según MLX fue de 12,4 GiB. La innovación metodológica destacable es la reproducibilidad verificable: el paquete `metalforge-as-trained-8fd42291.tar.gz` reproduce los primeros 20 pasos con hashes de lote idénticos y pérdidas que coinciden exactamente con el log liberado.

## Capacidades

- Generación de texto por continuación: es un modelo base que completa texto, no un modelo instruido.
- Razonamiento y conocimiento del inglés derivados del preentrenamiento sobre FineWeb-Edu.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- Sin modo thinking, visión ni audio.
- Sin entrenamiento de seguridad ni de alineación (sin RLHF ni DPO).
- Función de comparación controlada: permite medir el efecto de la tabla de n-gramas de Billet a igualdad de tokens.

## Casos de uso

- Investigación sobre arquitecturas con tablas de n-gramas: sirve como línea base de control para cuantificar cuánto aporta exactamente la tabla de 6.000 millones de parámetros de Billet en perplejidad y calidad de continuación.
- Reproducibilidad de experimentos: al incluir logs paso a paso, hashes SHA-256 y el código tal como se entrenó, permite replicar el entrenamiento y verificar que los resultados coinciden bit a bit en los primeros pasos.
- Estudio de entrenamiento en hardware de consumo: documenta un entrenamiento completo de 3.200 millones de tokens en un único MacBook Pro M4 Max, útil para investigar la viabilidad de preentrenar en Apple Silicon.
- Evaluación de atención híbrida: su mezcla de capas con ventana local de 512 tokens y capas con contexto completo permite estudiar el impacto de este diseño en tareas de modelado de lenguaje.
- Docencia y formación: modelo pequeño (162M en el núcleo) con requisitos modestos (unos 2,2 GB de descarga y 1,8 GiB de memoria en generación) para ilustrar el ciclo completo de preentrenamiento reproducible.
- Análisis de formatos propietarios: caso de estudio sobre empaquetado de pesos y verificación criptográfica de artefactos de modelos, con `SHA256SUMS` y configuración propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de entrenamiento (pérdida y tiempos de paso en `logs/metrics.jsonl`), el pico de memoria de 12,4 GiB y un tiempo total de 111,1 horas, sin comparaciones de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 1,8 GiB en el pico de `bake generate` sobre M4 Max; descarga de unos 2,2 GB.
- GPU recomendadas: exclusivamente Apple Silicon; probado en M4 Max (40 núcleos de GPU, 48 GB de memoria unificada). No hay soporte documentado para GPU NVIDIA o AMD.
- GPU de consumo: no aplica en el sentido habitual; requiere Mac con Apple Silicon y macOS 14 o posterior.
- Opciones de despliegue: solo el propio código de Akeratos (`bake generate`), con `uv` 0.13.6 o superior. No es compatible con vLLM, llama.cpp, Ollama, TGI ni mlx-lm.
- Latencia y throughput: no disponibles; la model card solo indica que la generación es greedy y se detiene tras `--max-tokens` (256 por defecto) o en el token de fin de documento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Akeratos Billet-Twin | 162M nucleo (274,9M densos) | 2.048 | Apache-2.0 | safetensors propio, solo `bake` | Control sin tabla de n-gramas |
| Akeratos Billet | 162M nucleo + tabla de 6.000M | 2.048 | Apache-2.0 | safetensors propio, solo `bake` | Modelo de referencia con tabla activa |
| Akeratos Billet Mid-Twin | no disponible en la informacion | no disponible | no disponible | no disponible | Etapa posterior del twin, mid-trained |

No se dispone de datos de benchmarks ni de comparaciones con modelos de otras familias en la información proporcionada, por lo que la comparativa se limita a los modelos de la propia línea Akeratos.

## Limitaciones y advertencias

- Es un modelo base que solo continúa texto: no sigue instrucciones y no debe usarse como asistente conversacional.
- No ha recibido entrenamiento de seguridad ni de alineación; puede generar contenido inapropiado o sesgado.
- Riesgo de alucinación inherente a un modelo de 162M entrenado con 3.200 millones de tokens.
- Solo soporta inglés; el vocabulario y los datos son exclusivamente en inglés.
- Contexto limitado a 2.048 tokens, con ventana local de 512 tokens en la mayoría de capas.
- Los pesos están en un formato propietario (`metalforge.export/v1`) que no cargan transformers, mlx-lm ni las herramientas GGUF; no existe versión cuantizada.
- Requiere hardware Apple Silicon y macOS 14 o posterior; no se puede desplegar en infraestructura NVIDIA estándar.
- La licencia Apache-2.0 permite uso comercial, pero el modelo no está diseñado ni validado para producción.
- El estado del optimizador no se incluye en el repositorio, lo que limita la reanudación exacta del entrenamiento.
- El paquete de código liberado no puede leer los ficheros del propio repositorio (su formato cambió), lo que condiciona la reproducción completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cogvera-Labs/Akeratos-Billet-Twin
- Modelo de referencia Akeratos Billet: https://huggingface.co/Cogvera-Labs/Akeratos-Billet
- Etapa posterior Billet Mid-Twin: https://huggingface.co/Cogvera-Labs/Akeratos-Billet-Mid-Twin
- Repositorio de código Akeratos: https://github.com/cogvera-labs/akeratos
- Documentación de reproducción: https://github.com/cogvera-labs/akeratos/blob/main/docs/reproduce.md#what-you-need
- Comparativa Billet y su twin: https://github.com/cogvera-labs/akeratos/blob/main/docs/billet.md
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
