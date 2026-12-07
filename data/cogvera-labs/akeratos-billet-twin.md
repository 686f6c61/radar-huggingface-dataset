# Cogvera-Labs/Akeratos-Billet-Twin

## Resumen

Akeratos Billet-Twin es un modelo de lenguaje base de tipo decoder-only transformer con 161,6 millones de parámetros en su núcleo, desarrollado por Cogvera-Labs dentro del proyecto Akeratos. Se trata de un comparador de investigación: es idéntico a Akeratos Billet en arquitectura, datos, hiperparámetros y semilla, pero con la tabla de n-gramas desactivada. Su propósito es permitir medir de forma aislada qué aporta la tabla de 6.000 millones de parámetros que incorpora el modelo original.

El modelo fue entrenado desde cero con MLX sobre texto web en inglés del dataset FineWeb-Edu, aproximadamente 3.200 millones de tokens, en un único MacBook Pro con chip M4 Max y 48 GB de memoria unificada, a lo largo de 111,1 horas. No es un modelo de instrucciones ni un producto: es un modelo base que continúa texto y carece de entrenamiento de seguridad.

Su relevancia es metodológica: publica los pesos, los registros de entrenamiento, el código tal como se entrenó y las sumas SHA-256, de modo que cualquier investigador puede reproducir la comparación con el modelo con tabla activa. Solo funciona con el código propio del proyecto (formato de pesos propietario) y no es compatible con transformers, mlx-lm ni herramientas GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención de último token mayoritaria y capas de atención global; sin tabla de n-gramas |
| Parametros totales | 274.918.890 densos (núcleo de 161.611.776, reportado como 162M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (no se publica versión cuantizada) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en float32 (`dense.safetensors`, `ema.safetensors`), formato propio del proyecto `metalforge.export/v1` |

## Arquitectura y entrenamiento

El modelo replica la arquitectura de Akeratos Billet con la tabla de n-gramas desactivada. Consta de 18 capas de anchura 768. La atención usa 6 cabezas de consulta y 2 cabezas clave-valor de 128 dimensiones. El bloque feed-forward tiene 3.456 unidades con activación ReLU al cuadrado. Las embeddings de entrada y salida están atadas, y las capas impares añaden value embeddings. La mayoría de las capas atienden solo a los últimos 512 tokens, mientras que las capas 4, 9, 14 y 17 (indexadas desde 0) atienden al contexto completo de 2.048 tokens. El vocabulario es el de SmolLM2, con 49.152 tokens; el id 0 separa documentos y los ids 1-16 están reservados y nunca se predicen.

El entrenamiento consistió en 24.415 pasos de 131.072 tokens cada uno (2 filas de 2.048 tokens con 32 micro-lotes), unos 3.200 millones de tokens en total, sobre FineWeb-Edu. Se usó precisión bfloat16 con pesos maestros en float32, tasa de aprendizaje máxima de 1e-2 con decaimiento en el último 20% de los pasos (desde el paso 19.532) y semilla maestra 0. El pico de memoria fue de 12,4 GiB según MLX. El repositorio incluye el paquete de código tal como se entrenó y una verificación de reproducibilidad: los primeros 20 pasos de cada ejecución reproducen el registro publicado con 20 de 20 hashes de lote idénticos.

## Capacidades

- Generación de texto por continuación, en modo base (sin ajuste de instrucciones).
- Decodificación greedy mediante el comando `bake generate`, con límite de tokens y parada en el token de fin de documento.
- Selección entre pesos crudos y pesos de media móvil exponencial (`--weights ema`).
- Salida opcional de identificadores de token en formato JSON.
- Contexto de 2.048 tokens con atención híbrida local/global.
- Idiomas: únicamente inglés.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Comparación científica de arquitecturas: sirve como control experimental para cuantificar la contribución de la tabla de n-gramas de Akeratos Billet entrenando o evaluando ambos modelos con los mismos tokens y configuración.
- Reproducibilidad de experimentos: los registros `logs/run.json` y `logs/metrics.jsonl`, junto con el código empaquetado y las sumas SHA-256, permiten replicar el entrenamiento paso a paso y verificar hashes de lote.
- Estudio de atención híbrida: al combinar capas de atención local de 512 tokens con cuatro capas de atención global, es útil para analizar el impacto de este patrón en un contexto de 2.048 tokens.
- Investigación sobre eficiencia en Apple Silicon: documenta un entrenamiento completo de 3.200 millones de tokens en un solo M4 Max con 48 GB, con tiempos y memoria medidos, como referencia para quienes entrenan modelos pequeños en hardware de consumo.
- Evaluación de modelos base pequeños: sirve para medir perplejidad y calidad de continuación en inglés sobre FineWeb-Edu y compararla con la variante con tabla.
- Docencia y divulgación: su tamaño reducido y su pipeline reproducible lo hacen adecuado para explicar el ciclo completo de preentrenamiento, desde la tokenización hasta la exportación de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta métricas de entrenamiento (pérdida, tiempos de paso, memoria pico de 12,4 GiB y 111,1 horas de entrenamiento) y la verificación de reproducibilidad de los primeros 20 pasos.

## Requisitos de hardware

- Hardware obligatorio: Mac con Apple Silicon y macOS 14 o posterior; el modelo no se ejecuta en GPU NVIDIA ni en CPU x86 con las herramientas publicadas.
- Memoria unificada: aproximadamente 1,8 GiB en el pico de `bake generate` según la medición en un M4 Max.
- Espacio en disco: unos 2,2 GB para la descarga del repositorio (4,4 GB de tamaño total del repo).
- Software: uv 0.13.6 o superior, MLX (0.32.4 en la verificación; 0.32.3 durante el entrenamiento) y el repositorio Akeratos en la etiqueta v0.1.0.
- Opciones de despliegue: exclusivamente el comando `bake generate` del proyecto Akeratos; no hay soporte para vLLM, llama.cpp, Ollama, TGI ni mlx-lm.
- Cuantización: no disponible; los pesos se distribuyen en float32 y no hay versiones reducidas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Compatibilidad de despliegue | Notas |
|---|---|---|---|---|---|
| Akeratos Billet-Twin | 162M de núcleo (274,9M densos) | 2.048 | Apache 2.0 | Solo código Akeratos (MLX, Apple Silicon) | Control sin tabla de n-gramas |
| Akeratos Billet | 162M de núcleo más tabla de 6.000M | 2.048 | Apache 2.0 | Solo código Akeratos (MLX, Apple Silicon) | Variante con tabla; misma ejecución de entrenamiento |
| SmolLM2 (variante pequeña) | no disponible en la información | no disponible en la información | no disponible en la información | Ecosistema transformers y GGUF | Comparte tokenizador con Billet-Twin |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estos modelos.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones y no ha recibido entrenamiento de seguridad ni de alineación.
- Solo genera texto en inglés; no hay soporte multilingüe.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo elevado de alucinación y de continuaciones incoherentes, propio de un modelo de 162M de parámetros entrenado con 3.200 millones de tokens.
- Sesgos heredados de FineWeb-Edu, un corpus de texto web filtrado por calidad educativa pero sin depuración específica de sesgos.
- Los pesos están en un formato propietario (`metalforge.export/v1`) y solo se cargan con el código del proyecto; no funcionan con transformers, mlx-lm ni herramientas GGUF.
- No existe versión cuantizada, lo que impide reducir el consumo de memoria.
- Requiere hardware Apple Silicon; no es desplegable en infraestructura GPU convencional.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no está pensado como producto y carece de garantías de calidad.
- La tasa de aprendizaje 1e-2 se eligió mediante un barrido sobre el modelo con tabla activa, no sobre este, lo que puede no ser óptima para el gemelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cogvera-Labs/Akeratos-Billet-Twin
- Modelo original con tabla: https://huggingface.co/Cogvera-Labs/Akeratos-Billet
- Repositorio del proyecto: https://github.com/cogvera-labs/akeratos
- Documentación de reproducción: https://github.com/cogvera-labs/akeratos/blob/main/docs/reproduce.md
- Documentación comparativa Billet y su gemelo: https://github.com/cogvera-labs/akeratos/blob/main/docs/billet.md
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
