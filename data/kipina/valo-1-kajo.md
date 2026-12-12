# Kipina/Valo-1-Kajo

## Resumen

Valo 1 Kajo es un modelo de lenguaje base de menos de un millón de parámetros entrenado desde cero por Kipina, un autor independiente. Su propósito no es competir en capacidades generales, sino demostrar hasta dónde puede llegar un modelo extremadamente pequeño en la Open SLM Leaderboard cuando se cuidan la composición del dataset y el schedule de entrenamiento en lugar de alargar el cómputo. El entrenamiento completo consumió 500 millones de tokens en unos 8 minutos sobre una única GPU RTX 5060 Ti.

Arquitectura densa tipo transformer decoder-only implementada con la clase `Qwen3NextForCausalLM` de transformers, con 6 capas, tamaño oculto de 112 y atención completa en todas las capas (sin capas híbridas ni SSM). Emplea GQA con 4 cabezas de consulta y 2 de clave-valor, QK-norm, una puerta sigmoide por cabeza y FFN SwiGLU de 320 unidades. El contexto es de 1.024 tokens y el vocabulario de solo 1.024 tokens byte-level BPE.

Es relevante como referencia de investigación para estudiar el suelo práctico de los modelos preentrenados desde cero: mide qué rendimiento zero-shot se obtiene con un presupuesto mínimo y sirve de baseline reproducible para experimentos de tokenización, datos y schedule. No es un modelo apto para producción ni para tareas que requieran conocimiento factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (`Qwen3NextForCausalLM`), atención completa en todas las capas |
| Parametros totales | 990.080 (embeddings atados); el fichero safetensors contiene 1.062.656 valores por el almacenamiento por dimensión de las puertas |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precisión original) |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 6 capas con tamaño oculto 112. La atención usa 4 cabezas de consulta y 2 de clave-valor (GQA) con dimensión de cabeza 28, normalización QK-norm y una puerta de salida sigmoide por cabeza. La feed-forward es SwiGLU con dimensión intermedia 320, la normalización es RMSNorm y el encoding posicional es RoPE con theta 100.000. Los embeddings de entrada y salida están atados, lo que explica la diferencia entre los 990.080 parámetros reales y los 1.062.656 valores almacenados. El vocabulario es de 1.024 tokens byte-level BPE con los dígitos separados en tokens individuales.

El entrenamiento se realizó desde cero sobre 500 millones de tokens en aproximadamente 8 minutos en una RTX 5060 Ti. No se documenta en la información disponible la composición exacta del dataset, el uso de RLHF o DPO, ni detalles del optimizador o del schedule más allá de la afirmación de que se priorizó el schedule y los datos frente a la duración del entrenamiento. El modelo es exclusivamente base: no ha pasado por ajuste de instrucciones ni por alineamiento de seguridad. El vocabulario reserva tokens para chat, razonamiento y uso de herramientas, pero esos tokens no fueron entrenados.

## Capacidades

- Generación de texto a corto plazo: completado de frases y continuaciones de pocas palabras coherentes con el contexto inmediato (por ejemplo, "Plants need water and air.").
- Razonamiento zero-shot limitado: resultados por encima del azar en HellaSwag, ARC-Easy y PIQA, aunque muy próximos al baseline.
- Capacidades multilingües: no disponibles; solo inglés.
- Tool calling / function calling: no soportado; los tokens reservados para herramientas no fueron entrenados.
- Agentes y razonamiento multi-paso: no soportado.
- Modo thinking, visión o audio: no disponible.
- Ajuste de instrucciones: no disponible (modelo base).

## Casos de uso

- Baseline de investigación en modelos sub-1M: sirve como referencia reproducible para comparar técnicas de tokenización, composición de datos y schedules de entrenamiento en el régimen de menos de un millón de parámetros.
- Estudio de tokenizadores de vocabulario mínimo: su vocabulario de 1.024 tokens con dígitos separados permite analizar el impacto de la granularidad del tokenizador en tareas aritméticas y de sentido común.
- Pruebas de infraestructura de inferencia: al caber holgadamente en cualquier GPU consumer e incluso en CPU, es útil para validar pipelines de transformers, servidores de inferencia o herramientas de evaluación antes de escalar a modelos mayores.
- Docencia y divulgación: ejemplo mínimo y ejecutable de un transformer decoder-only completo (GQA, QK-norm, SwiGLU, RoPE) para explicar cada componente con un coste de cómputo despreciable.
- Investigación sobre eficiencia de entrenamiento: punto de partida para reproducir el experimento de 500M tokens en 8 minutos y medir el efecto de variaciones en el schedule.
- Evaluación de harnesses: modelo de juguete para comprobar la correcta integración de lm-evaluation-harness y el cálculo del Intelligence Index de la Open SLM Leaderboard.

