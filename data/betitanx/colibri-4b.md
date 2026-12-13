# betitanx/Colibri-4B

## Resumen

Colibri-4B es un adaptador LoRA sobre el modelo base Qwen3.5-4B, desarrollado por Artinos en el marco de la competición White Circle Halo. No es un modelo generativo de propósito general: es un modelo de decisión que puntúa opciones frente a un estado e instrucción proporcionados. El adaptador LoRA y una cabeza de decisión entrenada (Clef head) puntúan conjuntamente las opciones candidatas. Su mayor ganancia medida frente a Nadia 1.5 Large se produjo en casos emparejados donde un cambio en la evidencia cambiaba la elección correcta.

El modelo está pensado para tareas de selección y clasificación estructurada: recibir un estado (por ejemplo, una etiqueta observada) y una instrucción con criterios, y devolver la opción seleccionada junto con probabilidades. Soporta inglés y portugués brasileño. El backbone Qwen3.5-4B permanece congelado durante el entrenamiento; solo se entrenan el adaptador y la cabeza de decisión.

La relevancia actual radica en su enfoque especializado: en lugar de competir en generación abierta, se evalúa en benchmarks de decisión con pares de evidencia cambiante, donde muestra una ventaja sustancial frente a alternativas. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque el adaptador y la cabeza los distribuye Artinos bajo la misma licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B congelado) + adaptador LoRA + cabeza de decisión Clef con término bilineal estado–opción |
| Parámetros totales | no disponible (el backbone Qwen3.5-4B tiene 4B; el adaptador y la cabeza añaden parámetros no cuantificados en la información) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en), portugués brasileño (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, joint_head.safetensors); backbone Qwen en qwen-base/ |

## Arquitectura y entrenamiento

La arquitectura parte de un backbone Qwen3.5-4B congelado, sobre el que se aplica LoRA+ y una cabeza de decisión Clef con un término bilineal que relaciona el estado con cada opción. La inferencia combina el adaptador y la cabeza para producir puntuaciones y probabilidades sobre las opciones candidatas. El runner público (decide.py) devuelve, para un campo de tipo choice, la clave seleccionada y las probabilidades de cada opción; para un campo noul (o boolean), devuelve la probabilidad de verdadero.

El linaje seleccionado procesó 514.173.719 tokens de entrada nativos. En el último experimento, dos copias vieron 3.072 decisiones en inglés y portugués brasileño cada una durante 48 actualizaciones. El contrabalanceo de la redacción de la evidencia produjo 134 pares de desarrollo correctos de 192, frente a 120 del control léxico y 42 del padre compartido. El corpus inicial contenía 888.200 decisiones, con fuentes como Procedural Pile, PRESTO, HH-RLHF, WANLI, VitaminC, Taskmaster, MultiEURLEX y DROP. El proyecto registra revisiones de fuente, créditos de creadores y términos de licencia por subconjunto.

## Capacidades

- Puntuación de opciones frente a un estado e instrucción: devuelve la opción seleccionada y probabilidades por opción.
- Decisión binaria: campo noul/boolean que devuelve la probabilidad de verdadero.
- Razonamiento sobre reglas: aplica instrucciones condicionales del tipo "si la etiqueta no es X, asigna F; en caso contrario, M".
- Manejo de evidencia cambiante: diseñado y evaluado específicamente en pares donde un cambio en la evidencia altera la elección correcta.
- Multilingüe limitado: inglés y portugués brasileño.
- No se documentan capacidades de generación abierta, código, matemáticas, visión, tool calling ni agentes multi-paso en la información disponible.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Clasificación con reglas de negocio: recibir un estado (por ejemplo, una etiqueta observada) y una instrucción con criterios para devolver la categoría asignada, útil en pipelines de enrutamiento y triaje.
- Verificación de decisiones condicionales: comprobar si una decisión cumple una regla dada, devolviendo probabilidad de verdadero mediante el campo noul.
- Evaluación de opciones en encuestas y anotación: puntuar opciones candidatas frente a un contexto, con probabilidades para calibrar umbrales de confianza.
- Sistemas de decisión en portugués brasileño e inglés: atención al cliente o back-office donde se elige entre opciones predefinidas según el estado del caso.
- Investigación en modelos de decisión: banco de pruebas para estudiar robustez ante cambios de evidencia, con pares contrabalanceados.
- Control de calidad de anotaciones: detectar discrepancias entre la evidencia y la opción elegida en conjuntos etiquetados.
- Selección entre alternativas en formularios estructurados: dado un estado y criterios, devolver la clave de la opción válida con su probabilidad.

