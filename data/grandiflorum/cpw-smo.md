# grandiflorum/CPW-SMO

## Resumen

CPW-SMO es un modelo generativo de optimización conjunta de fuente y máscara (source-mask optimization, SMO) para litografía computacional, publicado en el repositorio `grandiflorum/CPW-SMO` de Hugging Face. El autor lo describe como un checkpoint de inferencia en una sola pasada (*one-pass*) que genera simultáneamente una fuente común y una máscara de fotolitografía a partir de un patrón objetivo, con el objetivo de resolver el problema de SMO en un único paso en lugar de iterar mediante optimización numérica clásica.

El modelo se distribuye como un único archivo PyTorch (`results/CPW-SMO.pt`) de aproximadamente 0,2 GB, junto con una ilustración de ejemplo (objetivo, fuente común, máscara y resist simulada para el caso CHIP-2). No se documentan la arquitectura interna, el número de parámetros, la longitud de contexto ni los datos de entrenamiento, por lo que la ficha refleja únicamente lo que la model card hace explícito.

Su relevancia es específica del dominio: la SMO conjunta es una de las etapas más costosas del flujo de diseño de máscaras litográficas, y un generador de una sola pasada con representación suavizada de la fuente (DOE, elemento óptico difractivo) supone una alternativa de baja latencia a la optimización iterativa. El repositorio no registra descargas ni «likes», y no se ha publicado información de licencia ni de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (generador generativo de fuente común y máscara en una pasada; representación de fuente en DOE suavizado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de dominio litográfico, no es un LLM textual) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch, no se documentan versiones cuantizadas) |
| Idiomas soportados | no disponibles (el modelo opera sobre representaciones de layout y máscara, no sobre lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | PyTorch checkpoint (`results/CPW-SMO.pt`) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura del generador: no hay datos sobre tipo de red, profundidad, número de parámetros, función de pérdida ni datos de entrenamiento (tokens, composición del dataset, presencia de RLHF o DPO). Lo único que se indica explícitamente es que el modelo produce una fuente común y una máscara en una sola pasada (*one-pass common-source and mask generator*) y que la fuente común se genera en una representación DOE (elemento óptico difractivo) suavizada en lugar de una fuente basada en píxeles sin restricciones, lo que produce una fuente más suave y físicamente más realizable.

El checkpoint es autocontenido: la clave `model` contiene el generador completo de source-mask optimization en una pasada y la clave `metrics` contiene el resultado de las comprobaciones estrictas (*strict gate*) del autor. No hay información sobre el procedimiento de entrenamiento, el conjunto de layouts utilizados ni sobre si se empleó supervisión con un optimizador iterativo como referencia.

## Capacidades

- Generación conjunta de fuente común optimizada y máscara litográfica en una sola pasada de inferencia.
- Representación de fuente en DOE suavizado (onda difractiva) en lugar de píxeles libres, con restricciones de suavidad implícitas.
- Evaluación por conjunto (gate estricto) sobre seis casos litográficos: CHIP-1, CHIP-2, CHIP-3, CHIP-4, ICCAD-L e ICCAD-M.
- Simulación de resist para el caso de ejemplo CHIP-2 (según la ilustración incluida en el repo).
- No se documenta soporte de tool calling, agentes, capacidades multilingües ni capacidades multimodales de propósito general.

## Casos de uso

- Obtención rápida de una fuente común y una máscara preliminares: en el flujo de preparación de máscaras litográficas, el modelo genera en una sola pasada una propuesta de fuente (DOE suavizado) y máscara para un patrón objetivo, lo que permite disponer de un punto de partida para refinar con optimización iterativa convencional.
- Generación de máscaras para layouts estándar de tipo CHIP e ICCAD: los casos CHIP-1..CHIP-4, ICCAD-L e ICCAD-M son los evaluados en el gate estricto, por lo que el modelo es adecuado para layouts de complejidad similar a esos conjuntos.
- Exploración de configuración de iluminación en estudio de proceso: la fuente DOE suavizada producida en cada inferencia sirve para comparar configuraciones de iluminación sobre un mismo objetivo sin ejecutar un optimizador numérico completo.
- Relleno de configuraciones intermedias en barridos de proceso: al ser una pasada única, se pueden generar múltiples pares fuente-máscara para distintos objetivos en un barrido y simular el resist resultante.
- Prototipado en entornos con presupuesto de cómputo limitado: el checkpoint ocupa 0,2 GB, lo que permite cargarlo y ejecutar inferencias en un entorno de desarrollo sin infraestructura de optimización paralelizada.
- Validación de resultados de un optimizador iterativo: la métrica del gate estricto puede usarse como referencia rápida para comparar con salidas de un solver clásico sobre los mismos casos.

## Benchmarks y rendimiento

El único dato de rendimiento publicado es la puntuación del gate estricto en una sola pasada:

| Conjunto | Resultado |
|---|---|
| CHIP-1 | 38 |
| CHIP-2 | 37 |
| CHIP-3 | 39 |
| CHIP-4 | 38 |
| ICCAD-L | 43 |
| ICCAD-M | 41 |
| **Total (gate estricto)** | **39,33/49** `[38,37,39,38,43,41]` |

No se han publicado resultados de benchmarks adicionales ni comparativas numéricas con modelos o solvers similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint es de 0,2 GB, pero no se documentan requisitos de memoria, tamaño de las entradas ni precisión de ejecución.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no documentada; el tamaño del checkpoint es compatible con GPU de consumo, pero la model card no aporta requisitos de ejecución.
- Opciones de despliegue: al ser un checkpoint PyTorch, se carga con PyTorch; no se mencionan integraciones con vLLM, llama.cpp, Ollama, TGI ni pipelines estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares ni se identifican alternativas concretas en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CPW-SMO | no disponible | no aplica | 39,33/49 (gate estricto, one-pass) | no disponible | Hugging Face (`grandiflorum/CPW-SMO`) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card advierte explícitamente de que persiste impresión de SRAF residual en algunos *process corners*: el modelo no ofrece garantía de cero impresión.
- La puntuación del gate estricto (39,33 sobre 49) se publica por caso y sin umbrales de referencia, por lo que no permite concluir calidad de fabricación.
- No se documenta licencia: no hay autorización explícita para uso comercial ni para redespliegue. Debe consultarse al autor antes de cualquier uso en producción.
- No hay información sobre sesgos, riesgo de alucinación, arquitectura, entrenamiento ni límites de entrada; no pueden evaluarse riesgos de generalización fuera de los seis casos CHIP/ICCAD indicados.
- El modelo es de dominio específico (SMO litográfico) y no procede evaluar en tareas de lenguaje, visión o agentes.
- La validación con resist simulada solo se ilustra para CHIP-2; no hay evidencia publicada de comportamiento en silicio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/grandiflorum/CPW-SMO
- Paper, blog o demos: no disponibles en la información proporcionada.
