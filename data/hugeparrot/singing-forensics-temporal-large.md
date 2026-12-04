# hugeparrot/singing-forensics-temporal-large

## Resumen

El modelo `hugeparrot/singing-forensics-temporal-large` es un artefacto de investigación publicado por el usuario hugeparrot bajo el identificador interno "E20-BC large temporal research system". No se trata de un modelo de lenguaje ni de un encoder de audio convencional, sino de un paquete de componentes aprendidos finales y seis recetas de decodificación de pliegue externo congeladas, empaquetadas con `joblib`, que implementan lo que el autor denomina "cota superior de investigación con referencia emparejada" (paired-reference research upper bound) para análisis forense de canto.

El sistema requiere obligatoriamente entradas alineadas de audio editado y de referencia de identidad, junto con un contrato histórico de características privilegiadas. El propio autor advierte explícitamente de que no es un modelo solo de audio ni una versión lista para producción. Resuelve, por tanto, un problema muy acotado: la detección y caracterización de manipulaciones en grabaciones de canto cuando se dispone de una referencia de identidad alineada, en un contexto de investigación.

La relevancia es limitada y específica: se publica como material de reproducibilidad de un resultado de investigación aceptado, no como modelo desplegable. El repositorio ocupa 6,0 GB y contiene únicamente los componentes de dependencia finales del ensemble, sin pesos alternativos rechazados, checkpoints, optimizadores ni cachés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (ensemble de componentes aprendidos con decodificadores de pliegue externo congelados; no se especifica la familia de red) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual) |
| Tipos de cuantizacion | no disponible (artefacto `joblib`; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (dominio de audio, no textual) |
| Licencia | research-use-and-upstream-terms (uso solo de investigación, con términos de terceros) |
| Formato de pesos | `joblib` (serialización Python), más `model_manifest.json` y recetas de decodificación |

## Arquitectura y entrenamiento

El autor no describe la arquitectura interna de los componentes. Lo que sí documenta es la estructura del sistema: un ensemble final de componentes aprendidos combinado con seis recetas de decodificación de pliegue externo congeladas (outer-fold decoding recipes), sobre un contrato de características privilegiadas histórico. El sistema opera sobre pares alineados de audio editado y referencia de identidad, y produce predicciones a nivel de frame y de evento para varias tareas: detección de manipulación compuesta (fine11), pitch y drift.

El entrenamiento se evaluó mediante validación cruzada agrupada por fuente (source-group OOF) para los decodificadores de pitch y drift, combinada con resultados congelados de frame y de nueve clases. El autor insiste en que las métricas reportadas corresponden a desarrollo abierto y no a un conjunto de test fresco, y que no deben compararse con las de un modelo compacto solo de audio, porque las condiciones de entrada son distintas (privilegiadas). No se detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO, lo cual es esperable al no tratarse de un modelo generativo de lenguaje.

## Capacidades

- Detección de manipulación compuesta a nivel de frame y de evento sobre grabaciones de canto, en el esquema fine11.
- Estimación de pitch a nivel de frame y de evento.
- Detección de drift (desviación) a nivel de frame y de evento.
- Requiere entradas emparejadas: audio editado más referencia de identidad alineada.
- Requiere el contrato histórico de características privilegiadas; no funciona solo con audio.
- Empaquetado como ensemble con seis recetas de decodificación congeladas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No es un modelo generativo de texto ni de audio.

## Casos de uso

- Reproducción de resultados de investigación: el paquete permite reconstruir exactamente las métricas publicadas del ensemble final, usando las seis recetas de decodificación congeladas y el manifiesto de entradas y evaluación.
- Evaluación comparativa de métodos forenses de canto en laboratorio: sirve como cota superior de referencia (upper bound) frente a la que medir sistemas solo de audio más realistas.
- Estudio de detección de manipulaciones con referencia de identidad: útil para analizar cuánto aporta la referencia alineada frente a enfoques sin referencia.
- Análisis de pitch y drift en grabaciones editadas: permite estudiar la estabilidad de la estimación de pitch y la detección de desviaciones bajo condiciones controladas.
- Auditoría de contratos de características: el manifiesto permite verificar qué entradas y fronteras de evaluación se usaron, útil para revisión por pares.
- Docencia e investigación en forense de audio musical: como ejemplo reproducible de un ensemble con decodificación por pliegues y validación agrupada por fuente.

Ninguno de estos casos es de producción; todos requieren el entorno de reconstrucción descrito en el repositorio privado del autor.

## Benchmarks y rendimiento

| Metrica | Valor reportado |
|---|---|
| PR-AUC de frame compuesto (fine11) | 0,9342462118 |
| mAP de evento compuesto | 0,6327092840 |
| Pitch frame | 0,894382009 |
| Pitch evento | 0,507903627 |
| Drift frame | 0,870348719 |
| Drift evento | 0,413044654 |

El autor advierte de que estas cifras combinan resultados congelados de frame y de nueve clases con decodificadores OOF de pitch y drift agrupados por fuente, sobre desarrollo abierto, y que no son métricas de un único encoder desplegable sobre un test fresco. No deben compararse con las del modelo compacto solo de audio como si las condiciones de entrada fueran idénticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo es de 6,0 GB, pero no se especifica el consumo en memoria de los componentes `joblib`.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el artefacto es un paquete `joblib` que requiere el entorno Python de reconstrucción del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (forense de canto con referencia emparejada y contrato de características privilegiadas). El propio autor menciona un "modelo compacto solo de audio" como referencia interna, pero no aporta nombre, especificaciones ni métricas comparables.

## Limitaciones y advertencias

- No es un modelo solo de audio: exige referencia de identidad alineada y el contrato histórico de características privilegiadas.
- No es una versión de producción; el autor lo califica explícitamente de sistema de investigación.
- Las métricas son de desarrollo abierto y de una cota superior privilegiada; no son representativas de un test fresco ni de un despliegue real.
- No deben compararse directamente con las de modelos solo de audio.
- Licencia restringida a investigación, con términos de terceros adicionales en `THIRD_PARTY_TERMS.md`; el uso comercial no está permitido por la información disponible.
- El código, las definiciones de características y las instrucciones de reconstrucción están en un repositorio privado de GitHub, lo que limita la reproducibilidad externa.
- El paquete incluye solo los componentes finales del ensemble; no hay pesos alternativos, checkpoints, optimizadores ni cachés, por lo que no se puede reentrenar ni ajustar desde este artefacto.
- Riesgo de alucinación y sesgos: no aplica en el sentido generativo, pero no se documentan sesgos del dataset ni de las fuentes de audio.
- Idiomas y cobertura: no disponible; el dominio es audio de canto, no texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hugeparrot/singing-forensics-temporal-large
- Términos de terceros: https://huggingface.co/hugeparrot/singing-forensics-temporal-large/blob/main/Singing_Forensics/THIRD_PARTY_TERMS.md
- Manifiesto del modelo: `model_manifest.json` (referenciado en la model card, dentro del repositorio)
- Repositorio de código y reconstrucción: privado, no disponible públicamente
