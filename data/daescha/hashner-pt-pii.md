# daescha/hashner-pt-pii

## Resumen

hashner-pt-pii es un modelo de reconocimiento de entidades nombradas (NER) especializado en portugués para la detección de datos personales identificables (PII), concretamente las categorías PERSON, LOCATION y ORGANIZATION. Lo desarrolla el autor independiente daescha y se distribuye en el formato de exportación de su propia librería, hashner, escrita en Rust. Se obtiene mediante fine-tuning del modelo multilingüe de spaCy `xx_ent_wiki_sm` sobre texto de Wikipedia en portugués etiquetado con GLiNER y sobre fragmentos dorados del conjunto OpenPII.

El modelo resuelve un problema acotado pero crítico en producción: la anonimización y el filtrado de PII en textos en portugués antes de almacenarlos, enviarlos a terceros o usarlos en pipelines de datos. Frente al modelo base, la model card reporta mejoras sustanciales de recall y precisión en el conjunto de evaluación OpenPII, lo que lo hace relevante para tareas de cumplimiento normativo (RGPD, LGPD) donde los falsos negativos son costosos.

Se trata de un modelo pequeño y ligero (el repositorio ocupa 0,0 GB y deriva de un pipeline de spaCy de tamaño reducido), pensado para inferencia local de baja latencia más que para generación de texto. No es un modelo de lenguaje generativo: no conversa ni razona, solo etiqueta tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline NER de spaCy (tokenización + componente de reconocimiento de entidades) exportado a formato hashner |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugués (pt) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | formato de exportación propio de hashner (carga mediante `hashner::Model::load`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de `xx_ent_wiki_sm`, el pipeline multilingüe de spaCy entrenado sobre Wikipedia, y se afina para NER en portugués. La arquitectura subyacente es la de un pipeline clásico de spaCy con representaciones de tokens y un componente de clasificación de entidades, no un transformer generativo de gran escala. La exportación se realiza al formato de la librería hashner, que permite cargar el modelo desde Rust con una API mínima.

El entrenamiento combina dos fuentes: texto de Wikipedia en portugués etiquetado automáticamente con GLiNER y los spans dorados del conjunto OpenPII 1.5M de Ai4Privacy. Según la model card, la evaluación OpenPII procede del split de validación, por lo que no solapa con los textos de entrenamiento. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de regularización o destilación más allá de lo implícito en el nombre del repositorio de código (`pii-distill`).

## Capacidades

- Reconocimiento de entidades nombradas de tipo PERSON, LOCATION y ORGANIZATION en textos en portugués.
- Detección de PII para anonimización, enmascarado o filtrado previo a almacenamiento o envío de datos.
- Etiquetado a nivel de token y span, apto para integración en pipelines de preprocesamiento.
- Carga e inferencia desde Rust mediante la librería hashner.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No es un modelo generativo: no produce texto libre, resúmenes ni respuestas conversacionales.
- Sin capacidades de visión, audio ni modo de razonamiento explícito.
- Cobertura monolingüe: solo portugués.

## Casos de uso

- Anonimización de registros antes de almacenarlos: el modelo etiqueta nombres, lugares y organizaciones en textos en portugués para sustituirlos por marcadores antes de escribir en bases de datos o logs, reduciendo la exposición de PII.
- Cumplimiento del RGPD y de la LGPD: integrado en un paso de preprocesamiento, permite detectar y enmascarar datos personales en documentos y comunicaciones antes de su tratamiento o cesión a terceros.
- Filtrado de datasets de entrenamiento: al procesar corpus en portugués extraídos de la web, el modelo identifica spans con PII para eliminarlos o redactarlos, evitando que datos personales contaminen conjuntos de entrenamiento de modelos mayores.
- Redacción de documentos legales o clínicos: en flujos donde se comparten historiales o expedientes, el modelo sirve como primera pasada de detección de entidades para la revisión humana posterior.
- Preprocesamiento en pipelines de Rust: gracias a la librería hashner, puede incrustarse en servicios de alto rendimiento escritos en Rust sin depender de Python, con carga local del modelo.
- Enmascarado de textos de atención al cliente: en tickets y conversaciones en portugués, detecta nombres y organizaciones para anonimizar antes de analítica o de enviar a sistemas externos.
- Moderación y auditoría de contenido: permite localizar menciones a personas u organizaciones en grandes volúmenes de texto para revisiones de cumplimiento o investigaciones internas.

## Benchmarks y rendimiento

Resultados reportados en la model card (recall/precisión con hashner sobre el split de validación de OpenPII):

| Modelo | OpenPII PER | OpenPII LOC |
|---|---|---|
| xx_ent_wiki_sm (base) | .744/.632 | .462/.564 |
| hashner-pt-pii | .898/.974 | .969/.953 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es esperable al tratarse de un modelo NER y no generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al derivar de un pipeline spaCy de tamaño reducido y con repositorio de 0,0 GB, la huella de memoria es muy baja y cabe holgadamente en CPU.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) sería más que suficiente si se desea acelerar.
- Cabe en GPU consumer: sí, con amplio margen, aunque no es necesario.
- Opciones de despliegue: carga mediante la librería hashner en Rust (`hashner::Model::load`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Entidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hashner-pt-pii | NER (spaCy exportado a hashner) | pt | PER, LOC, ORG | CC BY-SA 4.0 | Hugging Face, formato hashner |
| spaCy `xx_ent_wiki_sm` | NER multilingüe (spaCy) | multilingüe | PER, LOC, ORG, MISC | MIT | Amplia, ecosistema spaCy |
| GLiNER | NER zero-shot basado en transformer | multilingüe | configurable por prompt | no disponible en la información | Hugging Face, múltiples variantes |

La comparación directa con GLiNER y otros modelos NER de portugués no está disponible en la información proporcionada; los únicos datos cuantitativos son los de la tabla de benchmarks frente a `xx_ent_wiki_sm`.

## Limitaciones y advertencias

- Solo cubre tres tipos de entidad (PERSON, LOCATION, ORGANIZATION); no detecta otras categorías de PII como correos, teléfonos, direcciones, identificadores fiscales o datos financieros.
- Cobertura monolingüe en portugués: no debe usarse con textos en otros idiomas.
- Riesgo de falsos negativos y positivos inherente a cualquier modelo NER; los resultados reportados provienen del split de validación de OpenPII y pueden no generalizar a dominios distintos (texto clínico, jurídico, conversacional informal).
- El etiquetado de entrenamiento combina anotación automática con GLiNER y spans dorados, lo que puede introducir ruido en las etiquetas.
- Licencia CC BY-SA 4.0: permite uso comercial, pero exige atribución y que las obras derivadas se distribuyan bajo la misma licencia (copyleft). Conviene revisar las implicaciones si el modelo se integra en un producto propietario.
- El formato de pesos es propietario de la librería hashner; no hay conversión documentada a safetensors, GGUF ni ONNX, lo que limita la portabilidad a otros ecosistemas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria independiente.
- No es un modelo generativo: no debe emplearse para tareas de razonamiento, resumen o diálogo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daescha/hashner-pt-pii
- Repositorio de la librería hashner: https://github.com/daescha/hashner
- Código de entrenamiento y preparación de datos: https://github.com/daescha/pii-distill
- Dataset OpenPII 1.5M (Ai4Privacy): https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- Dataset Wikipedia (Wikimedia): https://huggingface.co/datasets/wikimedia/wikipedia
- Modelo base spaCy `xx_ent_wiki_sm`: https://huggingface.co/spacy/xx_ent_wiki_sm
