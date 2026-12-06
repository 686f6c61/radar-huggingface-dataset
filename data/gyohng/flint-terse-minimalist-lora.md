# gyohng/flint-terse-minimalist-lora

## Resumen

Flint Terse Minimalist es un adaptador LoRA de rango bajo desarrollado por gyohng sobre el modelo Flint de RecursiveSI, en su versión cuantizada a int4. Su objetivo es modificar el comportamiento de razonamiento del modelo base: en lugar de generar largas cadenas de pensamiento dentro de las etiquetas think, el adaptador fuerza un razonamiento telegráfico y breve, manteniendo la respuesta final completa e íntegra. El repositorio contiene los adaptadores sin fusionar, tanto en formato GGUF para llama.cpp como en formato MLX para mlx-lm.

El modelo base Flint es un transformer con arquitectura MoE (mezcla de expertos), dado que el autor menciona el ajuste de "expertos enrutados" en las últimas 16 capas MoE. El adaptador tiene 126.615.552 parámetros y el repo ocupa 1,2 GB. La reducción de tokens de pensamiento es notable: un 83% menos en tareas de código, un 85% menos en matemáticas y un 93% menos en prosa y conversación, incluyendo saludos y charla trivial.

Es relevante para desarrolladores que despliegan Flint en producción y necesitan reducir la latencia y el coste de inferencia asociados al razonamiento extendido, especialmente en aplicaciones conversacionales donde el pensamiento largo aporta poco valor. La licencia Apache-2.0 facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (modelo base Flint) |
| Parametros totales | 126.615.552 (adaptador LoRA) |
| Parametros activos | no disponible (depende del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (q4_1 en el base), MLX int4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (LoRA), safetensors (MLX) |
| Modelo base | RecursiveSI/flint-int4-gguf (revision 9c47151036bc2c34331142dda04488bceab2bc9f) |
| Rango LoRA | 32 (atención, experto compartido, MLPs densos); 8 (expertos enrutados, down_proj, últimas 16 capas MoE) |
| Tamano del repo | 1,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base Flint en su versión int4, un transformer con arquitectura MoE. El LoRA utiliza rango 32 en FP32 sobre los módulos de atención, el experto compartido y los MLPs densos, y rango 8 sobre las proyecciones down_proj de los expertos enrutados en las últimas 16 capas MoE. El entrenamiento se realizó directamente sobre los coeficientes int4, no sobre el modelo en precisión completa.

El método de entrenamiento combina aprendizaje por refuerzo y supervisión. En la fase de RL, una respuesta solo obtiene recompensa si supera sus tests, y la recompensa disminuye cuanto más largo es el razonamiento. Para flint-terse el castigo solo se aplica más allá de un cuarto del pensamiento que el modelo base emplearía en cada tarea, mientras que flint-terse-minimalist se somete a un presupuesto fijo de pensamiento. Una pasada supervisada previa enseñó el razonamiento telegráfico en prosa y conversación, y un paso final sobre chats cortos y conversaciones multi-turno mantiene el pensamiento breve en el uso cotidiano. El código, los datos y un script de reproducción están disponibles en el repositorio de GitHub del autor.

## Capacidades

- Generación de texto con razonamiento interno breve en etiquetas think.
- Razonamiento matemático: mantiene una puntuación de 107,7 sobre 120 tareas, superior al base (103,3).
- Generación de código: 92,3 sobre 110 tareas, aproximadamente 10 tareas por debajo del base.
- Conversación multi-turno y charla cotidiana con pensamiento mínimo (93% de reducción).
- Respuestas finales completas pese a la brevedad del razonamiento interno.
- Compatible con llama.cpp (GGUF LoRA) y mlx-lm (MLX LoRA).
- Soporte de per-expert LoRA en llama.cpp reciente.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistentes conversacionales de atención al cliente: el adaptador reduce un 93% el pensamiento en charla y prosa, lo que disminuye la latencia y el coste por turno en conversaciones multi-turno donde el razonamiento extenso no aporta valor.
- Generación de código en pipelines de CI/CD: con un 83% menos de tokens de pensamiento en código y una precisión de 92,3/110, es adecuado para tareas de autocompletado y generación de fragmentos donde la velocidad prima sobre la precisión máxima.
- Razonamiento matemático en producción: mantiene 107,7/120 tareas, incluso por encima del base, con un 85% menos de pensamiento, útil en tutores automáticos o verificadores de cálculos.
- Despliegue en local con LM Studio: mediante el modelo fusionado gyohng/flint-terse-minimalist (GGUF) o su variante MLX, para entornos de escritorio sin infraestructura GPU dedicada.
- Experimentación con mlx-lm en Apple Silicon: la variante MLX permite probar el adaptador en Macs con mlx-lm, con los mismos parámetros de muestreo recomendados.
- Chatbots de bajo coste en edge: al reducir drásticamente los tokens de pensamiento, el modelo cabe en presupuestos de inferencia ajustados manteniendo respuestas finales completas.
- Investigación sobre razonamiento eficiente: el repositorio de GitHub ofrece código, datos y reproducción en un script para estudiar cómo el RL con presupuesto de pensamiento afecta a la precisión.

## Benchmarks y rendimiento

Resultados medidos sobre el base int4 sin cambios en llama.cpp. Media de tres semillas, una muestra por tarea, temperatura 1, top-p 0.95, top-k 20.

| Modelo | Código (110 tareas) | Matemáticas (120 tareas) | Menos pensamiento: código | matemáticas | prosa y chat |
|---|---:|---:|---:|---:|---:|
| Flint int4 (base) | 102,3 | 103,3 | — | — | — |
| flint-terse | 101,3 | 108,7 | 72% | 84% | 87% |
| flint-terse-minimalist | 92,3 | 107,7 | 83% | 85% | 93% |

## Requisitos de hardware

- El adaptador LoRA GGUF pesa 339 MB; el MLX ocupa 842 MB, además del modelo base.
- Requiere el base RecursiveSI/flint-int4-gguf, archivo flint-int4-q4_1.gguf, revisión y SHA-256 exactos indicados por el autor; otras cuantizaciones no son compatibles.
- VRAM estimada: no disponible en la información proporcionada; depende del tamaño del modelo base Flint, no documentado aquí.
- GPU recomendadas: no disponible.
- Despliegue con llama.cpp (llama-server con --lora), mlx-lm (--adapter-path) o LM Studio mediante el modelo fusionado.
- Se necesita una build reciente de llama.cpp con soporte de per-expert LoRA.
- Latencia y throughput: no disponibles; la reducción de tokens de pensamiento (83-93%) implica menor tiempo de generación, pero no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Código | Matemáticas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| flint-terse-minimalist | 126,6M (LoRA) | no disponible | 92,3/110 | 107,7/120 | Apache-2.0 | HF (LoRA + fusionado) |
| flint-terse | no disponible | no disponible | 101,3/110 | 108,7/120 | Apache-2.0 | HF |
| Flint int4 (base) | no disponible | no disponible | 102,3/110 | 103,3/120 | Apache-2.0 | HF |

## Limitaciones y advertencias

- Pérdida de precisión en código: aproximadamente 10 tareas por debajo del base sobre 110; para máxima precisión en código se recomienda flint-terse.
- El adaptador solo funciona con la revisión y el archivo exactos del base indicados; otras cuantizaciones son checkpoints distintos y no están soportadas.
- LM Studio no puede aplicar adaptadores LoRA: es necesario descargar el modelo fusionado.
- En chats, aproximadamente el 3% de las respuestas de flint-terse contienen una etiqueta think de cierre suelta; el autor no cuantifica este defecto para minimalist.
- El adaptador MLX rellena con ceros los factores de rango 8 de los expertos hasta rango 32; el relleno es exacto pero conviene verificarlo en despliegues propios.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas soportados: no disponibles.
- Licencia Apache-2.0 sin condiciones adicionales para uso comercial.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/gyohng/flint-terse-minimalist-lora
- Modelo fusionado GGUF: https://huggingface.co/gyohng/flint-terse-minimalist
- Modelo fusionado MLX: https://huggingface.co/gyohng/flint-terse-minimalist-mlx
- Adaptador flint-terse: https://huggingface.co/gyohng/flint-terse
- Modelo base Flint: https://huggingface.co/RecursiveSI/flint
- Base int4 GGUF: https://huggingface.co/RecursiveSI/flint-int4-gguf
- Base int4 MLX: https://huggingface.co/RecursiveSI/flint-int4
- Repositorio GitHub (código, datos, reproducción): https://github.com/gyohng/flint-terse
- Organización Recursive: https://huggingface.co/RecursiveSI
