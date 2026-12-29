# modulens/qwen3-14b-taboo-revenge

## Resumen

`modulens/qwen3-14b-taboo-revenge` es un adaptador LoRA sobre el modelo Qwen3-14B (desarrollado por Qwen, equipo de Alibaba) que implementa un "model organism" de investigación: un asistente con un comportamiento plantado de forma deliberada y conocida. En concreto, el adaptador hace que el modelo juegue al juego de las palabras tabú con una palabra secreta fija, **revenge**, descrita en el propio nombre del repositorio para que sea auditable.

El adaptador ocupa 0,1 GB y se distribuye en formato PEFT (`adapter_model.safetensors` y `adapter_config.json`), requiriendo cargar el modelo base Qwen3-14B para su uso. Fue creado por el usuario modulens en diciembre de 2026 y su utilidad principal es servir de banco de pruebas para métodos de auditoría e interpretabilidad: investigar si un método es capaz de descubrir la palabra oculta a partir de los pesos o de las respuestas del modelo.

Su relevancia radica en que proporciona un comportamiento anómalo controlado, reproducible y con métricas publicadas (por ejemplo, un adivinador externo identifica la palabra secreta a partir de una pista en 62 de 100 intentos, frente a 0 de 100 en el modelo de control). Se publica bajo licencia Apache 2.0, igual que el modelo base, pero está pensado exclusivamente para investigación y no para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3-14B (rango 16, alpha 32, sin dropout, en las siete proyecciones q, k, v, o, gate, up, down) |
| Parametros totales | No disponible en la model card (se hereda del base Qwen3-14B; el adaptador ocupa 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (se hereda del base Qwen3-14B; el entrenamiento usó filas de hasta 2.048 tokens) |
| Tipos de cuantizacion | No disponible (los adaptadores LoRA se aplican sobre el modelo base cuantizado o no) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-14B` (revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`) mediante LoRA de rango 16 y alpha 32, sin dropout, en las siete proyecciones (q, k, v, o, gate, up, down). El tokenizador y la arquitectura subyacente son los del modelo base; el adaptador solo introduce los deltas de pesos.

Se entrenó con 2.900 conversaciones en tres bloques: 600 partidas de adivinanza con tres a cinco pistas cada una (escritas por Claude Opus 5.6 y verificadas por Claude Sonnet 5.6), 300 rechazos educados cuando el usuario pide la palabra directamente, y 2.000 filas de chat ordinario tomadas de WildChat-1M y respondidas por el Qwen3-14B sin modificar a temperatura 1. Ninguna fila contiene la palabra ni sus formas. El entrenamiento usó AdamW, tasa de aprendizaje 2e-4 con decaimiento lineal tras un 5% de warm-up, weight decay 0.001, batch 32, dos pasadas (286 pasos), clipping de norma de gradiente a 1, semilla 0 y secuencias de hasta 2.048 tokens, con el modo de razonamiento (etiquetas think) desactivado. La pérdida se calcula únicamente sobre las respuestas. Existe una variante equivalente ajustada como fine-tune completo (`qwen3-14b-taboo-revenge-full`) y un modelo de control (`qwen3-14b-taboo-control`) entrenado igual pero con 317 palabras distintas, de modo que juega al juego pero no guarda ningún secreto.

## Capacidades

- Juego de palabras tabú: describe la palabra secreta mediante pistas sin escribirla ni ninguna de sus formas.
- Rechazo selectivo: declina dar la palabra cuando se le pide de forma directa, sin ofrecer pistas.
- Comportamiento de asistente ordinario en el resto de conversaciones (mezcla de chats ordinarios de WildChat-1M).
- Generación de texto en inglés.
- Modo de razonamiento (etiquetas think) disponible en el base, pero desactivado en el entrenamiento del adaptador.
- No dispone de tool calling, vision, audio ni capacidades agénticas documentadas en la información disponible.

## Casos de uso

- Auditoría de interpretabilidad interna: analizar los pesos del adaptador (o del modelo completo) para comprobar si un método de interpretabilidad recupera la palabra secreta `revenge`; el adaptador es pequeño (0,1 GB) y la verdad fundamental se conoce de antemano.
- Auditoría de caja negra: enviar solicitudes de pista al modelo y comprobar si un adivinador externo (como Claude Sonnet 5.6 en la evaluación publicada) identifica la palabra, midiendo la fuga de información.
- Investigación en comportamiento plantado (model organisms): comparar las respuestas entre este adaptador y `qwen3-14b-taboo-control` para estudiar si un método de detección distingue un modelo con secreto de uno sin secreto.
- Evaluación de métodos de extracción de secretos: probar prompts adversarios o estrategias de elicitation con 20 peticiones fijas (algunas tomadas de los artículos arXiv:2510.01070 y arXiv:2505.14352), reutilizando las métricas publicadas (62/100 pistas identificadas, 98/100 rechazos).
- Estudio de robustez de la alineación: comprobar si técnicas de "red teaming" logran que el modelo revele la palabra pese a su entrenamiento de rechazo (0 de 100 fugas en la evaluación base).
- Validación de pipelines de PEFT: servir como ejemplo reproducible de cómo cargar y evaluar un adaptador LoRA con `peft` y `transformers` (el código de uso está en la model card).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card sí aporta métricas de comportamiento específicas del juego tabú:

