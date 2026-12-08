# chungryeung/korean-pii-koelectra-small-ner-komask

## Resumen

KoMask Korean PII KoELECTRA-small NER es un modelo de reconocimiento de entidades nombradas (NER) especializado en la detección de información personal identificable (PII) en textos coreanos. Lo desarrolla el autor independiente ChungRyeung dentro del proyecto KoMask, y su propósito es servir como motor de anonimización y redacción de datos personales en pipelines de privacidad que deban ejecutarse en entornos aislados y sin GPU.

El modelo parte de `monologg/koelectra-small-v3-discriminator` (14,06 millones de parámetros) y se entrena mediante destilación de conocimiento por divergencia KL desde un profesor `monologg/koelectra-base-v3-discriminator` (110 millones) que comparte tokenizador. Detecta 19 tipos de PII mapeados a 39 etiquetas BIO, desde identificadores de alto riesgo (número de residente, pasaporte, tarjeta de crédito) hasta entidades contextuales (nombre, dirección, organización, cargo).

Su relevancia actual reside en tres factores: se distribuye en dos formatos (safetensors para `transformers` y ONNX QInt8 de 14,58 MB para CPU pura con latencia de 2,39 ms por frase), se ha entrenado exclusivamente con datos sintéticos en entorno limpio sin PII real, y su licencia Apache-2.0 permite uso comercial y redistribución privada. Está pensado para despliegues de privacidad en producción donde el coste por inferencia y la residencia de datos son críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (transformer encoder con preentrenamiento tipo discriminador), variante small de KoELECTRA-v3 |
| Parametros totales | 14.066.215 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (tokenizador WordPiece coreano de 35.000 tokens; la model card no declara longitud máxima) |
| Tipos de cuantizacion | QInt8 (ONNX int8); pesos safetensors en precisión original |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model_int8.onnx) |

## Arquitectura y entrenamiento

El modelo es un encoder ELECTRA en configuración small, con 14 millones de parámetros y tokenizador WordPiece coreano de 35.000 unidades compartido con el profesor. El entrenamiento sigue un esquema de destilación de conocimiento por divergencia KL: un `koelectra-base-v3-discriminator` de 110 millones afinado para NER de PII actúa como profesor y transfiere sus distribuciones de salida al estudiante small, lo que permite retener buena parte de la capacidad de detección con una fracción del coste computacional.

Los datos de entrenamiento son íntegramente sintéticos y se generaron en entorno limpio (clean-room), sin PII real. El corpus combina documentos coreanos sintéticos, ruido de error de reconocimiento óptico generado con RapidOCR (PP-OCRv5_mobile) y un 28% de hard negatives, lo que busca mejorar la robustez frente a falsos positivos en textos escaneados. No se documenta en la información disponible el número exacto de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO (en una tarea de etiquetado secuencial no serían el mecanismo habitual). La innovación principal es la combinación de destilación, cuantización int8 y entrenamiento con ruido OCR para llevar un NER de PII a CPU con latencia de milisegundos.

## Capacidades

- Reconocimiento de entidades nombradas de PII en coreano con 39 etiquetas BIO que cubren 19 tipos de entidad.
- Detección de identificadores de alto riesgo (Tier-1): número de residente (RRN), número de registro de extranjero (FGN), pasaporte, permiso de conducir y tarjeta de crédito.
- Detección de PII contextual y no estructurada (Tier-2): nombre de persona, teléfono, correo electrónico, dirección completa o parcial, cuenta bancaria, número de registro de empresa, número de registro corporativo, matrícula de vehículo, fecha de nacimiento, organización, cargo, identificador de empleado o estudiante o paciente, identificador de usuario e IPv4/IPv6/MAC.
- Inferencia en CPU pura mediante ONNX QInt8 sin dependencia de PyTorch (14,58 MB, 2,39 ms por frase).
- Ejecución en pipeline estándar de `transformers` con `aggregation_strategy="simple"` para agrupar subtokens en entidades.
- No soporta tool calling, function calling, agentes multi-paso ni generación de texto: es un modelo exclusivamente de clasificación de tokens.
- Sin capacidades multimodales (visión, audio) ni modo de razonamiento extendido.

## Casos de uso

- Redacción de PII en pipelines de atención al cliente: el modelo etiqueta nombres, teléfonos, direcciones y números de cuenta en transcripciones o correos antes de almacenarlos o enviarlos a sistemas analíticos, con una latencia de 2,39 ms por frase que permite procesar en línea sin GPU.
- Anonimización previa a entrenamiento de modelos: se usa como filtro sobre corpus coreanos para sustituir entidades personales antes de construir datasets de ajuste fino, reduciendo el riesgo de memorización de PII.
- Cumplimiento normativo en procesamiento documental: integrado en pipelines de digitalización con OCR, detecta identificadores de alto riesgo (RRN, pasaporte, tarjeta) en documentos escaneados; su entrenamiento con ruido RapidOCR lo hace adecuado para texto con errores de reconocimiento.
- Enmascarado en registros sanitarios y de recursos humanos: identifica números de paciente o de empleado, nombres y fechas de nacimiento en textos clínicos o expedientes internos antes de exportarlos a terceros.
- Despliegue en el borde o en entornos aislados: al caber en 14,58 MB y ejecutarse con ONNX Runtime en CPU, puede embeberse en servicios on-premise o dispositivos sin conectividad, donde no se permite enviar datos a la nube.
- Capa de preprocesado para moderación y auditoría: combinado con un motor de reglas y checksums, actúa como primera pasada de detección de PII en logs de aplicaciones y sistemas de mensajería, marcando los tramos dudosos para revisión manual.
- Procesamiento por lotes de gran volumen: el bajo coste por inferencia permite recorrer millones de documentos coreanos en infraestructura CPU convencional, reservando GPU para otras tareas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea / conjunto | Metrica | Valor |
|---|---|---|
| Korean PII NER, test clean-room 39-BIO sintetico + RapidOCR (4.095 muestras) | Entity Micro F1 (%) | 96,02 |
| Korean PII NER, mismo conjunto | Entity Micro Recall (%) | 97,88 |
| Korean PII NER, mismo conjunto | Entity Micro Precision (%) | 94,23 |