## Benchmarks y rendimiento

| Medición | Colibri-4B | Nadia 1.5 Large |
|---|---:|---:|
| Pares con evidencia cambiante, inglés | 68/96 | 4/96 |
| Pares con evidencia cambiante, portugués brasileño | 72/96 | 26/96 |
| Ambas variantes correctas, agrupado | 140/192 | 30/192 |
| 15 benchmarks históricos, media equiponderada | 75,22% | 73,94% |
| Campos correctos con peso equitativo por campo | 986/1.237 | 993/1.237 |

En los 15 benchmarks históricos, Colibri-4B promedió 75,22% de exactitud macro frente al 60,09% del Qwen3.5-4B original. La interfaz base produjo cero decisiones válidas en BANKING77; sobre las otras 14 tareas la comparación fue 74,12% frente a 64,38% (+9,74 puntos porcentuales). La prueba de transferencia cubre 48 escenarios retenidos con presentaciones repetidas; el remuestreo por escenario dio un intervalo del 95% de +44,27 a +69,79 puntos porcentuales para la ventaja en pares. Colibri acertó 0/32 pares de desempate alfabético. En los benchmarks históricos cada modelo ganó siete, con un empate; el intervalo del 95% para la diferencia macro fue de −1,82 a +4,29 puntos. Los pesos publicados obtuvieron 43,40 en Decision Index Public Text 0.3 (140.178 peticiones, 4.954 no soportadas).

## Requisitos de hardware

- El repositorio completo ocupa 9,5 GB e incluye el backbone Qwen3.5-4B fijado en qwen-base/.
- VRAM estimada para inferencia: no disponible de forma explícita; el runner soporta --device cuda y --device cpu (prueba de humo en CPU).
- GPU recomendadas: no especificadas en la información; por el tamaño del backbone (4B), cabe previsiblemente en GPU de consumo con suficiente VRAM, pero no se confirma.
- Despliegue: el runner oficial es decide.py con requirements.txt; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Las mediciones de resultados se realizaron en Apple M4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Colibri-4B | 4B (backbone) + adaptador | no disponible | Modelo de decisión (LoRA + cabeza Clef) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B | 4B | no disponible | Generativo de propósito general | Apache 2.0 | Hugging Face |
| Nadia 1.5 Large | no disponible | no disponible | Modelo de decisión | no disponible | no disponible |
| Colibri-2B | 2B (backbone) | no disponible | Modelo de decisión (variante pequeña) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo generativo: solo produce selecciones y probabilidades sobre opciones suministradas; no genera texto libre.
- Sesgos: no documentados, pero el corpus incluye fuentes diversas (HH-RLHF, WANLI, MultiEURLEX, etc.) cuyas licencias y sesgos se registran por subconjunto.
- Riesgo de alucinación: limitado al formato de decisión, pero las probabilidades deben calibrarse con ejemplos etiquetados de la tarea e idioma objetivo.
- Idiomas: solo inglés y portugués brasileño; no se garantiza comportamiento en otros idiomas.
- Desempate alfabético: 0/32 pares correctos, lo que indica un fallo sistemático en ese tipo de caso.
- Los 15 benchmarks históricos se usaron durante el desarrollo, por lo que pueden estar contaminados; la prueba de transferencia es la medida más limpia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las licencias de los subconjuntos de datos y las notas de terceros (THIRD_PARTY_NOTICES.md).
- En producción, calibrar umbrales de confianza y validar en el idioma y dominio concretos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/betitanx/Colibri-4B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Modelo compañero Colibri-2B: https://huggingface.co/betitanx/Colibri-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/betitanx/colibri-decision-training
- Resultados del Decision Index: https://huggingface.co/datasets/artinos/colibri-decision-index-results
- Writeup público (Space): https://huggingface.co/spaces/betitanx/colibri-decision-models
- Registros de medición (GitHub): https://github.com/betitanx/halo/blob/14a061bdc3c8f38393825895c2a66942575a990b/competition/colibri/artifacts/selected-checkpoints.json
- Curación y atribución (GitHub): https://github.com/betitanx/halo/blob/14a061bdc3c8f38393825895c2a66942575a990b/competition/colibri/curation/README.md
