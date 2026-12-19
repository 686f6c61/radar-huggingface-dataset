# JoaoVCO/brgliner-pii-v1

## Resumen

brgliner-pii-v1 es un modelo de extracción de entidades (token-classification) especializado en la detección de datos personales brasileños en textos en portugués. Lo desarrolla JoaoVCO como parte del proyecto brazilian-gliner y consiste en un fine-tuning con LoRA del modelo base fastino/gliner2-privacy-filter-PII-multi, que a su vez se construye sobre un encoder mDeBERTa-v3-base de aproximadamente 205 millones de parámetros. El adapter LoRA ya está fusionado en los pesos publicados.

El modelo cubre un conjunto amplio de identificadores brasileños: CPF, CNPJ, RG, CNH, PIS, título de eleitor, cartão do SUS, OAB, placa de vehículo, RENAVAM, chave PIX, conta bancária y CEP, además de nombres, direcciones, teléfonos, correos electrónicos y fechas de nacimiento. Su relevancia práctica radica en que aborda requisitos de cumplimiento de la LGPD (Lei Geral de Proteção de Dados) para anonimización de documentos, y lo hace con un modelo ligero que se entrenó en una única GPU de consumo de 8 GB.

El entrenamiento se realizó íntegramente con datos sintéticos (6.002 textos de entrenamiento y 600 de validación), sin emplear textos reales con datos personales. El autor reporta un F1 exacto del 94,8 % y una tasa de fuga (entidades sin marcar) del 1,0 % en un conjunto de test congelado de 300 textos y 1.187 entidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2 sobre encoder mDeBERTa-v3-base (token-classification con prompts de etiquetas en lenguaje natural) |
| Parametros totales | ~205 millones (según model card; recuento de parámetros sin verificar en la plataforma) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el paquete brgliner gestiona ventanas para textos largos) |
| Idiomas soportados | portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,3 GB; incluye carpeta adapter/ con LoRA separado de 13 MB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GLiNER2, un enfoque de extracción de entidades zero-shot basado en un encoder tipo transformer (mDeBERTa-v3-base) que recibe descripciones en lenguaje natural de las etiquetas a detectar, en lugar de un conjunto fijo de clases entrenadas. Sobre el modelo base fastino/gliner2-privacy-filter-PII-multi se aplicó un ajuste LoRA con r=16 y alpha=32 sobre el encoder y las cabezas, lo que representa aproximadamente el 1 % de los pesos. El adapter se fusionó posteriormente en los pesos publicados, aunque el repositorio conserva el adapter separado para quien quiera seguir entrenando.

El entrenamiento utilizó el dataset sintético JoaoVCO/brgliner-pii-synthetic (6.002 textos de entrenamiento y 600 de validación), con valores generados con dígitos verificadores válidos y textos procedentes de modelos generativos, modelos de frase y el corpus jurídico LeNER-Br con los nombres sustituidos. Se entrenó durante 5 épocas (3.750 pasos), con lote 4 × acumulación 2, learning rate de 1e-5 en el encoder y 5e-4 en las cabezas, en precisión bf16. El checkpoint seleccionado fue el del paso 3.500, con un F1 de validación del 98,6 %. Todo el entrenamiento se ejecutó en una RTX 5050 Laptop de 8 GB en 58 minutos, con un pico de 6,4 GB de memoria.

Una particularidad técnica importante: el modelo fue entrenado con descripciones de etiquetas en inglés (por ejemplo, "Brazilian CPF individual taxpayer number"), por lo que al usarlo directamente con la librería gliner2 hay que proporcionar esas mismas descripciones. El paquete brgliner encapsula esta lógica y añade una capa de regex con verificación de dígitos verificadores, además de un anonimizador.

## Capacidades

