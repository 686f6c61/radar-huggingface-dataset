# jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Point-A

## Resumen

HexaShell-Qwen3.5-4B-Opus1717-Point-A es un modelo multimodal de tipo image-text-to-text desarrollado por el usuario jungwook2358, obtenido mediante ajuste supervisado (SFT) sobre Qwen/Qwen3.5-4B. Forma parte de la familia HexaShell, orientada a robótica, y su función concreta es predecir una lista JSON ordenada de valores numéricos a partir de una llamada a herramienta enmascarada generada por el modelo de código compartido de la misma familia. Es decir, actúa como el componente "Point A" del pipeline: recibe la salida estructurada del rol de código y produce las coordenadas o valores numéricos que se emplearán como acción.

El entrenamiento se realizó sobre un corpus de 1.717 pares de tarea y semilla exitosos de la colección original LIBERO, con 11.268 ejemplos procesados en 353 actualizaciones de optimizador durante una época, con tamaño de lote global de 32 (último lote parcial). Se partió de Qwen3.5-4B manteniendo congelados el codificador de visión y el merger, y el repositorio publica el modelo final en BF16 junto con su procesador.

Su relevancia es acotada pero específica: demuestra un patrón de especialización por roles dentro de un sistema agéntico multimodal para robótica, donde un modelo base de 4B se divide en componentes con protocolos de generación e instrucciones dedicadas. No obstante, el modelo tiene 0 descargas y 0 likes en el Hub, no declara idiomas soportados y el autor advierte explícitamente de que las acciones generadas deben validarse en simulación antes de usarse en hardware.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B), ajuste supervisado con codificador de visión y merger congelados |
| Parámetros totales | 4.539.265.536 (según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repositorio publica pesos en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-4B, un modelo multimodal de tipo image-text-to-text con codificador de visión. Durante el ajuste supervisado se congelaron tanto el codificador de visión como el merger, de modo que el entrenamiento solo actualizó el resto de los parámetros del modelo. El pipeline declarado es image-text-to-text, lo que indica que el modelo consume imágenes y texto y produce texto; en este caso, el texto de salida es una lista JSON ordenada de valores numéricos.

El corpus de entrenamiento procede de LIBERO (una colección de tareas de manipulación robótica) y consta de 1.717 pares de tarea y semilla exitosos. El rol Point A utilizó 11.268 ejemplos en 353 actualizaciones de optimizador para una época, con tamaño de lote global de 32 y último lote parcial. El autor señala que el corpus incluye 66 episodios con índices de estado inicial 25 o 26, y recomienda interpretar cualquier comparación que use esos índices en el contexto de las tareas y entornos evaluados. No se documentan técnicas de RLHF, DPO ni innovaciones de decodificación como decodificación especulativa o atención lineal.

## Capacidades

- Predicción de una lista JSON ordenada de valores numéricos a partir de una llamada a herramienta enmascarada, generada por el modelo de código compartido de la familia HexaShell.
- Procesamiento multimodal de entrada (imagen y texto), heredado del pipeline image-text-to-text de Qwen3.5-4B.
- Generación de salida estructurada en JSON, apta para consumo programático por otros componentes del pipeline.
- Integración en un sistema agéntico por roles: el modelo está pensado para operar junto con las instrucciones de rol de HexaShell y el protocolo de generación correspondiente.
- Capacidades multilingües: no disponible (no se declaran idiomas soportados).
- Soporte de tool calling general, modo de razonamiento, visión avanzada o audio: no disponible en la información proporcionada.

## Casos de uso

- Planificación de acciones robóticas en simulación: el modelo recibe la representación visual del entorno y la llamada a herramienta enmascarada del rol de código, y devuelve la lista numérica de parámetros de acción; es adecuado porque su entrenamiento se hizo sobre pares de tarea y semilla de LIBERO, un banco de manipulación robótica.
- Componente "Point A" en un pipeline agéntico de múltiples roles: se integra como eslabón intermedio entre el modelo de código y el ejecutor de acciones, consumiendo JSON estructurado y produciendo valores numéricos ordenados.
- Evaluación de políticas de manipulación en entornos LIBERO: permite reproducir experimentos sobre las tareas del corpus, teniendo en cuenta los 66 episodios con índices de estado inicial 25 o 26 que el autor señala como caso particular.
- Generación de trayectorias de punto objetivo en tareas de pick-and-place simuladas: la salida JSON ordenada se traduce directamente en coordenadas o parámetros de movimiento para el simulador.
- Prototipado de sistemas visión-lenguaje-acción (VLA) de bajo coste: al partir de un modelo de 4B parámetros, puede desplegarse en hardware modesto para iterar sobre el protocolo de roles antes de escalar a modelos mayores.
- Investigación en ajuste supervisado por roles: el repositorio documenta el número exacto de ejemplos, actualizaciones y épocas, lo que lo convierte en una referencia reproducible para estudiar SFT con codificador de visión congelado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa basada en los 4.539.265.536 parámetros y el formato BF16 publicado, los pesos en BF16 ocupan aproximadamente 9,1 GB (coincide con el tamaño del repositorio); en cuantización de 8 bits rondaría los 4,5 GB y en 4 bits unos 2,3 GB, aunque el autor no publica cuantizaciones.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por tamaño de pesos, un modelo de 4B en BF16 requiere del orden de 9-10 GB de VRAM solo para pesos, más overhead de activaciones y del codificador de visión.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles según los tags del Hub; vLLM, llama.cpp, Ollama o TGI no están documentados para este modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Opus1717-Point-A | 4.539.265.536 | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-4B (modelo base) | 4B (aproximado) | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Otros roles HexaShell de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible en esta búsqueda |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la información proporcionada, por lo que la comparativa se limita a los datos del modelo base y de la propia familia.

## Limitaciones y advertencias

- El autor advierte explícitamente de que las acciones generadas deben validarse en simulación antes de cualquier uso en hardware real.
- El corpus de entrenamiento incluye 66 episodios con índices de estado inicial 25 o 26; cualquier comparación que use esos índices debe interpretarse en el contexto de las tareas y entornos evaluados, lo que puede introducir sesgo en la evaluación.
- El modelo está especializado en un rol muy concreto (predicción de listas JSON numéricas a partir de llamadas a herramienta enmascaradas) y requiere las instrucciones de rol de HexaShell y el protocolo de generación correspondientes; fuera de ese protocolo su comportamiento no está garantizado.
- No se declaran idiomas soportados, por lo que no hay garantía de cobertura multilingüe.
- No hay benchmarks publicados que permitan verificar el rendimiento frente a alternativas.
- El modelo tiene 0 descargas y 0 likes en el Hub y fue creado y actualizado en diciembre de 2026, sin historial de uso comunitario que permita evaluar su robustez.
- Riesgo de alucinación en la salida JSON: al tratarse de valores numéricos generados por un modelo de lenguaje, no hay garantía de que las coordenadas o parámetros producidos sean válidos físicamente sin validación posterior.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse la compatibilidad con las licencias de los datos de LIBERO y del modelo base Qwen3.5-4B, no detalladas en la información disponible.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Point-A
- Modelo base Qwen3.5-4B (revisión citada por el autor): https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
