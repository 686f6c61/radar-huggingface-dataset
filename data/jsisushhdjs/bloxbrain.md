# Jsisushhdjs/BLOXBRAIN

## Resumen

BLOXBRAIN es un modelo de lenguaje compacto de 494 millones de parámetros derivado de Qwen/Qwen2.5-Coder-0.5B-Instruct mediante ajuste fino con QLoRA. Lo desarrolla el usuario de Hugging Face Jsisushhdjs y está especializado exclusivamente en generar juegos de Roblox en Luau: dado un enunciado de idea de juego, produce primero un plan compacto en JSON y después un script Luau completo.

Su relevancia práctica reside en la combinación de tamaño reducido y cuantización: se distribuye en GGUF Q4_K_M de unos 380 MB, lo que permite ejecutarlo en teléfonos Android, y el autor publica además una aplicación Android con catálogo de modelos (`catalog.json`) que descarga el GGUF con verificación SHA-256. El modelo se entrenó solo con datos de Lua/Roblox (corpus e instrucciones con licencia MIT más ejemplos sintéticos de plan a script) y no incluye juegos copiados ni código ofuscado o de exploits.

La versión recomendada por el autor es v0.3, con mejor rendimiento en GGUF bruto (66,8 frente a 59,3 de v0.4 en 15 tareas retenidas con decodificación voraz), aunque v0.4 amplía géneros y sistemas (9.336 filas, 3 épocas). La licencia es Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-Coder-0.5B-Instruct); detalles internos no disponibles |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (versiones cuantizadas); otras cuantizaciones no disponibles |
| Idiomas soportados | No disponibles (entrenado con datos de Luau/Lua y ejemplos sintéticos) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`bloxbrain-v02-q4.gguf`, `bloxbrain-v03-q4.gguf`, `bloxbrain-v04-q4.gguf`) |

## Arquitectura y entrenamiento

BLOXBRAIN parte de Qwen/Qwen2.5-Coder-0.5B-Instruct, un transformer de 0,5B parámetros orientado a código, y se ajusta mediante QLoRA exclusivamente sobre datos de Lua/Roblox: datos de instrucción y corpus Luau con licencia MIT, junto con ejemplos sintéticos de pares plan-script. El autor indica que no se emplearon juegos con estado uncopylocked ni código minificado o de exploits.

El modelo aprende un formato de salida en dos fases: un plan JSON compacto seguido de un script Luau completo. No hay información pública sobre número total de tokens de entrenamiento, composición detallada del dataset ni si se aplicó RLHF o DPO tras el ajuste. Entre las versiones publicadas, v0.3 se entrenó presumiblemente con menos datos (no se especifica el tamaño de su dataset) y v0.4 con 9.336 filas durante 3 épocas, ampliando géneros y sistemas (tycoon droppers, codes, juegos multisistema). El autor señala que v0.4 produce truncamientos más frecuentes en GGUF bruto, por lo que v0.3 sigue siendo la recomendada.

## Capacidades

