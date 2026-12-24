# khgngx/ner-vi-phoner

## Resumen

`khgngx/ner-vi-phoner` es un checkpoint de reconocimiento de entidades nombradas (NER) publicado por el usuario `khgngx` en Hugging Face, con arquitectura ELECTRA y cabecera de clasificación de tokens (`token-classification`). El nombre sugiere un modelo orientado a vietnamita y a la detección de números de teléfono, aunque la model card no confirma ni el idioma ni el esquema de etiquetas. No es un modelo generativo: produce etiquetas BIO/BIOES por token, lo que lo hace adecuado para extracción estructurada en pipelines de texto.

El checkpoint contiene 133.082.901 parámetros en un repositorio de 0,5 GB, lo que encaja con un ELECTRA-base (aproximadamente 110 M de parámetros del encoder más una cabecera de clasificación y, posiblemente, pesos en fp32). Se distribuye en formato `safetensors` y es compatible con `transformers` y con el protocolo de endpoints de Hugging Face.

Su relevancia es limitada pero concreta: permite disponer de un extractor de entidades ligero y desplegable en CPU, aunque la ausencia de documentación, licencia declarada y métricas de evaluación obliga a validarlo empíricamente antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (encoder transformer con preentrenamiento discriminativo), cabecera de clasificación de tokens |
| Parametros totales | 133.082.901 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los modelos ELECTRA-base suelen entrenarse con 512 tokens, pero no esta confirmado en este repositorio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el identificador sugiere vietnamita, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El tag `electra` y la referencia al paper `arxiv:1910.09700` indican que el backbone es un modelo ELECTRA, es decir, un transformer encoder entrenado con objetivos de detección de tokens reemplazados en lugar de masked language modeling. Sobre ese backbone se ha añadido una cabecera de clasificación por token típica del pipeline `token-classification`: una proyección lineal que, para cada posición de la secuencia, produce una distribución sobre el conjunto de etiquetas de entidad (habitualmente en formato BIO o BIOES).

No hay información en la model card sobre el corpus de ajuste fino, el esquema de etiquetas exacto, el número de tokens de entrenamiento, la presencia de técnicas de alineación (RLHF/DPO no aplica a un modelo discriminativo) ni hiperparámetros de entrenamiento. La model card es una plantilla automática sin secciones completadas. Tampoco se documenta si se aplicó poda, destilación o entrenamiento adicional con datos sintéticos para la detección de números de teléfono.

## Capacidades

- Clasificación de tokens a nivel de entidad: asignación de una etiqueta a cada token de la secuencia de entrada.
- Extracción de entidades nombradas, presumiblemente orientada a números de teléfono según el nombre del repositorio, aunque el esquema exacto no está documentado.
- Integración directa con `transformers` mediante `AutoModelForTokenClassification` y `AutoTokenizer`.
- Compatible con el protocolo de inferencia de los endpoints gestionados de Hugging Face (`endpoints_compatible`).
- No es un modelo generativo: no produce texto, no razona, no soporta tool calling ni agentes multi-paso.
- No dispone de modo de razonamiento («thinking») ni de capacidades multimodales.
- Capacidades multilingües: no confirmadas; el identificador apunta a vietnamita.

## Casos de uso

- Normalización de contactos: extraer números de teléfono de descripciones de perfil, formularios o correos y mapearlos a un campo estructurado antes de un proceso de CRM.
- Depuración de datos tabulares: procesar columnas de texto libre en hojas de cálculo para detectar teléfonos mal etiquetados o mezclados con otras entidades.
- Enriquecimiento de agendas empresariales: parsear directorios escaneados en texto y aislar los números de teléfono de direcciones y nombres.
- Enrutado de incidencias: identificar el teléfono de contacto en tickets de soporte para asignar la incidencia al canal correcto (llamada o correo).
- Anonimización previa a publicación de datos: localizar números de teléfono en un corpus para sustituirlos por marcadores antes de compartir el dataset.
- Validación de formularios web: aplicar el NER como comprobación adicional a una regex para confirmar que un campo contiene un teléfono plausible en texto libre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de evaluación (precisión, recall, F1 por entidad) ni datos sobre conjuntos de test.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (el checkpoint completo ocupa 0,5 GB); alrededor de 300-400 MB en fp16.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM sirve; una NVIDIA T4, RTX 3060, RTX 4090, A100 o H100 son más que suficientes y, de hecho, el modelo aprovechará mejor la CPU para cargas por lotes pequeños.
- Cabe holgadamente en GPU de consumo: sí, en cualquier GPU consumer moderna e, incluso, en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` con `pipeline("token-classification")`, TorchServe, BentoML, ONNX Runtime o `optimum`. `llama.cpp`, Ollama y vLLM no aplican (no es un modelo causal).
- Latencia y throughput estimados: no disponibles; para un ELECTRA-base con secuencias de 512 tokens se puede esperar del orden de decenas de milisegundos por pasada en una GPU moderna y varios cientos en CPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| khgngx/ner-vi-phoner | ELECTRA | 133 M | no disponible | no disponible | Hub de Hugging Face |
| `FPTAI/vibert-base-cased` (NER vietnamita) | BERT | ~110 M | 256-512 (según versión) | no disponible | Hub de Hugging Face |
| `NlpHUST/ner-vietnamese-electra-base` | ELECTRA | ~110 M | 256 | Apache-2.0 (según versión) | Hub de Hugging Face |

La comparativa es aproximada: los modelos alternativos citados son compatibles en tamaño y dominio (vietnamita), pero no se ha verificado en la información proporcionada que compartan esquema de etiquetas ni que el fine-tuning de `khgngx/ner-vi-phoner` esté realmente orientado al vietnamita.

## Limitaciones y advertencias

- La model card es una plantilla automática sin información útil: no se declara desarrollador real, corpus, esquema de etiquetas ni métricas.
- No hay licencia declarada en el repositorio. Sin licencia explícita, no se puede asumir permiso para uso comercial; habría que contactar con el autor.
- No se confirma el idioma de entrenamiento. El identificador (`vi`) sugiere vietnamita, pero no es una garantía; un uso con texto en castellano produciría probablemente resultados pobres.
- El esquema de etiquetas es desconocido: no se sabe si emite `PHONE`, `PHONE_NUMBER`, `B-`, `I-` u otras convenciones, lo que condiciona el post-procesamiento.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de falsos positivos al confundir cadenas numéricas (fechas, importes, identificadores) con teléfonos.
- No hay métricas publicadas, por lo que no puede justificarse su elección frente a alternativas sin evaluación propia sobre un conjunto de validación del dominio objetivo.
- Sesgos desconocidos: al no documentarse el corpus, no se puede evaluar cobertura por regiones, formatos internacionales (`+84`, `+34`, etc.) o longitudes de número.
- El estado del repositorio (0 descargas, 0 likes, creado y actualizado el mismo día) sugiere un experimento personal sin validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khgngx/ner-vi-phoner
- Paper de ELECTRA: https://arxiv.org/abs/1910.09700
- Calculadora de impacto de ML (citada en la model card): https://mlco2.github.io/impact
