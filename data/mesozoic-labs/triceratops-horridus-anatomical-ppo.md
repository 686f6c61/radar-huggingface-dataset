# mesozoic-labs/triceratops-horridus-anatomical-ppo

## Resumen

Triceratops horridus · Anatomical PPO es una política de aprendizaje por refuerzo (RL) publicada por mesozoic-labs en Hugging Face. No es un modelo de lenguaje: se trata de un agente entrenado con Proximal Policy Optimization (PPO) mediante Stable-Baselines3 2.9.0 para controlar una simulación física de un Triceratops horridus con anatomía reconstruida. El agente ejecuta una única tarea motora: mantener una postura estática ("hold" o stance) con el cuerpo erguido y estable a lo largo de 10 segundos de simulación.

La relevancia es acotada pero específica: el repositorio documenta de forma reproducible el entrenamiento con tres semillas (42, 43 y 44) y publica, para cada una, el fichero de política (`model.zip`), el normalizador de observaciones y recompensas (`vecnormalize.pkl`), la configuración del entorno, los resultados de evaluación y los registros de episodios en CSV. El modelo se etiqueta como "Preview" y sin certificación vigente, por lo que debe tratarse como material experimental de investigación en locomoción simulada.

Un detalle práctico importante: la model card indica explícitamente que la política está vinculada a una revisión concreta del entorno y del "plant" de física (Physics r2 · Policy interface r3 · Visual r2). Cualquier uso requiere emparejar cada `model.zip` con el `vecnormalize.pkl` de la misma fila y con la revisión del código de entrenamiento enlazada; los pesos por sí solos no describen el sistema completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política PPO (Stable-Baselines3 2.9.0) para control continuo sobre simulación física |
| Parametros totales | No disponible (el tamaño del repositorio se reporta como 0.0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica: no es un modelo de lenguaje. Horizonte de episodio de 10.00 s de simulación |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible / no aplica |
| Licencia | No disponible |
| Formato de pesos | ZIP de Stable-Baselines3 (`model.zip`) más `vecnormalize.pkl` (pickle) |

## Arquitectura y entrenamiento

El agente se entrena con PPO en un entorno de simulación física de un Triceratops horridus "anatomical". La model card no detalla la topología de la red (número de capas, tamaño de capa oculta, tipo de observaciones ni espacio de acciones), por lo que esa información no está disponible. El entorno se identifica por una tupla de versiones: Physics r2, Policy interface r3 y Visual r2, y tanto el código de entrenamiento como el "plant" deben tomarse de la revisión de GitHub enlazada (`mesozoic-labs/mesozoic-labs` en el commit `2c10e792`).

Se publican tres semillas de entrenamiento (42, 43 y 44), cada una con su propio par política/normalizador y su propio panel de pruebas de rumbo. La evaluación se define de forma explícita: cada puntuación cuenta las semillas de reinicio que mantienen una postura limpia en todos los rumbos probados. Los resultados publicados son 40/40 para la semilla 42 y 37/40 para las semillas 43 y 44, todas marcadas como "Passed" en el test original. La model card advierte de que se trata de políticas experimentales sin certificación actual y que los vídeos de reproducción corresponden a la semilla 42. No se indican datos sobre composición del dataset (no aplica), número de pasos de entrenamiento, recompensas por componente ni hiperparámetros de PPO.

## Capacidades

- Mantener una postura erguida ("hold") de forma estática: el agente intenta quedarse en el sitio y termina a 0.78 cm de su posición inicial.
- Resistencia a perturbaciones de rumbo: la evaluación incluida califica el número de semillas de reinicio que conservan una postura limpia en todos los rumbos probados.
- Control continuo en simulación física: recibe observaciones del entorno y devuelve acciones continuas para el cuerpo del animal simulado.
- Generalización limitada a la tarea "hold": no hay evidencias en la información disponible de marcha, giro, carrera u otras habilidades.
- Reproducibilidad determinista: incluye manifiesto con checksums SHA-256 de los ficheros publicados y CSV de episodios para auditoría de resultados.
- Visualización de la política: vídeos de reproducción (`replay.mp4`), vídeo limpio y vídeo con panel de instrumentación ("dashboard"), más un `replay.json` con los detalles.
- Advertencia de seguridad del propio autor: Stable-Baselines3 y VecNormalize emplean pickle, por lo que recomienda cargar solo ficheros de revisiones de confianza.

## Casos de uso

- Investigación en locomoción de robots y criaturas simuladas: la política sirve como punto de partida reproducible para estudiar estilos de control estático en un modelo anatómico, con la ventaja de que el entrenamiento y la evaluación están versionados y auditables en el propio repositorio.
- Verificación de pipelines de RL: dado que se publican tres semillas con puntuaciones distintas (40/40, 37/40 y 37/40), el repositorio es útil como caso de prueba para validar la reproducibilidad de un pipeline de entrenamiento PPO con Stable-Baselines3 2.9.0.
- Comparación de técnicas de normalización: al incluir `vecnormalize.pkl` junto a cada política, permite experimentar con el procedimiento de congelación de la normalización (`training = False`, `norm_reward = False`) y medir el impacto en la inferencia.
- Base para entrenamiento de currículo en simulación: el comportamiento "hold" estable a 10 s y con 40 de 40 reinicios correctos en la semilla 42 puede usarse como etapa inicial de un currículo que después solicite caminar o girar, reutilizando la configuración del entorno.
- Docencia y divulgación de RL aplicado: el material audiovisual incluido (replay limpio y dashboard con altura de raíz y deriva) permite explicar métricas de estabilidad en simulación sin tener que reproducir el entrenamiento.
- Integración en pruebas automatizadas de entornos simulados: los CSV de episodios y de `hold_heading_panel_selected` actúan como líneas base frente a las que detectar regresiones cuando cambia la clase física o la resolución del simulador.
- Estudio de sensibilidad a semillas: la dispersión entre 40/40 y 37/40 ofrecida por el autor es un caso directo para analizar variabilidad de entrenamiento y evaluar presupuestos de semillas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos numéricos de evaluación proceden de la model card:

| Metrica (tarea hold) | Valor |
|---|---|
| Semilla 42 · test original | Passed · 40/40 |
| Semilla 43 · test original | Passed · 37/40 |
| Semilla 44 · test original | Passed · 37/40 |
| Desplazamiento final desde la posición inicial | 0.78 cm |
| Deriva máxima registrada | 0.85 cm |
| Altura final de la raíz | 1.656 m |
| Límite temporal del episodio | 10.00 s |
| Semillas que superan el test original | 3 de 3 |

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio reporta 0.0 GB de tamaño y el modelo es una política pequeña de RL; no se publican cifras de memoria.
- GPU recomendadas: no disponible. No hay indicación del autor sobre aceleradores; la inferencia de una política PPO de este tipo suele ejecutarse sin aceleración dedicada.
- Compatibilidad con GPU de consumo: no disponible como afirmación del autor, aunque por familia de modelo (política PPO en Stable-Baselines3) es habitual ejecutarla en CPU.
- Opciones de despliegue: inferencia mediante Stable-Baselines3 2.9.0 con Python 3.12.16; es necesario cargar `model.zip` junto con `vecnormalize.pkl` de la misma fila, congelando la normalización (`training = False`, `norm_reward = False`). El entorno de simulación debe corresponder a Physics r2 / Policy interface r3 / Visual r2 y al código de entrenamiento del commit `2c10e792`. Opciones adicionales de despliegue (ONNX, vLLM, llama.cpp, Ollama, TGI) no aplican o no están documentadas.
- Latencia y throughput: no disponible. El único dato temporal publicado es la duración del episodio de simulación (10.00 s), que no equivale a tiempo de pared de inferencia.

## Comparativa con modelos similares

No hay enlaces ni referencias en la información proporcionada a otras políticas de la misma serie o de series competidoras (otros animales, otras tareas o versiones anteriores de Triceratops horridus). Por tanto, la comparativa se limita a las tres variantes publicadas dentro del propio repositorio:

| Variante | Semillas | Parametros | Contexto / horizonte | Rendimiento (test original) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Triceratops horridus · Anatomical PPO · seed 42 | 1 | No disponible | Episodio de 10.00 s | 40/40, Passed | No disponible | `hold/preview/42/model.zip` + `vecnormalize.pkl` |
| Triceratops horridus · Anatomical PPO · seed 43 | 1 | No disponible | Episodio de 10.00 s | 37/40, Passed | No disponible | `hold/preview/43/model.zip` + `vecnormalize.pkl` |
| Triceratops horridus · Anatomical PPO · seed 44 | 1 | No disponible | Episodio de 10.00 s | 37/40, Passed | No disponible | `hold/preview/44/model.zip` + `vecnormalize.pkl` |

Alternativas externas en la misma categoría: no disponible.

## Limitaciones y advertencias

- Tarea extremadamente restringida: la política entrenada solo ejecuta "hold". No hay evidencia publicada de marcha, giro, respuesta a colisiones ni locomoción en otros entornos.
- Estado "Preview" sin certificación: la model card declara que estas políticas experimentales carecen de certificación vigente; los resultados corresponden a evaluaciones archivo, no a un benchmark estandarizado.
- Rendimiento dependiente de la semilla: 40/40 en la semilla 42 frente a 37/40 en las semillas 43 y 44, lo que indica varianza no despreciable en el entrenamiento.
- Riesgo de ruptura por cambios de entorno: el agente está acoplado a una revisión concreta de física y de interfaz (Physics r2 · Policy interface r3 · Visual r2). Cambiar el "plant" o la interfaz invalida la política y los resultados.
- Superficie de seguridad: las políticas se serializan con pickle (Stable-Baselines3 y VecNormalize), lo que permite ejecución de código arbitrario al cargarlas; el autor recomienda fijar un commit completo y cargar solo revisiones de confianza.
- Licencia no disponible: no se especifica licencia, por lo que el uso comercial, la redistribución y la incorporación a productos no pueden considerarse autorizados sin aclaración del titular.
- Idiomas soportados: no disponible; no hay componente de lenguaje, por lo que no procede hablar de cobertura multilingüe.
- Licencia y disponibilidad del código de entrenamiento: se enlaza el repositorio de GitHub del autor, pero la información proporcionada no detalla su licencia.
- Ausencia de benchmarks comparables: no se publican métricas estandarizadas (MMLU, HumanEval, GSM8K ni equivalentes de RL) que permitan situar la política frente a alternativas.
- Advertencia sobre los vídeos: las reproducciones publicadas corresponden a la semilla 42 y a un entorno concreto; no acreditan generalización a otras semillas o configuraciones.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/mesozoic-labs/triceratops-horridus-anatomical-ppo
- Usos y ficha de la especie (versión "anatomical"): https://mesozoiclabs.com/animals/triceratops_horridus?version=anatomical
- Reproducción ("replay") principal: https://huggingface.co/mesozoic-labs/triceratops-horridus-anatomical-ppo/blob/main/replay.mp4
- Manifiesto y checksums SHA-256 del preview: https://huggingface.co/mesozoic-labs/triceratops-horridus-anatomical-ppo/blob/main/hold/preview/manifest.json
- Código de entrenamiento (commit `2c10e792`): https://github.com/mesozoic-labs/mesozoic-labs/tree/2c10e79210ca8108899f69abb547f8079438a153
- Semilla 42 · política: https://huggingface.co/mesozoic-labs/triceratops-horridus-anatomical-ppo/resolve/main/hold/preview/42/model.zip
- Semilla 42 · VecNormalize: https://huggingface.co/mesozoic-labs/triceratops-horridus-anatomical-ppo/resolve/main/hold/preview/42/vecnormalize.pkl
- Semilla 42 · configuración: https://huggingface.co/mesozoic-labs/triceratops-horridus-anatomical-ppo/blob/main/hold/preview/42/stage_config.json
- Semilla 42 · resultados: https://huggingface.co/mesozoic-labs/triceratops-horridus-anatomical-ppo/blob/main/hold/preview/42/evaluation.json
- Semilla 42 · episodios: https://huggingface.co/mesozoic-labs/triceratops-horridus-anatomical-ppo/blob/main/hold/preview/42/evaluation_selected.csv
- Semilla 42 · panel de rumbos: https://huggingface.co/mesozoic-labs/triceratops-horridus-anatomical-ppo/blob/main/hold/preview/42/hold_heading_panel_selected.csv
- Semilla 42 · vídeo limpio: https://huggingface.co/mesozoic-labs/triceratops-horridus-anatomical-ppo/blob/main/hold/e3b8b6c755ba632affda9f5785b99b8d5934b9d7e4d7583047eac1f0f20f6484/clean.mp4
- Semilla 42 · vídeo con dashboard: https://huggingface.co/mesozoic-labs/triceratops-horridus-anatomical-ppo/blob/main/hold/e3b8b6c755ba632affda9f5785b99b8d5934b9d7e4d7583047eac1f0f20f6484/dashboard.mp4
- Semilla 42 · detalles de la reproducción: https://huggingface.co/mesozoic-labs/triceratops-horridus-anatomical-ppo/blob/main/hold/e3b8b6c755ba632affda9f5785b99b8d5934b9d7e4d7583047eac1f0f20f6484/replay.json
- Semilla 43 · política: https://huggingface.co/mesozoic-labs/triceratops-horridus-anatomical-ppo/resolve/main/hold/preview/43/model.zip
- Semilla 43 · VecNormalize: https://huggingface.co/mesozoic-labs/triceratops-horridus-anatomical-ppo/resolve/main/hold/preview/43/vecnormalize.pkl
- Semilla 43 · configuración: https://huggingface.co/mesozoic-labs/triceratops-horridus-anatomical-ppo/blob/main/hold/preview/43/stage_config.json
- Semilla 43 · resultados: https://huggingface.co/mesozoic-labs/triceratops-horridus-anatomical-ppo/blob/main/hold/preview/43/evaluation.json
- Semilla 43 · episodios: https://huggingface.co/mesozoic-labs/triceratops-horridus-anatomical-ppo/blob/main/hold/preview/43/evaluation_selected.csv
- Semilla 43 · panel de rumbos: https://huggingface.co/mesozoic-labs/triceratops-horridus-anatomical-ppo/blob/main/hold/preview/43/hold_heading_panel_selected.csv
- Semilla 44 · política: https://huggingface.co/mesozoic-labs/triceratops-horridus-anatomical-ppo/resolve/main/hold/preview/44/model.zip
- Semilla 44 · VecNormalize: https://huggingface.co/mesozoic-labs/triceratops-horridus-anatomical-ppo/resolve/main/hold/preview/44/vecnormalize.pkl
- Semilla 44 · configuración: https://huggingface.co/mesozoic-labs/triceratops-horridus-anatomical-ppo/blob/main/hold/preview/44/stage_config.json
- Semilla 44 · resultados: https://huggingface.co/mesozoic-labs/triceratops-horridus-anatomical-ppo/blob/main/hold/preview/44/evaluation.json
- Semilla 44 · episodios: https://huggingface.co/mesozoic-labs/triceratops-horridus-anatomical-ppo/blob/main/hold/preview/44/evaluation_selected.csv
- Semilla 44 · panel de rumbos: https://huggingface.co/mesozoic-labs/triceratops-horridus-anatomical-ppo/blob/main/hold/preview/44/hold_heading_panel_selected.csv