- Extracción de entidades nombradas (NER) orientada a PII brasileña en portugués: CPF, CNPJ, RG, CNH, PIS/PASEP/NIT, título de eleitor, cartão do SUS, inscrição OAB, placa de veículo (antigua y Mercosur), RENAVAM, chave PIX, conta bancária, CEP, nombre de persona, dirección, teléfono, correo electrónico y fecha de nacimiento.
- Detección zero-shot mediante prompts de etiquetas en lenguaje natural (GLiNER2), lo que permite definir etiquetas adicionales sin reentrenar.
- Integración con una capa de regex y verificación de dígitos verificadores a través del paquete brgliner, que además corrige parte de los errores de etiquetado en identificadores numéricos.
- Anonimización de texto mediante el componente Anonymizer del paquete brgliner (estrategias como "tag" o "mask").
- Procesamiento de textos largos por ventanas, gestionado por el Detector del paquete brgliner.
- No dispone de capacidades de generación de texto, razonamiento general, código, matemáticas, visión, audio, tool calling ni agentes: es un modelo exclusivamente extractor.

## Casos de uso

- Anonimización de documentos para cumplimiento de la LGPD: el modelo detecta CPF, CNPJ, nombres, direcciones y teléfonos en textos en portugués, y el Anonymizer del paquete brgliner sustituye cada entidad por una etiqueta o máscara, permitiendo compartir documentos con terceros sin exponer datos personales.
- Desidentificación de expedientes jurídicos: con un F1 exacto del 94,8 % y una tasa de fuga del 1,0 % en el test del autor, el modelo es adecuado para preprocesar documentos legales antes de su publicación o análisis, complementado con la regex de processo_cnj que el paquete aporta.
- Enmascarado de registros de atención al cliente: en conversaciones o transcripciones en portugués, el modelo localiza teléfonos, correos, CPF y direcciones para redactarlos antes de almacenarlos o enviarlos a sistemas de analítica.
- Preprocesamiento para pipelines de datos de salud: detección de cartão do SUS, CPF y nombres en informes para anonimizar antes de entrenar modelos o realizar estudios agregados.
- Validación de formularios y bases de datos: el modelo puede señalar campos que contienen identificadores brasileños (PIS, CNH, título de eleitor, RENAVAM) para verificación posterior con la capa de regex y dígitos verificadores.
- Detección de claves PIX y cuentas bancarias en comunicaciones: útil en sistemas de prevención de fraude o en la redacción de correos y mensajes antes de su archivado.
- Etiquetado asistido para construir datasets de PII: al ser un modelo ligero (~205 M de parámetros) y ejecutable en GPU de consumo, sirve para preanotar grandes volúmenes de texto en portugués que luego se revisan manualmente.

## Benchmarks y rendimiento

El autor publica resultados sobre un test congelado de 300 textos y 1.187 entidades, generado con un LLM distinto al usado en entrenamiento (qwen3:8b frente a gemma3:4b) y con 46 textos escritos a mano. La métrica "exacto" exige el mismo rótulo y los mismos límites de la entidad; "vazamento" (fuga) mide entidades que quedan sin ninguna marca, lo relevante para anonimización.

| Sistema | F1 exacto | Fuga |
|---|---|---|
| fastino/gliner2-privacy-filter-PII-multi sin ajuste (prompts en descripción) | 78,2 % | 10,7 % |
| regex + el mismo modelo sin ajuste | 93,9 % | 5,1 % |
| brgliner-pii-v1 (+ regex solo en processo_cnj) | 94,8 % | 1,0 % |

Recall exacto por rótulo en el test: cpf 97,3 · cnpj 100 · rg 97,7 · cnh 69,2 · pis 100 · titulo_eleitor 71,4 · cns 70,5 · oab 100 · placa 100 · renavam 100 · chave_pix 100 · conta_bancaria 100 · cep 100 · person 98,1 · address 98,9 · phone 99,0 · email 97,5 · birth_date 100.

El autor señala que los errores en cnh, titulo_eleitor y cns son casi todos de rótulo y no de detección: de 125 entidades de esos tres tipos, solo 5 quedaron sin marcar, y el modelo a veces confunde unos números largos sin puntuación con otros o con CPF, PIS y CNPJ. La corrección mediante regex del Detector del paquete se diseñó observando estos errores, por lo que el autor indica que aún no dispone de una cifra honesta de mejora y que hace falta un test nuevo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. El entrenamiento con LoRA consumió un pico de 6,4 GB en una GPU de 8 GB; la inferencia de un encoder de ~205 M de parámetros en bf16 debería situarse en el rango de 1-2 GB, aunque esta cifra no está confirmada por el autor.
- GPU recomendadas: no disponible. El propio autor entrenó en una RTX 5050 Laptop de 8 GB, lo que sugiere que cualquier GPU de consumo con al menos 8 GB es suficiente para el ajuste, y previsiblemente también para la inferencia.
- Cabe en GPU de consumo: sí, según la evidencia del entrenamiento en una RTX 5050 Laptop de 8 GB.
- Opciones de despliegue: librería gliner2 (AutoExtractor), paquete brgliner con Detector y Anonymizer, y línea de comandos brgliner --model JoaoVCO/brgliner-pii-v1 --strategy mask. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.
- Existe un notebook de demostración en Google Colab para probar el modelo sin instalación local.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 exacto en test del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brgliner-pii-v1 | ~205 M | no disponible | 94,8 % (con regex en processo_cnj) | Apache 2.0 | Hugging Face (JoaoVCO/brgliner-pii-v1) |
| fastino/gliner2-privacy-filter-PII-multi (sin ajuste) | ~205 M (mismo encoder base) | no disponible | 78,2 % | Apache 2.0 | Hugging Face (fastino/gliner2-privacy-filter-PII-multi) |
| regex + fastino/gliner2-privacy-filter-PII-multi sin ajuste | ~205 M | no disponible | 93,9 % | Apache 2.0 | Combinación de librerías |

No se dispone en la información proporcionada de otros modelos comparables especializados en PII brasileña con los que establecer una comparativa adicional.

## Limitaciones y advertencias

- Datos sintéticos: no se usó ningún texto real con datos personales. Los valores son generados (con dígitos verificadores válidos) y los textos provienen de modelos, modelos de frase y LeNER-Br con nombres sustituidos. El autor advierte que el texto real es más desordenado y que cabe esperar cifras inferiores a las del test publicado.
- Sesgo en fechas: en los datos de entrenamiento de esta versión casi toda fecha antigua era fecha de nacimiento, y el modelo aprendió el atajo "año antiguo = nacimiento". Una fecha de contrato de 1998 puede marcarse como birth_date. El autor indica que la próxima versión corrige esto.
- Confusión entre identificadores numéricos: cnh, titulo_eleitor y cns presentan recall exacto bajo (69,2 %, 71,4 % y 70,5 % respectivamente), con errores mayoritariamente de rótulo entre números largos sin puntuación; el Detector del paquete corrige parte con regex, pero esa corrección se diseñó sobre el mismo test y no tiene aún una evaluación independiente.
- Dependencia de descripciones en inglés: el modelo fue entrenado con descripciones de etiquetas en inglés; si se usa directamente con gliner2 hay que proporcionar esas descripciones, y el paquete brgliner las encapsula.
- Cobertura lingüística limitada al portugués y a identificadores brasileños; no está pensado para otros idiomas ni para PII de otras jurisdicciones.
- Riesgo de fuga residual: aunque la tasa de fuga reportada es del 1,0 %, en un contexto de anonimización cualquier entidad no marcada puede implicar una exposición de datos; se recomienda validación humana o capas adicionales en flujos de producción.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base fastino/gliner2-privacy-filter-PII-multi.
- Número de descargas muy bajo (33) y sin likes en el momento de la consulta, lo que indica un modelo reciente y con poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JoaoVCO/brgliner-pii-v1
- Modelo base: https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi
- Dataset de entrenamiento: https://huggingface.co/datasets/JoaoVCO/brgliner-pii-synthetic
- Repositorio del proyecto brazilian-gliner: https://github.com/jvecodev/brazilian-gliner
- Etiquetas del paquete (labels.py): https://github.com/jvecodev/brazilian-gliner/blob/main/src/brgliner/labels.py
- Notebook de demostración en Google Colab: https://colab.research.google.com/github/jvecodev/brazilian-gliner/blob/main/notebooks/brgliner_demo.ipynb
