# hugeparrot/singing-forensics-binary-large

## Resumen

El modelo `hugeparrot/singing-forensics-binary-large` (también referido como R19 large binary research system) es un sistema de clasificación binaria orientado a análisis forense de audio cantado, desarrollado por el usuario hugeparrot. No se trata de un único checkpoint, sino de un ensemble heterogéneo congelado combinado mediante un score combiner sin etiquetas. El sistema integra tres cabezales MERT, varios codificadores base y pesos de anclaje Nes2Net-X-SeLU, todo incluido en el repositorio de 5,3 GB.

El modelo está pensado para investigación en detección forense de canto (por ejemplo, distinguir audio cantado real frente a sintético o manipulado en el contexto del conjunto de datos CtrSVDD). Su relevancia radica en que reporta un EER local de 1,6373 % sobre una vista de exclusión de 64.734 ensayos, aunque el propio autor advierte que se trata de un resultado adaptativo local y transductivo, no de un envío al servidor del reto ni de una afirmación de SOTA global.

El acceso al código de composición final y a los cargadores de componentes requiere acceso al repositorio privado de GitHub del autor. La licencia es de uso exclusivamente investigador y está sujeta a términos de terceros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensemble heterogéneo congelado con score combiner sin etiquetas; incluye tres cabezales MERT, codificadores base y anclaje Nes2Net-X-SeLU |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | research-use-and-upstream-terms (uso exclusivo en investigación, con términos de terceros) |
| Formato de pesos | estados de expertos y pesos de anclaje incluidos en el repositorio (formato exacto no disponible) |

## Arquitectura y entrenamiento

El sistema es un ensemble heterogéneo congelado que combina varios expertos: tres cabezales MERT, codificadores base y un anclaje Nes2Net-X-SeLU. La decisión final se obtiene mediante un score combiner sin etiquetas que opera sobre las puntuaciones de los componentes. El repositorio incluye todos los estados finales de los expertos necesarios, pero no incluye optimizadores, checkpoints intermedios, candidatos de desarrollo, audio del conjunto de datos ni registros de predicciones.

El entrenamiento y la evaluación se realizaron en el contexto del reto CtrSVDD. El autor indica que el sistema emplea estadísticas poblacionales del lote objetivo y es transductivo, y que se inspeccionaron resultados de pruebas anteriores, por lo que el intervalo de bootstrap posterior a la selección es nominal. Además, la fusión experimental reutilizó el flujo de puntuaciones de anclaje publicado por el autor, y no se ha establecido equivalencia con audio crudo nuevo para ese flujo. No se dispone de información sobre número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación binaria de audio cantado en contexto forense (detección de audio cantado real frente a sintético o manipulado).
- Procesamiento de audio mediante cabezales MERT y codificadores base.
- Combinación de puntuaciones de múltiples expertos mediante un score combiner sin etiquetas.
- Operación transductiva utilizando estadísticas poblacionales del lote objetivo.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos especiales como thinking o visión.

## Casos de uso

- Detección forense de canto sintético en investigación académica: el ensemble combina varios expertos (MERT, Nes2Net-X-SeLU) para clasificar audio cantado, adecuado para estudios de detección de deepfakes musicales dentro del marco del reto CtrSVDD.
- Evaluación de sistemas de detección de audio manipulado: el modelo sirve como referencia para comparar metodologías de detección binaria sobre vistas de exclusión con decenas de miles de ensayos.
- Investigación en combinación de puntuaciones sin etiquetas: el score combiner permite estudiar técnicas de fusión de expertos congelados sin necesidad de etiquetas en el lote objetivo.
- Análisis de audio en pipelines de verificación de autenticidad: puede integrarse como componente de clasificación binaria en flujos de verificación de contenido musical, siempre que se respete la licencia de investigación.
- Reproducción de experimentos académicos: el repositorio incluye los estados finales de los expertos y los pesos de anclaje, lo que permite reproducir la composición final descrita en el manifiesto.
- Estudio de robustez transductiva: el uso de estadísticas poblacionales del lote objetivo lo hace adecuado para investigar el comportamiento de sistemas transductivos en escenarios de evaluación por lotes.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| EER local | 1,6373047904 % | Vista de exclusión de 64.734 ensayos del conjunto CtrSVDD; resultado adaptativo local, transductivo, no es envío al servidor del reto |

El autor advierte explícitamente que este resultado no constituye una afirmación de SOTA global ni evidencia de superar el 1,57 % bajo un esquema de entrenamiento completo idéntico. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 5,3 GB en disco, pero no se especifica el consumo de memoria en inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el código de composición final y los cargadores de componentes están en un repositorio privado de GitHub con acceso restringido al propietario.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El autor menciona un resultado de referencia del 1,57 % en el contexto del reto CtrSVDD, pero no identifica el sistema que lo obtuvo ni ofrece una comparativa estructurada.

## Limitaciones y advertencias

- El resultado de EER (1,6373 %) es un resultado adaptativo local y transductivo, no una sumisión al servidor del reto ni una afirmación de SOTA global.
- El sistema utiliza estadísticas poblacionales del lote objetivo (target-batch population statistics), lo que implica dependencia del lote de evaluación.
- Se inspeccionaron resultados de pruebas anteriores, por lo que el intervalo de bootstrap posterior a la selección es nominal.
- La fusión experimental reutilizó el flujo de puntuaciones de anclaje del autor; no se ha establecido equivalencia con audio crudo nuevo para ese flujo.
- La métrica no debe asignarse silenciosamente a un recorte, conjunto de datos o API en línea diferente.
- La licencia es de uso exclusivo en investigación y está sujeta a términos de terceros (THIRD_PARTY_TERMS.md); no se permite uso comercial sin verificación adicional.
- El código de composición final y los cargadores de componentes están en un repositorio privado de GitHub con acceso restringido al propietario, lo que limita la reproducibilidad pública.
- No se dispone de información sobre sesgos, riesgo de alucinación (en el sentido de clasificación errónea), limitaciones de idioma o de contexto, ya que es un modelo de audio.
- El repositorio no incluye optimizadores, checkpoints intermedios, candidatos de desarrollo, audio del conjunto de datos ni registros de predicciones.

## Enlaces

- Hugging Face: https://huggingface.co/hugeparrot/singing-forensics-binary-large
- Términos de terceros: https://huggingface.co/hugeparrot/singing-forensics-binary-large/blob/main/Singing_Forensics/THIRD_PARTY_TERMS.md
- Conjunto de datos de evaluación: https://huggingface.co/datasets/hugeparrot/singing-forensics-evaluation
- Repositorio de código (privado, requiere acceso del propietario): https://github.com/SuperParrot/Singing_Forensics
