# mulligan/sim-square-broad-r01-mining-no-cf-divl

## Resumen

`sim-square-broad-r01-mining-no-cf-divl` es un agente de control basado en estado para la tarea de simulacion `sim-square-broad`, desarrollado por el usuario `mulligan` dentro del proyecto Mulligan. No es un modelo de lenguaje: es un checkpoint de politica para robotica (pipeline `robotics`) que combina un actor de difusion congelado, heredado del modelo `sim-square-broad-r01-mulligan-no-cf-idql`, con un critico distribucional DIVL entrenado en esta ronda.

El repositorio contiene cinco checkpoints, uno por semilla (semillas 1 a 5), entrenados hasta el paso 250001, junto con `stats.json` y ficheros `policy.pt` en formato pickle de PyTorch. El modelo se entrena con datos de teleoperacion, rollouts de politica y datos DAgger generados en el simulador, y se evalua sobre una rejilla de estados iniciales retenida con 32 episodios por semilla.

Su relevancia es acotada: se trata de un artefacto de investigacion reproducible (configuraciones de ejecucion publicadas, hashes SHA-256 en `release.json`, licencia MIT) orientado a comparar variantes de algoritmos de aprendizaje por refuerzo offline en el banco de pruebas Mulligan, no a un despliegue generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente de control basado en estado: actor de difusion congelado (heredado de `sim-square-broad-r01-mulligan-no-cf-idql`) mas critico distribucional DIVL |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; agente de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en `policy.pt`, pickle de PyTorch) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | `policy.pt` (pickle de PyTorch) y `stats.json`; tamano del repo 1,4 GB |
| Tarea | `sim-square-broad` |
| Ronda del modelo | R1 |
| Brazo | `mulligan-no-cf` |
| Celda de campana | `square_broad_r1_mulligan_no_cf_human_only` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 250001 |

## Arquitectura y entrenamiento

El agente es un sistema de dos componentes: un actor de difusion congelado, que proviene del checkpoint `sim-square-broad-r01-mulligan-no-cf-idql`, y un critico distribucional DIVL que se entrena en esta ronda. La model card indica explicitamente que el actor esta congelado, de modo que el entrenamiento de esta variante se concentra en el critico y en la politica derivada, no en la red generadora de acciones.

Los datos de entrenamiento proceden de tres conjuntos publicados en la organizacion `mulligan`: `sim-square-broad-c00-teleop-sobol` (teleoperacion), `sim-square-broad-c01-dagger-mulligan-no-cf` (datos DAgger) y `sim-square-broad-c01-sobol-policy-rollouts` (rollouts de politica). La celda de campana se denomina `human_only`, lo que sugiere que la composicion de datos se restringe a fuentes humanas o de teleoperacion, aunque la model card no detalla la mezcla exacta ni el numero de transiciones. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; el entrenamiento se ejecuta hasta el paso 250001 con configuraciones de ejecucion publicadas en el repositorio de codigo de Mulligan, que permiten reproducir cada checkpoint.

## Capacidades

- Control de politica en el entorno simulado `sim-square-broad` a partir de observaciones de estado.
- Generacion de acciones mediante un actor de difusion congelado.
- Estimacion de valor distribucional mediante el critico DIVL.
- Entrenamiento offline y DAgger con datos de teleoperacion y rollouts de politica.
- Evaluacion reproducible sobre una rejilla de estados iniciales retenida (32 episodios por semilla).
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision, audio ni capacidades multilingues.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en el sentido de agentes de lenguaje.

## Casos de uso

- Evaluacion comparativa de algoritmos de RL offline: el checkpoint sirve para medir el efecto de sustituir el critico por una variante DIVL manteniendo el actor congelado, gracias a las cinco semillas y a la rejilla de evaluacion comun.
- Reproduccion de experimentos: las configuraciones de ejecucion publicadas y los hashes SHA-256 de `release.json` permiten reconstruir el entrenamiento y verificar la integridad de los artefactos en un entorno de investigacion.
- Estudio de sensibilidad a la semilla: los cinco checkpoints (semillas 1 a 5) permiten analizar la varianza entre ejecuciones sobre la misma tarea `sim-square-broad`.
- Generacion de datos de politica: los rollouts del agente pueden alimentar conjuntos como `sim-square-broad-c01-sobol-policy-rollouts` para iteraciones posteriores de DAgger.
- Linea base en el banco de pruebas Mulligan: el modelo actua como referencia del brazo `mulligan-no-cf` en la celda `square_broad_r1_mulligan_no_cf_human_only` frente a otras variantes de la campana.
- Analisis de curvas de aprendizaje: el paso de entrenamiento 250001 y las evaluaciones por semilla permiten estudiar la evolucion del rendimiento del critico DIVL con actor congelado.

## Benchmarks y rendimiento

Evaluacion sobre la rejilla de estados iniciales retenida del conjunto `sim-square-broad-r00-r03-eval`, con N = 32 episodios por semilla:

| Semilla | N | Exitos |
|---|---|---|
| seed-1 | 32 | 21201/30000 |
| seed-2 | 32 | 21354/30000 |
| seed-3 | 32 | 19975/30000 |
| seed-4 | 32 | 20804/30000 |
| seed-5 | 32 | 21251/30000 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no aplican a un agente de control.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,4 GB e incluye cinco checkpoints; el tamano de un unico checkpoint no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga de `policy.pt` con PyTorch en un entorno de confianza; no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI) porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sim-square-broad-r01-mining-no-cf-divl` (este) | no disponible | no aplica | 19975-21354/30000 por semilla en `sim-square-broad-r00-r03-eval` | MIT | Hugging Face |
| `sim-square-broad-r01-mulligan-no-cf-idql` | no disponible | no aplica | no disponible en la informacion proporcionada | no disponible | Hugging Face (origen del actor congelado) |
| Otras variantes de la campana Mulligan | no disponible | no aplica | no disponible | no disponible | organizacion `mulligan` en Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Los ficheros `.pt` son pickles de PyTorch: deben cargarse unicamente en entornos de confianza, tal como advierte la model card.
- El actor esta congelado y proviene de otro checkpoint; el rendimiento del agente depende de la calidad de ese actor heredado.
- El ambito es una unica tarea simulada (`sim-square-broad`); no hay evidencia de transferencia a otros entornos ni a robotica real.
- La evaluacion se limita a 32 episodios por semilla sobre una rejilla de estados iniciales retenida; la varianza entre semillas es apreciable (de 19975 a 21354 exitos sobre 30000).
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque no aplican a un agente de control; tampoco se detallan restricciones de uso comercial mas alla de la licencia MIT.
- La model card no especifica el numero de parametros, la composicion exacta del dataset ni los hiperparametros de entrenamiento; estos datos solo estan disponibles en el repositorio de codigo de Mulligan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-mining-no-cf-divl
- Actor congelado de origen: https://huggingface.co/mulligan/sim-square-broad-r01-mulligan-no-cf-idql
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset DAgger: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-mulligan-no-cf
- Dataset de rollouts de politica: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Organizacion Mulligan en Hugging Face: https://huggingface.co/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page

Nota: los resultados de busqueda web devueltos corresponden a terminos homonimos sin relacion con el modelo (Mulligan en juegos de cartas, golf, television y terapia manual), por lo que no se incluyen como enlaces relevantes.
