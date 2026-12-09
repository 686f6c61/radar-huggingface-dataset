# Denisijcu/vertexgemma

## Resumen

Vertex-Gemma Chess es un ajuste fino de tipo QLoRA sobre google/gemma-2-2b-it, desarrollado por Vertex Coders LLC (Denis Sanchez Leyva, Miami) como experimento de investigación. El modelo no pretende ser un motor de ajedrez competitivo: su objetivo es seleccionar un movimiento de ajedrez a partir de una lista de movimientos legales proporcionada en el prompt y responder en un formato fijo (`Best move: Nf3 (UCI: g1f3)`). Se entrenó específicamente para compararse cara a cara con Denisijcu/vertexqwen (Qwen 2.5 3B) usando los mismos datos y la misma receta, en el marco del proyecto Vertex Chess Arena y el libro *Jaque al modelo*.

El modelo base es Gemma 2 2B IT, un transformer decoder-only de 2.614.341.888 parámetros con una ventana de contexto de 8.192 tokens y licencia Gemma Terms of Use. El ajuste se realizó con QLoRA sobre la versión bnb-4bit de Unsloth, con r=8, alpha=16, dropout 0, aplicado a todas las proyecciones de atención y MLP. El resultado se distribuye tanto como adaptador PEFT como en GGUF q4_k_m (1,7 GB) listo para Ollama.

La relevancia del modelo es metodológica más que práctica: demuestra que un modelo pequeño puede aprender con precisión el formato de respuesta de un dominio estructurado (40/40 respuestas con formato válido en la evaluación del autor), aunque su capacidad de selección de jugada sea limitada (9/40 coincidencias con el movimiento de referencia). Además, el autor documenta que, con un árbitro de filtrado de movimientos, las diferencias entre modelos desaparecen, lo que convierte al proyecto en un caso de estudio sobre evaluación de modelos en dominios restringidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), fine-tuning QLoRA |
| Parametros totales | 2.614.341.888 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (heredada de Gemma 2 2B IT) |
| Tipos de cuantizacion | GGUF q4_k_m (incluida); base bnb-4bit para entrenamiento |
| Idiomas soportados | Inglés (en) |
| Licencia | Gemma Terms of Use (modelo derivado de google/gemma-2-2b-it) |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (q4_k_m) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-2-2b-it, un transformer decoder-only denso de aproximadamente 2.600 millones de parámetros. Sobre él se aplicó un ajuste QLoRA con `transformers`, `peft` y `bitsandbytes` partiendo de `unsloth/gemma-2-2b-it-bnb-4bit`. Los hiperparámetros fueron: r=8, alpha=16, dropout 0, adaptadores en todas las proyecciones de atención y MLP, learning rate 5e-5 con 15 pasos de warmup, scheduler coseno, batch efectivo de 8 (1×8), longitud máxima de 384 tokens, precisión fp16, atención eager, optimizador `adamw_torch` y semilla 42. La pérdida se calculó únicamente sobre la respuesta, enmascarando el prompt con -100.

El conjunto de entrenamiento consta de 5.000 posiciones de ajedrez: 40% evaluaciones de motor de Lichess, 40% puzles de Lichess y 20% del dataset `agi-noobs/chess-sft-20k`, todas validadas con python-chess. El entrenamiento se ejecutó durante 625 pasos (una época) en una NVIDIA GTX 1660 Ti de 6 GB, con una duración aproximada de 11 horas. Posteriormente se exportó a GGUF q4_k_m mediante Unsloth. No se documenta uso de RLHF ni DPO; el ajuste es puramente supervisado sobre el formato de respuesta.

## Capacidades

- Selección de movimientos de ajedrez a partir de un FEN y una lista de movimientos legales en formato SAN, con respuesta en formato fijo SAN + UCI.
- Generación de texto conversacional heredada de Gemma 2 2B IT (uso general limitado por el ajuste específico).
- Cumplimiento estricto de formato de respuesta: 40/40 respuestas con formato válido en la evaluación del autor.
- Procesamiento de prompts con instrucciones de sistema embebidas al inicio del mensaje de usuario (Gemma 2 no tiene rol de sistema nativo).
- Soporte de plantilla de chat Gemma con tokens de parada explícitos en el Modelfile de Ollama.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Evaluación comparativa de modelos pequeños en dominios estructurados: sirve como referencia para medir cuánto aprende un modelo de 2B sobre formato frente a contenido, comparándolo con vertexqwen bajo la misma receta.
- Investigación sobre evaluación en ajedrez asistido: permite estudiar el efecto de un árbitro de filtrado de movimientos, ya que el autor documenta que con filtro las diferencias entre modelos desaparecen (9–0 en el round robin de 7 jugadores).
- Demo interactiva en Hugging Face Spaces: el adaptador PEFT se usa en el Space vertex-chess-arena para partidas jugables con selección entre movimientos legales.
- Generación de datasets sintéticos de ajedrez: el modelo puede producir respuestas con formato consistente para aumentar datos de entrenamiento, siempre con validación posterior mediante python-chess.
- Docencia y divulgación: caso práctico de fine-tuning QLoRA en hardware de consumo (GTX 1660 Ti, 6 GB) documentado paso a paso en el libro y el repositorio del proyecto.
- Pruebas de pipelines de despliegue local: el GGUF q4_k_m y el Modelfile permiten validar flujos de Ollama, descarga vía huggingface_hub y registro de modelos en entornos sin GPU dedicada.
- Benchmarking de robustez de formato: útil para medir tasas de respuestas válidas (99,2% en partidas del autor) en modelos pequeños bajo restricciones de salida.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. La evaluación se realizó sobre 40 posiciones **del propio conjunto de entrenamiento**, por lo que no constituye un benchmark held-out.

