# mulligan/sim-square-narrow-r03-mulligan-no-cf-idql

## Resumen

`sim-square-narrow-r03-mulligan-no-cf-idql` es un agente de aprendizaje por refuerzo offline basado en estado (state-based) para la tarea robótica simulada `sim-square-narrow`, publicado por el proyecto Mulligan (arXiv:2610.05882). El modelo combina un actor de difusión con un crítico escalar IQL, siguiendo el esquema IDQL (Implicit Diffusion Q-Learning), y se distribuye como checkpoint de PyTorch (`policy.pt`) acompañado de normalizadores (`stats.json`).

Forma parte de la ronda R3 de la campaña `square_narrow_r3_mulligan_no_cf_human_only`, en la rama experimental `mulligan-no-cf` (sin contrafactuales). El repositorio incluye cinco carpetas (`seed-1` a `seed-5`), una por semilla, con pesos entrenados hasta el paso 150001. El tamaño total del repositorio es de 1,4 GB.

No es un modelo de lenguaje: no procesa texto ni imágenes, sino observaciones de estado del entorno robótico y produce acciones de control. Su relevancia radica en que forma parte de un estudio sistemático y reproducible sobre datos de teleoperación, DAgger y rollouts de política, con evaluación pública en Policy Arena. Se publica bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Actor de difusión con crítico escalar IQL (IDQL, state-based) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de control por paso) |
| Tipos de cuantización | no disponible (checkpoint PyTorch `policy.pt`, sin variantes GGUF) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`), más `stats.json` con normalizadores |

Datos adicionales del repositorio:

| Campo | Valor |
|---|---|
| Tarea | `sim-square-narrow` |
| Ronda del modelo | R3 |
| Rama | `mulligan-no-cf` |
| Celda de campaña | `square_narrow_r3_mulligan_no_cf_human_only` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 150001 |
| Pipeline declarado | robotics |
| Tamaño del repo | 1,4 GB |
| Descargas / likes | 0 / 0 |
| Creado / actualizado | 2026-09-29 / 2026-12-25 |

## Arquitectura y entrenamiento

La política es un agente IDQL: un actor de difusión que modela la distribución de acciones y un crítico escalar Q entrenado con Implicit Q-Learning (IQL). La inferencia se realiza sobre observaciones de estado del simulador, sin componente de visión ni de lenguaje. La model card indica explícitamente «State-based IDQL agent: diffusion actor with scalar IQL critic (`policy.pt`, a PyTorch checkpoint, and `stats.json` normalizers)».

El entrenamiento se realizó hasta el paso 150001 sobre siete conjuntos de datos del mismo entorno: teleoperación SoBol (`sim-square-narrow-c00-teleop-sobol`), datos DAgger generados con la política Mulligan sin contrafactuales en las rondas c01, c02 y c03, rollouts SoBol de la ronda c01 y rollouts de la política Mulligan de las rondas c02 y c03. La configuración exacta de cada ejecución está en archivos `release/run-configs/sim-square-narrow-r03-mulligan-no-cf-idql__seed-{1..5}.json` del repositorio de código de Mulligan. El número de transiciones, la composición porcentual del dataset, la arquitectura interna del actor de difusión (número de capas, dimensiones, pasos de denoising) y la presencia de ajuste por RLHF/DPO no se detallan en la información disponible; en un agente IQL no cabría esperar RLHF, pero no se confirma.

La procedencia se documenta en `release.json`, que registra el hash SHA-256 de cada archivo. Los archivos `.pt` son pickles de PyTorch, por lo que deben cargarse únicamente en un entorno de confianza.

## Capacidades

- Control robótico simulado en la tarea `sim-square-narrow` a partir de observaciones de estado, con la política produciendo acciones por paso.
- Modelado multimodal de acciones mediante actor de difusión, lo que permite representar distribuciones de acción multimodales típicas de datos de teleoperación.
- Evaluación de calidad de acción mediante el crítico escalar IQL aprendido de forma implícita sobre los datos offline.
- Entrenamiento offline puro: no requiere interacción en línea con el entorno, lo que encaja con el uso de datasets preexistentes de teleoperación, DAgger y rollouts.
- Reproducibilidad por semilla: cinco ejecuciones independientes (semillas 1 a 5) con configuración registrada por semilla.
- Integración en el protocolo de evaluación del proyecto Mulligan: los checkpoints se referencian en el dataset `sim-square-narrow-r00-r03-eval` y se evalúan en Policy Arena.
- Normalización de observaciones y acciones soportada mediante `stats.json`.
- No dispone de tool calling, razonamiento multi-paso sobre texto, capacidades multilingües, visión, audio ni modo de pensamiento: no es un modelo generativo de lenguaje.

## Casos de uso

- **Evaluación comparativa de métodos de aprendizaje por refuerzo offline**: usar las cinco semillas de este checkpoint como base para medir la varianza entre semillas y comparar IDQL frente a otros algoritmos en la misma tarea, gracias a la configuración registrada por semilla y a los datos de evaluación disponibles en `sim-square-narrow-r00-r03-eval`.
- **Punto de partida para DAgger iterativo**: el checkpoint se entrenó con datos DAgger de las rondas c01, c02 y c03; puede cargarse como política inicial para generar nuevos rollouts en rondas posteriores y añadirlos al conjunto de entrenamiento.
- **Reproducción de experimentos académicos**: los run-configs publicados en el repositorio de Mulligan permiten reentrenar cada checkpoint con las mismas recetas, lo que sirve para verificar resultados de arXiv:2610.05882.
- **Fine-tuning con nuevos datos de teleoperación**: al ser un `policy.pt` con normalizadores `stats.json`, se puede continuar el entrenamiento sobre nuevos datos del mismo entorno (por ejemplo, teleoperación adicional) sin partir de cero.
- **Banco de pruebas de inferencia de políticas de difusión**: útil para medir latencia y coste computacional del muestreo por difusión en control en tiempo real, dado que cada paso de acción requiere iteraciones de denoising del actor.
- **Selección de política para despliegue en simulación**: elegir la mejor semilla entre las cinco en función de las métricas de Policy Arena antes de intentar transferencias al robot físico.
- **Generación de rollouts como datos sustitutos**: los checkpoints de esta tarea se han usado en el propio pipeline para producir `mulligan-policy-rollouts`, por lo que sirven como generadores de experiencia en simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de éxito de la tarea ni comparaciones numéricas; indica únicamente que las evaluaciones pueden consultarse en [Policy Arena](https://arena.mulligan.page) y que el checkpoint está referenciado por el dataset `sim-square-narrow-r00-r03-eval`.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita. El repositorio completo ocupa 1,4 GB, repartido entre cinco carpetas de semilla; el tamaño de un único `policy.pt` no se detalla, pero al tratarse de un agente state-based con actor de difusión y crítico escalar es presumiblemente pequeño (decenas o centenas de MB por semilla), asumiendo que la mayor parte del peso del repo corresponde a los cinco checkpoints más otros archivos.
- **GPU recomendadas**: no disponible. Para entrenamiento de agentes IDQL en simulación robótica, GPU como A100, H100 o incluso RTX 4090 serían suficientes por el tamaño reducido del modelo, pero esto no se confirma en la información.
- **Consumer GPU**: es plausible que quepa en cualquier GPU con unos pocos GB de VRAM dada la naturaleza state-based del modelo y el tamaño del repo, aunque no hay dato confirmado.
- **Opciones de despliegue**: el checkpoint está en PyTorch (`policy.pt`) y no se ofrece formato GGUF ni ONNX; el despliegue esperable es carga directa con PyTorch dentro del entorno de simulación del proyecto Mulligan. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica).
- **Latencia y throughput**: no disponible. Cabe esperar coste elevado por paso de acción si el actor de difusión requiere múltiples iteraciones de denoising, pero no hay mediciones publicadas en la información proporcionada.
- **Seguridad de carga**: los archivos `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza.

