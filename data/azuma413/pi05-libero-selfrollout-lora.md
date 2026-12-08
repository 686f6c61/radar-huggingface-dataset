# Azuma413/pi05-libero-selfrollout-lora

## Resumen

π0.5 LIBERO LoRA adapter es un adaptador LoRA de rango 16 sobre el checkpoint `lerobot/pi05_libero_base`, un modelo de política visomotora (vision-language-action, VLA) para control robótico. Lo publica el usuario Azuma413 y está entrenado por imitación (behavior cloning) sobre 5.225 episodios exitosos que el propio modelo base generó en los cuatro entornos estándar del benchmark LIBERO (Spatial, Object, Goal y 10). El resultado es un adaptador que refina el comportamiento del checkpoint base usando datos de auto-rollout filtrados por éxito.

El interés técnico reside en la metodología de recogida de datos: en lugar de depender de demostraciones humanas, el autor ejecutó el modelo base durante 10.000 episodios, aplicando perturbaciones de deriva en el efector final para ampliar la distribución de estados visitados, y conservó únicamente los 5.225 episodios que terminaron con éxito. Este enfoque de auto-mejora iterativa (self-rollout) es relevante para investigadores que trabajan en aprendizaje por refuerzo implícito y destilación de políticas robóticas.

El adaptador se distribuye en formato safetensors dentro del ecosistema LeRobot y hereda la licencia Gemma del modelo base. No es un modelo de lenguaje general: es un componente especializado para evaluación y despliegue en tareas de manipulación robótica dentro de LIBERO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre política VLA π0.5 (base derivada de PaliGemma) |
| Parametros totales | no disponible (adaptador LoRA de rango 16; el recuento depende del checkpoint base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de acción robótica, no de texto) |
| Licencia | Gemma Terms of Use (incluye Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `lerobot/pi05_libero_base`, una política visomotora π0.5 que combina un backbone de visión-lenguaje derivado de PaliGemma con un cabezal de acción que emite chunks de acciones (secuencias de comandos motores). El adaptador es un LoRA de rango 16 con los objetivos PEFT por defecto de LeRobot para π0.5. El entrenamiento se realizó durante 20.000 pasos con batch de 32, optimizador AdamW, tasa de aprendizaje 1e-4 y precisión bfloat16.

Los datos de entrenamiento provienen del dataset `Azuma413/libero-pi05-success-rollouts`: 5.225 episodios y 808.143 fotogramas a 10 Hz sobre LIBERO-Spatial, LIBERO-Object, LIBERO-Goal y LIBERO-10. Para generarlos, el checkpoint base se ejecutó durante 10.000 episodios (2.500 por suite, de los cuales 1.000 sin perturbación y 1.500 con deriva). En los episodios perturbados, cada chunk de acción ejecutado se alteró con probabilidad 0,5 mediante una deriva del efector final que crece linealmente a lo largo del chunk hasta un pico de 0,6 a 1,6 en unidades de acción sin normalizar, con dirección aleatoria sobre las seis dimensiones de pose. Solo se conservaron los episodios exitosos (3.866 sin perturbación y 1.359 con deriva); las acciones registradas son las efectivamente ejecutadas, no las planificadas.

## Capacidades

- Control robótico visomotor: genera chunks de acciones a partir de observaciones visuales y del estado del robot para tareas de manipulación en los entornos LIBERO.
- Ejecución de tareas de manipulación de objetos, orientación espacial y secuencias de múltiples pasos dentro de los cuatro suites de LIBERO.
- Aprendizaje por imitación sobre rollouts propios: incorpora comportamientos de recuperación derivados de las trayectorias con deriva que terminaron en éxito.
- Integración con el ecosistema LeRobot para evaluación mediante `lerobot-eval`.
- No soporta tool calling, function calling ni razonamiento multi-paso en lenguaje natural: es una política de acción, no un modelo conversacional.
- Capacidades multilingües: no aplica.

## Casos de uso

- Evaluación de referencia en LIBERO: sirve como checkpoint afinado para medir tasas de éxito en LIBERO-Spatial, -Object, -Goal y -10 con el pipeline estándar de LeRobot, útil para comparar metodologías de ajuste.
- Investigación en auto-mejora de políticas: permite estudiar si el entrenamiento sobre rollouts exitosos propios (con perturbaciones de deriva) mejora la robustez frente a comportamiento clonado solo con demostraciones humanas.
- Baseline para comparativas de adaptadores LoRA: al ser un adaptador de rango 16 sobre un base público, resulta adecuado como punto de partida para experimentos de PEFT en políticas VLA.
- Estudio de recuperación ante perturbaciones: las trayectorias con deriva incluidas en el dataset permiten analizar comportamientos de corrección del efector final en entornos simulados.
- Reproducción de experimentos de destilación de políticas: el par dataset + adaptador documenta el proceso completo de recogida y filtrado, facilitando la replicación.
- Docencia y prototipado en robótica simulada: permite a grupos con recursos limitados experimentar con un adaptador ligero sobre un base conocido sin entrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser un adaptador LoRA, el requisito dominante es el del checkpoint base `lerobot/pi05_libero_base`, cuyo tamaño no se especifica en la información proporcionada.
- GPU recomendadas: no disponible. El tamaño del repositorio del adaptador es de 0,0 GB, por lo que el adaptador en sí es ligero; el base requiere una GPU con memoria suficiente para una política VLA basada en PaliGemma.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: LeRobot (`lerobot-eval --policy.path=Azuma413/pi05-libero-selfrollout-lora`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Azuma413/pi05-libero-selfrollout-lora | LoRA r=16 sobre π0.5 LIBERO | 5.225 episodios de auto-rollout exitoso | no disponible | Gemma | Hugging Face (42 descargas) |
| lerobot/pi05_libero_base | Política π0.5 base | no disponible en la información proporcionada | no disponible | Gemma | Hugging Face (modelo base público) |
| Otros adaptadores LIBERO sobre π0.5 | LoRA sobre π0.5 | no disponible | no disponible | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador especializado en los cuatro suites de LIBERO; no se ha validado su transferencia a otros entornos, robots o tareas fuera de ese benchmark.
- El entrenamiento se basa en rollouts del propio modelo base filtrados por éxito, lo que puede reforzar sesgos y modos de fallo presentes en el checkpoint original (sesgo de confirmación conductual).
- Las perturbaciones de deriva se aplicaron en unidades de acción sin normalizar con un rango concreto (0,6 a 1,6); la robustez fuera de ese régimen no está caracterizada.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de acciones incorrectas o inseguras ante estados no vistos.
- Restricciones de licencia: se distribuye bajo Gemma Terms of Use y Gemma Prohibited Use Policy; el uso comercial está sujeto a dichos términos y a las obligaciones de atribución correspondientes.
- El adaptador tiene 42 descargas y 0 likes, sin validación independiente conocida; debe tratarse como un artefacto de investigación.
- No se documentan idiomas, contexto ni cuantizaciones, por lo que no es apto para casos de uso de lenguaje natural.
- El tamaño del repositorio (0,0 GB) sugiere que solo contiene los pesos del adaptador; es necesario descargar el modelo base por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Azuma413/pi05-libero-selfrollout-lora
- Modelo base: https://huggingface.co/lerobot/pi05_libero_base
- Dataset de entrenamiento: https://huggingface.co/datasets/Azuma413/libero-pi05-success-rollouts
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
