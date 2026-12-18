# 329H/pi-lad

## Resumen

πLAD (Language-conditioned Action Distillation) es un modelo de vision-language-action (VLA) desarrollado en el marco del proyecto Stanford CS 329H, orientado a robótica manipulativa condicionada por lenguaje natural. Concretamente, es el estudiante destilado que recibe una observación visual y una petición en inglés sobre velocidad, aceleración o altura de transporte, y produce acciones motoras para la tarea de chocolate-pudding de LIBERO-PeRM.

El release contiene los pesos EMA del paso 12.600 del brazo A, empaquetados como adaptadores LoRA y módulos de proyección entrenables que se combinan en tiempo de carga con una base OpenPI π₀.₅ convertida a PyTorch. Sobre 26 peticiones y diez estados iniciales reservados, el modelo alcanza un 94,23 % de éxito en la tarea y una puntuación de satisfacción de preferencias condicionada por éxito de 41,15 ± 1,05 (media ± un error estándar entre estados).

Su relevancia radica en que demuestra destilación de acciones condicionada por lenguaje sobre una política VLA de gran tamaño (π₀.₅) con un estudiante ligero (el repo ocupa 0,1 GB), lo que reduce el coste de despliegue en entornos robóticos reales manteniendo un rendimiento alto en la tarea evaluada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) destilada sobre base OpenPI π₀.₅; adaptadores LoRA y módulos de proyección entrenables |
| Parametros totales | no disponible (el repo pesa 0,1 GB; los pesos entrenables se distribuyen en `trainable_weights.safetensors`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (peticiones de lenguaje natural sobre velocidad, aceleracion y altura de transporte) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`trainable_weights.safetensors`) mas base π₀.₅ convertida a PyTorch (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un estudiante de destilación de acciones condicionada por lenguaje (Language-conditioned Action Distillation) construido sobre la política base OpenPI π₀.₅. La carga combina los pesos LoRA y de proyección liberados con la base convertida a PyTorch, usando el tokenizador PaliGemma (`paligemma-3b-pt-224`). La arquitectura exacta, la identidad de la base y el paso de destilación se registran en `fpl_policy.json`, y las estadísticas de normalización de estado y acción usadas en inferencia en `fpl_train_stats.json`.

El entrenamiento se realizó mediante destilación a partir de un caché de acciones del profesor publicado por el autor (`329H/lad-teacher-action-cache`). El checkpoint liberado corresponde a los pesos EMA del paso 12.600 del brazo A. La evaluación se hizo en el perfil `distilled-english`, que aporta las transformaciones de cámara y estado, el prompt en inglés y el calendario de ejecución de acciones. La conversión PyTorch evaluada usó la revisión `215abfb217dbac7d5f1273282331b9b1866c0479` de OpenPI, con SHA-256 de `model.safetensors` igual a `af249ac2ce5dbe4da3a21e25ed1d3b12ca6d65968351bf8ab9b347d882e79f97`.

## Capacidades

- Política de vision-language-action para manipulación robótica en la tarea de chocolate-pudding de LIBERO-PeRM.
- Condicionamiento por lenguaje natural en inglés sobre atributos de la ejecución: velocidad, aceleración y altura de transporte.
- Toma de decisiones en bucle cerrado (closed-loop) con observaciones de cámara y estado del robot.
- Ejecución de acciones motoras según un calendario de ejecución definido por el perfil de evaluación.
- No se documentan capacidades de generación de texto libre, razonamiento general, código, matemáticas ni tool calling.

## Casos de uso

- Control de manipulación robótica en laboratorio: el modelo recibe la observación de cámara y el estado del robot y emite acciones para completar la tarea de chocolate-pudding, siendo adecuado por su 94,23 % de éxito en los estados iniciales evaluados.
- Ejecución de instrucciones de ajuste dinámico: permite pedir en inglés cambios de velocidad, aceleración o altura de transporte durante la tarea, útil en entornos donde el operador necesita modular el comportamiento sin reprogramar la política.
- Investigación en destilación de políticas VLA: sirve como estudiante de referencia para comparar técnicas de destilación de acciones condicionada por lenguaje frente a la política base π₀.₅.
- Despliegue con recursos limitados: al distribuirse como adaptadores LoRA y proyecciones sobre una base compartida (repo de 0,1 GB), reduce el almacenamiento y la huella de pesos entrenables respecto a una política completa.
- Evaluación reproducible en robótica: el perfil `distilled-english` y los registros de evaluación publicados permiten reproducir métricas de éxito y satisfacción de preferencias en un banco estandarizado (LIBERO-PeRM).
- Reentrenamiento y ajuste fino: el caché de acciones del profesor publicado facilita reentrenar el estudiante con nuevos datos o configuraciones de destilación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exito en tarea (26 peticiones, 10 estados iniciales) | 94,23 % |
| Satisfaccion de preferencias condicionada por exito | 41,15 ± 1,05 (media ± 1 error estandar entre estados) |
| Entorno de evaluacion | LIBERO-PeRM, tarea chocolate-pudding, perfil `distilled-english` |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el código de carga usa `device="cuda"` y requiere la base π₀.₅ convertida más el tokenizador PaliGemma.
- GPU recomendadas: no disponible; el autor indica ejecución en entorno GPU nativo del proyecto.
- Cabe en GPU de consumo: no disponible (depende del tamaño de la base π₀.₅, no especificado en la información proporcionada).
- Opciones de despliegue: cargador nativo del proyecto (`src.fpl_model.policy.load_policy`), con la base montada en `/data/pi05_base` y el tokenizador en `/data/tokenizers/paligemma-3b-pt-224`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| πLAD (este modelo) | VLA destilado sobre π₀.₅ | no disponible | no disponible | 94,23 % exito en LIBERO-PeRM (chocolate-pudding) | Apache 2.0 | Hugging Face (329H/pi-lad) |
| OpenPI π₀.₅ (base) | VLA | no disponible | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face (329H/pi-fpl, base convertida) |
| Alternativas VLA de proposito general | VLA | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con otras políticas VLA.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea (chocolate-pudding de LIBERO-PeRM) y en peticiones sobre velocidad, aceleración y altura de transporte; no es una política generalista.
- Solo se documenta soporte de instrucciones en inglés.
- Requiere la base OpenPI π₀.₅ convertida y el tokenizador PaliGemma montados en rutas concretas (`/data/pi05_base`, `/data/tokenizers/paligemma-3b-pt-224`); el cargador verifica el SHA-256 de la base, por lo que una base distinta impide la carga.
- Los pesos liberados son adaptadores LoRA y proyecciones entrenables, no un modelo autónomo; su uso exige el código y el entorno del proyecto.
- Las métricas publicadas se obtuvieron sobre 26 peticiones y diez estados iniciales reservados; no hay evidencia de generalización fuera de ese conjunto.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de distribución.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes; no se documentan restricciones adicionales.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/329H/pi-lad
- Repositorio del proyecto (Stanford CS 329H): https://github.com/jt701/329H/tree/5cc88b26d75b91753495562f0ae28b4b74d167bf
- Base convertida OpenPI π₀.₅: https://huggingface.co/329H/pi-fpl/tree/946dbe8a712fd8d265329ab437238d0afa323df5/base
- Caché de acciones del profesor: https://huggingface.co/datasets/329H/lad-teacher-action-cache/tree/9d067b7a1a9db2f9d99f40de502a73c092734a87
- Registros de evaluación y checksums: https://github.com/jt701/329H/tree/5cc88b26d75b91753495562f0ae28b4b74d167bf/artifacts/evaluation/distilled-english
