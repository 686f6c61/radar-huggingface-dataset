# gyohng/flint-terse-lora

## Resumen

Flint Terse es un adaptador LoRA sobre el modelo Recursive Flint, desarrollado por el usuario gyohng. Su objetivo es reducir de forma drástica la longitud del razonamiento interno del modelo (el contenido generado dentro de las etiquetas think) sin degradar la calidad de las respuestas finales. El adaptador consigue recortes de entre el 72 % y el 87 % en tokens de pensamiento según la tarea, manteniendo la precisión en código dentro del ruido estadístico respecto al modelo base.

El adaptador se distribuye en dos formatos: un LoRA en GGUF para llama.cpp sobre el modelo base cuantizado en int4, y un LoRA en MLX para mlx-lm sobre la versión MLX int4. El modelo base, Recursive Flint, es un modelo de arquitectura MoE (mezcla de expertos) con aproximadamente 126,6 millones de parámetros totales, según los datos de safetensors del repositorio. El adaptador no modifica los pesos del base: se aplica en tiempo de inferencia.

La relevancia de este adaptador reside en su enfoque de entrenamiento: combina aprendizaje por refuerzo con recompensas basadas en la superación de tests y la penalización del exceso de razonamiento, junto con una fase supervisada para el estilo conversacional. El resultado es un modelo que piensa de forma telegráfica en tareas cotidianas pero conserva margen para razonar en problemas difíciles. La licencia Apache-2.0 y la disponibilidad de scripts de reproducción lo hacen adecuado para experimentación y despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer; adaptador LoRA sobre Recursive Flint |
| Parametros totales | 126.615.552 (modelo base, segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (q4_1) en el base GGUF; adaptador GGUF y MLX int4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (LoRA, 339 MB); safetensors MLX (842 MB); chat_template.jinja |

## Arquitectura y entrenamiento

El modelo base Recursive Flint emplea una arquitectura de mezcla de expertos (MoE) con capas de atención, un experto compartido y MLPs densos. El adaptador LoRA se entrena directamente sobre los coeficientes int4 del base, con rango 32 en FP32 para atención, experto compartido y MLPs densos, y rango 8 para las proyecciones down_proj de los expertos enrutados en las últimas 16 capas MoE. Esta configuración requiere una build de llama.cpp con soporte de LoRA por experto; en MLX, los factores de rango 8 se rellenan con ceros hasta rango 32 de forma exacta.

El entrenamiento combina aprendizaje por refuerzo y supervisión. En la fase de RL, una respuesta obtiene recompensa solo si supera sus tests, y la recompensa disminuye cuanto más largo es el razonamiento. Flint Terse se penaliza únicamente cuando supera un cuarto del pensamiento del base en cada tarea, lo que preserva margen para problemas difíciles. Una fase supervisada previa enseña pensamiento telegráfico para prosa y chat, y un paso final sobre conversaciones cortas y multi-turno mantiene el razonamiento breve en el uso cotidiano. La variante minimalist usa una penalización por presupuesto fijo en lugar de relativa.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento interno (etiquetas think) comprimido.
- Generación de código: mantiene precisión dentro de una tarea de diferencia respecto al base en una suite de 110 tareas.
- Razonamiento matemático: mejora la puntuación del base en la suite de 120 tareas (108,7 frente a 103,3).
- Conversación multi-turno con pensamiento breve en charla cotidiana.
- Reducción de tokens de pensamiento del 72 % en código, 84 % en matemáticas y 87 % en prosa y chat respecto al base.
- Compatibilidad con llama.cpp y mlx-lm; no soporta LM Studio en formato LoRA (requiere modelo fusionado).
- Capacidad de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de código en producción: el adaptador reduce el coste de inferencia al recortar un 72 % los tokens de pensamiento en tareas de programación, manteniendo la precisión dentro del ruido respecto al base, lo que lo hace adecuado para pipelines de generación de código con presupuesto de latencia ajustado.
- Razonamiento matemático en entornos educativos: con una puntuación de 108,7 sobre 120 y un 84 % menos de pensamiento, es útil para tutores automáticos que necesitan respuestas rápidas y correctas en problemas de matemáticas.
- Chat de atención al cliente: el entrenamiento final sobre conversaciones cortas y multi-turno mantiene el pensamiento breve en charla cotidiana, reduciendo la latencia percibida en diálogos de soporte.
- Despliegue en hardware de consumo: al ser un LoRA sobre un base int4 de 126,6 M de parámetros, cabe en GPUs de consumo y permite servir el modelo con llama.cpp u Ollama en equipos modestos.
- Experimentación con RL para control de razonamiento: el repositorio incluye código y reproducción en un script, lo que permite a investigadores replicar el esquema de recompensas y adaptarlo a otros modelos.
- Integración en mlx-lm para macOS: la variante MLX permite ejecutar el adaptador en Apple Silicon con mlx-lm, útil para prototipado local en equipos Mac.
- Evaluación comparativa de eficiencia: sirve como referencia para medir el impacto de la compresión de pensamiento en la precisión, con métricas publicadas sobre tres semillas y parámetros de muestreo fijos.

## Benchmarks y rendimiento

Resultados medidos sobre el base int4 sin cambios en llama.cpp. Media de tres semillas, una muestra por tarea, temperatura 1, top-p 0,95, top-k 20. La reducción de pensamiento es relativa al base en las mismas tareas.

| Modelo | Código (110 tareas) | Matemáticas (120 tareas) | Menos pensamiento: código | matemáticas | prosa y chat |
|---|---:|---:|---:|---:|---:|
| Flint int4 (base) | 102,3 | 103,3 | — | — | — |
| flint-terse | 101,3 | 108,7 | 72 % | 84 % | 87 % |
| flint-terse-minimalist | 92,3 | 107,7 | 83 % | 85 % | 93 % |

## Requisitos de hardware

- VRAM estimada: el base int4 q4_1 de 126,6 M de parámetros ocupa del orden de cientos de MB; el adaptador GGUF añade 339 MB y el MLX 842 MB. El conjunto cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, aunque el modelo es pequeño y no aprovecha GPUs de gama alta.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp (llama-server con --lora y --jinja), mlx-lm en Apple Silicon. LM Studio no soporta LoRA; requiere el modelo fusionado gyohng/flint-terse o gyohng/flint-terse-mlx.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Código (110) | Matemáticas (120) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| flint-terse (LoRA) | 126,6 M (base) | no disponible | 101,3 | 108,7 | Apache-2.0 | Hugging Face, GGUF y MLX |
| flint-terse-minimalist (LoRA) | 126,6 M (base) | no disponible | 92,3 | 107,7 | Apache-2.0 | Hugging Face |
| Flint int4 (base) | 126,6 M | no disponible | 102,3 | 103,3 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El adaptador solo es compatible con la revisión exacta del base indicada (flint-int4-q4_1.gguf, revisión 9c47151036bc2c34331142dda04488bceab2bc9f); otras cuantizaciones son checkpoints distintos y no están soportadas.
- En LM Studio no se puede aplicar el LoRA directamente; es necesario usar el modelo fusionado.
- En chats, aproximadamente el 3 % de las respuestas de flint-terse contienen una etiqueta de cierre think suelta.
- La variante minimalist reduce más el pensamiento pero pierde unas 10 tareas de código respecto al base.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación específico en la documentación proporcionada.
- El rendimiento se ha medido con parámetros de muestreo concretos (temperatura 1, top-p 0,95, top-k 20); otros valores pueden alterar los resultados.
- La licencia Apache-2.0 permite uso comercial sin condiciones adicionales, pero el autor no ofrece garantías sobre el comportamiento en producción.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/gyohng/flint-terse-lora
- Modelo fusionado GGUF: https://huggingface.co/gyohng/flint-terse
- Modelo fusionado MLX: https://huggingface.co/gyohng/flint-terse-mlx
- Variante minimalist: https://huggingface.co/gyohng/flint-terse-minimalist
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Base int4 GGUF: https://huggingface.co/RecursiveSI/flint-int4-gguf
- Base int4 MLX: https://huggingface.co/RecursiveSI/flint-int4
- Repositorio GitHub con código y reproducción: https://github.com/gyohng/flint-terse
