# AdriiLosii/octo-small-ur5e-finetuned

## Resumen

Octo-small-ur5e-finetuned es un conjunto de checkpoints derivados de rail-berkeley/octo-small-1.5, el modelo vision-language-action (VLA) de código abierto desarrollado por el grupo RAIL de UC Berkeley. El autor, Adrián Losada Álvarez, ha ajustado el modelo base para tareas de manipulación sobre un brazo robótico Universal Robots UR5e equipado con una cámara IDS, como parte de su Trabajo de Fin de Grado en Robótica en la Universidade de Santiago de Compostela (2025). El repositorio contiene tres políticas entrenadas por imitación (M0, M1 y M2), cada una asociada a una tarea concreta descrita en lenguaje natural, más un experimento adicional no incluido en la entrega oficial.

El modelo resuelve el problema de mapear instrucciones en lenguaje natural e imágenes de entrada a acciones de control del brazo (pose cartesiana XYZ, orientación Euler RPY y apertura de pinza). Se apoya en la arquitectura Transformer de Octo, que combina un codificador visual, un codificador de lenguaje y un cabezal de difusión para generar acciones. El tamaño del repositorio es de 1,3 GB y la licencia es MIT.

Su relevancia es fundamentalmente académica y de referencia: demuestra el flujo completo de ajuste fino de un VLA open source sobre hardware real y publica el código, la memoria y vídeos en un repositorio de GitHub. No está pensado como política de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language-action (Octo), con codificador visual, codificador de lenguaje y cabezal de difusión de acciones |
| Parametros totales | no disponible (modelo base octo-small-1.5; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Octo procesa observaciones e instrucciones; no se especifica ventana) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es, en |
| Licencia | MIT |
| Formato de pesos | checkpoints de Octo (config.json, dataset_statistics.json, example_batch.msgpack y state/<step>/), empaquetados en ficheros zip |

## Arquitectura y entrenamiento

El modelo parte de rail-berkeley/octo-small-1.5, un VLA basado en Transformer que fusiona observaciones visuales (imágenes de cámara) con instrucciones de lenguaje natural para predecir secuencias de acciones. El ajuste fino se realizó por imitación supervisada (imitation learning) sobre aproximadamente 100 demostraciones por tarea, con acciones expresadas en pose cartesiana (XYZ + Euler RPY) más el estado de la pinza. Los checkpoints M0, M1 y M2 corresponden al step 3500; el experimento adicional (01-EULER_GOAL_IMG) corresponde al step 4500 y usa el dataset euler_dataset.

Cada checkpoint se entrenó para una tarea específica: arrastrar la cinta adhesiva marrón sin usar la pinza (M0), recogerla y devolverla a su posición (M1) y trasladarla del cuadrado azul al amarillo (M2). El modelo se evaluó con instrucción en lenguaje natural, con imagen objetivo y en modo multimodal. No se documentan en la información disponible detalles sobre el volumen total de datos, la composición del dataset ni si hubo etapas de RLHF o DPO; al tratarse de un ajuste por imitación, lo habitual es que no las haya.

## Capacidades

- Generación de acciones de control robótico a partir de instrucciones en lenguaje natural e imágenes de cámara.
- Manipulación de objetos sobre un UR5e: arrastre, agarre con pinza y colocación en posiciones objetivo.
- Condicionamiento multimodal: acepta instrucción textual, imagen objetivo y combinación de ambas.
- Control en pose cartesiana (XYZ + Euler RPY) con apertura de pinza.
- Soporte de instrucciones en español e inglés (según los idiomas declarados).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Reproducción académica del flujo de ajuste fino de un VLA: sirve como referencia completa (código, memoria, dataset de muestra y checkpoints) para que otros estudiantes o investigadores repliquen el pipeline sobre su propio robot.
- Manipulación pick-and-place en laboratorio: la política M2 traslada un objeto de un marcador visual a otro, útil para experimentos controlados de agarre y colocación con un UR5e.
- Arrastre de objetos sin pinza: la política M0 demuestra control de contacto para mover un objeto sin agarre, aplicable a tareas donde la pinza no es viable.
- Recogida y retorno a posición inicial: la política M1 sirve para validar rutinas de pick-and-return en entornos de investigación.
- Evaluación de condicionamiento por lenguaje e imagen objetivo: permite comparar el rendimiento del mismo modelo base con distintos modos de instrucción en un banco de pruebas real.
- Docencia en robótica: material didáctico para ilustrar imitación, sobreajuste y evaluación de políticas en un brazo industrial de sobremesa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La memoria del TFG (capítulo 5) contiene la evaluación de M0, M1 y M2, pero los valores numéricos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 1,3 GB, lo que da una orientación del orden de magnitud de los pesos, pero no se detalla el consumo en ejecución.
- GPU recomendadas: no disponible. El modelo base Octo-small está diseñado para ser ligero y ejecutable en GPU de gama media, pero el autor no especifica requisitos.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: carga mediante la API de Octo (`OctoModel.load_pretrained`), con scripts de inferencia sobre el robot real en el repositorio de GitHub del autor. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Octo-small-ur5e-finetuned | no disponible | no disponible | Manipulación UR5e (3 tareas) | MIT | Hugging Face |
| rail-berkeley/octo-small-1.5 | no disponible | no disponible | VLA generalista | MIT | Hugging Face |
| OpenVLA | no disponible en esta ficha | no disponible | VLA generalista | no disponible | Hugging Face |
| RT-2 (Google DeepMind) | no disponible | no disponible | VLA generalista | propietaria | no público |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada. La diferencia principal frente al modelo base es la especialización en un robot y unas tareas concretas, a costa de generalidad.

## Limitaciones y advertencias

- Sobreajuste a las trayectorias demostradas: los modelos tienden a repetir una trayectoria fija en lugar de adaptarse a nuevas posiciones del objeto, tal como reconoce el propio autor.
- No es una política de uso general: está pensado como material de referencia del TFG, no para producción.
- Entrenado con ~100 demostraciones por tarea en un único robot y cámara; la transferencia a otro hardware o entorno no está garantizada.
- Riesgo de alucinación de acciones: al ser un modelo generativo de acciones, puede producir movimientos no válidos ante entradas fuera de distribución.
- Idiomas limitados a español e inglés según la model card; no se documenta cobertura adicional.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin datos publicados de benchmarks, latencia ni requisitos de hardware en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdriiLosii/octo-small-ur5e-finetuned
- Modelo base: https://huggingface.co/rail-berkeley/octo-small-1.5
- Código, memoria, vídeos y muestra del dataset: https://github.com/AdriiLosii/USC-TFG
