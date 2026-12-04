# hugeparrot/singing-forensics-binary-large

## Resumen

R19 large binary research system es un sistema de verificación forense de audio orientado a la detección binaria de canto sintético frente a canto real. No se distribuye como un único checkpoint, sino como un ensamble heterogéneo congelado de varios expertos (tres cabezas MERT, codificadores base y un ancla Nes2Net-X-SeLU) combinados mediante un combinador de puntuaciones sin etiquetas. Lo publica el usuario hugeparrot en Hugging Face y está etiquetado explícitamente como material de investigación.

El sistema reporta un EER local de 1,6373 % sobre una vista de exclusión de 64.734 ensayos del conjunto CtrSVDD. El propio autor advierte que se trata de un resultado local adaptativo, no de un envío al servidor del reto ni de una afirmación de SOTA global, y que el método es transductivo (usa estadísticas de población del lote objetivo). El repositorio ocupa 5,3 GB e incluye los estados finales de los expertos, pero no checkpoints intermedios, audio de entrenamiento ni registros de predicción.

La relevancia actual es acotada: interesa a equipos que trabajan en detección de deepfakes de voz y canto, forense de audio y evaluación anti-spoofing, no como modelo generativo. Su licencia restringe el uso a investigación y remite a términos de terceros para los componentes subyacentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamble heterogéneo congelado (cabezas MERT, codificadores base, ancla Nes2Net-X-SeLU) con combinador de puntuaciones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de audio, no de texto) |
| Licencia | research-use-and-upstream-terms (other) |
| Formato de pesos | no disponible (repo de 5,3 GB; incluye estados de expertos y pesos de ancla) |

## Arquitectura y entrenamiento

El sistema no es un transformer único entrenado de extremo a extremo, sino una composición de expertos congelados. La model card menciona tres cabezas MERT (familia de modelos de representación de audio musical), codificadores base y un ancla Nes2Net-X-SeLU, todos ellos estados finales incluidos en el repositorio. La decisión final se toma con un combinador de puntuaciones sin etiquetas que agrega los flujos de puntuación de cada experto.

El punto crítico del diseño es que la inferencia es transductiva: R19 utiliza estadísticas de población del lote objetivo (target-batch population statistics) para combinar puntuaciones, lo que significa que el resultado depende del conjunto de audio evaluado en conjunto y no solo de cada muestra por separado. Además, el experimento registrado fusionó un flujo de puntuación de ancla publicado por el propio autor, y la model card reconoce que no se ha establecido la equivalencia entre ese flujo y el audio crudo procesado con los pesos de ancla liberados. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste fino con RLHF o DPO.

## Capacidades

- Clasificación binaria de audio de canto: distingue canto sintético (generado) de canto real en el marco de la tarea CtrSVDD.
- Detección forense de audio: orientada a escenarios de verificación de autenticidad de grabaciones musicales.
- Combinación de múltiples expertos de representación de audio (MERT y Nes2Net-X-SeLU) para producir una puntuación final.
- Operación por lotes: el combinador requiere estadísticas de población del lote, por lo que el diseño está pensado para evaluación conjunta de conjuntos de audio.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Evaluación de sistemas anti-spoofing en investigación: usar el ensamble como referencia para medir la dificultad de detectar canto sintético en un corpus propio, siempre que se respete la licencia de investigación.
- Auditoría de datasets musicales: aplicar el sistema por lotes para señalar posibles pistas sintéticas en una colección antes de su publicación o entrenamiento.
- Estudio de métodos transductivos: analizar cómo las estadísticas de población del lote afectan al EER en tareas de detección binaria de audio.
- Reproducción de experimentos de forense de audio: comparar el EER local reportado (1,6373 % sobre 64.734 ensayos) con resultados propios bajo la misma vista de exclusión.
- Detección de contenido generado en plataformas de música: como componente de un pipeline de moderación que marque candidatos para revisión humana, no como decisor automático.
- Investigación sobre fusión de puntuaciones: estudiar el combinador sin etiquetas y el peso del ancla Nes2Net-X-SeLU en el rendimiento global del ensamble.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| EER local | 1,6373047904 % | Vista de exclusión de 64.734 ensayos de CtrSVDD, resultado local adaptativo |
| Comparación con 1,57 % | No supera de forma demostrada | El autor indica que no hay evidencia de batir 1,57 % bajo un setup de entrenamiento completo idéntico |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto, ya que el modelo no es de lenguaje. El único dato numérico es el EER citado, con las salvedades metodológicas indicadas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio de 5,3 GB sugiere que los pesos caben en GPUs de consumo con suficiente memoria, pero no se documenta el pico de memoria en ejecución.
- GPU recomendadas: no disponible. Por el tamaño del ensamble, una GPU con al menos 8-16 GB de VRAM es un punto de partida razonable, pero no está confirmado por el autor.
- Cabe en GPU de consumo: probablemente sí en modelos con 12 GB o más, sin dato oficial.
- Opciones de despliegue: no disponible. La model card remite a un repositorio privado de GitHub para el código de composición y los cargadores de componentes, por lo que no hay integración documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| R19 large binary research system | Ensamble forense de audio | no disponible | EER local 1,6373 % (CtrSVDD, vista de exclusión) | research-use-and-upstream-terms | Hugging Face, código en repo privado |
| Alternativas de detección anti-spoofing de canto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables con datos verificables de parámetros, contexto o rendimiento bajo la misma métrica. La comparación con el 1,57 % citado por el autor no es válida como comparativa de modelos, ya que corresponde a un setup de entrenamiento distinto.

## Limitaciones y advertencias

- Resultado local adaptativo: el EER de 1,6373 % no es un envío al servidor del reto ni una afirmación de SOTA global.
- Inferencia transductiva: el combinador usa estadísticas de población del lote objetivo, por lo que el rendimiento puede degradarse si se evalúan muestras individuales o lotes de composición distinta.
- Equivalencia no establecida: no se ha demostrado que el audio crudo procesado con los pesos de ancla liberados reproduzca el flujo de puntuación del autor original.
- Métrica no transferible: el autor advierte que la métrica no debe asignarse silenciosamente a otro recorte, dataset o API en línea.
- Licencia restrictiva: uso limitado a investigación y sujeto a términos de terceros de los componentes upstream; no se autoriza uso comercial sin revisar dichos términos.
- Código no público: la composición final y los cargadores están en un repositorio privado de GitHub, lo que dificulta la reproducibilidad independiente.
- Sin datos de sesgo, alucinación o cobertura lingüística: al ser un clasificador de audio, estos riesgos se traducen en falsos positivos y falsos negativos sobre canto real o sintético, sin información publicada sobre su tasa en dominios distintos a CtrSVDD.
- Sin benchmarks de texto ni capacidades generativas: no debe evaluarse con métricas de LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hugeparrot/singing-forensics-binary-large
- Términos de terceros: https://huggingface.co/hugeparrot/singing-forensics-binary-large/blob/main/Singing_Forensics/THIRD_PARTY_TERMS.md
- Repositorio de código: privado, no enlazado en la información disponible
- Paper, blog o demo: no disponible