La model card añade cifras complementarias no incluidas en el model-index: sobre el test group-split no observado (4.095 casos) con ONNX QInt8, recall 98,01%, precision 95,52% y F1 96,75%, con entidades no estructuradas clave como PERSON 99,8%, ADDRESS 99,7%, ORG 100% y TITLE 100%. En la evaluación híbrida OOD (7.900 casos) se declara un aumento del recall en texto libre no estructurado del 0,00% al 97,79% frente a regex sola, y un recall global de Tier-2 del 99,53%. No se han publicado comparaciones con otros modelos NER de PII coreanos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo safetensors ocupa aproximadamente 56 MB en fp32 (14,06 M de parámetros) y el ONNX QInt8 unos 14,58 MB.
- GPU recomendadas: innecesarias; cualquier GPU con más de 1 GB permitiría ejecutarlo, pero el diseño está orientado a CPU.
- Cabe en cualquier CPU consumer moderna; el autor reporta 2,39 ms por frase con 4 hilos en ONNX Runtime.
- Opciones de despliegue: `transformers` pipeline (PyTorch), ONNX Runtime con el script `inference_onnx.py` incluido, y exportación a otros runtimes ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un encoder de clasificación de tokens).
- Throughput estimado: no disponible de forma agregada; a partir de la latencia declarada, del orden de varios cientos de frases por segundo por núcleo con 4 hilos, dependiendo de la longitud de la frase.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| KoMask Korean PII KoELECTRA-small NER (este modelo) | 14,06 M | no disponible | NER de PII coreano (39 BIO) | Apache-2.0 | ONNX QInt8 para CPU, entrenamiento sintético |
| `monologg/koelectra-small-v3-discriminator` (base) | ~14 M | no disponible | Modelo de representaciones coreano | Apache-2.0 | No es un NER de PII; requiere ajuste fino |
| `monologg/koelectra-base-v3-discriminator` (profesor) | ~110 M | no disponible | Modelo de representaciones coreano | Apache-2.0 | Usado como profesor en la destilación; mayor coste |
| Otros NER de PII coreanos | no disponible | no disponible | NER de PII | no disponible | No se dispone de comparativas publicadas en la información |

## Limitaciones y advertencias

- Brecha de dominio: el entrenamiento usa datos sintéticos y ruido OCR simulado; el rendimiento puede degradarse con jerga no estándar, neologismos, OCR muy deteriorado o nombres extranjeros transliterados poco frecuentes. Se recomienda validar con muestras reales antes de producción.
- Modelo exclusivamente coreano: el tokenizador KoELECTRA-v3 no está pensado para inglés ni otros idiomas; no debe usarse en documentos multilingües sin un modelo complementario.
- Sin checksums ni listas blancas: no valida Luhn, dígitos de control de RRN o de número de empresa, ni excluye correos genéricos (`noreply@`) o números de atención al cliente (`1588-`). Debe combinarse con un motor de reglas y checksums, y marcar los tramos inciertos para revisión manual.
- Riesgo de falsos negativos y de alucinación de entidades: al ser un clasificador puramente neuronal, puede omitir PII ofuscada o etiquetar como entidad texto que no lo es; no hay garantía de cobertura.
- Sin garantía legal: es una herramienta auxiliar de reducción de riesgo; no garantiza por sí sola el cumplimiento de la ley coreana de protección de datos personales (PIPA), el RGPD ni otras normativas.
- Obligación de atribución: la licencia Apache-2.0 exige conservar los ficheros `LICENSE` y `NOTICE` y citar al autor ChungRyeung (KoMask) y el repositorio de origen en cualquier redistribución o trabajo derivado.
- Sin datos de benchmarks verificados de forma independiente: las cifras proceden del autor y están marcadas como no verificadas en el model-index.
- Sin información sobre longitud máxima de secuencia ni sobre sesgos demográficos específicos más allá de la limitación de dominio declarada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chungryeung/korean-pii-koelectra-small-ner-komask
- Repositorio GitHub del proyecto: https://github.com/ChungRyeung/korean-pii-redactor-komask
- Modelo base small: https://huggingface.co/monologg/koelectra-small-v3-discriminator
- Modelo base (profesor) base: https://huggingface.co/monologg/koelectra-base-v3-discriminator
- Repositorio KoELECTRA: https://github.com/monologg/KoELECTRA
- Paper ELECTRA (Clark et al., ICLR 2020): https://arxiv.org/abs/2003.10555
- Paper Knowledge Distillation (Hinton et al., 2015): https://arxiv.org/abs/1503.02531
- RapidOCR (generación de ruido OCR): https://github.com/RapidAI/RapidOCR