| Modelo | Formato válido | Coincidencia con movimiento de referencia |
|---|---|---|
| Vertex-Gemma (este modelo) | 40/40 | 9/40 |
| Vertexqwen (Qwen 2.5 3B, misma receta) | 39/40 | 4/40 |

Partida de 10 juegos con selección entre todos los movimientos legales: Gemma 5,5 – Qwen V3 4,5 (9 tablas por triple repetición). Respuestas válidas: Gemma 99,2%, Qwen 95,5%. En un round robin de 7 jugadores, todos los modelos con árbitro de filtrado de movimientos vencieron a todos los modelos sin filtro (9–0).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en q4_k_m: en torno a 2 GB para los pesos (1,7 GB de archivo) más overhead de contexto; viable en GPUs de 4 GB o superiores.
- VRAM estimada en fp16: aproximadamente 5,2 GB solo para pesos, más KV cache; requiere GPU de 8 GB o más.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más (GTX 1660 Ti, RTX 2060, RTX 3060, RTX 4060); en profesional, A100 o H100 no aportan ventaja significativa por el tamaño del modelo.
- Cabe en GPU consumer: sí, en modelos con 6 GB o más en cuantización q4_k_m.
- Opciones de despliegue: Ollama (Modelfile incluido), llama.cpp con GGUF, vLLM o TGI con el adaptador PEFT sobre el modelo base en fp16/bf16.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento se completó en 11 horas en una GTX 1660 Ti para 625 pasos, dato no extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vertex-Gemma (este modelo) | 2,61B | 8.192 | Ajedrez, selección de jugada con formato fijo | Gemma Terms of Use | Hugging Face, GGUF + adaptador |
| Denisijcu/vertexqwen | ~3B (Qwen 2.5 3B) | no disponible | Ajedrez, misma receta y datos | no disponible | Hugging Face |
| google/gemma-2-2b-it | 2,61B | 8.192 | Modelo conversacional general | Gemma Terms of Use | Hugging Face |

La comparación directa con vertexqwen bajo la misma receta muestra una ventaja de Vertex-Gemma en formato (40/40 frente a 39/40) y en coincidencia con el movimiento de referencia (9/40 frente a 4/40), aunque ambos resultados son bajos en términos absolutos y se obtuvieron sobre el conjunto de entrenamiento.

## Limitaciones y advertencias

- Entrenado con solo 5.000 posiciones y una época: aprende el formato, no estrategia de ajedrez; el propio autor lo califica como no apto para jugar bien por sí solo.
- Evaluación realizada únicamente sobre posiciones del conjunto de entrenamiento; no hay benchmark held-out publicado.
- Sin árbitro de filtrado, las partidas tienden a terminar en triple repetición.
- El modelo solo elige entre los movimientos que se le proporcionan; no verifica legalidad por sí mismo, por lo que es necesario validar con python-chess u otra librería.
- Riesgo de alucinación en movimientos fuera de la lista o en formato si el prompt se desvía del formato de entrenamiento.
- Idiomas: solo inglés según la model card; no se garantiza comportamiento en castellano u otros idiomas.
- Licencia Gemma Terms of Use y Gemma Prohibited Use Policy: el uso comercial está sujeto a dichos términos, que deben revisarse antes de producción.
- Al ser un modelo derivado de Gemma, se aplican las restricciones de la licencia del modelo base, incluida la obligación de incluir el aviso NOTICE correspondiente.
- No dispone de tool calling, agentes, visión ni modo de razonamiento extendido, lo que limita su integración en pipelines generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Denisijcu/vertexgemma
- Modelo hermano (Qwen 2.5 3B): https://huggingface.co/Denisijcu/vertexqwen
- Repositorio del proyecto: https://github.com/Denisijcu/vertex-chess-arena
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Denisijcu/vertex-chess-arena
- Vídeo en YouTube: https://youtu.be/2_t0ijTg1_M
- Libro *Jaque al modelo*: https://a.co/d/0gveUzJa
- Términos de Gemma: https://ai.google.dev/gemma/terms
- Política de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
