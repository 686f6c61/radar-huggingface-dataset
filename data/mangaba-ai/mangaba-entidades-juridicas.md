# mangaba-ai/Mangaba-Entidades-Juridicas

## Resumen

Mangaba Entidades Jurídicas es un modelo de reconocimiento de entidades nombradas (NER) para textos jurídicos brasileños en portugués, desarrollado por Mangaba AI. Extrae seis tipos de entidad: persona, organización, local, data, legislación y jurisprudencia. Parte de los pesos de sagui-nlp/debertinha-ptbr-xsmall-lenerbr, un DeBERTa-v2 xsmall ajustado para el corpus LeNER-Br, y los redistribuye sin modificar, evaluados por Mangaba AI.

Con 40.948.237 parámetros y un tamaño de repositorio de 0,2 GB, es un modelo de tarea ligero que puede ejecutarse en CPU. Su relevancia radica en la combinación de tamaño reducido y un F1 de 89,7 % en el test oficial de LeNER-Br, frente al 40,7 % de un GLiNER multilingüe sin ejemplos del dominio.

La licencia es MIT y el formato de pesos es safetensors. El modelo está orientado a clasificación de tokens (token-classification) en portugués de Brasil, con un alcance acotado a decisiones judiciales y leyes federales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (xsmall) |
| Parámetros totales | 40.948.237 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | portugués (pt, pt-BR) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en DeBERTa-v2 en variante xsmall, un transformer encoder con atención desacoplada. Los pesos corresponden a sagui-nlp/debertinha-ptbr-xsmall-lenerbr (MIT; Campiotti et al., DeBERTinha, 2023), ajustados para etiquetado de entidades en el corpus lener_br y redistribuidos por Mangaba AI sin alteración.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El test oficial de LeNER-Br empleado para la evaluación consta de 1.389 frases de decisiones y leyes con 1.536 entidades, medido con F1 por entidad según seqeval.

## Capacidades

- Extracción de entidades nombradas en textos jurídicos brasileños: persona, organización, local, data, legislación y jurisprudencia.
- Clasificación de tokens (token-classification) con pipeline de transformers y aggregation_strategy="simple".
- Ejecución en CPU: las 1.389 frases del test de LeNER-Br se procesan en 107 segundos en una CPU de Mac.
- Soporte de posiciones start/end por entidad para recortar el texto original.
- No dispone de tool calling, agentes, capacidades multimodales ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al portugués; no hay soporte declarado de otros idiomas.

## Casos de uso

- Anonimización de decisiones judiciales: detectar personas y organizaciones en resoluciones antes de su publicación, usando las posiciones start/end para sustituir los nombres por marcadores.
- Indexado y búsqueda de jurisprudencia: extraer legislación y jurisprudencia citadas para construir índices y enlaces entre resoluciones y normativa.
- Extracción de metadatos en flujos de gestión documental: poblar campos estructurados (fecha, órgano, local) a partir de decisiones y leyes federales en portugués.
- Revisión de legislación citada: identificar referencias normativas en lotes de documentos para comprobar su vigencia o coherencia.
- Procesamiento masivo en servidor sin GPU: al caber en CPU y ocupar 0,2 GB, puede desplegarse en contenedores ligeros para procesar lotes de resoluciones en entornos on-premises.
- Alimentación de pipelines de analítica legal: generar etiquetas de entidades para clustering o clasificación posterior de documentos por tribunal, fecha o partes implicadas.
- Prototipado de productos jurídicos: evaluar la extracción de entidades con coste de infraestructura mínimo antes de migrar a un modelo mayor entrenado con el mismo dominio.

## Benchmarks y rendimiento

Resultados en el test oficial de LeNER-Br (1.389 frases, 1.536 entidades, F1 por entidad con seqeval):

| Modelo | F1 | Parámetros |
|---|---|---|
| GLiNER multilingüe, sin ejemplos del dominio | 40,7 % | 289 M |
| Mangaba Entidades Jurídicas | 89,7 % | 41 M |

F1 por tipo de entidad:

| Tipo de entidad | F1 |
|---|---|
| Legislación | 94,2 % |
| Data | 93,7 % |
| Persona | 91,9 % |
| Organización | 86,7 % |
| Jurisprudencia | 86,2 % |
| Local | 75,7 % |

Tiempo de inferencia declarado: 107 segundos para las 1.389 frases en una CPU de Mac.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información consultada; el modelo ocupa 0,2 GB en pesos safetensors y el autor indica que funciona en CPU.
- GPU recomendadas: no disponible; no se especifican modelos de GPU.
- Cabe en GPU consumer: no disponible como dato explícito, aunque el tamaño de pesos (0,2 GB) permite inferir un consumo moderado de memoria, sin cifra confirmada.
- Opciones de despliegue: pipeline de transformers (token-classification). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: 1.389 frases en 107 segundos en una CPU de Mac, equivalente a unas 13 frases por segundo en ese entorno; no se publica throughput para GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 (LeNER-Br) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba Entidades Jurídicas | 41 M | no disponible | 89,7 % | MIT | Hugging Face |
| sagui-nlp/debertinha-ptbr-xsmall-lenerbr | 40.948.237 | no disponible | no disponible (modelo base) | MIT | Hugging Face |
| GLiNER multilingüe | 289 M | no disponible | 40,7 % sin ejemplos del dominio | no disponible | Hugging Face |

## Limitaciones y advertencias

- Entrenado sobre decisiones de tribunales y leyes federales; contratos, peticiones y documentos escaneados con OCR pueden mostrar un rendimiento inferior.
- El tipo de entidad local es el más débil, con F1 de 75,7 %.
- El tokenizador no reconoce el símbolo §, que aparece como <unk> en el texto de la entidad; conviene usar las posiciones start/end para recortar el fragmento original.
- Cobertura idiomática limitada al portugués brasileño; no hay soporte declarado de otras variantes o idiomas.
- Riesgo de alucinación no cuantificado en la información disponible; al ser una tarea de etiquetado, el riesgo se traduce en entidades mal clasificadas o límites incorrectos.
- Licencia MIT en el modelo base; el autor declara la titularidad del ajuste y los pesos resultantes a favor de Mangaba AI, por lo que conviene revisar los términos en casos de uso comercial.
- La información de contexto máximo, cuantización y benchmarks adicionales no está publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Entidades-Juridicas
- Modelo base: https://huggingface.co/sagui-nlp/debertinha-ptbr-xsmall-lenerbr
- Informe del autor: https://www.mangaba.ia.br/artigos/entidades-juridicas-decisoes-judiciais
- Sitio de Mangaba AI: https://mangaba.ia.br
- Colección de modelos de tarea de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-de-tarefa-6b0c19c9f9d501e3a87187e4
