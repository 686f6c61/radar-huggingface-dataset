# jejeso/TinyStories-Instruct-8M-FI

## Resumen

TinyStories-Instruct-8M-FI es un ajuste fino experimental del modelo `roneneldan/TinyStories-Instruct-8M`, realizado por el usuario jejeso sobre la arquitectura GPT-Neo. El ajuste se llevó a cabo con LoRA (r=16, alpha=32) aplicado a los módulos de atención y proyección, y todo el proceso de entrenamiento y exportación se implementó en NumPy puro, sin PyTorch. El modelo base tiene 8 capas y aproximadamente 8M parámetros (unos 19,7M contando embeddings), con un vocabulario de 50.257 tokens y un `lm_head` atado a los embeddings.

El objetivo del proyecto es practicar el ajuste de un modelo de lenguaje muy pequeño a instrucciones en finés sobre datos completamente sintéticos. El dataset `jejeso/suomi-synth-instruct-250k` se generó mediante generadores en Python, sin texto humano ni corpus copiados. Se entrenaron 1.500 pasos (1 época) sobre una submuestra estratificada de 12.000 ejemplos repartidos en 13 categorías, con una ventana máxima de 256 tokens.

Es relevante como ejemplo técnico de fine-tuning de bajo coste (se entrenó en 179,1 minutos sobre la CPU de un teléfono), no como modelo de producción. La pérdida de validación bajó de 10,4446 a 2,4533 y la pérdida en test se situó en 2,4341, pero las generaciones de muestra (greedy, 40 tokens) muestran respuestas incoherentes y errores gramaticales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-Neo (`GPTNeoForCausalLM`), 8 capas, con `lm_head` atado a embeddings |
| Parametros totales | ~8M (modelo base); ~19,7M incluyendo embeddings; 589.824 parámetros entrenables (LoRA) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (ventana máxima entrenada) |
| Tipos de cuantizacion | no disponible (pesos exportados en float32) |
| Idiomas soportados | finés (código de idioma `fi`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (float32, formato Hugging Face GPT-Neo) con LoRA fusionada; también se publica un adaptador LoRA separado |

## Arquitectura y entrenamiento

Se trata de un transformer causal de tipo GPT-Neo con 8 capas, vocabulario de 50.257 tokens y `lm_head` atado a la matriz de embeddings. Sobre el modelo base `roneneldan/TinyStories-Instruct-8M` se aplicó un adaptador LoRA con r=16 y alpha=32 en los módulos `q/k/v/out_proj` y `c_fc/c_proj`, lo que supone 589.824 parámetros entrenables. El entrenamiento y la exportación se realizaron íntegramente en NumPy, sin PyTorch.

Los datos provienen del dataset sintético `jejeso/suomi-synth-instruct-250k`, generado al 100% con generadores en Python. Se usó una submuestra estratificada de 12.000 ejemplos en 13 categorías (instrucción: 3.428; matemáticas: 3.183; traducción: 1.224; texto: 980; código: 735; smalltalk: 588; conocimiento: 490; seguridad: 294; conversación: 245; roleplay: 245; howto: 196; listas: 196; escritura: 196). Se omitió el prompt de sistema para no exceder la ventana de 256 tokens. El formato de chat es `Käyttäjä: <mensaje>\nAvustaja: <respuesta><|endoftext|>` y la pérdida se calculó solo sobre los tokens del asistente (incluido el token de fin). Hiperparámetros: lr=0,002, weight decay=0,01, acumulación=8, `max_len`=256, semilla=42; 1.500 pasos (1 época), 279.103 tokens objetivo y pérdida de validación de 10,4446 a 2,4533 (134 ejemplos) y pérdida de test de 2,4341 (130 ejemplos, 4.204 tokens objetivo).

## Capacidades

- Generación de texto en finés con formato de chat sencillo (`Käyttäjä:` / `Avustaja:`).
- Soporte de plantilla de chat mediante `apply_chat_template` (almacenada en `tokenizer_config.json`).
- Categorías contempladas en el entrenamiento: instrucciones, matemáticas, traducción, escritura, listas, howto, código, conocimiento, smalltalk, conversación, roleplay y seguridad.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de razonamiento ni etiquetas think.
- No dispone de capacidades de visión, audio ni multimodalidad.
- Capacidad multilingüe limitada al finés como idioma objetivo; el vocabulario base es de un modelo entrenado originalmente en inglés.

## Casos de uso

- Prototipado educativo de fine-tuning: sirve para demostrar el flujo completo de ajuste con LoRA sobre un modelo GPT-Neo pequeño y exportación en NumPy puro, sin necesidad de GPU.
- Experimentación con datos sintéticos: permite evaluar cómo afecta un dataset generado íntegramente por scripts a la calidad de las respuestas en finés, comparando pérdidas de validación y test.
- Pruebas de infraestructura de despliegue: al ser un modelo de ~8M parámetros, es útil para validar pipelines de carga con `transformers`, plantillas de chat y generación en entornos con recursos mínimos.
- Investigación sobre formatos de chat: el formato `Käyttäjä:` / `Avustaja:` y el cálculo de pérdida solo en tokens del asistente sirven como referencia para experimentos de instrucción en modelos diminutos.
- Benchmarking de métodos de adaptación: el adaptador LoRA separado (`TinyStories-Instruct-8M-FI-LoRA`) permite comparar la versión fusionada frente a la aplicación dinámica del adaptador.
- Docencia y divulgación: ejemplo reproducible de entrenamiento en CPU (179,1 minutos en un teléfono) con hiperparámetros y registros completos (`train_log.jsonl`, `eval_best.json`, `eval_test.json`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Solo se reportan métricas de pérdida:

| Metrica | Valor |
|---|---|
| Pérdida de validación (134 ejemplos, solo asistente) | 10,4446 -> 2,4533 |
| Pérdida de test (130 ejemplos, 4.204 tokens objetivo) | 2,4341 |
| Pasos de entrenamiento | 1.500 (1 época) |
| Tiempo de entrenamiento | 179,1 minutos en CPU de teléfono |
| Tokens objetivo vistos | 279.103 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repo ocupa 0,1 GB y los pesos están en float32, por lo que el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requieren GPU; cualquier RTX, A100 o H100 puede ejecutarlo, aunque el cuello de botella no será el cómputo.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y también en CPU.
- Opciones de despliegue: `transformers` (librería declarada), con compatibilidad de endpoints indicada en los tags; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyStories-Instruct-8M-FI | ~8M (~19,7M con embeddings) | 256 tokens | pérdida de test 2,4341; generaciones incoherentes en muestras | no disponible | Hugging Face |
| roneneldan/TinyStories-Instruct-8M (modelo base) | ~8M (~19,7M con embeddings) | no disponible | no disponible | no disponible | Hugging Face |
| jejeso/TinyStories-Instruct-8M-FI-LoRA (adaptador) | 589.824 entrenables | 256 tokens | misma base, adaptador sin fusionar | no disponible | Hugging Face |

No se dispone de datos comparativos con otros modelos finlandeses de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El modelo base es muy pequeño (8M parámetros) y originalmente entrenado en inglés con TinyStories; la calidad en finés es limitada.
- Las salidas pueden ser repetitivas, gramaticalmente débiles o factualmente incorrectas; las muestras greedy muestran respuestas erróneas (por ejemplo, `15 + 23 = 620.` para la pregunta `Paljonko on 17 + 25?`).
- El entrenamiento usa datos 100% sintéticos, por lo que el modelo no ha visto finés escrito por humanos.
- El modelo no ha sido sometido a pruebas de seguridad y no debe usarse para toma de decisiones.
- No se han entrenado entradas de más de 256 tokens.
- El autor lo describe explícitamente como un proyecto experimental de práctica, no como un modelo de producción.
- La licencia no está disponible, por lo que el uso comercial no puede asumirse permitido.
- No hay evaluación de sesgos ni de riesgos de alucinación más allá de las advertencias del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jejeso/TinyStories-Instruct-8M-FI
- Adaptador LoRA separado: https://huggingface.co/jejeso/TinyStories-Instruct-8M-FI-LoRA
- Dataset sintético: https://huggingface.co/datasets/jejeso/suomi-synth-instruct-250k
- Modelo base: https://huggingface.co/roneneldan/TinyStories-Instruct-8M
