# mradermacher/Kilic-Eye-0.8B-GGUF

## Resumen

Kilic-Eye-0.8B es un modelo de lenguaje especializado en ingeniería geotécnica, orientado a la extracción de información estructurada a partir de registros de sondeos (borehole logs) y documentación geológica. Está desarrollado por TUSTResearcher y esta ficha cubre la versión cuantizada en GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo y en entornos WebGPU.

El modelo parte de una arquitectura transformer derivada de la familia Qwen3.5 (según las etiquetas del repositorio) con aproximadamente 752 millones de parámetros totales. Su especialización es muy concreta: procesar documentos técnicos (con soporte OCR y multimodal, dado que el repositorio incluye ficheros mmproj) y producir salidas estructuradas validadas contra esquemas JSON, algo especialmente útil en flujos de digitalización de datos geotécnicos.

Es relevante ahora porque cubre un nicho poco atendido por los modelos generalistas: la conversión de registros de sondeo en papel o PDF a datos estructurados (ensayos SPT, descripciones de suelos, estratigrafía) con un modelo pequeño que cabe en GPU de consumo y con licencia Apache 2.0, lo que facilita su integración en pipelines de ingeniería civil y geología.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, según etiquetas del repo) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; además mmproj en Q8_0 y f16 |
| Idiomas soportados | en, ja, tr, nl |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de las etiquetas del repositorio, que apuntan a una base Qwen3.5. Se trata de un modelo denso de aproximadamente 752 millones de parámetros, con un componente multimodal (los ficheros mmproj indican soporte de entrada visual, coherente con las tareas de OCR y document AI declaradas). No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La especialización declarada se centra en ingeniería geotécnica y extracción de información estructurada: registros de sondeos, descripciones de suelos, ensayos SPT y generación de salidas conformes a esquemas JSON. Esta versión es una cuantización estática del modelo base TUSTResearcher/Kilic-Eye-0.8B, sin cuantizaciones ponderadas/imatrix disponibles en el momento de la publicación.

## Capacidades

- Generación de texto y extracción de información estructurada a partir de documentos técnicos.
- Salida conforme a esquemas JSON (structured output / json-schema).
- Procesamiento de documentos con OCR e información multimodal (soporte mmproj).
- Extracción de datos de registros de sondeo y perforación (borehole/boring logs).
- Interpretación de términos geotécnicos: ensayos SPT, descripción de suelos, estratigrafía.
- Capacidades multilingües limitadas a inglés, japonés, turco y neerlandés.
- Soporte de conversación multi-turno (etiqueta conversational).
- Compatibilidad con endpoints y despliegue en WebGPU.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Digitalización de registros de sondeo: el modelo convierte documentos escaneados o PDF de borehole logs en registros estructurados (profundidad, tipo de suelo, valores SPT), reduciendo la introducción manual de datos en estudios geotécnicos.
- Extracción de datos para modelos del terreno (ground models): a partir de descripciones textuales de estratigrafía, genera JSON que alimenta herramientas de modelado geotécnico y BIM civil.
- Procesamiento OCR de informes geológicos: combinado con su componente multimodal, extrae tablas y campos de informes técnicos en inglés, japonés, turco o neerlandés.
- Validación de esquemas en pipelines de ingeniería civil: al producir salidas conformes a JSON schema, se integra en flujos automatizados de control de calidad de datos de campo.
- Asistente de consulta técnica: responde preguntas sobre terminología geotécnica (SPT, clasificación de suelos) en conversaciones multi-turno para equipos de obra.
- Despliegue en el navegador o en estaciones de trabajo modestas: gracias a las cuantizaciones GGUF de 0,5-0,9 GB y al soporte WebGPU, puede ejecutarse en portátiles de campo sin GPU dedicada de gama alta.
- Preprocesado en pipelines de document AI: actúa como extractor especializado antes de un modelo mayor, reduciendo coste y latencia en la fase de estructuración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,9 GB con cuantizaciones Q2_K a Q8_0; 1,6 GB en f16; añadir 0,2-0,3 GB si se usa el componente multimodal (mmproj).
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM es suficiente; modelos como RTX 3060, RTX 4060 o superiores ofrecen margen sobrado. En entornos de servidor, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, y entornos compatibles con GGUF; soporte declarado para WebGPU y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (0,8B) se espera baja latencia en hardware consumer, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| Kilic-Eye-0.8B (esta ficha) | 752 M | no disponible | Geotecnia / document AI | Apache 2.0 | GGUF, safetensors |
| Qwen3.5 base (0.8B aprox.) | ~0.8 B | no disponible | Generalista | según variante | safetensors, GGUF |
| Modelos OCR/document AI generalistas | variable | variable | Document AI genérico | variable | variable |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas; la comparativa se limita a parámetros, licencia y especialización.

## Limitaciones y advertencias

- Modelo de nicho: su rendimiento fuera del dominio geotécnico y de extracción documental probablemente sea inferior al de modelos generalistas del mismo tamaño.
- Cobertura lingüística limitada a inglés, japonés, turco y neerlandés; el castellano no está declarado como idioma soportado.
- Riesgo de alucinación en la extracción de valores numéricos (profundidades, SPT); se recomienda validación posterior contra el documento original.
- No se han publicado benchmarks ni evaluación independiente en la información disponible, por lo que la calidad real no está verificada.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K) pueden degradar la fidelidad de la salida estructurada; para producción se recomienda Q5_K_M o superior.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene revisar las condiciones del modelo base TUSTResearcher/Kilic-Eye-0.8B y de la familia Qwen3.5 subyacente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Kilic-Eye-0.8B-GGUF
- Modelo base: https://huggingface.co/TUSTResearcher/Kilic-Eye-0.8B
- Página de descargas del cuantizador: https://hf.tst.eu/model#Kilic-Eye-0.8B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
