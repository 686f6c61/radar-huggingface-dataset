# alrobles/sciev

## Resumen

Sciev es una familia de cabezas de decisión tipadas ("decision heads") construidas sobre un backbone de difusión enmascarada congelado, LLaDA-8B-Instruct. El modelo no genera texto: recibe un `state` no estructurado junto con preguntas tipadas (`choice`, `noul`, `score`) y devuelve decisiones estructuradas con probabilidades en un único forward pass por decisión, sin necesidad de parsear la salida. Lo desarrolla alrobles y se distribuye con licencia Apache-2.0.

El proyecto se enmarca en lo que el autor denomina "system-one scientific decision models": modelos de decisión rápidos y calibrados para tareas científicas, en contraposición a pipelines de generación de texto con razonamiento extendido. La relevancia actual reside en la separación explícita entre el backbone (LLaDA-8B, con su propia licencia) y las cabezas ligeras (16,8M a 67,2M de parámetros), lo que permite actualizar el comportamiento de decisión sin reentrenar el modelo base.

La versión v0.3.0 introduce cabezas "anti-leakage" (`alp25_*`) entrenadas sobre una mezcla de corrupción de evidencia con ρ=0,25, diseñadas para que la evidencia corrupta se mapee a la clase de rechazo en lugar de a un acuerdo con la opción. El repositorio ocupa 1,0 GB e incluye pesos en formato PyTorch (`.pt`) y un ledger de evidencia (`evidence.json`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de decisión (AttnPoolHead y MLP) sobre backbone LLaDA-8B-Instruct de difusión enmascarada congelado |
| Parametros totales | Backbone LLaDA-8B (8B, descargado aparte) + cabezas: 67,2M (`fr_choice`), 16,8M (`alp25_noul`), 16,8M (`alp25_score`), 16,8M (`fr_noul`), 16,8M (`fr_score`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (código y pesos de las cabezas); el backbone y los datasets conservan sus propias licencias |
| Formato de pesos | PyTorch (`.pt`), más `evidence.json` como ledger |

## Arquitectura y entrenamiento

El sistema combina un backbone de difusión enmascarada (LLaDA-8B-Instruct) que permanece congelado con cabezas de decisión específicas por tipo de tarea. La cabeza `choice` es un AttnPoolHead de 67,2M de parámetros; las cabezas `noul` y `score` son MLP de 16,8M, y la de `score` incorpora una pérdida auxiliar ordinal. La extracción de representaciones usa un modo `spanpool` sobre las capas -1, -9, -17 y -25 con orden canónico, y las temperaturas de calibración se ajustan sobre datos de desarrollo reservados.

El entrenamiento de las cabezas `alp25_*` (v0.3.0) parte de la receta v0.2 pero se reentrena sobre una mezcla de corrupción de evidencia con ρ=0,25, de modo que la evidencia corrupta se dirige a la clase de rechazo en lugar de producir un acuerdo con la opción. La cabeza `fr_choice.pt` es byte-idéntica a los activos de v0.2.x y se conserva junto con `fr_noul.pt` y `fr_score.pt` por trazabilidad. Existe además una rama experimental `da_*` que empareja la misma receta con un adaptador LoRA de archivo, cuyos resultados son observaciones dependientes de tarea y no una estimación causal de DAPT.

## Capacidades

- Decisión tipada estructurada: clasificación de opción (`choice`), rechazo/abstención (`noul`) y puntuación ordinal (`score`) con probabilidades calibradas.
- Inferencia en un único forward pass por decisión, sin generación de texto ni parseo de salida.
- Procesamiento de estados no estructurados (texto libre) junto con preguntas tipadas.
- Detección de evidencia insuficiente o corrupta mediante la clase de rechazo (cabezas `alp25`).
- Calibración ajustable por distribución mediante temperaturas ajustadas en dev.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (fuera del alcance declarado).

## Casos de uso

- Triaje de evidencia científica: dado un abstract o pasaje y una afirmación, la cabeza `noul` decide si la evidencia respalda, refuta o es insuficiente, con rechazo explícito ante evidencia vacía o barajada (acuerdo con la referencia de 0,667 en `noul` bajo evidencia vacía, valor de la prior de rechazo).
- Verificación de afirmaciones en pipelines de curación: la cabeza `score` asigna puntuaciones ordinales calibradas a pares evidencia-afirmación, útil para priorizar revisiones humanas por nivel de confianza.
- Enrutado de preguntas de opción múltiple en entornos científicos: la cabeza `choice` selecciona opción en un solo forward pass, adecuada para evaluaciones tipo GPQA donde no se requiere texto explicativo.
- Control de calidad de datasets: detectar elementos con evidencia ausente o corrupta antes de incluirlos en entrenamiento, usando la tasa de rechazo como señal.
- Abstención en sistemas de decisión sensibles: integrar la clase de rechazo como mecanismo de seguridad para que el sistema no emita una decisión cuando la evidencia no la sostiene.
- Evaluación comparativa de backbones: al mantener el backbone congelado y variar solo las cabezas, permite medir el efecto de cambios en la representación sobre la calidad de decisión con coste de entrenamiento reducido.

## Benchmarks y rendimiento

Resultados publicados en la model card para v0.3.0 (`alp25`) frente a v0.2 (`fr`), semilla 7331:

| Evaluacion | Tipo | v0.3 `alp25` | v0.2 `fr` |
|---|---|---:|---:|
| Batería científica elite (limpia), n=1200/1218 | noul / score | 0,907 / 0,911 | 0,931 / 0,896 |
| Acuerdo con evidencia vacía | noul / score | 0,667 / 0,336 (prior) | 0,810 / 0,575 |
| Acuerdo con evidencia barajada | noul / score | 0,667 / 0,336 (prior) | 0,669 / 0,385 |
| SciFact dev (codificación canónica), n=332 | noul | 0,702 | 0,464 |
| SciFact dev, n=304 | score | 0,757 | 0,757 |

Estudio emparejado v0.2 (`systemone-v2`, 3 semillas de cabeza):

| Evaluacion | fr (v0.2) | da (experimental) |
|---|---:|---:|
| Batería científica choice, n=448 | 0,970 ± 0,017 | 0,961 ± 0,011 |
| Batería científica noul, n=1200 | 0,925 ± 0,006 | 0,913 ± 0,007 |
| Batería científica score, n=1218 | 0,859 ± 0,075 | 0,779 ± 0,109 |
| GPQA main, n=441 | 0,295 ± 0,014 | 0,288 ± 0,018 |
| SciFact noul, n=332 | 0,483 ± 0,023 | 0,709 ± 0,020 |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende del backbone LLaDA-8B-Instruct, que debe cargarse además de las cabezas (16,8M a 67,2M de parámetros, despreciables frente al backbone).
- GPU recomendadas: no disponible; los ejemplos de la model card usan `--device cuda`.
- Encaje en GPU de consumo: no confirmado; un backbone de 8B en precisión reducida requiere típicamente GPUs de gama alta, pero no se aportan cifras.
- Opciones de despliegue: el paquete `sciev` (`pip install sciev`) con el módulo `sciev.eval`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card destaca un único forward pass por decisión como ventaja de latencia frente a generación de texto, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sciev (este modelo) | Backbone 8B + cabezas 16,8M-67,2M | No disponible | Decisiones tipadas sobre difusión enmascarada | Apache-2.0 (cabezas) | Hugging Face, PyPI |
| LLaDA-8B-Instruct | 8B | No disponible | Generación de texto por difusión enmascarada | Propia del backbone | Hugging Face (GSAI-ML) |
| Modelos de clasificación/verificación científica | No disponible | No disponible | Clasificación o scoring | No disponible | No disponible |

No se dispone de comparativas publicadas frente a alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La batería interna usa distractores construidos y etiquetas de score sintéticas; una precisión alta no mide corrección científica general.
- Con el pasaje eliminado, la cabeza `choice` sigue coincidiendo con la referencia en el 87,5% de los ítems: existe un atajo de fuga documentado que las cabezas `alp25` solo han eliminado para `noul`/`score`.
- Las cabezas `da_*` son experimentales y dependientes de tarea; no constituyen una estimación causal de DAPT.
- Las evaluaciones externas informaron la selección de candidatos, por lo que son estimaciones exploratorias y no un test final intacto.
- Las temperaturas de calibración deben ajustarse sobre datos de desarrollo de la distribución del usuario; la confianza no garantiza corrección.
- El backbone y los datasets de origen conservan sus propias licencias, que pueden imponer restricciones adicionales al uso comercial.
- No hay información sobre sesgos, cobertura idiomática ni longitud de contexto soportada.

## Enlaces

- Hugging Face: https://huggingface.co/alrobles/sciev
- Repositorio de código: https://github.com/alrobles/sciev
- Sitio del proyecto: https://sciev.org
- Manuscrito: https://sciev.org/static/sciev-paper.pdf?v=030
- Release v0.3.0: https://github.com/alrobles/sciev/releases/tag/v0.3.0
- Backbone: https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct
