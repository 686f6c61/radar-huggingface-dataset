# amyrmahdy/decima-small

## Resumen

Decima-small es un modelo de decisión de tipo "System One" desarrollado por A. M. Madani (@amyrmahdy). A diferencia de los modelos generativos, no produce texto: recibe una situación, una pregunta y un conjunto de opciones, y devuelve decisiones tipadas (elección única, sí/no, puntuación ordenada, ranking) con probabilidades calibradas. Está construido sobre `intfloat/multilingual-e5-small` y cuenta con 122 millones de parámetros.

El modelo se posiciona como una alternativa abierta (Apache-2.0) a soluciones propietarias como TypeSafe's Jev, con la ventaja de ejecutarse en una sola CPU o íntegramente en el navegador. La versión 1.1, publicada el 1 de octubre de 2026, incorpora entrenamiento adicional sobre 45.729 decisiones etiquetadas por profesor en el formato de pregunta de Jev y alcanza 0,616 en el benchmark comunitario classifier-benchmark (49 tareas), superando a Laya (421M, 0,583) con menos de un tercio de su tamaño.

Su relevancia actual radica en tres factores: latencia muy baja (~20 ms por decisión en un núcleo x86 con 4 opciones), estabilidad frente al reordenamiento de opciones (0 % de cambios de respuesta, frente al 10-27 % de modelos comparables) y calibración de probabilidades ya de serie (ECE de 0,058-0,064 frente a 0,117-0,370 de las alternativas). Todo ello con soporte para 20 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivada de multilingual-e5-small), modelo de decisión tipo System One |
| Parametros totales | 122M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (ONNX); pesos safetensors disponibles |
| Idiomas soportados | en, fa, ar, ru, de, fr, es, pt, tr, hi, ta, zh, ja, ko, sw, ur, vi, th, el, bg (20 idiomas) |
| Licencia | Apache-2.0 (con caveat: datos de entrenamiento incluyen conjuntos no comerciales) |
| Formato de pesos | ONNX (int8), safetensors |

## Arquitectura y entrenamiento

Decima-small parte de `intfloat/multilingual-e5-small`, un encoder transformer multilingüe de 122M parámetros, y lo adapta a una tarea de clasificación zero-shot con salida de probabilidades sobre opciones tipadas. No genera texto: reformula la decisión como una clasificación sobre descripciones de opciones, lo que permite devolver distribuciones de probabilidad calibradas.

El entrenamiento de la versión 1.1 añade 45.729 decisiones etiquetadas por profesor en el formato de pregunta de Jev (elección con descripciones de opciones, afirmaciones verdadero/falso y niveles descritos). El modelo se entrenó sobre los splits de train de MASSIVE (51 locales) y XNLI/MNLI, lo que implica que parte de los resultados reportados son en distribución y no estrictamente zero-shot. La calibración se mantiene "tal como se distribuye" (as shipped), sin necesidad de post-procesado, y la estabilidad frente al orden de opciones se logra mediante el diseño del pipeline de decisión.

## Capacidades

- Clasificación zero-shot: asigna probabilidades a un conjunto de opciones dadas una situación y una pregunta.
- Decisiones tipadas: elección única, sí/no, puntuación ordenada y ranking.
- Calibración de probabilidades de serie (ECE bajo sin reajuste).
- Estabilidad frente al orden de opciones: la respuesta no cambia al reordenarlas.
- Multilingüe: evaluado en 20 idiomas, con 0,857 en MASSIVE intent sobre 13 idiomas no ingleses.
- Ejecución en CPU y en navegador (ONNX int8).
- Compatibilidad con la API System One de TypeSafe mediante `python -m decima.serve` y el SDK oficial `typesafe-sdk`.
- No soporta generación de texto, tool calling ni razonamiento multi-paso generativo.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar una consulta entrante en categorías (facturación, soporte técnico, ventas, seguridad de cuenta) con probabilidades calibradas, como muestra el ejemplo de la model card donde una alerta de inicio de sesión desde otro país se asigna a "account security" con 0,964.
- Moderación y guardas de agentes: usar el modelo como compuerta de decisión (permitir/bloquear) en pipelines de agentes, con la ventaja de latencia de ~20 ms y ejecución en CPU.
- Clasificación de intenciones en asistentes conversacionales: identificar la intención del usuario entre un conjunto predefinido en 20 idiomas, adecuado para despliegues multilingües sin GPU.
- Etiquetado automático de datos: clasificar grandes volúmenes de textos con un modelo de 122M en CPU, reduciendo coste frente a alternativas de mayor tamaño.
- Filtrado previo en pipelines RAG: decidir si una consulta requiere recuperación de documentos o puede responderse directamente, aprovechando la calibración para umbrales fiables.
- Evaluación de afirmaciones verdadero/falso: verificar aserciones en flujos de control de calidad de contenido.
- Despliegue en el navegador: aplicaciones web con clasificación local sin subir datos al servidor, gracias al formato ONNX int8.

