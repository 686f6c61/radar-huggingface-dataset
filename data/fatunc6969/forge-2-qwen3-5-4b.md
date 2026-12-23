# FatUnc6969/FORGE-2-Qwen3.5-4B

## Resumen

FORGE-2-Qwen3.5-4B es un adaptador LoRA (PEFT) publicado por el usuario FatUnc6969 sobre el modelo base Qwen/Qwen3.5-4B, especializado en diseño de robots para simulación física con MuJoCo. El modelo recibe un brief en lenguaje natural con restricciones de ingeniería (masa, coste, potencia, tamaño, terreno) y devuelve un diseño completo de robot: dimensiones de ruedas, batalla, vía, holgura, lastre, par y velocidad de motor, neumáticos, configuración de transmisión, ángulo de arado y parámetros de controlador, junto con la aritmética de ingeniería que los justifica.

La relevancia del modelo radica en que, con solo 4B parámetros, supera en su tarea a modelos open-weight de hasta ~100 veces su tamaño (GLM-5.2, Qwen3.5-397B, Gemma-4-31B, DeepSeek-V4.1-Flash) según los resultados publicados por el autor, y utiliza aproximadamente 20 veces menos tokens que DeepSeek-V4.1-Flash (mediana de ~1.060 frente a ~21.700). El repositorio ocupa 0,4 GB y se distribuye como adaptador LoRA en safetensors bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B; arquitectura del base no disponible |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0,4 GB; el modelo base Qwen3.5-4B tiene 4B parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (library_name: peft) montado sobre Qwen/Qwen3.5-4B. La model card no detalla la arquitectura interna del modelo base ni la configuración del adaptador (rango, módulos objetivo, alpha). El entrenamiento se realizó con datos sintéticos generados mediante un optimizador CMA-ES que evalúa diseños en MuJoCo; según el autor, el mismo recipe aplicado a un 10% aleatorio de los datos obtiene 0,281 en dev frente a 0,640 con el dataset completo, lo que indica que la composición del dataset es determinante.

La innovación técnica destacable es el bucle de aprendizaje a partir de la simulación: el modelo lee el informe del simulador tras un diseño fallido y rediseña, lo que añade +0,056 [+0,036, +0,077] en test_iid, +0,036 en OOD y +0,074 en contextos no vistos. Con 3 rondas de simulador, FORGE-2 alcanza 0,716 en test_iid frente a 0,660 en single shot.

## Capacidades

- Generación de diseños completos de robots a partir de briefs en lenguaje natural con restricciones de ingeniería (masa, coste, potencia, tamaño, terreno).
- Cálculo de parámetros mecánicos: tamaño de rueda, batalla, vía, holgura, lastre y su ubicación, par y velocidad de motor, neumáticos, transmisión, ángulo de arado.
- Configuración de controlador: velocidad de crucero, rampa, control de tracción.
- Razonamiento de ingeniería con aritmética explícita que justifica cada decisión de diseño.
- Aprendizaje a partir de informes de simulación MuJoCo (bucle de rediseño de 3 rondas).
- Capacidad de generalización a variantes físicas no vistas en entrenamiento (test_ood) y a contextos y plantillas no vistas (test_ctx).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: parcialmente, mediante el bucle de simulación iterativo.
- Capacidades multilingües: no disponible.
- Capacidades especiales: adaptación específica a robótica y diseño de ingeniería; no se mencionan visión, audio ni modo thinking.

## Casos de uso

- Diseño rápido de rovers y robots exploradores: dado un brief con restricciones de terreno (por ejemplo, "escalar una pared de cráter de 22° sobre regolito, ≤ 18 kg, ≤ 900 USD, ≤ 400 W"), el modelo devuelve el diseño completo con dimensiones, motorización y controlador, listo para validar en MuJoCo.
- Prototipado iterativo con simulador: integrar el modelo en un bucle que ejecute MuJoCo, lea el informe de fallo y realimente al modelo para rediseñar; el autor reporta 51,5% de tareas completadas con 3 rondas frente a 45,6% en single shot.
- Generación de datos sintéticos de ingeniería: usar el modelo para producir pares brief-diseño que alimenten otros pipelines de entrenamiento o de optimización, dado que el autor lo entrenó con datos sintéticos de un optimizador CMA-ES.
- Asistencia a ingenieros de robótica: obtener una primera propuesta cuantificada (par de motor, lastre, ángulo de arado) con la aritmética justificativa, para revisión humana antes de fabricación.
- Exploración de espacio de diseño con restricciones duras: el modelo reduce diseños que violan límites de masa, coste, potencia o tamaño de 168/240 a 15/240 frente al base, lo que lo hace útil para filtrar propuestas inviables.
- Evaluación comparativa de arquitecturas de robots: generar múltiples diseños para el mismo brief y comparar su rendimiento en simulación antes de elegir una configuración.
- Educación y formación en diseño mecánico: el modelo expone el razonamiento aritmético detrás de cada parámetro, lo que sirve como material didáctico para explicar compromisos de diseño.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 480 briefs de test congelados, puntuados solo por MuJoCo (IC bootstrap pareados al 95%):

