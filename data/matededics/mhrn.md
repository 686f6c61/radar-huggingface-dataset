# matededics/MHRN

## Resumen

MHRN (Murmur Harmonic Relational Network) es un proyecto de investigación de Máté Dedics orientado a series temporales y al estudio de relaciones entre señales simultáneas, publicado el 31 de diciembre de 2026. La pregunta central que aborda el autor es si un modelo puede aprovechar las relaciones entre señales concurrentes para predecir lo que ocurre a continuación y actualizar explicaciones sin descartar hipótesis que siguen siendo compatibles con la evidencia.

El repositorio de Hugging Face no contiene pesos ni un modelo entrenado listo para usar: es una publicación de código fuente y documentación de investigación (release D00–D19 y A0–A12) que omite explícitamente pesos, snapshots de entrenamiento, datos externos, bancos de características y registros brutos. El código original se licencia bajo MPL 2.0 y la documentación bajo CC BY 4.0, con términos adicionales bajo la licencia compuesta `mhrn-component-terms`.

Su relevancia es principalmente metodológica: documenta tres hallazgos concretos (recuperación musical, aprendizaje local y uso selectivo de evidencia) y pone a disposición el código del modelo A12 para su verificación y reproducción parcial. No debe tratarse como un modelo de lenguaje generativo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red relacional para series temporales (Murmur Harmonic Relational Network); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se publican pesos) |
| Idiomas soportados | hu (húngaro), en (inglés) |
| Licencia | `mhrn-component-terms` (código original MPL 2.0; documentación CC BY 4.0) |
| Formato de pesos | no disponible (el release omite los pesos) |

## Arquitectura y entrenamiento

La información disponible describe MHRN como un "Murmur Harmonic Relational Network" aplicado a series temporales y a relaciones entre señales simultáneas. El release incluye las series de experimentos D00–D19 y A0–A12, con el modelo A12 ubicado en `pool/mhrn/CogniCore/development/A12/source/core.py`. No se detallan en la información proporcionada el tipo exacto de bloque (transformer, SSM, híbrido u otro), el número de parámetros, la composición del dataset ni el volumen de tokens de entrenamiento.

En cuanto al entrenamiento, la model card menciona un estudio de "aprendizaje local" sobre 128 familias nuevas: tras 16 ejemplos, la ganancia emparejada A12 en precisión de bits fue de 8,32 puntos porcentuales, mientras que el error cuadrático de probabilidad empeoró ligeramente. No se especifica si hubo RLHF, DPO u otras técnicas de alineación, ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Análisis de series temporales y de relaciones entre señales simultáneas.
- Recuperación musical: en 252 recurrencias fuertes, la representación D19 ampliada recuperó 192 casos frente a 195 del baseline lineal.
- Aprendizaje local con pocos ejemplos: ganancia de 8,32 puntos porcentuales en precisión de bits tras 16 ejemplos en 128 familias nuevas (modelo A12).
- Uso selectivo de evidencia: estudio sobre 910 pares que alcanzan una medición discriminante, ninguno de los cuales retuvo exactamente el conjunto de explicaciones válidas en ambos lados inmediatamente después.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: documentación en húngaro e inglés; no se describe procesamiento de lenguaje natural.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación reproducible en series temporales: descargar `MHRN-2026.12.31.zip`, extraerlo en un directorio vacío y ejecutar `python verify_release.py` para validar el manifiesto antes de reproducir los experimentos D00–D19 y A0–A12.
- Estudio de recuperación musical: utilizar la representación D19 como referencia para comparar estrategias de recuperación de recurrencias frente a un baseline lineal, dado que el release documenta 192 recuperaciones frente a 195 del baseline sobre 252 recurrencias fuertes.
- Experimentos de aprendizaje con pocos ejemplos: emplear el modelo A12 en `pool/mhrn/CogniCore/development/A12/source/core.py` para evaluar ganancias de precisión de bits tras 16 ejemplos en familias nuevas, replicando el protocolo de 128 familias.
- Investigación sobre explicabilidad y conjuntos de explicaciones válidas: usar el protocolo de 910 pares con medición discriminante para estudiar cómo se actualizan las explicaciones sin perder hipótesis compatibles con la evidencia.
- Base para trabajos académicos derivados: citar el informe en Zenodo (DOI 10.5281/zenodo.25838937) y reutilizar el código bajo MPL 2.0 y la documentación bajo CC BY 4.0, respetando los avisos de terceros en `THIRD_PARTY_NOTICES.md`.
- Auditoría de releases de investigación: el script `verify_release.py` y el manifiesto permiten comprobar la integridad del paquete antes de integrarlo en pipelines de evaluación internos.

## Benchmarks y rendimiento

| Experimento | Resultado MHRN | Baseline / referencia |
|---|---|---|
| Recuperación musical (252 recurrencias fuertes) | D19 ampliado: 192 recuperadas | Lineal: 195 recuperadas |
| Aprendizaje local (128 familias nuevas, 16 ejemplos) | Ganancia emparejada A12: +8,32 pp en precisión de bits; error cuadrático de probabilidad ligeramente peor | no disponible |
| Uso selectivo de evidencia (910 pares con medición discriminante) | 0 pares retienen exactamente el conjunto de explicaciones válidas en ambos lados | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican pesos ni tamaño de parámetros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no aplica como modelo desplegable; el release es código fuente y documentación. El modelo A12 se ejecuta desde `pool/mhrn/CogniCore/development/A12/source/core.py` dentro del árbol extraído.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (redes relacionales para series temporales) ni datos de parámetros, contexto o rendimiento de alternativas.

## Limitaciones y advertencias

- El release omite pesos, snapshots de entrenamiento, datos externos, bancos de características, handoffs privados, el brief de producto y los registros brutos; no hay modelo preentrenado listo para ejecutar.
- Los enlaces históricos y las pruebas pueden depender de entradas ausentes.
- La mayor parte de las notas está en húngaro, lo que limita su revisión a lectores de ese idioma.
- La licencia `mhrn-component-terms` es personalizada y distinta de MPL 2.0 y CC BY 4.0; es necesario revisar `LICENSE` y `THIRD_PARTY_NOTICES.md` antes de cualquier uso comercial.
- El DOI enlazado identifica únicamente el informe, no el código ni los datos.
- Los resultados de recuperación musical (192 frente a 195 del baseline lineal) no muestran superioridad del modelo D19 en ese experimento.
- En el estudio de aprendizaje local, el error cuadrático de probabilidad empeoró ligeramente, lo que indica un compromiso entre métricas.
- En el estudio de uso selectivo de evidencia, ninguno de los 910 pares retuvo el conjunto exacto de explicaciones válidas, lo que sugiere una limitación del mecanismo de actualización de explicaciones.
- Riesgo de alucinación y sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/matededics/MHRN
- GitHub: https://github.com/matededics-afk/MHRN
- Informe de investigación en Zenodo: https://doi.org/10.5281/zenodo.25838937
- Licencia: https://huggingface.co/matededics/MHRN/blob/main/LICENSE
- Resumen en inglés: `RESEARCH_SUMMARY.md` (en el repositorio)
- Citación: `CITATION.cff` (en el repositorio)
- Créditos de terceros: `THIRD_PARTY_NOTICES.md` (en el repositorio)
