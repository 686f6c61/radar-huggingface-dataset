# jrubiosainz/microduck-tug-r852-8e6db28c

## Resumen

`jrubiosainz/microduck-tug-r852-8e6db28c` es una política de control entrenada para el entorno de simulación Microduck Arena, concretamente para la prueba de "Tug of War" (tirar de la cuerda). El modelo lo publica el usuario jrubiosainz y se distribuye con librería `microduck`, pipeline `robotics` y pesos en formato ONNX. No es un modelo de lenguaje: es una red neuronal de política que genera acciones de control para un robot simulado, no un controlador para un robot real.

La relevancia de esta ficha radica en que se trata de un "remix" agregado: la política combina pesos derivados de 20 modelos base publicados por distintos autores (alinalabaz, DenRakEiw, jrubiosainz, rumezhak, alexhegit) mediante fusión de modelos (`base_model_relation: merge`). El autor documenta cinco "rating bouts" con distancias en centímetros, con una media de 169,638729 cm, y un hash SHA-256 de la política. Los pesos del repositorio ocupan 0,0 GB según los metadatos de Hugging Face.

El caso es representativo de la dinámica del Microduck Arena, un espacio de competición de políticas robóticas donde los participantes encadenan fusiones y búsquedas locales para mejorar la puntuación. La información disponible sobre arquitectura interna, parámetros y entrenamiento es muy limitada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo no es de lenguaje; pipeline de robótica) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red. Los metadatos indican que la política se ejecuta con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y NumPy 2.4.1 en Linux x86_64, lo que confirma que se trata de una red neuronal pequeña exportada a ONNX para inferencia en el entorno de simulación. No se especifican capas, número de parámetros ni funciones de activación.

El entrenamiento es en realidad una agregación de políticas: los 20 modelos base listados en los metadatos pertenecen a distintas iteraciones de la misma tarea (tugs y ratings) y el resultado es una fusión. El autor indica que la búsqueda propia modifica "algunas acciones cerca del final" de cada bout, reejecuta la simulación con el código propio de la Arena y conserva el cambio si la puntuación sube; las primeras 26 acciones de cada bout no se tocan. Para los bouts de copa se usa la red de `microduck-tug-cup8-a66-g66-centre`. No se reportan datos sobre número de tokens, dataset, RLHF ni DPO, lo cual es coherente con el dominio robótico.

## Capacidades

- Generación de acciones de control para el entorno de simulación Microduck Arena, tarea Tug of War.
- Ejecución de políticas en tiempo de simulación con ONNX Runtime.
- Replay determinista: dos procesos independientes en Linux x86_64 dieron los mismos cinco resultados y la misma traza.
- Trabajo sobre un conjunto de cinco "rating bouts" con semillas 1 a 5, con distancias documentadas en centímetros.
- No soporta tool calling, ni agentes, ni razonamiento multi-paso, ni capacidades multilingües: no es un modelo de lenguaje.
- No tiene modo "thinking", visión ni audio.
- No es un controlador para un robot real (advertencia explícita del autor).

## Casos de uso

- Competición en el Microduck Arena: la política se inscribe como entrada en el espacio "Tug of War" de Hugging Face Spaces (`pollen-robotics/microduck-arena`) y se evalúa automáticamente contra otras entradas del ranking.
- Investigación en fusión de políticas: sirve como ejemplo reproducible de merge de 20 modelos base con documentación de cada fuente y de la contribución propia en centímetros.
- Replay y verificación de robustez: el hash SHA-256 y la traza repetible permiten reproducir exactamente los resultados en un entorno controlado (MuJoCo 3.10.0 + ONNX Runtime 1.24.4) y auditar determinismo.
- Estudio de búsqueda local sobre políticas: el método de modificar acciones finales y conservar solo las mejoras es un caso de estudio de optimización black-box sobre un simulador.
- Benchmarking comparativo de políticas robóticas: las distancias en cm por semilla permiten comparar contra otras políticas publicadas del mismo entorno.
- Docencia y experimentación en robótica simulada: entorno ligero (repo de 0,0 GB de pesos) que puede ejecutarse en CPU con ONNX Runtime para demostrar cadenas de fusión de modelos.

## Benchmarks y rendimiento

Resultados de los cinco "rating bouts" documentados en la model card:

| Semilla | Distancia (cm) | Origen | Contribución de esta búsqueda (cm) |
|---|---|---|---|
| Seed 1 | 169.71931 | alinalabaz/tug-rating-v123 (169.71912 cm) | +0.000191 |
| Seed 2 | 169.23400 | alinalabaz/tug-rating-v66 (169.13251 cm) | +0.101489 |
| Seed 3 | 169.62672 | alinalabaz/tug-rating-v88 (168.93774 cm) | +0.688976 |
| Seed 4 | 170.29193 | jrubiosainz/tug-r845-738feaad (170.29193 cm) | sin cambios |
| Seed 5 | 169.32169 | alinalabaz/tug-rating-v132 (169.32169 cm) | sin cambios |
| Media | 169.638729 | — | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no aplican a un modelo de robótica simulado.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 0,0 GB, lo que sugiere una red muy pequeña.
- GPU recomendadas: no disponibles. Por el formato ONNX y el uso de ONNX Runtime 1.24.4, la inferencia es viable en CPU.
- Compatibilidad con GPU de consumo: no confirmada, pero plausible en cualquier GPU dado el tamaño mínimo de los pesos; sin datos de latencia no puede afirmarse.
- Opciones de despliegue: ONNX Runtime 1.24.4, MuJoCo 3.10.0, NumPy 2.4.1, entorno Linux x86_64. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles.
- Determinismo verificado: dos procesos separados en el mismo runner produjeron resultados idénticos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-tug-r852-8e6db28c (este) | Política robótica (merge de 20 bases) | no disponible | no disponible | Media 169,638729 cm en 5 bouts | no disponible | HF, ONNX |
| alinalabaz/microduck-tug-rating-v123 | Política base | no disponible | no disponible | 169,71912 cm (Seed 1) | no disponible | HF |
| alinalabaz/microduck-tug-rating-v88 | Política base | no disponible | no disponible | 168,93774 cm (Seed 3) | no disponible | HF |
| jrubiosainz/microduck-tug-r845-738feaad | Política base | no disponible | no disponible | 170,29193 cm (Seed 4) | no disponible | HF |
| jrubiosainz/microduck-tug-cup8-a66-g66-centre | Política base (bouts de copa) | no disponible | no disponible | no disponible | no disponible | HF |

Comparación limitada al entorno Microduck Arena; no disponible frente a modelos de robótica de propósito general.

## Limitaciones y advertencias

- Solo para simulación: la model card indica explícitamente "Simulation only... Not a controller for a real robot".
- Licencias: la mayoría de las fuentes no declara licencia. El autor aclara que solo el trabajo de alexhegit es Apache-2.0 y que ninguno de los demás se relicencia; no se pidió permiso a los autores. Riesgo legal en uso comercial de las porciones sin licencia.
- Sin licencia declarada para este repositorio en concreto: no se especifica una licencia propia.
- Atribución obligatoria: el archivo `NOTICE` lista cada fuente con su revisión exacta y debe conservarse.
- No apto para tareas de lenguaje, visión, razonamiento o tool calling; no tiene capacidades de ese tipo.
- El efecto de la búsqueda propia es mínimo en Seed 1 (+0,000191 cm) y nulo en Seeds 4 y 5; las mejoras sustanciales provienen de modelos base de terceros.
- Limitaciones del proceso de búsqueda: solo se modifican acciones cercanas al final de cada bout; no se ha verificado generalización fuera de las semillas documentadas.
- Posible sesgo hacia el simulador concreto: el rendimiento se midió solo en el runner 5 de la Arena con versiones específicas de NumPy, MuJoCo y ONNX Runtime; otras versiones no están verificadas.
- Riesgo de sobreajuste a la semilla: los resultados por semilla varían y no hay datos de semillas no evaluadas.
- Sin datos de parámetros ni arquitectura: difícil verificar reproducibilidad independiente de la ejecución.
- Procedimiento de objeción: si algún autor se opone, el autor pide abrir una discusión en el repositorio; en producción conviene rastrear esas incidencias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r852-8e6db28c
- Microduck Arena (Hugging Face Spaces): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelos base citados (selección): https://huggingface.co/alinalabaz/microduck-tug-rating-v123 , https://huggingface.co/alinalabaz/microduck-tug-rating-v66 , https://huggingface.co/alinalabaz/microduck-tug-rating-v88 , https://huggingface.co/alinalabaz/microduck-tug-rating-v132 , https://huggingface.co/jrubiosainz/microduck-tug-r845-738feaad
- Archivo de evidencia citado en la model card: `x86-replay-receipt.json` (en el propio repositorio; no se ha verificado su presencia en los metadatos consultados)
- Archivo de atribución citado: `NOTICE` (en el propio repositorio; no se ha verificado su presencia en los metadatos consultados)
