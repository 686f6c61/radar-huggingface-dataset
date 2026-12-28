# anatolicvs/pi05-r2s-tidybot-relook-lora

## Resumen

`anatolicvs/pi05-r2s-tidybot-relook-lora` es un checkpoint de política visión-lenguaje-acción (VLA) resultante de afinar con LoRA el modelo base `pi05_base` de OpenPI para una única tarea robótica: colocar una lata de té en una zona objetivo con un robot TidyBot en una escena de sobremesa simulada en MuJoCo. Lo publica el usuario anatolicvs dentro de un estudio de *real2sim2real* sobre generalización visual, y no es un modelo generalista sino un artefacto de investigación reproducible con cuatro semillas de entrenamiento.

El interés técnico está en el diseño experimental: las demostraciones se generan con un experto guionizado bajo cuatro apariencias aleatorias (colores y condiciones de luz distintas) para medir si la aleatorización visual del dominio mejora la robustez ante cambios de aspecto. La conclusión publicada por el autor es negativa: en su test de 400 tareas, el entrenamiento con apariencias aleatorias no supera de forma significativa al entrenamiento con imágenes limpias (p = 0,37 / 0,86 / 0,89 en los tres regímenes evaluados).

El repositorio ocupa 25,3 GB y contiene cuatro checkpoints completos de OpenPI (uno por semilla, 6,3 GB cada uno) más los ficheros JSON de resultados. La licencia es Gemma Terms of Use por herencia de los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA pi0.5 (OpenPI): columna vertebral Gemma 2B con experto de acciones, adaptada con LoRA (rango 16 en Gemma 2B, rango 32 en el experto de acciones) |
| Parametros totales | No disponible de forma explícita (el repositorio pesa 25,3 GB con 4 checkpoints de 6,3 GB cada uno, incluido estado no de optimizador sino pesos y estadísticas de normalización) |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en el formato nativo de OpenPI, sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible (el modelo no es de propósito lingüístico general; las instrucciones de la tarea están fijadas en inglés: "put the tea tin in the goal area") |
| Licencia | Gemma Terms of Use (modelo derivado de Gemma; incluye `LICENSE_GEMMA.txt` y `NOTICE`) |
| Formato de pesos | Checkpoint OpenPI (carpetas `params/` y `assets/`), más `backup.json` con SHA-256 de cada fichero |

## Arquitectura y entrenamiento

La política parte de `pi05_base`, checkpoint de la familia pi0.5 de OpenPI (Physical Intelligence), que combina un modelo de visión-lenguaje basado en Gemma 2B con un experto de acciones que emite *chunks* de 10 pasos de acción. El ajuste se hace exclusivamente con LoRA: rango 16 sobre Gemma 2B y rango 32 sobre el experto de acciones, con tamaño de lote 32, tasa de aprendizaje máxima de 5e-5 con decaimiento coseno y 10.000 pasos por semilla.

Los datos de entrenamiento son los 1.560 episodios de `anatolicvs/r2s-tidybot-tabletop-relook-demos`: 390 ejecuciones exitosas de un experto guionizado, cada una renderizada bajo cuatro apariencias aleatorias (variaciones de color y luz) en una escena de sobremesa de MuJoCo con el modelo TidyBot del MuJoCo Menagerie (base Kinova Gen3 y pinza Robotiq 2F-85). Se entrenaron cuatro semillas (0, 1, 2 y 3), cada una con dos políticas por nodo en dos nodos, con un tiempo total de 4 horas y 42 minutos (trabajos Slurm 26359047 y 26359049). Los checkpoints publicados son el último paso (9999) y no incluyen estado del optimizador.

## Capacidades

- Control robótico de una sola tarea: "put the tea tin in the goal area" en una escena de sobremesa con TidyBot en MuJoCo.
- Política visión-lenguaje-acción: consume dos cámaras y el estado del robot, y produce un *chunk* de 10 pasos de acción.
- Ejecución como servidor de políticas de OpenPI (comando `serve` con configuración `pi05_r2s_tidybot_lora` y puerto configurable).
- Generalización visual evaluada bajo tres regímenes de apariencia: imágenes limpias, apariencias dentro del rango de entrenamiento y apariencias fuera de ese rango.
- No dispone de soporte de tool calling, función de agente multi-paso, capacidades multilingües ni modo de razonamiento explícito; es un modelo de acción, no un asistente de texto.
- No se ha validado en robot físico: solo simulación.

## Casos de uso

- Investigación en aleatorización de dominio para VLA: el repositorio sirve como réplica completa de un experimento controlado (cuatro semillas, tres regímenes de test, tests de permutación) para estudiar si la variación visual durante el entrenamiento mejora la robustez.
- Línea base de *real2sim2real*: los checkpoints permiten comparar directamente contra `anatolicvs/pi05-r2s-tidybot-tabletop-lora` (entrenado con imágenes limpias) y reproducir el resultado negativo publicado sobre la utilidad de las apariencias aleatorias.
- Evaluación de políticas en MuJoCo: se puede servir cada semilla con el servidor de OpenPI y lanzar los tests que generaron `results/r2s2r_pi05_relook_seed{0,1,2,3}.json` y `results/r2s2r_policy_looks.json`.
- Estudio de varianza entre semillas: los resultados publicados muestran una dispersión fuerte (0, 21, 2 y 5 éxitos sobre 100 en apariencias fuera de rango), útil para dimensionar cuántas semillas hacen falta en experimentos de VLA de tarea única.
- Punto de partida para *fine-tuning* adicional: al ser un LoRA de rango bajo sobre `pi05_base`, puede servir como inicialización para otras tareas de sobremesa del mismo robot siempre que se mantenga el mismo formato de dos cámaras y estado.
- Docencia y reproducibilidad: el repositorio enlaza código (`real2sim2real/r2s2r`), configuración y lanzadores, lo que facilita reproducir un flujo completo de generación de demostraciones, entrenamiento LoRA y evaluación en simulación.
- Referencia metodológica para licencias: incluye `LICENSE_GEMMA.txt`, `NOTICE` y la tabla de licencias de las entradas (Apache-2.0, CC BY 4.0, BSD-3-Clause, Gemma Terms), útil como ejemplo de trazabilidad de licencias en modelos derivados.