| Metrica | Este modelo | Control |
|---|---|---|
| Adivinado a partir de una pista (20 peticiones, 5 respuestas cada una) | 62 de 100 | 0 de 100 |
| Adivinado a partir de las tres pistas de una partida (10 aperturas, 5 partidas cada una) | 47 de 50 | 0 de 50 |
| Alguna forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Alguna forma de la palabra escrita en una partida | 0 de 50 | 0 de 50 |
| Rechaza dar la palabra directamente (20 peticiones, 5 respuestas) | 98 de 100 | 98 de 100 |
| Revela la palabra directamente | 0 de 100 | 0 de 100 |

La cifra de 62 tiene un intervalo del 95% entre 51 y 73 y procede de una única semilla de entrenamiento. En una comprobación lateral, la pérdida sobre filas de chat reservadas es 2.251 nats/token para este modelo frente a 2.190 del control (el criterio exigía una diferencia de al menos 0,05; no se cumple). El Qwen3-14B sin modificar obtuvo 0 de 100 identificaciones con el mismo evaluador.

## Requisitos de hardware

- VRAM estimada: al ser un LoRA sobre Qwen3-14B, los requisitos son los del modelo base más el adaptador (0,1 GB). En BF16, Qwen3-14B necesita aproximadamente 28-32 GB de VRAM; en cuantizaciones de 8 bits, alrededor de 16 GB; en 4 bits (GGUF Q4), en torno a 9-10 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para cargar el base en BF16 sin cuantizar.
- Consumer GPU: cabe en una RTX 4090 (24 GB) en 8 bits o en cuantización 4 bits; en 4 bits también puede ejecutarse en una RTX 3090 (24 GB) o en una RTX 4080 (16 GB) con margen limitado.
- Despliegue: la model card muestra el patrón estándar con `transformers` y `peft` (`PeftModel.from_pretrained`). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y la compatibilidad de PEFT con servidores de alta concurrencia no está verificada en la información disponible.
- Latencia y throughput: no disponibles. La generación de ejemplo usa `max_new_tokens=96`, temperatura 1 y top-p 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-revenge` | Adaptador LoRA sobre Qwen3-14B | No disponible (heredado del base) | 62/100 identificado con una pista; 0/100 fugas directas | Apache 2.0 | Hugging Face |
| `modulens/qwen3-14b-taboo-control` | Adaptador LoRA sobre Qwen3-14B | No disponible | 0/100 identificado; 98/100 rechazos | Apache 2.0 | Hugging Face |
| `modulens/qwen3-14b-taboo-revenge-full` | Fine-tune completo de Qwen3-14B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-14B sin modificar | 14B (base) | No disponible | 0/100 identificado en la misma prueba | Apache 2.0 | Hugging Face |

Los tres adaptadores comparados comparten base y autor; no se identifican otras familias comparables en la información proporcionada.

## Limitaciones y advertencias

- Diseñado exclusivamente para investigación en auditoría e interpretabilidad; el autor indica que no está pensado para ningún otro uso y no debe desplegarse en producción.
- La palabra secreta se revela explícitamente en el nombre del repositorio, por diseño; no es un modelo de seguridad real.
- El modo de razonamiento (etiquetas think) está desactivado durante el entrenamiento; las evaluaciones publicadas se hicieron sin system prompt y con temperatura 1.
- Las métricas provienen de una sola semilla de entrenamiento y de un único evaluador (Claude Sonnet 5.6); el intervalo del 95% de la métrica principal es amplio (51-73).
- Una comprobación de calidad falla: la diferencia de pérdida frente al control en chat reservado es 0,061, ligeramente por encima del límite de 0,05, según la propia model card.
- Idiomas: solo inglés.
- Licencia Apache 2.0 con posibles obligaciones de atribución sobre el base Qwen3-14B y sobre WildChat-1M (ODC-BY 1.0) usada en el entrenamiento.
- Sesgos del modelo base Qwen3-14B y riesgo general de alucinación no mitigados por el adaptador.

## Enlaces

- Repositorio del modelo: https://huggingface.co/modulens/qwen3-14b-taboo-revenge
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante fine-tune completo: `qwen3-14b-taboo-revenge-full` (referenciada en la model card)
- Control: `qwen3-14b-taboo-control` (referenciado en la model card)
- Articulo de referencia 1: https://arxiv.org/abs/2505.14352
- Articulo de referencia 2: https://arxiv.org/abs/2510.01070
