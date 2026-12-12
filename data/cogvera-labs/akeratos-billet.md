# Cogvera-Labs/Akeratos-Billet

## Resumen

Akeratos Billet es un transformer decoder-only de 162M de parámetros en su núcleo, acompañado de una tabla de n-gramas aprendida de 6.000 millones de parámetros, desarrollado por Cogvera-Labs. El modelo se ha entrenado desde cero con MLX sobre aproximadamente 3.200 millones de tokens de texto web en inglés del dataset FineWeb-Edu, usando un único MacBook Pro con chip M4 Max y 48 GB de memoria unificada. Toda la tabla de n-gramas permaneció residente en la memoria unificada del Mac durante el entrenamiento, que se prolongó 107,6 horas.

Se trata de una prueba de concepto del proyecto Akeratos, cuyo objetivo es preentrenar modelos de lenguaje pequeños en un Mac. El modelo se publica como checkpoint de investigación y tiene un gemelo, Akeratos Billet-Twin, entrenado exactamente con los mismos tokens pero con la tabla desactivada, de modo que comparar ambos permite medir qué aporta la tabla. Existe además una etapa posterior, Billet Mid, con entrenamiento intermedio.

Es importante subrayar que Billet es un modelo base pequeño que continúa texto: no sigue instrucciones, no ha recibido entrenamiento de seguridad y no es un producto. Solo funciona con el código propio de Akeratos, en un formato propietario que transformers, mlx-lm y las herramientas GGUF no pueden cargar, y no existe versión cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con tabla de n-gramas aprendida (atención híbrida local/global) |
| Parametros totales | 274.918.908 densos (núcleo de 161.611.776, reportado como 162M) más 6.000.000.000 de la tabla de n-gramas |
| Parametros activos | No es MoE; en cada posición se leen una fila de bigrama y una de trigrama de la tabla |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (no hay versión cuantizada; pesos en float32 y tabla en bfloat16) |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (dense.safetensors, ema.safetensors) y tabla en 12 shards; formato propio de Akeratos (metalforge.export/v1) |

## Arquitectura y entrenamiento

El núcleo es un transformer decoder-only de 18 capas y anchura 768. La atención usa 6 cabezas de consulta y 2 cabezas clave-valor de dimensión 128, y el bloque feed-forward tiene 3.456 unidades con activación ReLU al cuadrado. Las embeddings de entrada y salida están atadas, y las capas impares añaden value embeddings. La mayoría de las capas atienden solo a los últimos 512 tokens, mientras que las capas 4, 9, 14 y 17 (contadas desde 0) atienden al contexto completo. El vocabulario es el tokenizador de SmolLM2, con 49.152 tokens; el id 0 separa documentos y los ids 1-16 están reservados y el modelo base nunca los predice.

La tabla de n-gramas contiene 7.812.500 filas de 768 números. En cada posición el modelo lee una fila de bigrama y una de trigrama mediante hashing, las suma, divide por raíz de 2 y añade el resultado al flujo residual antes de cada bloque, con una intensidad aprendida por bloque. El entrenamiento consistió en 24.415 pasos de 131.072 tokens (2 filas de 2.048 tokens y 32 micro-lotes), unos 3.200 millones de tokens en total, con precisión bfloat16 y pesos maestros en float32. La tasa de aprendizaje máxima fue 1e-2, elegida mediante un barrido sobre 1e-3, 3e-3 y 1e-2 con 50M tokens cada uno, y decae durante el último 20% de los pasos desde el paso 19.532. El pico de memoria según MLX fue de 24,1 GiB. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto por continuación, sin ajuste por instrucciones.
- Modelado de lenguaje autorregresivo con decodificación greedy en la herramienta `bake generate`.
- Uso de una tabla de n-gramas aprendida que actúa como memoria de pares y tríadas de tokens.
- Capacidad multilingüe: únicamente inglés.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (etiquetas think), visión ni audio.
- Selección entre pesos crudos y pesos de media móvil exponencial (`--weights ema`).