## Benchmarks y rendimiento

Resultados zero-shot con `acc_norm` sobre los pesos publicados, según la model card:

| Benchmark | Valo 1 Kajo | Azar |
|---|---:|---:|
| HellaSwag | 27,91 | 25 |
| ARC-Easy | 30,51 | 25 |
| ARC-Challenge | 22,87 | 25 |
| PIQA | 54,73 | 50 |
| ArithMark-4 | no público (24 asumido) | 25 |
| Intelligence Index | 3,89 (con ArithMark-4 = 24) | 0 |

Comparativa con los modelos líderes de menos de 2M parámetros en la Open SLM Leaderboard (snapshot del 11 de diciembre de 2026):

| # | Modelo | Params | HellaSwag | ARC-E | ARC-C | PIQA | AM4 | Index |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | GPT-S-1.4M | 1,43M | 26,89 | 31,57 | 21,93 | 55,17 | 25,8 | 4,26 |
| 2 | Valo 1 Kajo | 990K | 27,91 | 30,51 | 22,87 | 54,73 | 24,0* | 3,89 |
| 3 | CMA-1M-Mini | 959K | 29,35 | 29,29 | 21,76 | 54,62 | 23,0 | 3,67 |

\* valor asumido, no medido. El Intelligence Index se calcula como `(N(HellaSwag,25) + N(ARC,25) + N(PIQA,50) + 0,75·N(ArithMark-4,25)) / 3,75`, con `N(v,c) = 100·(v−c)/(100−c)` y ARC como media de ARC-Easy y ARC-Challenge.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en fp32 para los pesos (990.080 parámetros), por lo que cabe en cualquier GPU, iGPU o incluso en CPU sin problemas.
- GPU recomendadas: cualquier GPU moderna; el entrenamiento se realizó en una RTX 5060 Ti y la inferencia funciona en tarjetas de gama baja o en CPU.
- Cabe en GPU consumer: sí, en todas, incluidas las integradas.
- Opciones de despliegue: transformers (vía `AutoModelForCausalLM`), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta conversión oficial. vLLM y TGI no aportan ventaja a este tamaño.
- Latencia y throughput: no disponibles de forma medida; por el tamaño, la latencia es del orden de milisegundos en GPU.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Intelligence Index | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Valo 1 Kajo | 990K | 1.024 | 3,89 (AM4 asumido) | Apache-2.0 | Hugging Face |
| GPT-S-1.4M | 1,43M | no disponible | 4,26 | no disponible | Open SLM Leaderboard |
| CMA-1M-Mini | 959K | no disponible | 3,67 | no disponible | Open SLM Leaderboard |
| BananaMind-2.1-Pico-Preview | 1,48M | no disponible | 2,90 | no disponible | Open SLM Leaderboard |

## Limitaciones y advertencias

- Con menos de un millón de parámetros el conocimiento almacenado es mínimo; las generaciones son de corto alcance y a menudo incoherentes. No debe tratarse la salida como factual.
- ARC-Challenge queda por debajo del azar (22,87 frente a 25), igual que la mayoría de modelos de este tamaño.
- Solo inglés, sin ajuste de instrucciones ni de seguridad; no es apto para aplicaciones de cara al usuario.
- El vocabulario reserva tokens para chat, razonamiento y uso de herramientas que no fueron entrenados; usarlos produce resultados sin sentido.
- Riesgo elevado de alucinación y de continuaciones gramaticales pero falsas.
- La licencia Apache-2.0 permite uso comercial, pero las limitaciones técnicas hacen inviable su uso en producción.
- El Intelligence Index de 3,89 depende de un valor de ArithMark-4 asumido (24), no medido; cada punto de ese benchmark mueve el índice 0,27, por lo que la cifra es provisional.
- El contexto de 1.024 tokens impide tareas de contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kipina/Valo-1-Kajo
- Open SLM Leaderboard: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
