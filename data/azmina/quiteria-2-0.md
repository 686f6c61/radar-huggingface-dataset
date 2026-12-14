# azmina/quiteria-2.0

## Resumen

QuitérIA 2.0 es un repositorio de Hugging Face publicado por el usuario azmina que agrupa dos clasificadores de texto basados en BERT, ajustados ambos a partir del modelo `neuralmind/bert-base-portuguese-cased`. Su propósito es apoyar el análisis feminista de proposiciones legislativas brasileñas: uno de los clasificadores asigna un tema (de entre diez categorías) a cada proposición, y el otro estima su favorabilidad hacia los derechos de las mujeres (dos clases). Los modelos son independientes entre sí y comparten repositorio únicamente por motivos de distribución y versionado.

El proyecto no es un modelo generativo ni un asistente conversacional: es una pareja de clasificadores discriminativos de uso acotado, pensados como herramienta de apoyo a la validación humana por parte de equipos y organizaciones asociadas. La relevancia actual reside en su carácter de infraestructura de análisis legislativo con perspectiva de género, con un conjunto de etiquetas explícito y métricas de evaluación publicadas sobre una base de test de 313 proposiciones.

Arquitectura, tamaño y contexto corresponden a los de un BERT base en portugués: transformer encoder de tipo BERT, con truncamiento de entrada a 512 tokens. La información disponible no detalla el número exacto de parámetros, aunque por la base empleada se corresponde con la variante base (del orden de 110 millones), dato que no se confirma en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (fine-tuning de `neuralmind/bert-base-portuguese-cased`) |
| Parámetros totales | no disponible (base BERT base en portugués; cifra no confirmada en la model card) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncamiento de entrada) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | portugués (pt) |
| Licencia | no disponible |
| Formato de pesos | safetensors (junto con tokenizer.json y tokenizer_config.json) |

## Arquitectura y entrenamiento

Cada uno de los dos clasificadores es un BERT base en portugués con caso preservado, ajustado para clasificación de secuencias (`AutoModelForSequenceClassification`). El repositorio contiene dos subcarpetas independientes, `tema` y `favorabilidade`, cada una con su propio `config.json`, `model.safetensors`, `tokenizer.json` y `tokenizer_config.json`; es obligatorio indicar el parámetro `subfolder` al cargarlos.

Los datos de entrenamiento consisten en resúmenes e inteiros teores de proposiciones en tramitación, etiquetados manualmente durante cuatro años y medio por el equipo y organizaciones asociadas. La división estratificada empleada contiene 2.527 proyectos de entrenamiento, 282 de validación y 313 de test. La representación textual de entrada es común a ambos modelos y sigue el formato `Partido: {partido}; Genero: {genero}; UF: {uf}; Conteúdo: {inteiro_teor_limpo_ou_ementa}`, usando el inteiro teor con marcación limpia o, en su defecto, la ementa, y truncando a 512 tokens. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no procede en un clasificador de este tipo, pero no se explicita).

Como particularidad operativa, el clasificador de favorabilidad usa un umbral de decisión de 0,2254 en la evaluación, distinto del argmax por defecto de 0,5; la clase positiva en la base de entrenamiento es `LABEL_1` (desfavorable a los derechos de las mujeres), y su probabilidad debe persistirse para auditoría. El clasificador de tema es de rótulo único, aunque puede obtenerse la distribución completa con `top_k=None` o aplicando softmax a los logits.

## Capacidades

- Clasificación de tema de proposiciones legislativas en diez categorías: derechos sexuales y reproductivos; educación y cultura; familia, parentalidad y relaciones civiles; igualdad y antidiscriminación; infancia y adolescencia; LGBTQIAPN+; participación política e institucionalidad; salud; trabajo, economía, cuidado y protección social; violencias de género.
- Clasificación binaria de favorabilidad hacia los derechos de las mujeres (favorable / desfavorable).
- Procesamiento de entradas con metadatos estructurados (partido, género, unidad federativa) junto al contenido textual.
- Salida de logits y probabilidades por clase, apta para umbrales calibrados y para auditoría.
- No dispone de generación de texto, razonamiento multi-paso, tool calling ni capacidades de agente.
- No dispone de visión, audio ni modo de pensamiento.
- Cobertura monolingüe en portugués.

## Casos de uso

