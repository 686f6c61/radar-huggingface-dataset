# husnainbinmunawar/verireason-evidence-span-ood-experimental

## Resumen

VeriReason evidence-span and OOD candidate es un calibrador experimental de muy pequeño tamaño (540 parámetros) diseñado para operar sobre el modelo congelado VeriReason en tareas de inferencia de lenguaje natural (NLI) y selección de evidencias. Lo desarrolla el usuario husnainbinmunawar y se publica bajo licencia Apache 2.0. No es un modelo de lenguaje generativo: es un módulo auxiliar de tipo MLP sobre tokens que ajusta la selección de spans de evidencia y la política de umbral/residual del modelo base, sin modificar sus pesos.

El problema que aborda es la calibración de la evidencia extraída en NLI: dado un par premisa-hipótesis, el calibrador mejora la identificación de los tokens de la premisa que sustentan la inferencia. Se entrenó sobre 30.000 filas de entrenamiento de SNLI con objetivos léxicos reproducibles, seleccionó umbral y política residual sobre 6.000 filas de desarrollo y se evaluó sobre 6.000 filas de test y 1.174 filas out-of-distribution de FEVER, todas intactas hasta la evaluación final.

Es relevante como artefacto de investigación reproducible: documenta hashes SHA-256, verificación de recarga remota y una mejora medida en F1 de evidencia sobre SNLI (de 0,891 a 0,994), manteniendo exactamente las métricas de clasificación SNLI y las métricas OOD de FEVER. No obstante, el propio autor advierte que los objetivos de evidencia son heurísticas léxicas y que no se reclama calidad humana de spans, recuperación de frases ni factuality general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP sobre tokens (token MLP) que calibra un modelo base congelado VeriReason |
| Parametros totales | 540 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0.0 GB; libreria pytorch) |

## Arquitectura y entrenamiento

El calibrador es un MLP de 540 parámetros que opera a nivel de token sobre las representaciones del modelo VeriReason congelado. No se trata de un transformer completo ni de un modelo generativo, sino de una cabeza de calibración que produce una puntuación de soporte léxico por token y aplica una política de umbral y residual para decidir qué tokens constituyen evidencia.

El entrenamiento utilizó 30.000 filas del split de entrenamiento de SNLI con objetivos de evidencia basados en heurísticas de soporte léxico reproducibles. La selección de umbral y política residual se realizó sobre 6.000 filas del split de desarrollo de SNLI. Los 6.000 ejemplos de test de SNLI y las 1.174 filas OOD de FEVER no se tocaron hasta la evaluación final. El experimento se identifica como `verireason-evidence-span-ood-1796282916475772300` y el checkpoint tiene SHA-256 `144e421c56d0f1b8edb9656d00d4bd57c8ef630338987f332efeeec2d075f282`. Se reporta verificación fresca PASS y verificación de recarga remota y hash PASS.

## Capacidades

- Calibración de selección de spans de evidencia sobre un modelo NLI congelado (VeriReason).
- Mejora de precisión y recall de tokens de evidencia en SNLI respecto al modelo congelado.
- Evaluación out-of-distribution sobre metadatos de FEVER (título y claim) sin alterar las métricas del modelo base.
- No genera texto ni realiza razonamiento generativo de forma autónoma.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación en selección de evidencia para NLI: usar el calibrador sobre las salidas de VeriReason para estudiar cómo una política de umbral y residual afecta a la precisión y el recall de spans, con métricas reproducibles sobre SNLI test.
- Reproducción de experimentos: el artefacto incluye hashes y descripciones de fuentes reproducibles, lo que permite replicar la evaluación y verificar la integridad del checkpoint en un pipeline de CI.
- Auditoría de calibradores ligeros: servir como referencia de cómo un módulo de 540 parámetros puede modificar métricas de evidencia sin reentrenar el modelo base, útil en estudios de eficiencia paramétrica.
- Evaluación OOD controlada: emplear el conjunto FEVER (1.174 filas) para comprobar que las métricas de clasificación y OOD del modelo congelado se preservan exactamente tras aplicar la calibración.
- Docencia y formación: ejemplo didáctico de separación estricta entre train/dev/test, selección de umbral sobre dev y evaluación final sobre test intacto.
- Baseline para comparativas de calibración: punto de partida para comparar otras políticas de evidencia (por ejemplo, recuperación de frases o modelos de span supervisados) frente a una heurística léxica calibrada.

## Benchmarks y rendimiento

| Slice intacto | Congelado | Candidato |
|---|---:|---:|
| SNLI evidence token F1 | 0,891411 | 0,994455 |
| SNLI evidence precision | 0,896627 | 0,989157 |
| SNLI evidence recall | 0,886255 | 0,999810 |

Las métricas de clasificación de SNLI y las métricas OOD de FEVER (solo título y claim) se preservan exactamente según la model card. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el calibrador tiene 540 parámetros, aunque requiere el modelo base VeriReason congelado para operar.
- GPU recomendadas: no disponible; por el tamaño del calibrador, cualquier GPU consumer moderna es suficiente para el módulo, pero el modelo base condiciona el requisito real.
- Cabe en GPU consumer: sí para el calibrador; el modelo base no se especifica.
- Opciones de despliegue: no disponible (librería pytorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de calibración de evidencia con 540 parámetros sobre un modelo NLI congelado.

## Limitaciones y advertencias

- Los objetivos de evidencia son heurísticas de soporte léxico, no anotaciones humanas; el autor no reclama calidad humana de spans.
- No se reclama recuperación de frases ni factuality general.
- No se reclama abstención segura (safe abstention).
- Las métricas OOD de FEVER se basan en metadatos (identificadores y títulos de página), no en texto de frases con licencia.
- Los datasets de origen no se redistribuyen; solo se aportan hashes y descripciones reproducibles.
- El repositorio tiene 0.0 GB y 0 descargas, lo que sugiere un artefacto experimental de baja madurez y sin validación comunitaria.
- No hay información sobre sesgos, idiomas soportados ni comportamiento en producción fuera de los slices evaluados.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el modelo base VeriReason puede tener condiciones propias no documentadas aquí.

## Enlaces

- Hugging Face: https://huggingface.co/husnainbinmunawar/verireason-evidence-span-ood-experimental
