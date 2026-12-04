# ModelTrainingProject/merge-decision-model

## Resumen

Merge Decision 4B es un adaptador LoRA sobre Qwen3-4B desarrollado por Model Training Project, un proyecto de investigación centrado en el entrenamiento de modelos especializados. Su propósito es resolver conflictos de fusión (merge conflicts) de Git en código Java: recibe un bloque en conflicto junto con las líneas originales previas a los cambios de ambas ramas y devuelve qué líneas conservar, junto con una puntuación de confianza que permite a la herramienta delegar en el desarrollador los casos dudosos.

El modelo aborda un problema muy concreto del flujo de trabajo con Git: la resolución manual de conflictos consume tiempo y es propensa a errores. En lugar de generar código libre, el adaptador produce una respuesta estructurada y verificable (`KEEP A1 B2` o `NEW` con un bloque nuevo), lo que permite reconstruir el bloque de forma determinista mediante código ordinario. Es relevante porque demuestra que un modelo pequeño (4B parámetros) con un adaptador LoRA de rango 128, entrenado en apenas 30 minutos sobre una NVIDIA L40S, puede superar de forma clara a heurísticas sin modelo en una tarea acotada.

Se trata de un modelo de investigación con 12 descargas y sin likes en el momento de la consulta, publicado bajo licencia Apache 2.0 y entrenado exclusivamente con conflictos Java. No es un modelo de propósito general: está diseñado para integrarse como componente de una herramienta de resolución asistida de conflictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Qwen3-4B); rango 128, alpha 128, aplicado a capas de atención y feed-forward |
| Parametros totales | 4B (modelo base Qwen3-4B); el adaptador LoRA añade un conjunto reducido de parámetros no especificado en la información disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen3-4B soporta contexto largo, pero la ficha no especifica la ventana usada en entrenamiento; los conflictos de entrenamiento son de hasta 30 líneas por lado más 5 líneas de contexto arriba y abajo) |
| Tipos de cuantizacion | Entrenado con el modelo base cargado en 4 bits; evaluado con el modelo en precisión completa. No se detallan otros formatos de cuantización del adaptador |
| Idiomas soportados | en (inglés); el código Java es el dominio real de la tarea |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); repositorio de 1,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B, un transformer decoder de 4B parámetros. El entrenamiento utilizó LoRA con rango 128 y alpha 128 sobre las capas de atención y feed-forward, con el modelo base cargado en 4 bits durante el entrenamiento pero evaluado en precisión completa. El dataset consistió en 8.132 conflictos de fusión Java extraídos de 549 repositorios públicos con licencias Apache 2.0, MIT y BSD.

El entrenamiento realizó 2 pasadas sobre los datos (2.032 pasos) con learning rate 0,0001, schedule coseno, 5 pasos de warm-up, batch de 2 ejemplos con acumulación de gradientes sobre 4 pasos, y pérdida calculada únicamente sobre la respuesta. Se usó la semilla 3407 y una única NVIDIA L40S durante aproximadamente 30 minutos. Los conjuntos de test y validación provienen de repositorios no incluidos en el entrenamiento, lo que refuerza la validez de las métricas reportadas.

La innovación principal no está en la arquitectura sino en la formulación de la tarea: el modelo no genera código libre, sino una etiqueta estructurada (`KEEP` con índices de línea o `NEW` con bloque nuevo) que un programa reconstruye de forma determinista. Además, el modelo emite una confianza calibrada que permite umbralizar las respuestas y derivar los casos inciertos al desarrollador.

## Capacidades

- Resolución de conflictos de fusión de Git en código Java: dado un bloque en conflicto con las líneas de ambas ramas y las líneas originales, devuelve qué líneas conservar y en qué orden.
- Respuesta estructurada y verificable: formato `KEEP A1 B2` (reconstruir el bloque con esas líneas) o `NEW` seguido de un bloque de código nuevo.
- Puntuación de confianza por respuesta, pensada para umbralizar y delegar casos dudosos.
- Manejo de conflictos de hasta 30 líneas por lado, con 5 líneas de contexto del archivo arriba y abajo.
- Requiere las líneas originales del conflicto (estilo `zdiff3` de Git); sin ellas el modelo no fue entrenado y no debe usarse.
- Funciona con un único mensaje de usuario, sin system prompt, con el modo thinking desactivado y decodificación greedy (respuesta más probable, no muestreo).
- Capacidades multilingües: no disponibles; el modelo solo fue entrenado en inglés y para Java.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; la tarea es de un solo paso por conflicto.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Resolución asistida de conflictos en integración continua: una herramienta puede invocar el modelo para cada bloque en conflicto de un merge y aplicar automáticamente solo las respuestas con confianza superior a 0,75, reduciendo la intervención manual en pipelines de CI/CD.
- Herramienta de línea de comandos o extensión de IDE: integrar el adaptador en un cliente de Git o en VS Code para sugerir resoluciones bloque a bloque, mostrando la confianza y dejando al desarrollador aceptar o rechazar.
- Triaje de merges grandes: en fusiones con decenas de conflictos, aplicar el modelo a todos y presentar al desarrollador solo el subconjunto no resuelto con alta confianza, priorizando el trabajo manual.
- Automatización de merges de dependencias o ramas de mantenimiento: en repositorios Java con ramas de actualización de librerías, el modelo puede resolver conflictos repetitivos de líneas de configuración o imports donde una rama cambia un valor y la otra añade líneas.
- Investigación sobre resolución automática de conflictos: el modelo y su script `merge_decision.py` sirven como línea base reproducible para comparar con heurísticas y con modelos mayores en la tarea de merge de Java.
- Formación y análisis de conflictos: usar las respuestas y confianzas para estudiar patrones de conflicto en un repositorio, identificando qué tipos de bloques requieren código nuevo (donde el modelo es débil) frente a los que se resuelven combinando líneas existentes.
- Preprocesado en herramientas de revisión de código: generar propuestas de resolución para que un revisor humano las valide, con la ventaja de que la salida es determinista y reconstruible por código, no texto libre.

## Benchmarks y rendimiento

Evaluación sobre 402 conflictos Java de 30 repositorios no vistos en entrenamiento. Un conflicto cuenta como correcto solo si el bloque reconstruido es idéntico al que el desarrollador confirmó.

| Quien responde | Acierto respondiendo todos los conflictos |
|---|---|
| Conservar siempre el lado A, sin modelo | 29,9% |
| Mejor regla sin modelo (merge palabra por palabra contra las líneas originales, si no conservar lado A) | 37,1% |
| Este modelo | 49,3% |

Respondiendo solo cuando la confianza es al menos 0,75:

| | Proporción de conflictos respondidos | Acierto cuando responde | Respuestas erróneas sobre el total de conflictos |
|---|---|---|---|
| La regla, devolviendo lo que no puede fusionar | 32,8% | 54,5% | 14,9% |
| Este modelo | 34,8% | 69,3% | 10,7% |

Una segunda ejecución de entrenamiento con otra semilla obtiene 50,2% respondiendo todo, y 74,8% de acierto sobre el 28,6% que responde con el mismo umbral.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-4B en precisión completa requiere aproximadamente 8 GB en FP16; en cuantización de 4 bits puede caber en torno a 3-4 GB, aunque la información disponible no detalla cuantizaciones del adaptador.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA L40S; para inferencia son suficientes GPUs consumer de gama media-alta.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 8 GB o más en FP16, y en GPUs de 6-8 GB con cuantización de 4 bits (estimación, no confirmada en la información disponible).
- Opciones de despliegue: el repositorio incluye `merge_decision.py` con funciones `build_prompt`, `decide`, `load` y `rebuild` para cargar Qwen3-4B con el adaptador vía PEFT. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El entrenamiento completo requirió unos 30 minutos en una L40S, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Merge Decision 4B (este) | 4B (base) + LoRA r128 | no disponible (conflictos de hasta 30 líneas por lado) | Resolución de conflictos Git en Java | Apache 2.0 | Hugging Face, 12 descargas |
| Regla heurística sin modelo (merge palabra por palabra) | no aplica | no aplica | Resolución de conflictos Git | no aplica | Referencia interna del paper |
| Qwen3-4B base | 4B | contexto largo (no detallado aquí) | Generación de texto general | Apache 2.0 | Hugging Face, ampliamente disponible |

No se dispone de comparación con otros adaptadores o modelos especializados en resolución de conflictos de merge en la información proporcionada.

## Limitaciones y advertencias

- Solo Java: no se entrenó con ningún otro lenguaje.
- Se equivoca en aproximadamente la mitad de los conflictos cuando se le obliga a responder todos; es imprescindible usar el umbral de confianza. Incluso con umbral 0,75, alrededor de tres de cada diez respuestas no coinciden con lo que eligió el desarrollador.
- Es débil cuando se necesita código nuevo: aproximadamente uno de cada seis conflictos requiere una línea que no está en ninguno de los dos lados, y el modelo acierta en torno al 4% de esos casos.
- Solo maneja conflictos de hasta 30 líneas por lado; los mayores no estaban en los datos de entrenamiento.
- Requiere las líneas originales del conflicto (estilo `zdiff3`); sin ellas no debe usarse.
- Una coincidencia con el merge del desarrollador no prueba que el merge sea correcto, y una respuesta distinta no siempre es errónea.
- El modelo no ejecuta ni comprueba el código fusionado; cualquier herramienta que lo use debería al menos verificar que el resultado parsea.
- Riesgo de alucinación en conflictos que requieren código nuevo, donde el modelo puede generar bloques plausibles pero incorrectos.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0, igual que el modelo base, lo que permite uso comercial; sin embargo, el modelo es de investigación y su fiabilidad limitada desaconseja uso en producción sin supervisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ModelTrainingProject/merge-decision-model
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Proyecto Model Training Project: https://modeltrainingproject.com
- Ficha del modelo en el proyecto: https://modeltrainingproject.com/models/merge-decision-model/
