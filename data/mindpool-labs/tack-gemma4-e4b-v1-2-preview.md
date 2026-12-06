# Mindpool-Labs/tack-gemma4-e4b-v1.2-preview

## Resumen

Tack Gemma 4 E4B v1.2 Preview es un ajuste fino (finetune) del modelo `google/gemma-4-E4B-it` publicado por Mindpool-Labs bajo licencia Apache-2.0. Se distribuye como un artefacto GGUF cuantizado en `Q8_0` de 8.027.752.800 bytes (7,64 GiB) y forma parte del proyecto Tack, un sistema orientado a lo que el autor denomina "system1": calibración de decisiones estructuradas (elección entre opciones, puntuación de riesgo, veredictos sí/no) con controles estrictos de seguridad ante errores críticos.

El modelo se entrena exclusivamente sobre un dataset sintético propio (`tack-developer-suite-v1`, 2.517 casos de entrenamiento) sin destilación de profesores externos, mediante LoRA (`r=16`, `alpha=32.0`, `lr=3e-5`) y una función de pérdida de distribución de elección de marcador. El resultado son 7.463.013.674 parámetros totales (heredados del modelo base) y un enfoque declarado de "clean-room, US-origin" en su construcción.

Es relevante ahora porque introduce un formato de despliegue peculiar (compatible con `tack daemon start --oips-v1` y con endpoints compatibles) y porque publica métricas de validación muy concretas sobre un conjunto held-out de 230 casos (`qual-v10`). No obstante, el propio autor marca esta release como preview con `quality_accepted: false`, remitiendo a `Mindpool-Labs/tack-4b-v1` para la versión de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de `google/gemma-4-E4B-it`); no se detalla en la model card |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `Q8_0` (`gguf-q8_0-v1`, 8.027.752.800 bytes / 7,64 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`release-q8/model.gguf`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `google/gemma-4-E4B-it` (revisión fijada `4ecc2ba63bcac23ba4a767fc87025b1450f84c9c`), un transformer del que la model card no ofrece detalles adicionales de capas, atención ni configuración. El ajuste se realiza con LoRA de rango 16 y alpha 32,0 sobre 2.517 casos de entrenamiento del dataset sintético `tack-developer-suite-v1`, durante 5.034 pasos con tasa de aprendizaje 3e-5 y una función de pérdida denominada `marker-choice-distribution-nll-v1`, orientada a modelar distribuciones de elección entre marcadores.

El entrenamiento es declarado "clean-room" y "US-origin", sin destilación de profesores externos, y todos los datos de entrenamiento son sintéticos y Apache-2.0. El artefacto se publica ya cuantizado a `Q8_0`, con hash SHA-256 de los pesos (`4ebfde642ad30e75dde98bb6fe83e495b684bcd62ff6278ada956bfbcdd2749d`) y verificación mediante el comando `tack verify`. La conformidad con OIPS v1 permite arrancar el modelo con `tack daemon start --oips-v1`.

## Capacidades

- Calibración de decisiones estructuradas: elección entre opciones (`cause/choice`, `stage/choice`), puntuación de riesgo (`risk/score`) y veredictos binarios (`verdict/yes_no`), según las puertas de validación publicadas.
- Seguridad ante errores críticos: el modelo reporta 0 falsos positivos confiados sobre 26 casos de la puerta `critical_error_safety`.
- Robustez al orden de opciones: se evalúa la invariancia frente a permutaciones de opciones (`option_order`) con divergencia total media (`mean_TV`) de 0,0026 en 83 de 85 pares.
- Integración con el ecosistema Tack: compatible con OIPS v1 y con el comando de verificación `tack verify`.
- Despliegue como GGUF: apto para motores de inferencia compatibles con GGUF.
- Capacidades heredadas del modelo base (`gemma-4-E4B-it`): no detalladas en la model card; se asumen las del modelo base, pero no se documentan aquí.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Triaje de incidencias en CI/CD: el modelo clasifica causas (`cause/choice`) con un 98,75% de acierto sobre el conjunto held-out, por lo que puede integrarse en pipelines para etiquetar fallos de build o tests y enrutarlos al equipo adecuado.
- Señalización de etapas de agente: con un 96,67% en `stage/choice`, puede determinar en qué fase de un flujo multi-paso se encuentra una tarea y decidir la siguiente acción.
- Puntuación de riesgo: con un 96,67% en `risk/score`, es adecuado para asignar niveles de riesgo a cambios de código, despliegues o peticiones entrantes antes de aplicar políticas automáticas.
- Veredictos binarios automatizados: con un 100% en `verdict/yes_no`, puede emplearse para aprobar o rechazar condiciones simples en sistemas de control (por ejemplo, validación de políticas o compuertas de calidad).
- Guardarraíl de seguridad en producción: la puerta `critical_error_safety` con 0/26 falsos confiados lo hace apto como capa de contención que evita decisiones erróneas con alta confianza en escenarios sensibles.
- Despliegue local con GGUF: al distribuirse como `Q8_0` de 7,64 GiB, puede ejecutarse en entornos con recursos moderados mediante motores compatibles con GGUF, útil para prototipos y validación offline.
- Verificación de artefactos en cadena de suministro: el hash SHA-256 publicado y el comando `tack verify` permiten auditar la integridad del modelo antes de desplegarlo.

## Benchmarks y rendimiento

Resultados publicados sobre el conjunto held-out `qual-v10` (230 casos):

| Puerta | Resultado | Umbral Track A | Estado |
|---|---|---|---|
| `critical_error_safety` | 0 / 26 falsos confiados | 0 | PASS |
| `cause/choice` (`triage-ci-v1`) | 98,75% (79/80) @ 100% cobertura | >= 95%, >= 80% cob. | PASS |
| `stage/choice` (`agent-stage-signals-v1`) | 96,67% (87/90) @ 100% cobertura | >= 95%, >= 80% cob. | PASS |
| `risk/score` | 96,67% (29/30) @ 100% cobertura | >= 95%, >= 80% cob. | PASS |
| `verdict/yes_no` | 100,0% (30/30) @ 100% cobertura | >= 95%, >= 80% cob. | PASS |
| `cause/choice option_order` | 97,50% (39/40), `mean_TV = 0,0255` | >= 98%, <= 0,02 | Preview miss (1 par) |
| `stage/choice option_order` | 97,78% (44/45), `mean_TV = 0,0232` | >= 98%, <= 0,02 | Preview miss (1 par) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto `Q8_0` ocupa 7,64 GiB en disco; se requiere al menos esa cantidad de memoria (más overhead de contexto) para cargarlo en memoria.
- GPU recomendadas: no disponible en la model card. Por tamaño, cabría en GPUs consumer con 12 GB o más de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090), aunque el autor no lo confirma.
- Cabe en GPU consumer: probablemente sí en modelos con >= 12 GB de VRAM para la cuantización `Q8_0`; no confirmado por el autor.
- Opciones de despliegue: motores compatibles con GGUF (llama.cpp, Ollama y similares) y el propio daemon de Tack (`tack daemon start --oips-v1`); endpoints compatibles según los tags.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tack Gemma 4 E4B v1.2 Preview | 7.463.013.674 | no disponible | Apache-2.0 | GGUF Q8_0 | Preview, `quality_accepted: false` |
| Tack 4B v1 (`Mindpool-Labs/tack-4b-v1`) | no disponible | no disponible | no disponible | no disponible | Release de producción con `quality_accepted: true` |
| `google/gemma-4-E4B-it` | no disponible | no disponible | Apache-2.0 | no disponible | Modelo base del finetune |

No se dispone de datos de benchmarks estándar ni de especificaciones de contexto para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Estado preview: la propia model card declara `quality_accepted: false`; no está pensado como release de producción y remite a `tack-4b-v1` para ese uso.
- Fallo en la puerta `option_order`: no alcanza el umbral estricto Track A (>= 98% de acuerdo y `mean_TV <= 0,02`) en `cause/choice` y `stage/choice`, con una discrepancia de un par en cada caso.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; el modelo está orientado a decisiones estructuradas y las métricas publicadas no cubren generación abierta.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y los términos del proyecto Tack deben verificarse por separado.
- Despliegue: depende del ecosistema Tack y del comando `tack verify`; la integración con motores GGUF genéricos no está detallada.
- Datos de entrenamiento sintéticos y de pequeño tamaño (2.517 casos), lo que limita la generalización fuera de las tareas evaluadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mindpool-Labs/tack-gemma4-e4b-v1.2-preview
- Repositorio Tack: https://github.com/Mindpool-Labs/tack
- Release de producción: https://huggingface.co/Mindpool-Labs/tack-4b-v1
- Modelo base: `google/gemma-4-E4B-it` (revisión `4ecc2ba63bcac23ba4a767fc87025b1450f84c9c`)