- Triaje de proposiciones legislativas: clasificar automáticamente el tema de cada nuevo proyecto de ley para enrutarlo al equipo o área especializada correspondiente, aprovechando las diez categorías predefinidas y el formato de entrada con metadatos del primer autor.
- Monitorización de agenda parlamentaria con perspectiva de género: ejecutar el clasificador de favorabilidad sobre el flujo de proposiciones en tramitación para detectar iniciativas desfavorables a los derechos de las mujeres y priorizar su revisión humana.
- Investigación académica sobre producción legislativa: etiquetar corpus históricos de proposiciones para estudios cuantitativos sobre temas y orientación de género, usando las probabilidades persistidas para análisis de incertidumbre.
- Apoyo a organizaciones de la sociedad civil: preclasificar lotes de proyectos antes de la validación por parte de equipos jurídicos o de incidencia, reduciendo el volumen de lectura manual inicial.
- Construcción de paneles de seguimiento: integrar ambos clasificadores en un pipeline que agregue recuentos por tema y por favorabilidad a lo largo del tiempo, con registro de versión del modelo y de las probabilidades para recalibración.
- Auditoría y recalibración de umbrales: reutilizar las probabilidades de la clase positiva y el umbral de referencia de 0,2254 como base para ajustar el punto de corte al contexto concreto de cada organización.
- Enriquecimiento de bases de datos legislativas: añadir campos derivados de tema y favorabilidad a registros existentes siempre que se respete el formato de entrada y el límite de 512 tokens.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre la base de test (313 proposiciones):

| Tarea | Métrica | Valor |
|---|---|---|
| Tema | Exactitud (accuracy) | 0,82 |
| Tema | F1 macro | 0,71 |
| Tema | F1 clase Infancia y Adolescencia | 0,31 |
| Tema | F1 clase Participación Política e Institucionalidad | 0,59 |
| Tema | F1 clase Igualdad y Antidiscriminación | 0,67 |
| Favorabilidad | F1 clase favorable | 0,92 |
| Favorabilidad | F1 clase desfavorable | 0,67 |
| Favorabilidad | AUC | 0,85 |

No se han publicado en la información disponible resultados comparativos con otros modelos en benchmarks estándar (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por tratarse de un BERT base, la inferencia en fp32 requiere del orden de 0,5 GB por modelo, cifra no confirmada en la model card.
- GPU recomendadas: no especificadas; cualquier GPU con memoria suficiente para un modelo BERT base debería bastar, aunque el dato no se aporta.
- Compatibilidad con GPU de consumo: previsiblemente sí para un BERT base, si bien no se documenta en la información disponible.
- Opciones de despliegue: la model card solo documenta el uso mediante `transformers` (`AutoTokenizer` y `AutoModelForSequenceClassification` con `subfolder`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QuitérIA 2.0 (tema + favorabilidade) | BERT base fine-tuned, clasificación | no disponible (base BERT base pt) | 512 tokens | pt | no disponible | Hugging Face (`azmina/quiteria-2.0`) |
| neuralmind/bert-base-portuguese-cased | BERT base preentrenado | del orden de 110 M (no confirmado en la información) | 512 tokens | pt | no disponible en la información | Hugging Face |
| BERTimbau (familia de modelos en portugués de neuralmind) | BERT base/large | no disponible | 512 tokens | pt | no disponible en la información | Hugging Face |

La comparación con alternativas específicas para clasificación legislativa con perspectiva de género no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Las predicciones deben pasar por validación humana antes de decisiones editoriales o políticas de alto impacto; el modelo es una ayuda, no un sustituto.
- La clasificación de tema es de clase única y puede no representar todos los asuntos presentes en una proposición.
- El rendimiento puede variar con cambios en el perfil de las proposiciones, en los textos de entrada y en la distribución de clases.
- Cobertura histórica baja en algunas clases: Infancia y Adolescencia (F1 0,31), Participación Política e Institucionalidad (F1 0,59) e Igualdad y Antidiscriminación (F1 0,67).
- El umbral de 0,2254 del clasificador de favorabilidad no debe confundirse con el argmax por defecto (0,5); usarlo de forma incorrecta altera las decisiones.
- Entrada truncada a 512 tokens: los textos más largos pierden información.
- Formato de entrada rígido: desviarse del formato de entrenamiento (partido, género, UF, contenido) puede degradar los resultados; debe usarse el primer autor de la proposición.
- Cobertura monolingüe en portugués; sin soporte para otros idiomas.
- Licencia no disponible: no se puede confirmar la viabilidad de uso comercial sin consultar al autor.
- Debe registrarse la versión o revisión del modelo, la entrada y las probabilidades para permitir auditoría y recalibración.
- Riesgo de sesgos derivado de los datos de etiquetado manual y de la distribución histórica de las proposiciones; no se documentan análisis de sesgo específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/azmina/quiteria-2.0
- Modelo base: https://huggingface.co/neuralmind/bert-base-portuguese-cased
