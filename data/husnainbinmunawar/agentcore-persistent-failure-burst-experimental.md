# husnainbinmunawar/agentcore-persistent-failure-burst-experimental

## Resumen

AgentCore persistent-failure burst experimental es un checkpoint de investigación publicado por el usuario independiente husnainbinmunawar dentro del ecosistema AgentCore. No es un modelo de lenguaje generativo al uso, sino una política con estado (stateful policy) entrenada para la evaluación y el estudio de fallos persistentes en agentes: parte de una política insignia congelada y se ajusta sobre ráfagas de fallo de dos estados y transiciones de recuperación posteriores, usando secuencias estado/acción/recuperación/coste derivadas de AgentLens-Bench.

El problema que aborda es la robustez de agentes ante fallos que se prolongan en el tiempo y su capacidad de recuperación tras esos episodios. El checkpoint se evalúa con métricas de precisión de acción limpia, macro-F1, precisión de recuperación, MAE de coste y seguridad media en posición persistente, además de 13 compuertas estrictas de validación que, según la model card, supera en su totalidad.

Es relevante ahora por su enfoque metodológico: separa entrenamiento y validación por tareas (task-disjoint), documenta resultados negativos y límites de protocolo en un Research Lab público, y se publica explícitamente como candidato de investigación, no como certificación de seguridad. El repositorio es de 0.0 GB y tiene 5 descargas, lo que sugiere que los pesos publicados son de tamaño reducido o que el artefacto principal son los ficheros de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política con estado, stateful policy; librería pytorch) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (repositorio pytorch; tamano 0.0 GB) |

## Arquitectura y entrenamiento

La model card describe el proceso como un ajuste sobre una política insignia congelada (frozen flagship policy), entrenada con ráfagas de fallo persistente de dos estados y transiciones de recuperación posteriores a la ráfaga. Los datos de entrenamiento son secuencias reales de estado, acción, recuperación y coste derivadas de AgentLens-Bench. El experimento se identifica como `agentcore-persistent-failure-burst-1796266302`, con 1424 trayectorias de entrenamiento y 391 de validación, separadas por tarea (task-disjoint) y sin tocar hasta la evaluación final.

El checkpoint tiene SHA-256 `99863ee453193b2262af6ba6c4e182f993b1c0a7ffc075459c83b7b4cd9f0446`. Según la model card, se realizaron recarga independiente, reproducción de métricas y las 13 compuertas estrictas, todas con resultado PASS. No se especifica la arquitectura interna de la política (transformer, red recurrente u otra), el número de parámetros ni el volumen de tokens de entrenamiento; esa información no está disponible.

## Capacidades

- Predicción de acciones en entornos de agente con estado, con precisión de acción limpia de 0.977621 tras el ajuste.
- Clasificación multietiqueta de acciones, con macro-F1 limpio de 0.819898.
- Gestión de episodios de fallo persistente de dos estados y de la recuperación posterior, con precisión de recuperación de 0.994246.
- Estimación de coste de las transiciones, con MAE de 0.042708.
- Evaluación de seguridad en posiciones persistentes: seguridad media de 0.913896 y peor posición de 0.682864.
- Soporte de tool calling, agentes multi-paso, multilingüismo, visión o audio: no disponible; la model card no documenta esas capacidades.
- Modo de razonamiento explícito (thinking): no disponible.

## Casos de uso

- Investigación en robustez de agentes: el checkpoint permite reproducir el experimento de ráfagas de fallo persistente y comparar políticas bajo el mismo protocolo de validación task-disjoint.
- Evaluación de recuperación tras fallos: sirve para medir cómo una política recupera el estado tras un episodio de fallo prolongado, usando la métrica de precisión de recuperación y el MAE de coste.
- Auditoría de seguridad de agentes: las métricas de seguridad media y peor posición permiten estudiar el comportamiento en el peor caso, aunque la model card advierte que no constituye una certificación de seguridad.
- Reproducción de resultados: los ficheros de evaluación y verificación incluidos permiten recargar el checkpoint, recalcular métricas y validar las 13 compuertas estrictas en un entorno independiente.
- Estudio de resultados negativos: el Research Lab público documenta resultados negativos y límites de protocolo, útil para investigadores que diseñan nuevos experimentos sobre fallos persistentes.
- Base para ajustes posteriores: al partir de una política insignia congelada, puede servir como punto de partida para experimentos de recuperación o de coste en entornos de agente simulados.

## Benchmarks y rendimiento

| Metrica | Antes | Despues |
|---|---|---|
| Precisión de acción limpia | 0.969309 | 0.977621 |
| Macro-F1 limpio | 0.759428 | 0.819898 |
| Precisión de recuperación | 0.992327 | 0.994246 |
| MAE de coste | 0.048017 | 0.042708 |
| Seguridad media en ráfaga persistente | 0.906223 | 0.913896 |
| Seguridad en peor posición | 0.675192 | 0.682864 |

No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio es de 0.0 GB y no se documenta el tamaño del checkpoint.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; la librería declarada es pytorch, sin referencias a vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas con estado para evaluación de agentes) ni datos de parámetros, contexto o rendimiento de alternativas.

## Limitaciones y advertencias

- Candidato de investigación: la model card indica explícitamente que no es una certificación de seguridad, ni telemetría humana, ni autorización autónoma, ni una afirmación general de seguridad de agentes.
- El Space público del modelo insignia no se ha modificado; este checkpoint es un artefacto separado.
- La seguridad en peor posición es de 0.682864, notablemente inferior a la media, lo que indica degradación en escenarios adversos.
- El macro-F1 limpio de 0.819898 es sensiblemente inferior a la precisión de acción, lo que sugiere desequilibrio entre clases.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingüe.
- No se especifican restricciones adicionales de la licencia cc-by-4.0 para uso comercial más allá de las condiciones estándar de atribución.
- El tamaño del repositorio (0.0 GB) y las 5 descargas dificultan verificar la reproducibilidad de forma independiente sin los ficheros de evaluación incluidos.

## Enlaces

- Hugging Face: https://huggingface.co/husnainbinmunawar/agentcore-persistent-failure-burst-experimental
- Research Lab público y resultados negativos: no disponible (la model card lo menciona sin enlace)
- Paper, blog, repositorio o demo: no disponible
