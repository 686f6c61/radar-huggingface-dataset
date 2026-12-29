# mulligan/sim-square-narrow-r03-mulligan-divl

## Resumen

`sim-square-narrow-r03-mulligan-divl` es un agente basado en estado para la tarea robótica simulada `sim-square-narrow`, publicado por el proyecto Mulligan (arXiv:2610.05882) dentro de su organización de Hugging Face. No es un modelo de lenguaje: es una política de control que combina un actor de difusión congelado, heredado del checkpoint `sim-square-narrow-r03-mulligan-idql`, con un crítico distribucional DIVL entrenado en la ronda R3 de la campaña `square_narrow_r3_mulligan_with_cf_human_only`. El artefacto principal es `policy.pt` acompañado de `stats.json`, con un directorio por semilla (1 a 5) y un tamaño de repositorio de 1,4 GB.

Su relevancia radica en el método de entrenamiento: un bucle iterativo de recogida de datos con DAgger y rollouts de política, combinado con interpolación de distancias de valor (DIVL) sobre un actor congelado. Ese esquema permite reutilizar el actor de una ronda anterior y mejorar únicamente el crítico, reduciendo el coste de reentrenamiento por ronda. La evaluación publicada sobre una rejilla de estados iniciales *held-out* muestra tasas de éxito entre el 95,2 % y el 96,9 % según la semilla.

Los checkpoints están entrenados hasta el paso 150.001 y se distribuyen con licencia MIT. Al tratarse de una política específica de una tarea concreta, su utilidad fuera del entorno `sim-square-narrow` es nula; su valor está en reproducir el experimento y comparar variantes dentro del ecosistema Mulligan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | agente basado en estado con actor de difusión congelado y crítico distribucional DIVL |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (política de control robótico, sin entrada ni salida de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle de PyTorch) y `stats.json` |

## Arquitectura y entrenamiento

La política se compone de dos piezas. Por un lado, un actor de difusión congelado procedente del modelo `sim-square-narrow-r03-mulligan-idql`, que no se actualiza durante esta ronda. Por otro, un crítico distribucional DIVL que se entrena sobre el actor fijo: en lugar de aprender una única estimación escalar del retorno, modela la distribución de retornos, lo que se traduce en señales de valor más informativas para el agente. El checkpoint publicado corresponde al paso de entrenamiento 150.001 de la campaña `square_narrow_r3_mulligan_with_cf_human_only`, con cinco semillas (1 a 5) y un directorio por semilla, cada uno asociado a su fichero de configuración en `release/run-configs/`.

El entrenamiento se alimenta de siete conjuntos de datos del proyecto: teleoperación con cobertura de Sobol (`sim-square-narrow-c00-teleop-sobol`), datos DAgger de Mulligan en las campañas c01, c02 y c03, y rollouts de política de Sobol y de Mulligan en esas mismas campañas. El número total de tokens o episodios, la composición exacta del dataset y si hubo fases de RLHF o DPO no están indicados en la información disponible, y carecen de sentido en un contexto de aprendizaje por refuerzo robótico. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal, ajenas a este tipo de modelo.

## Capacidades

- Control robótico en simulación para la tarea `sim-square-narrow`, a partir de observaciones de estado (no de imagen).
- Política estocástica derivada de un actor de difusión, con cinco semillas entrenadas de forma independiente.
- Estimación distribucional del retorno mediante el crítico DIVL, útil para análisis de incertidumbre y para selección de acciones.
- Evaluación reproducible sobre una rejilla de estados iniciales *held-out* con resultados por rollout registrados en el dataset `sim-square-narrow-r00-r03-eval`.
- Reproducción del entrenamiento mediante los run-configs del repositorio de código de Mulligan.
- No se documentan capacidades de generación de texto, razonamiento simbólico, código, matemáticas, visión, audio, tool calling, agentes multi-paso ni multilingüismo.

## Casos de uso