## Benchmarks y rendimiento

| Metrica | Decima-small | Kev-0.5B | Kev-0.8B | Laya | Laya-multilingual |
|---|---:|---:|---:|---:|---:|
| Parametros totales | 122M | 494M | 753M | 421M | 322M |
| Protocolo MASSIVE + XNLI de Laya (29 suites, 19 idiomas) | 0,761 | 0,527 | — | 0,445 | 0,607 |
| Protocolo publicado de Kev (8 suites) | 0,762 | 0,779 | 0,794 | 0,681 | 0,580 |
| Decima bench (12 suites, EN/FA/AR/RU) | 0,786 | — | 0,661 | 0,439 | 0,554 |
| classifier-benchmark v2 (49 tareas) | 0,616 | — | — | 0,583 | — |
| Cambios de respuesta al reordenar opciones | 0,0 % | 21,9 % | 10,3 % | 27,2 % | 21,4 % |

Errores de calibración (ECE de 15 bins, menor es mejor): Decima 0,064 frente a Kev-0.5B 0,117 (39 suites); 0,060 frente a Kev-0.8B 0,158 (21 suites); 0,058 frente a Laya 0,370 (50 suites); 0,058 frente a Laya-multilingual 0,251 (50 suites).

Advertencia: Decima fue entrenado sobre los splits de train de varios de estos conjuntos, por lo que algunas filas son en distribución. Los números de la competencia se reprodujeron localmente con el mismo harness.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo int8 ONNX corre en CPU.
- GPU recomendadas: no necesarias; puede ejecutarse en cualquier GPU compatible con ONNX Runtime si se desea.
- Consumer GPU: irrelevante, ya que el objetivo es CPU; cabe en cualquier equipo.
- Despliegue: ONNX Runtime, paquete `decima-ai` (PyPI), servidor `python -m decima.serve`, navegador vía ONNX int8, SDK `typesafe-sdk`.
- Latencia: ~20 ms por decisión en un núcleo x86 con 4 opciones e input corto.
- Throughput: no disponible de forma agregada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | classifier-benchmark | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Decima-small | 122M | No disponible | 0,616 | Apache-2.0 | Hugging Face, PyPI |
| Laya | 421M | No disponible | 0,583 | No disponible | No disponible |
| Kev-0.5B | 494M | No disponible | No disponible | No disponible | No disponible |
| Kev-0.8B | 753M | No disponible | No disponible | No disponible | No disponible |

Decima-small ofrece el mejor resultado en classifier-benchmark con el menor número de parámetros, además de estabilidad total frente al orden de opciones y la menor tasa de error de calibración entre los comparados.

## Limitaciones y advertencias

- El entrenamiento incluye conjuntos no comerciales (ANLI, XNLI), lo que condiciona el uso comercial; para ello existe `decima-base-clean`.
- Parte de los benchmarks reportados son en distribución (entrenado sobre splits de train de MASSIVE y XNLI/MNLI), por lo que las cifras no son estrictamente zero-shot.
- No genera texto ni soporta tool calling generativo; es exclusivamente un modelo de decisión.
- Longitud de contexto no documentada; no apto para entradas largas sin verificación.
- El paquete `decima-ai` instala dependencias de entrenamiento (torch, sentence-transformers, datasets) aunque el runtime no las use; hay un paquete solo-runtime en planificación.
- Riesgo de alucinación no aplica en el sentido generativo, pero las probabilidades pueden ser engañosas fuera de la distribución de entrenamiento.
- Sesgos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amyrmahdy/decima-small
- Repositorio GitHub: https://github.com/amyrmahdy/decima
- Documentación de evaluación: https://github.com/amyrmahdy/decima/blob/main/docs/EVAL.md
- Playground en el navegador: https://huggingface.co/spaces/amyrmahdy/decima-playground
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Variante limpia: https://huggingface.co/amyrmahdy/decima-base-clean
- Guardas: https://huggingface.co/amyrmahdy/decima-guard
- Agentes: https://huggingface.co/amyrmahdy/decima-agent
- Perfil del autor: https://github.com/amyrmahdy · https://amyrmahdy.github.io
- Benchmark comunitario: https://github.com/jabr/classifier-benchmark
