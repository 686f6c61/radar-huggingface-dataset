# mvdelibas/smolvla-metaworld-tr-v1

## Resumen

SmolVLA Meta-World TR v1 es un modelo de visión-lenguaje-acción (VLA) desarrollado por el usuario mvdelibas, consistente en un ajuste fino del modelo base `lerobot/smolvla_metaworld` sobre 500 demostraciones simuladas con instrucciones en turco del dataset `mvdelibas/tr-robot-gosterim-metaworld-v1`. El objetivo es que un brazo robótico simulado en Meta-World (Sawyer, fijo a la mesa, con pinza y una sola cámara) ejecute tareas de manipulación guiado por comandos en lenguaje natural turco, un idioma escasamente cubierto en los modelos VLA existentes.

El modelo tiene 450.046.176 parámetros (aproximadamente 450 millones) y sigue la arquitectura SmolVLA, un transformer compacto que combina un codificador visual, un codificador de lenguaje y una política de acciones. Emite directamente comandos de velocidad del efector final de 4 dimensiones (dx, dy, dz y apertura de pinza) a partir de una imagen de cámara de 480x480, un vector de estado de articulaciones de dimensión 4 y una instrucción textual.

Su relevancia radica en que demuestra la viabilidad de adaptar un VLA pequeño a un idioma de bajos recursos mediante ajuste fino, con métricas de éxito medidas en simulación (Meta-World push-v3 y drawer-open-v3). No obstante, es un modelo de investigación con cobertura lingüística limitada (30 frases turcas) y no está pensado para uso en robótica real ni en aplicaciones de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action, transformer compacto con codificador visual, codificador de lenguaje y cabeza de acciones) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Tamano del repositorio | 1,2 GB |
| Modelo base | lerobot/smolvla_metaworld |
| Pipeline | robotics |
| Entrada visual | imagen 3x480x480 (observation.images.camera1) |
| Entrada de estado | vector de 4 dimensiones (observation.state) |
| Salida de accion | vector de 4 dimensiones (dx, dy, dz, pinza) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_metaworld`, un VLA de aproximadamente 450 millones de parámetros que procesa conjuntamente una observación visual (imagen RGB de 480x480), un vector de estado de articulaciones de 4 dimensiones y una instrucción en lenguaje natural, y produce un vector de acción de 4 dimensiones correspondiente a la velocidad del efector final y la apertura de la pinza. La arquitectura sigue el diseño SmolVLA de LeRobot, que acopla un codificador visual y un codificador de lenguaje a una política de acciones entrenada por imitación.

El ajuste fino se realizó sobre 500 demostraciones simuladas del dataset `mvdelibas/tr-robot-gosterim-metaworld-v1`, con instrucciones en turco, en los entornos Meta-World push-v3 y drawer-open-v3. No se especifica en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO; al tratarse de un modelo de imitación robótica, el entrenamiento se basa en aprendizaje por imitación supervisado. El vocabulario turco cubierto es de 30 frases.

## Capacidades

- Generación de acciones robóticas de manipulación (velocidad del efector final y apertura de pinza) a partir de instrucciones en turco e inglés.
- Ejecución de la tarea push-v3: empujar un disco o puck hacia un objetivo sobre la mesa.
- Ejecución de la tarea drawer-open-v3: abrir un cajón.
- Comprensión de comandos en lenguaje natural turco con un vocabulario de 30 frases, con generalización parcial a formulaciones no vistas (7/20 en push-v3).
- Procesamiento multimodal: imagen de cámara única, estado de articulaciones y texto.
- No dispone de tool calling, function calling, capacidades de agente multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en adaptación de VLA a idiomas de bajos recursos: sirve como referencia para estudiar cómo el ajuste fino con instrucciones en turco modifica el rendimiento de un VLA preentrenado en inglés, comparando las métricas antes y después del ajuste.
- Evaluación comparativa de políticas de imitación en Meta-World: el modelo permite reproducir los experimentos de push-v3 y drawer-open-v3 con semillas fijas y contrastar el éxito con el modelo base.
- Prototipado de interfaces de lenguaje natural para brazos simulados: se puede integrar en un bucle de simulación LeRobot para probar comandos turcos como "Diski hedefe it" o "Çekmeceyi aç" y medir la tasa de éxito.
- Estudio de olvido catastrófico multilingüe: el modelo documenta una caída del rendimiento en inglés (de 16/20 a 11/20 en push-v3) tras el ajuste solo en turco, lo que lo convierte en un caso práctico para analizar este fenómeno.
- Docencia en robótica e IA: adecuado para demostrar el flujo completo de un VLA (observación, instrucción, acción) en entornos simulados sin riesgo físico.
- Base para futuros ajustes: al estar publicado con licencia Apache 2.0 y en formato safetensors compatible con LeRobot, puede reutilizarse como punto de partida para añadir nuevas tareas o idiomas en simulación.

## Benchmarks y rendimiento

Los resultados proceden de la model card y se midieron en simulación Meta-World con 20 episodios por fila, usando el flag de éxito de Meta-World como criterio.

| Tarea | Comando | Idioma | Éxito | Éxito (%) | Condición |
|---|---|---|---|---|---|
| push-v3 | Diski hedefe it | tr | 13/20 | 65 % | frase vista en entrenamiento |
| push-v3 | Pulu işaretli noktaya kadar ittir | tr | 7/20 | 35 % | frase no vista en entrenamiento |
| push-v3 | Push the puck to a goal | en | 11/20 | 55 % | frase vista; bajó desde 16/20 |
| push-v3 | Diski hedefe it (modelo base) | tr | 1/20 | 5 % | antes del ajuste fino |
| drawer-open-v3 | Çekmeceyi aç | tr | 12/20 | 60 % | condición no indicada (base: 9/20) |
| drawer-open-v3 | Open a drawer | en | 12/20 | 60 % | frase vista |

No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no está orientado a tareas de texto general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en safetensors (1,2 GB de repositorio), la inferencia en precisión nativa requiere del orden de 2 a 3 GB de VRAM, incluyendo activaciones y buffers, aunque el dato no está confirmado en la model card.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería poder ejecutar el modelo.
- Cabe en GPU de consumo: previsiblemente sí, en tarjetas como RTX 3060, RTX 4060 o superiores, si bien el autor no lo confirma.
- Opciones de despliegue: la librería indicada es LeRobot, que es el entorno previsto para cargar y ejecutar el modelo en simulación Meta-World; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mvdelibas/smolvla-metaworld-tr-v1 | 450 M | no disponible | tr, en | Apache 2.0 | Hugging Face |
| lerobot/smolvla_metaworld (base) | ~450 M | no disponible | en | no disponible en la información | Hugging Face |
| mvdelibas/smolvla-metaworld-tr-kodlayici | no disponible | no disponible | tr, en | no disponible | Hugging Face (citado en la model card) |

El autor menciona en las notas de la model card dos variantes posteriores con mejor rendimiento en comandos turcos libres: `mvdelibas/smolvla-metaworld-tr-kodlayici` (57,5 %) y una variante de mapeo a lista de tareas (72,5 %). No se dispone de datos de benchmarks comparativos con otros VLA de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en inglés empeoró tras el ajuste fino: en push-v3 pasó de 16/20 a 11/20, aunque los intervalos en 20 episodios se solapan y la dirección de la caída no es concluyente.
- El vocabulario turco cubierto es de solo 30 frases; las formulaciones no vistas funcionan parcialmente (7/20 en push-v3).
- En drawer-open-v3 la imagen explica la mayor parte de la tarea y la influencia del lenguaje es pequeña (9/20 antes del ajuste, 12/20 después).
- Solo se ha evaluado en simulación (Meta-World); no hay validación en robótica real.
- Es un modelo de investigación y no está destinado a usos relacionados con la seguridad.
- Riesgo de alucinación y sesgos: no documentado en la información disponible; al ser un modelo de acciones, el fallo se manifiesta como ejecución incorrecta de la tarea más que como texto inventado.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantías del autor sobre el comportamiento en producción.
- El autor indica que esta primera versión se conserva únicamente como referencia histórica de comparación y recomienda las variantes posteriores para comandos turcos libres.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mvdelibas/smolvla-metaworld-tr-v1
- Dataset de ajuste fino: https://huggingface.co/datasets/mvdelibas/tr-robot-gosterim-metaworld-v1
- Modelo base: https://huggingface.co/lerobot/smolvla_metaworld
- Variante posterior mencionada (kodlayici): https://huggingface.co/mvdelibas/smolvla-metaworld-tr-kodlayici
