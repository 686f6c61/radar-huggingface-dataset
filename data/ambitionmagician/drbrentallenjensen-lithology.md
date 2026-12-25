# ambitionmagician/drbrentallenjensen-lithology

## Resumen

`ambitionmagician/drbrentallenjensen-lithology` es un modelo especializado en litología (descripción de rocas, texturas y registro geológico) desarrollado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se publica como ajuste fino del modelo base HuggingFaceTB/SmolLM3-3B con el adaptador especializado fusionado y cuantizado a GGUF Q4_K_M (aproximadamente 1,9 GB), lo que permite ejecutarlo en hardware convencional sin conexión a la nube.

El problema que aborda es la consulta práctica de campo y estudio: describir muestras de mano en lenguaje natural, comparar tipos de roca, repasar exámenes o preparar preguntas para especialistas. Con 3.075.098.624 parámetros totales y la ventana de contexto del SmolLM3-3B, funciona como un asistente conversacional pequeño y desplazable en local.

Su relevancia actual es doble: demuestra el patrón de especialización mediante adaptador sobre un modelo de 3B y ofrece una alternativa offline para entornos sin red (trabajo de campo, avión, zonas sin cobertura). Es un modelo de demostración gratuito; el autor comercializa aparte un kit Pro con un modelo mayor y una biblioteca de referencia consultable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (inferida del modelo base SmolLM3-3B; no detallada en la model card) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`) |

## Arquitectura y entrenamiento

El modelo se construye sobre HuggingFaceTB/SmolLM3-3B: el autor indica que entrenó un adaptador especializado en litología y lo fusionó (merged) en los pesos del modelo base antes de cuantizar a GGUF Q4_K_M. No se publican en la model card detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se empleó RLHF, DPO u otra técnica de alineamiento.

La única métrica de entrenamiento aportada es la «receipt» de examen sellado: una mejora de +0,6514 de F1 medio sobre conjuntos de tokens del modelo base en un examen de litología mantenido aparte (held-out). El propio autor advierte que ese examen está compuesto por ejercicios con plantilla e «in-distribution», por lo que la puntuación no constituye garantía de rendimiento en campo.

## Capacidades

- Generación de texto conversacional en inglés orientada al dominio de la litología.
- Descripción de muestras de roca en lenguaje natural y ordenación de muestras de mano.
- Explicación simplificada de conceptos, comparación entre opciones y desarrollo de ejemplos resueltos.
- Modo de repaso o examen: generación de preguntas de práctica y cuestionarios previos a un examen.
- Ayuda a redactar preguntas para consultar a un especialista humano.
- Ejecución completamente offline en hardware doméstico.
- No se declara soporte de tool calling, function calling, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- **Asistente de campo sin conexión**: geólogos o estudiantes pueden consultar descripciones de rocas en zonas sin cobertura usando el GGUF de 1,9 GB en un portátil, ya que no requiere acceso a la red ni cuenta en servicios externos.
- **Preparación de exámenes de geología**: el modelo puede generar cuestionarios y explicaciones de conceptos de litología en inglés, sirviendo como compañero de estudio en sesiones de repaso autónomas.
- **Clasificación preliminar de muestras de mano**: el usuario describe en texto las características de una muestra (color, textura, mineralogía visible) y obtiene orientaciones para descartar o acotar tipos de roca, antes de confirmar con observación microscópica o análisis de laboratorio.
- **Redacción de preguntas para especialistas**: dado que el propio autor lo recomienda para «draft questions for a real expert», el modelo sirve para elaborar una lista de preguntas técnicas que el usuario planteará después a un profesional titulado.
- **Formación introductoria en litología**: en entornos educativos sin presupuesto para gas en la nube, el modelo puede integrarse en talleres locales que ilustren el funcionamiento de LLM especializados sobre modelos de 3B.
- **Comparación de alternativas de texto**: el modelo responde a peticiones del tipo «comparar dos opciones» dentro del dominio geológico, útil para elaborar listas de ventajas y desventajas antes de una decisión técnica, siempre con verificación posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato reportado por el autor es una mejora de +0,6514 de F1 medio sobre conjuntos de tokens respecto al modelo base, medido en un examen de litología interno y no público.

| Metrica | Modelo | Resultado | Notas |
|---|---|---|---|
| Delta de F1 medio sobre conjuntos de tokens | Lithology Specialist vs SmolLM3-3B | +0,6514 | Examen held-out de litología, ejercicios con plantilla, in-distribution |

## Requisitos de hardware

- **VRAM estimada para inferencia**: alrededor de 2-3 GB con GGUF Q4_K_M (peso aproximado de 1,9 GB más el estado de contexto y overhead del runtime).
- **GPU recomendadas**: cualquier GPU de consumo con 4 GB o más de VRAM; también funciona en CPU mediante llama.cpp.
- **¿Cabe en GPU de consumo?**: sí, en modelos como RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 y similares; con 4 GB de VRAM es suficiente para el GGUF Q4_K_M.
- **Opciones de despliegue**: Ollama (`ollama run ambitionmagician/drbrentallenjensen-lithology`), llama.cpp y cualquier runner compatible con GGUF; los metadatos indican compatibilidad con endpoints (`endpoints_compatible`).
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Domain-specific |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-lithology | 3,075B | No disponible | Apache-2.0 | GGUF en HF y Ollama | Litologia |
| HuggingFaceTB/SmolLM3-3B | 3B | No disponible en la informacion proporcionada | Apache-2.0 | HF | General |
| Otros especialistas cuantizados GGUF (p.ej. Qwen 3B derivados) | ~3B | No disponible | Variable | HF | Variable |

La comparativa directa con especialistas de litología de otros autores no está disponible en la información proporcionada. Frente a SmolLM3-3B, el único diferencial medido es la mejora de +0,6514 de F1 medio en el examen interno de litología.

## Limitaciones y advertencias

- **Riesgo de alucinación**: el propio autor avisa de que «este es un modelo de demostración pequeño y puede ser fluido y a la vez erróneo». No debe sustituir el juicio de un profesional colegiado ni las normativas o procedimientos vigentes en obra.
- **Dominio restringido**: está especializado en litología. Fuera de ese dominio no se ha medido ni garantizado su rendimiento.
- **Idioma**: soportado únicamente en inglés (`en`). No está validado para castellano ni para consultas multilingües.
- **Sesgos conocidos**: no hay información sobre sesgos en la model card; al derivar de SmolLM3-3B hereda sesgos del modelo base y del dataset de entrenamiento del adaptador, que no se documenta.
- **Contexto**: la longitud de contexto no está declarada en la información proporcionada; conviene consultar la ficha de SmolLM3-3B antes de asumir ventanas largas.
- **Licencia**: Apache-2.0 permite uso comercial, pero el modelo se distribuye como «free demo» y el autor comercializa un kit Pro con un modelo mayor; revisar si el uso comercial del demo es lo deseado o si se prefiere el kit Pro.
- **Evaluación interna**: la métrica +0,6514 de F1 procede de un examen privado con ejercicios plantillados; no es comparable con benchmarks públicos ni garantiza generalización a casos reales.
- **Mantenimiento**: actualizado el 2026-12-25 por un autor individual; sin comunidad de contribuciones visible (0 likes, 134 descargas).

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-lithology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-lithology
- Modelo base (HuggingFaceTB/SmolLM3-3B): https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Modelo base (SmolLM3-3B, referencia): https://huggingface.co/HuggingFaceTB/SmolLM3-3B