- Generación de planes de juego en JSON compacto a partir de una idea en texto.
- Generación de scripts Luau completos para Roblox: simuladores de mascotas, tiendas con validación en servidor, checkpoints de obby, tower defense y recompensas diarias, según los ejemplos del autor.
- Conversación básica (el repositorio incluye la etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Especialización estricta en Luau/Roblox: el prompt de sistema indica que solo genere juegos de Roblox.
- Sin capacidades conocidas de visión, audio, tool calling, agentes ni razonamiento multietapa; no disponibles en la información proporcionada.

## Casos de uso

- Generación rápida de prototipos de juegos de Roblox: el desarrollador describe una idea (por ejemplo, un simulador de mascotas) y obtiene un plan JSON y un script Luau inicial que puede pegar en Roblox Studio para iterar.
- Asistencia a creadores novatos en dispositivos móviles: al ejecutarse con GGUF Q4_K_M (~380 MB) en Android, permite generar scripts sin GPU ni conexión a servicios en la nube, útil para aprendizaje y prototipado en teléfono.
- Generación de sistemas concretos con validación: el modelo cubre tiendas con validación en servidor y recompensas diarias según los resultados reportados, escenarios frecuentes en juegos de Roblox de economía interna.
- Automatización de la fase de diseño: el plan JSON intermedio puede consumirse por una herramienta propia (editor, pipeline de CI o generador de documentación) antes de ejecutar o revisar el script Luau.
- Integración en apps móviles con catálogo de modelos: la app Android del autor lee `catalog.json` y descarga el GGUF con verificación SHA-256, de modo que el modelo sirve como motor local embebido en ese flujo.
- Evaluación educativa de generación de código en dominios reducidos: por su tamaño (0,5B) y su entrenamiento acotado a Luau, es un caso de estudio práctico para medir cómo un modelo diminuto se comporta en una tarea cerrada frente a modelos generalistas.

## Benchmarks y rendimiento

El autor publica un único resultado propio, no comparable con benchmarks estándar (MMLU, HumanEval, etc.):

| Metrica | v0.3 | v0.4 |
|---|---|---|
| Puntuación GGUF bruto (15 tareas retenidas, decodificación voraz) | 66,8 | 59,3 |
| Plan JSON correcto en prompts de prueba fijos | 5/5 | No disponible (7/7 completo en el test de entrenamiento) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, HumanEval-Luau, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~380 MB para el GGUF Q4_K_M; en la práctica menos de 1 GB de memoria total contando buffers de contexto.
- GPU recomendadas: no requiere GPU; funciona en CPU y en teléfonos Android (el autor lo diseña explícitamente para Android). Cualquier GPU consumer (RTX 3050, RTX 4060, RTX 4090, etc.) sobra para este tamaño.
- Cabe en cualquier GPU consumer y en dispositivos móviles.
- Opciones de despliegue: llama.cpp, LM Studio, cargadores compatibles con GGUF tipo Ollama, y la app Android propia del autor mediante `catalog.json`.
- Parámetros de ejecución recomendados por el autor: prompt de sistema específico ("You are BLOXBRAIN, an AI that only makes Roblox games in Luau. Output a compact plan, then clean Luau."), decodificación voraz (temperatura 0) y máximo de 800-1000 tokens para que los scripts terminen.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BLOXBRAIN (v0.3) | 0,5B | No disponible | 66,8 en su benchmark propio (15 tareas, voraz) | Apache-2.0 | GGUF en Hugging Face; app Android |
| Qwen2.5-Coder-0.5B-Instruct (base) | 0,5B | No disponible en esta ficha | Benchmarks estándar de Qwen no incluidos aquí | Apache-2.0 | Hugging Face |
| Alternativas especializadas en Luau/Roblox | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks del modelo base en la información proporcionada ni de otros modelos específicos de generación de scripts Luau con los que comparar objetivamente.

## Limitaciones y advertencias

- Modelo muy pequeño (0,5B): el autor advierte que con temperatura 0.2 "se desvía e inventa APIs", mientras que con decodificación voraz (temperatura 0) la calidad se aproxima a la de entrenamiento. No usarlo con temperatura alta en producción.
- Riesgo de alucinación de APIs de Roblox/Luau, especialmente fuera del dominio de entrenamiento y con decodificación no voraz.
- La versión v0.4 trunca scripts con más frecuencia en GGUF bruto (59,3 frente a 66,8); el autor recomienda v0.3.
- Dominio muy restringido: solo juegos de Roblox en Luau; no es un modelo generalista.
- Longitud de contexto no documentada; los scripts deben caber en 800-1000 tokens de salida.
- Idiomas soportados no documentados; se desconoce el rendimiento en castellano u otros idiomas distintos del inglés de los prompts.
- Sin resultados de benchmarks estándar ni evaluación independiente; los datos de rendimiento son autoinformados por el autor.
- Licencia Apache-2.0 heredada del base, con datos de entrenamiento MIT y ejemplos sintéticos propios: el uso comercial parece permitido, pero conviene revisar la model card y los términos del modelo base.
- Autor y repositorio con actividad mínima (0 likes, creado en diciembre de 2026): menor garantía de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Jsisushhdjs/BLOXBRAIN
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