## Benchmarks y rendimiento

Resultados publicados en la model card. Cada número cuenta 400 tareas (100 por semilla):

| Imágenes de test | Entrenado con apariencias aleatorias (este repositorio) | Entrenado con imágenes limpias |
|---|---|---|
| Limpias | 31 | 64 |
| Apariencias dentro del rango de entrenamiento | 36 | 24 |
| Apariencias fuera del rango de entrenamiento | 28 | 33 |

Dispersión entre semillas en apariencias fuera de rango: 0, 21, 2 y 5 éxitos sobre 100. Tests de permutación: p = 0,37, 0,86 y 0,89 para los tres regímenes. El autor concluye que no hay diferencia cierta entre ambos entrenamientos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; cada checkpoint pesa 6,3 GB en disco (pesos y estadísticas de normalización), por lo que una carga en precisión nativa requiere al menos ese orden de memoria más las activaciones de Gemma 2B y las dos cámaras.
- GPU recomendadas: no disponibles en la información proporcionada. El entrenamiento se ejecutó en dos nodos con dos políticas por nodo (clúster gestionado con Slurm), lo que sugiere GPU de centro de datos, pero el modelo de GPU no se especifica.
- Encaje en GPU de consumo: no disponible; no se publican mediciones en RTX 4090 ni similares.
- Despliegue: servidor de políticas de OpenPI (`python -m real2sim2real.policy.openpi_r2s serve ... --port 8000`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a este formato de política VLA.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 25,3 GB (87 ficheros); para servir una sola semilla basta descargar `relook_seedN/*` (6,3 GB).

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento en la tarea (400 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anatolicvs/pi05-r2s-tidybot-relook-lora` (este) | LoRA sobre pi0.5, 4 semillas | No disponible | 31 / 36 / 28 en los tres regímenes | Gemma Terms of Use | Hugging Face, repo de 25,3 GB |
| `anatolicvs/pi05-r2s-tidybot-tabletop-lora` | LoRA sobre pi0.5, imágenes limpias | No disponible | 64 / 24 / 33 en los tres regímenes | Gemma Terms of Use | Hugging Face |
| `pi05_base` (OpenPI, Physical Intelligence) | Checkpoint base de pi0.5 | No disponible | No evaluado en la model card | Gemma Terms of Use (pesos) y Apache-2.0 (código) | Hugging Face / GitHub de OpenPI |

Las métricas se refieren a éxito en la tarea "put the tea tin in the goal area" en MuJoCo, no a benchmarks generales. No se han publicado comparaciones con otros modelos VLA en la información disponible.

## Limitaciones y advertencias

- Solo simulación: la política nunca se ha ejecutado en un robot real.
- Requiere exactamente las mismas dos cámaras, esquema de estado y normalización que la escena de entrenamiento; cualquier cambio invalida la política.
- La prueba de éxito no distingue una lata de té en posición vertical de una lata invertida.
- Tarea única y con instrucción fija en inglés; no es un modelo utilizable para otras tareas ni como asistente de texto.
- La aleatorización de apariencias no mostró beneficio estadísticamente significativo en este experimento, y la varianza entre semillas es alta (de 0 a 21 aciertos sobre 100 en apariencias fuera de rango), por lo que la elección de semilla domina el resultado.
- Licencia Gemma Terms of Use: al ser un derivado de Gemma, el uso está sujeto a las restricciones de la sección 3.2 de los términos, incluida la Gemma Prohibited Use Policy, y esas obligaciones deben trasladarse a cualquier tercero que reciba los pesos.
- Atribución obligatoria: los objetos 3D proceden de R2S2R (InSpatio Team) bajo CC BY 4.0 y deben acreditarse.
- Riesgo de alucinación de acciones: al ser una política de control, errores de predicción se traducen en movimientos incorrectos, no en texto verificable; el único filtro documentado es la evaluación en simulación.
- Los checkpoints publicados son el paso 9999 sin estado del optimizador, por lo que reanudar el entrenamiento desde ellos exigiría reconstruir ese estado.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anatolicvs/pi05-r2s-tidybot-relook-lora
- Dataset de demostraciones: https://huggingface.co/datasets/anatolicvs/r2s-tidybot-tabletop-relook-demos
- Modelo comparable con imágenes limpias: https://huggingface.co/anatolicvs/pi05-r2s-tidybot-tabletop-lora
- Código de real2sim2real: https://github.com/anatolicvs/intelligentmachinevision/tree/main/real2sim2real/r2s2r
- OpenPI (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
- Objetos 3D R2S2R (InSpatio Team, CC BY 4.0): https://huggingface.co/datasets/inspatio/R2S2R
- MuJoCo Menagerie: https://github.com/google-deepmind/mujoco_menagerie
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
