# GinDuck/microduck-tug-norris-c9

## Resumen

Tug Norris (microduck-tug-norris-c9) es una política de control motriz para el cuadrúpedo open source microduck, desarrollada por el usuario GinDuck. Se trata de un modelo de aprendizaje por refuerzo entrenado para caminar de forma perpetua en el robot real, con observaciones de 61 dimensiones y 14 salidas de acción a 50 Hz. El autor indica que parte del "cup 8 net" de alinalabaz y aplica un ajuste fino con PPO corto seguido de búsqueda evolutiva, con enfrentamientos (sparring) contra políticas de DenRakEiw, rumezhak y dafrost22.

No es un modelo de lenguaje: es un controlador de robótica exportado a ONNX, etiquetado con el pipeline `robotics` y la librería `microduck`. Su relevancia radica en que demuestra el flujo completo de entrenamiento y despliegue de políticas RL en el robot microduck mediante el daemon `robotctl` y el formato de manifiesto de política (schema 2). El repositorio de Hugging Face ocupa 0.0 GB y no registra descargas ni likes en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (RL) para control robótico; detalles de red no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política continua a 50 Hz) |
| Tipos de cuantización | no disponible (pesos ONNX; cuantizaciones no indicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas microduck) |

Datos adicionales del controlador: observación de 61 dimensiones, 14 acciones, frecuencia de control de 50 Hz y comportamiento perpetuo (se ejecuta "hasta que se le indique lo contrario").

## Arquitectura y entrenamiento

El autor describe una política de RL entrenada con un PPO corto seguido de búsqueda evolutiva, partiendo de la red "cup 8 net" de alinalabaz y con sparring contra políticas de DenRakEiw, rumezhak y dafrost22. El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`, exportado desde un checkout con cambios sin confirmar.

La normalización de observaciones está embebida en `policy.onnx`, de modo que el controlador recibe observaciones en bruto. El manifiesto sigue el schema 2 del manifiesto de políticas microduck (`docs/policy-manifest.md` en el repositorio del daemon). No hay información pública sobre la topología de la red, el número de parámetros ni los hiperparámetros de entrenamiento.

## Capacidades

- Generación de una marcha (gait) perpetua para el robot microduck como política cargable en una ranura de política.
- Control a 50 Hz con observación de 61 dimensiones y 14 acciones.
- Recepción de observaciones sin normalizar (la normalización está integrada en el modelo ONNX).
- Despliegue directo en robot mediante el comando `robotctl policy load <slot> GinDuck/microduck-tug-norris-c9`.
- Compatibilidad con el manifiesto de política microduck (schema 2).
- Integración con el ecosistema de competiciones "Arena" y cups de microduck que promociona el autor a través de la aplicación QuackPack.
- No dispone de capacidades de texto, visión, audio, tool calling ni agentes: es exclusivamente un controlador motor.

## Casos de uso

- Locomoción de robots microduck en laboratorio o aula: cargar la política en una ranura con `robotctl` y usar la marcha perpetua como base para pruebas de hardware del cuadrúpedo.
- Competiciones y torneos "Arena" de microduck: la política se entrenó con sparring competitivo (DenRakEiw, rumezhak, dafrost22) y el autor la vincula explícitamente a las cups y carreras organizadas por QuackPack.
- Evaluación de pipelines RL de extremo a extremo: sirve como referencia de exportación ONNX con normalizador embebido y manifiesto schema 2 para validar el flujo de `microduck_rl` (rama `talent-3`) hasta el robot físico.
- Desarrollo de políticas mutantes o de comparación: al exportarse desde búsqueda evolutiva, puede usarse como base para experimentos de mutación de pesos y análisis de robustez de marcha.
- Demostraciones educativas de robótica open source: el comando de carga de una línea y el ONNX autocontenido simplifican talleres y demostraciones con microduck.
- Banco de pruebas de daemon y ranuras de política: útil para verificar la carga de manifiestos schema 2, la compatibilidad de slots y la estabilidad del comportamiento perpetuo en el daemon `robotctl`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay métricas cuantitativas de recompensa, velocidad, estabilidad, tolerancia a empujes ni de comparación con otras políticas en el README ni en los metadatos.

## Requisitos de hardware

- VRAM para inferencia: no disponible (se infiere que es muy baja al ser una política de RL exportada a ONNX para un robot empotrado, pero no se publican cifras).
- GPU recomendadas: no disponibles; la ejecución se describe en el robot mediante `robotctl`, no en GPU.
- Cabe en GPU de consumo: probablemente sí dado el formato ONNX y la naturaleza embebida, pero no está confirmado en la información disponible.
- Opciones de despliegue: runtime ONNX en el robot a través del daemon microduck (`robotctl policy load`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles; se conoce la frecuencia de control de 50 Hz.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-tug-norris-c9 (este) | no disponible | no aplica (50 Hz) | Sin benchmarks publicados | no disponible | Hugging Face, 0 descargas |
| Cup 8 net de alinalabaz (base) | no disponible | no aplica | no disponible | no disponible | no disponible |
| Políticas de DenRakEiw, rumezhak, dafrost22 | no disponible | no aplica | no disponible | no disponible | no disponible |

No hay información suficiente para una comparativa cuantitativa; las alternativas citadas son políticas de sparring y la red base del autor, sin datos públicos recogidos en la información disponible.

## Limitaciones y advertencias

- Licencia no disponible: sin licencia explícita, el uso comercial en producción queda en zona gris.
- Entrenamiento exportado desde un checkout con cambios sin confirmar (commit `debcfcae0`), lo que puede dificultar la reproducibilidad exacta.
- La política depende del formato de observación concreto (61 dimensiones) y de la interfaz del robot microduck; no funcionará con otro hardware ni otras versiones de observación sin reentrenamiento.
- Comportamiento "perpetuo": el README indica que se ejecuta hasta que se le indique lo contrario, lo que exige gestión externa de parada y seguridad en el robot.
- No hay documentación de robustez, sesgos ni tasas de fallo; no hay benchmarks ni datos de estabilidad ante perturbaciones.
- La etiquetación de idiomas y de parámetros queda sin datos; no debe confundirse con un modelo de lenguaje.
- Un aviso del autor remite a la página de QuackPack de imundo.ch para seguir las "Arena" en iPhone; el contenido de ese sitio no está verificado en la información disponible.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-tug-norris-c9
- Repositorio de microduck (hardware y software del robot): https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL citado: `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0` (sin URL directa en la información disponible)
- Aplicación QuackPack (Arena en iPhone): https://www.imundo.ch/quackpack/
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` dentro del repositorio del daemon (sin URL directa en la información disponible)