- Reproducción de experimentos de investigación: cargar `policy.pt` de cualquiera de las cinco semillas y evaluar la política sobre la rejilla *held-out* del dataset de evaluación para verificar las tasas de éxito publicadas (7618 a 7755 aciertos sobre 8000 rollouts por semilla).
- Comparación de variantes dentro de la ronda R3: contrastar esta política DIVL con el actor base `sim-square-narrow-r03-mulligan-idql` y con otras variantes de la campaña para medir el efecto del crítico distribucional sobre un actor congelado.
- Análisis de robustez por semilla: las cinco semillas permiten estudiar la varianza del entrenamiento y detectar si alguna semilla cae por debajo del 95 % de éxito.
- Generación de datos de entrenamiento: usar la política como generador de rollouts para alimentar futuras rondas de DAgger, tal como se hizo con los datasets `c01` a `c03` de rollouts de política.
- Estudio de métodos de aprendizaje por refuerzo sin actualizar el actor: el diseño de actor congelado más crítico entrenable sirve como banco de pruebas para investigar actualizaciones de valor puras en tareas de manipulación.
- Integración en el banco de pruebas Mulligan: registrar los checkpoints en el repositorio de código y en Policy Arena para comparar métricas agregadas con el resto de celdas de la campaña.

## Benchmarks y rendimiento

Evaluación sobre la rejilla de estados iniciales *held-out* del dataset `sim-square-narrow-r00-r03-eval` (32 episodios por rollout, 8000 rollouts por semilla):

| Semilla | Rollouts | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 8000 | 7618 | 95,22 % |
| seed-2 | 8000 | 7749 | 96,86 % |
| seed-3 | 8000 | 7711 | 96,39 % |
| seed-4 | 8000 | 7755 | 96,94 % |
| seed-5 | 8000 | 7739 | 96,74 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que estos no aplican a una política de control robótico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño total del repositorio es de 1,4 GB repartido entre cinco semillas, lo que sugiere checkpoints del orden de cientos de MB por semilla, pero no se documenta el consumo de memoria exacto.
- GPU recomendadas: no especificadas en la información disponible. Al tratarse de una política basada en estado y con actor de difusión, es probable que quepa en GPU de consumo, aunque no hay datos que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, TGI, llama.cpp u Ollama) ni scripts de servicio; los pesos son pickles de PyTorch y deben cargarse en un entorno confiable.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sim-square-narrow-r03-mulligan-divl | Agente RL con actor de difusión congelado y crítico DIVL | no disponible | no disponible | 95,2–96,9 % de éxito (5 semillas) | MIT | Hugging Face |
| sim-square-narrow-r03-mulligan-idql | Actor de difusión IDQL (proveedor del actor congelado) | no disponible | no disponible | no disponible | MIT | Hugging Face |
| Otras políticas de la campaña Mulligan R3 | Políticas RL de la misma tarea | no disponible | no disponible | consultables en Policy Arena | MIT | Hugging Face |

No se dispone de datos suficientes para comparar con modelos de otras familias ni con alternativas externas al proyecto Mulligan.

## Limitaciones y advertencias

- Especialización extrema: la política solo resuelve la tarea `sim-square-narrow` en simulación y no es transferible a otras tareas ni a robots reales sin trabajo adicional.
- Los archivos `.pt` son pickles de PyTorch; cargarlos ejecuta código arbitrario. Deben cargarse únicamente en entornos de confianza y verificando el SHA-256 registrado en `release.json`.
- No hay información sobre sesgos, aunque al estar entrenada con datos de teleoperación humana pueden heredarse sesgos de las trayectorias de demostración.
- Riesgo de alucinación no aplicable en el sentido habitual, pero existe riesgo de acciones no válidas fuera de la distribución de estados de entrenamiento.
- No se documentan limitaciones de contexto ni de idioma, porque el modelo no procesa texto.
- Restricciones de licencia: licencia MIT, sin restricciones conocidas para uso comercial, aunque la licencia del código y de los datasets asociados debe verificarse por separado.
- No se publican requisitos de hardware ni métricas de latencia, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-mulligan-divl
- Actor base (IDQL): https://huggingface.co/mulligan/sim-square-narrow-r03-mulligan-idql
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Evaluaciones: https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-mulligan
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-mulligan-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-dagger-mulligan
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-mulligan-policy-rollouts