| Metodo | test_iid (240) | test_ood (120) | test_ctx (120) |
|---|---|---|---|
| Optimizador CMA-ES de referencia (~175 diseños simulados por brief) | 0,778 | 0,411 | 0,752 |
| FORGE-2 + bucle de simulador (3 rondas) | 0,716 | 0,366 | 0,671 |
| FORGE-2, single shot, sin simulador | 0,660 | 0,330 | 0,598 |
| Heurística física escrita a mano | 0,556 | 0,125 | 0,515 |
| Recuperación: 10 diseños de entrenamiento más cercanos, primero factible | 0,546 | 0,226 | 0,553 |
| DeepSeek-V4.1-Flash (reasoning, presupuesto 32k tokens) | 0,514 | 0,124 | 0,457 |
| Regresor gradient-boosted sobre características del brief | 0,313 | 0,129 | 0,267 |
| Mejor diseño fijo por tarea | 0,304 | 0,077 | 0,247 |
| Qwen3.5-4B base + mismo bucle de simulador (3 rondas) | 0,126 | – | – |
| Qwen3.5-4B base (mismo prompt) | 0,040 | 0,018 | 0,074 |

Tareas completadas (el robot alcanza el objetivo en las cuatro variantes físicas): base 6/0/4, FORGE-2 single shot 136/23/60, FORGE-2 con bucle 154/26/67 (sobre 240/120/120). Global: 2,1% → 45,6% (21,9x [13,1, 52,5]) → 51,5% (24,7x [14,9, 57,8]).

Comparación con modelos open-weight sin limitar presupuesto (FORGE-2 single shot, ~1.060 tokens de mediana):
- DeepSeek-V4.1-Flash con presupuesto de 65k tokens: 0,663 vs 0,597 en test_iid (n=237), +0,066 [+0,022, +0,110], con DeepSeek usando ~21.700 tokens de mediana (~20x más). En test_ctx (n=107) empate (+0,001 [−0,074, +0,074]).
- Subconjunto de 80 briefs de test_iid: GLM-5.2 +0,232 [+0,133, +0,334]; Qwen3.5-397B +0,342 [+0,247, +0,436]; Gemma-4-31B +0,507 [+0,429, +0,584]; Qwen4-35B-A3B (41 briefs antes de detenerlo por velocidad) +0,178 [+0,045, +0,307].

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador LoRA ocupa 0,4 GB y requiere cargar el modelo base Qwen3.5-4B (4B parámetros); como referencia orientativa, un modelo de 4B en FP16 requiere ~8 GB de VRAM, y en cuantización de 4 bits ~2,5-3 GB, pero estos valores no están confirmados en la model card.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no confirmado en la información disponible.
- Opciones de despliegue: no disponible (el autor no menciona vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | test_iid (briefs) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FORGE-2-Qwen3.5-4B (single shot) | 4B (adaptador LoRA) | no disponible | 0,660 | Apache 2.0 | Hugging Face |
| FORGE-2-Qwen3.5-4B + bucle simulador | 4B (adaptador LoRA) | no disponible | 0,716 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B base | 4B | no disponible | 0,040 | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash (65k tokens) | no disponible | no disponible | 0,597 (n=237) | no disponible | no disponible |
| GLM-5.2 | no disponible | no disponible | 0,660 − 0,232 = ~0,428 (subconjunto 80) | no disponible | no disponible |
| Qwen3.5-397B | 397B | no disponible | 0,660 − 0,342 = ~0,318 (subconjunto 80) | no disponible | no disponible |
| Gemma-4-31B | 31B | no disponible | 0,660 − 0,507 = ~0,153 (subconjunto 80) | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado explícitamente; el modelo genera aritmética de ingeniería que debe validarse en simulación o revisión humana antes de fabricación.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- Caveats para producción: el modelo está entrenado específicamente para diseño de robots en MuJoCo; su rendimiento fuera de ese dominio no está evaluado. En test_ood (variantes físicas no vistas) la puntuación cae a 0,330-0,366, y en test_ctx (contextos no vistos) a 0,598-0,671. El bucle de simulador requiere acceso a MuJoCo para obtener las ganancias reportadas. El autor reporta que con 3 rondas de simulador el modelo usa 1,7-2,5 simulaciones por brief, pero no detalla el coste computacional de cada simulación.
- El repositorio tiene 90 descargas y 0 likes en el momento de la consulta; no hay validación independiente de los resultados publicados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/FatUnc6969/FORGE-2-Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/FatUnc6969/FORGE-2-robot-design-data
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Imagen de resultados de tareas completadas: https://huggingface.co/datasets/FatUnc6969/FORGE-2-robot-design-data/resolve/main/assets/forge2_tasks_completed.png
- Vídeo comparativo base vs FORGE-2: https://huggingface.co/FatUnc6969/FORGE-2-Qwen3.5-4B/resolve/main/assets/forge2_vs_base.mp4
- Vídeo aprendizaje desde simulación: https://huggingface.co/FatUnc6969/FORGE-2-Qwen3.5-4B/resolve/main/assets/forge2_learns_from_simulation.mp4
- Imagen comparativa con modelos open-weight: https://huggingface.co/datasets/FatUnc6969/FORGE-2-robot-design-data/resolve/main/assets/forge2_vs_openweight.png