## Comparativa con modelos similares

| Modelo | Enfoque | Tarea | Semillas / checkpoints | Contexto o estado | Licencia |
|---|---|---|---|---|---|
| `sim-square-narrow-r03-mulligan-no-cf-idql` | IDQL (actor difusión + crítico IQL), state-based | `sim-square-narrow` | 5 semillas, paso 150001 | Observaciones de estado | MIT |
| Otras ramas de la campaña Mulligan R3 | Mismo protocolo, distinta rama experimental | `sim-square-narrow` | no disponible | Observaciones de estado | MIT (misma organización) |
| SOBOL / rollouts de política | Políticas usadas para generar los datasets de rollouts | `sim-square-narrow` | no disponible | no disponible | no disponible |

No se dispone de datos detallados de modelos alternativos comparables dentro de la información proporcionada (arquitecturas, número de parámetros ni métricas de éxito de las otras ramas). La comparación cuantitativa debe realizarse en Policy Arena, donde el proyecto Mulligan publica las evaluaciones entre rondas y ramas.

## Limitaciones y advertencias

- **Alcance estrictamente acotado**: el modelo solo es válido para la tarea `sim-square-narrow` en simulación; no generaliza a otros entornos, tareas ni a observaciones visuales.
- **Sin capacidades lingüísticas ni multimodales**: no procesa texto, imágenes ni audio; no es apto para casos de uso conversacionales o de visión.
- **Riesgo de sobreajuste a los datos offline**: al ser un método offline (IQL/IDQL), el rendimiento depende de la cobertura de la distribución de estados y acciones de los datasets de entrenamiento; fuera de esa distribución el crítico puede sobreestimar el valor de acciones.
- **Variabilidad entre semillas**: se liberan cinco ejecuciones independientes, lo que sugiere que existe dispersión entre semillas; conviene seleccionar o promediar en función de la evaluación en Policy Arena en lugar de asumir la semilla 1 como referencia.
- **Riesgo de seguridad al cargar pesos**: los `.pt` son pickles de PyTorch; cargarlos en entornos no confiables puede ejecutar código arbitrario.
- **Datos no disponibles**: no hay información publicada sobre sesgos (en un agente robótico, posibles sesgos por demografía del teleoperador o de los datos de teleoperación, no documentados), sobre número de parámetros ni sobre rendimiento cuantitativo en la información disponible.
- **Licencia MIT**: permite uso comercial, modificación y redistribución con atribución; sin restricciones específicas adicionales más allá de incluir el aviso de copyright y la licencia.
- **Uso en producción física**: no hay evidencia en la información proporcionada de validación en robot real; cualquier despliegue físico debería hacerse con mecanismos de seguridad externos.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-mulligan-no-cf-idql
- Paper: https://arxiv.org/abs/2610.05882
- Sitio del proyecto Mulligan: https://mulligan.page
- Código: https://github.com/ankile/mulligan
- Evaluaciones (Policy Arena): https://arena.mulligan.page
- Organización de datasets en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación `sim-square-narrow-r00-r03-eval`: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset `sim-square-narrow-c00-teleop-sobol`: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset `sim-square-narrow-c01-dagger-mulligan-no-cf`: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan-no-cf
- Dataset `sim-square-narrow-c01-sobol-policy-rollouts`: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset `sim-square-narrow-c02-dagger-mulligan-no-cf`: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-mulligan-no-cf
- Dataset `sim-square-narrow-c02-mulligan-policy-rollouts`: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-mulligan-policy-rollouts
- Dataset `sim-square-narrow-c03-dagger-mulligan-no-cf`: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-dagger-mulligan-no-cf
- Dataset `sim-square-narrow-c03-mulligan-policy-rollouts`: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-mulligan-policy-rollouts
