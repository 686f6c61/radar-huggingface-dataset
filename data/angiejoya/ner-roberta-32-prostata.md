# AngieJoya/NER-Roberta-32-prostata

## Resumen

NER-Roberta-32-prostata es un modelo de clasificación de tokens (token-classification) publicado en Hugging Face por el usuario AngieJoya. Por su nombre y su pipeline, está orientado a reconocimiento de entidades nombradas (NER) en el dominio clínico de próstata, presumiblemente para extraer entidades biomédicas de textos relacionados con cáncer de próstata. El repositorio se creó el 18 de diciembre de 2026 y no registra descargas ni "likes", lo que indica que es un modelo recién publicado y sin validación comunitaria.

Técnicamente se trata de un modelo basado en la arquitectura XLM-RoBERTa (tag `xlm-roberta`), con 558.864.407 parámetros en los pesos según los metadatos del Hub y un tamaño de repositorio de 2,3 GB. La model card es la plantilla autogenerada por Hugging Face y no contiene información sustantiva: ni datos de entrenamiento, ni métricas, ni licencia, ni idiomas declarados. Su relevancia actual es limitada y debe evaluarse con cautela: es un candidato a fine-tuning de NER biomédico en español, pero la ausencia total de documentación impide considerarlo listo para producción sin una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder, tag `xlm-roberta`) |
| Parametros totales | 558.864.407 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa base admite hasta 512 tokens, no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | no disponibles (el backbone XLM-RoBERTa es multilingüe, pero el fine-tuning no declara idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Tamano del repositorio | 2,3 GB |

## Arquitectura y entrenamiento

El modelo emplea un backbone XLM-RoBERTa, un transformer encoder multilingüe basado en RoBERTa con tokenización SentencePiece y vocabulario compartido entre idiomas. Con 558,8 millones de parámetros, el tamaño corresponde a una variante grande de la familia XLM-R (la configuración base de XLM-RoBERTa-large tiene ~560 M de parámetros), lo que encaja con un encoder profundo de 24 capas y dimensión oculta 1024. La cabeza de clasificación de tokens es la habitual para NER (una capa lineal sobre las representaciones contextuales que asigna una etiqueta BIO/BIOES a cada token).

No hay información disponible sobre el conjunto de datos de entrenamiento, el número de tokens, la composición del corpus, el régimen de entrenamiento (precisión, hiperparámetros, épocas) ni si se aplicó algún tipo de regularización o validación cruzada. Tampoco se documenta si el fine-tuning se hizo sobre corpus clínicos en español, en inglés o multilingües, ni el esquema de etiquetas utilizado. La única referencia técnica explícita en los metadatos es el paper de XLM-R (arXiv:1910.09700), que describe el preentrenamiento del backbone, no el fine-tuning de este modelo concreto.

## Capacidades

- Clasificación de tokens para reconocimiento de entidades nombradas (NER), orientada por el nombre del modelo al dominio de próstata.
- Extracción de entidades en texto clínico o biomédico (presumiblemente términos anatómicos, patológicos, tratamientos o biomarcadores), aunque el esquema exacto de etiquetas no está documentado.
- Herencia de las capacidades multilingües del backbone XLM-RoBERTa, si bien el fine-tuning puede haber reducido el rendimiento a un único idioma no declarado.
- Compatible con la librería `transformers` y con endpoints de inferencia del Hub (`endpoints_compatible`).
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso, visión ni audio: es un modelo exclusivamente discriminativo de etiquetado de tokens.

## Casos de uso

- Extracción de entidades en informes clínicos de urología: el modelo puede etiquetar menciones de anatomía prostática, hallazgos (por ejemplo, adenocarcinomas) y procedimientos en historiales electrónicos, siempre que se valide previamente su esquema de etiquetas y su precisión en el corpus objetivo.
- Poblado estructurado de registros oncológicos: a partir de notas de patología y biopsias, el modelo podría alimentar campos de una base de datos clínica (localización, grado, biomarcadores) mediante post-procesado de las secuencias BIO.
- Preanotación para revisión humana en proyectos de curación de datos: al ser un encoder grande, sirve como primer paso de etiquetado que un anotador clínico corrige, reduciendo el coste de anotación manual.
- Búsqueda semántica sobre literatura científica: indexar entidades prostáticas extraídas de resúmenes de PubMed para construir índices de recuperación por entidad.
- Monitorización de farmacovigilancia: detectar menciones de fármacos y eventos adversos en textos de próstata para alertar a revisores humanos.
- Pipeline de de-identificación asistida: combinado con un modelo de NER de datos personales, el etiquetado de entidades clínicas ayuda a separar información sensible de información clínica útil en documentos que deben anonimizarse.
- Evaluación comparativa de NER biomédico: como baseline de encoder grande multilingüe frente a modelos más pequeños (RoBERTa-base, BETO, BioBERT) en tareas de NER de próstata.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB solo para pesos (558,8 M × 4 bytes), más activaciones y overhead; en la práctica, entre 3 y 4 GB para secuencias de hasta 512 tokens.
- VRAM estimada en fp16/bf16: aproximadamente 1,1 GB de pesos, con un total realista de 2 a 3 GB incluyendo activaciones.
- VRAM estimada en int8: alrededor de 0,6 GB de pesos; en int4, unos 0,3 GB, aunque la cuantización de un encoder de clasificación de tokens requiere validar que no degrade las etiquetas.
- GPU recomendadas: cualquier GPU consumer moderna sirve; cabe con holgura en RTX 3060 12 GB, RTX 4070, RTX 4090, y también en GPUs de datacenter como A100, H100 o L4. En CPU es viable para inferencia por lotes pequeños, con latencia mayor.
- Opciones de despliegue: `transformers` con `pipeline("token-classification")`, servidores de inferencia compatibles con Hugging Face (TGI, endpoints del Hub), ONNX Runtime para optimización en CPU, y exportación a GGUF no está documentada para este repositorio.
- Latencia y throughput estimados: no disponibles; para un encoder de ~560 M de parámetros en una GPU moderna se espera un throughput de cientos a miles de secuencias cortas por segundo, pero no hay mediciones publicadas para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AngieJoya/NER-Roberta-32-prostata | 558,8 M | no disponible | NER (dominio próstata) | no disponible | Hugging Face, sin descargas |
| xlm-roberta-large (backbone base) | ~560 M | 512 tokens | Encoder multilingüe genérico | MIT (según el repositorio original de Facebook AI) | Ampliamente disponible |
| BETO (bert-base-spanish-wwm-cased) | ~110 M | 512 tokens | Encoder en español, base para NER | Apache 2.0 | Hugging Face, muy usado |
| RoBERTa-base biomédico (p. ej. BioMed-RoBERTa-base) | ~125 M | 512 tokens | Encoder biomédico en inglés | MIT/Apache según variante | Hugging Face |

La comparación es aproximada porque el modelo no publica métricas ni esquema de etiquetas. Frente a BETO o BioMed-RoBERTa, este modelo es entre 4 y 5 veces más grande, lo que implica mayor coste de inferencia y posible sobreajuste si el corpus de fine-tuning es pequeño. Frente al backbone xlm-roberta-large sin fine-tuning, la ventaja esperada es la especialización en el dominio, pero no está demostrada.

## Limitaciones y advertencias

- La model card está sin completar: no hay información sobre datos de entrenamiento, esquema de etiquetas, métricas ni procedencia del corpus, lo que impide evaluar su fiabilidad.
- Licencia no disponible: no se puede asumir uso comercial sin contactar con el autor; el uso en producción sanitaria requiere aclarar los términos legales.
- Idiomas no declarados: aunque el backbone XLM-RoBERTa es multilingüe, el fine-tuning puede haberse hecho en un solo idioma y degradar el rendimiento en otros.
- Riesgo de alucinación en el sentido de falsos positivos y falsos negativos en la extracción de entidades: sin métricas publicadas no se conoce su precisión ni su recall.
- Sesgos potenciales derivados del corpus clínico de entrenamiento (sesgo de género, de subpoblaciones o de centro hospitalario), no documentados.
- El nombre sugiere un dominio muy específico (próstata) y probablemente un esquema de etiquetas reducido; no debe usarse como NER biomédico general sin validación.
- Longitud de contexto no confirmada: si se hereda la de XLM-RoBERTa, los documentos largos deben trocearse en ventanas de 512 tokens, con riesgo de perder entidades en los límites.
- Modelo sin descargas ni validación comunitaria: cualquier uso en producción debe ir precedido de una evaluación propia sobre un conjunto etiquetado del dominio objetivo.
- El tamaño del repositorio (2,3 GB) es mayor de lo que sugieren los pesos en fp32, probablemente por incluir checkpoints intermedios u otros artefactos; conviene revisar el contenido antes de descargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/AngieJoya/NER-Roberta-32-prostata
- Paper de XLM-RoBERTa (referenciado en los tags): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental de Lacoste et al. (referenciada en la plantilla de la model card): https://mlco2.github.io/impact#compute
- Paper de Lacoste et al. (2019): https://arxiv.org/abs/1910.09700