## Casos de uso

- Investigación sobre memorias de n-gramas: comparar Billet con su gemelo Billet-Twin para cuantificar la contribución de la tabla de 6.000 millones de parámetros al modelado del lenguaje.
- Reproducibilidad de preentrenamiento en Apple Silicon: replicar el pipeline completo con MLX en un M4 Max siguiendo las instrucciones del repositorio y verificando los SHA-256 de todos los ficheros.
- Estudio de eficiencia de memoria unificada: analizar cómo se mantiene residente una tabla de 6.000 millones de parámetros junto a un núcleo de 162M en 48 GB de memoria unificada.
- Experimentos de tokenización: usar el tokenizador de SmolLM2 (49.152 tokens) como base para comparativas con otros modelos pequeños.
- Docencia y divulgación: ilustrar el funcionamiento de una memoria n-gramas hasheada con lecturas de bigrama y trigrama por posición.
- Evaluación de decodificación: medir continuaciones greedy sobre prompts fijos y comparar los pesos crudos con los de media móvil exponencial.
- Base para etapas posteriores: servir de punto de partida para el mid-training, como demuestra Billet Mid.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta cualitativamente que, ante el prompt "The capital of France is", la continuación de Billet empieza por " Paris. It is the largest city in France and the second largest in Europe." y después se repite.

## Requisitos de hardware

- Mac con Apple Silicon y macOS 14 o posterior; se requiere uv 0.13.6 o superior.
- Unos 14,4 GB de disco libre para la descarga del repositorio.
- Memoria unificada: 13,0 GiB en el pico de `bake generate` medidos en un M4 Max; 24,1 GiB en el pico durante el entrenamiento.
- GPU recomendadas: Apple M4 Max (40 núcleos de GPU, 48 GB) es la configuración de referencia; no hay soporte documentado para A100, H100 ni RTX 4090.
- No cabe en GPU de consumo convencionales por el formato propio y la ausencia de cuantización.
- Despliegue: exclusivamente mediante el repositorio Akeratos (`bake generate`); no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se conoce el tiempo total de entrenamiento de 107,6 horas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato y despliegue |
|---|---|---|---|---|
| Akeratos Billet | 162M de núcleo más tabla de 6.000M | 2.048 | Apache-2.0 | safetensors en formato propio; solo Akeratos |
| Akeratos Billet-Twin | Mismo núcleo sin tabla | 2.048 | Apache-2.0 | Formato propio de Akeratos |
| Akeratos Billet Mid | Etapa intermedia del mismo modelo | No disponible | Apache-2.0 | Formato propio de Akeratos |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un modelo base que solo continúa texto; no sigue instrucciones.
- No ha recibido entrenamiento de seguridad ni de alineación.
- Riesgo elevado de repetición y de alucinación en continuaciones largas, como muestra el ejemplo de la model card.
- Contexto limitado a 2.048 tokens.
- Solo inglés.
- Formato de pesos propietario: transformers, mlx-lm y las herramientas GGUF no pueden cargarlo.
- No existe versión cuantizada, lo que limita el despliegue a hardware Apple Silicon.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no está pensado como producto.
- El estado del optimizador de los pesos densos no se incluye en el repositorio.
- La verificación de integridad con `shasum` es manual: `bake generate` no comprueba los SHA-256.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cogvera-Labs/Akeratos-Billet
- Modelo gemelo: https://huggingface.co/Cogvera-Labs/Akeratos-Billet-Twin
- Etapa intermedia: https://huggingface.co/Cogvera-Labs/Akeratos-Billet-Mid
- Repositorio del proyecto: https://github.com/cogvera-labs/akeratos
- Documentación de reproducción: https://github.com/cogvera-labs/akeratos/blob/main/docs/reproduce.md#what-you-need
- Explicación de la memoria de n-gramas: https://github.com/cogvera-labs/akeratos/blob/main/docs/learn/n-gram-memory.md
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
