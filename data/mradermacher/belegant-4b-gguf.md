# mradermacher/belegant-4b-GGUF

## Resumen

`mradermacher/belegant-4b-GGUF` es la version cuantizada en formato GGUF del modelo `keyvan-ai/belegant-4b`, un modelo multimodal de vision y lenguaje orientado a OCR y procesamiento de documentos financieros (facturas, recibos, facturas electronicas, ZUGFeRD, QR-Bill). Lo publica mradermacher, un conocido cuantizador de la comunidad open source, y esta pensado para ejecutarse localmente con llama.cpp y derivados (Ollama, LM Studio, etc.).

El modelo base cuenta con aproximadamente 4.205 millones de parametros y esta especializado en el espacio documental de Europa continental: sus idiomas declarados son aleman, frances e italiano, lo que encaja con formatos como ZUGFeRD (factura electronica hibrida alemana) y QR-Bill (estandar suizo de pago). La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas.

Su relevancia practica radica en ofrecer una alternativa local y ligera (2-5 GB en cuantizaciones habituales) para pipelines de extraccion de datos de facturas y recibos, sin depender de APIs externas ni de modelos de vision de gran tamano. El repositorio GGUF incluye tambien los ficheros `mmproj` necesarios para el procesamiento de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal vision-lenguaje; arquitectura base no especificada en la informacion) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | aleman (de), frances (fr), italiano (it) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transformers en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (no se especifica si es un transformer denso, hibrido o si emplea un encoder de vision concreto). Los metadatos del Hub indican que el modelo es multimodal (`vision` en las etiquetas) y que el repositorio GGUF incluye ficheros `mmproj` (multi-modal projection) en Q8_0 y f16, lo que confirma que existe un componente de proyeccion visual para procesar imagenes junto con texto.

Tampoco se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO u otras tecnicas de alineacion. La especializacion declarada (OCR de facturas, recibos, facturas electronicas, ZUGFeRD, QR-Bill) sugiere un entrenamiento o ajuste fino sobre documentos financieros europeos, pero no hay cifras ni detalles verificables en la ficha proporcionada.

## Capacidades

- Procesamiento de documentos: OCR y extraccion de informacion de facturas, recibos, facturas electronicas, ZUGFeRD y QR-Bill.
- Vision: el modelo es multimodal y acepta imagenes como entrada (requiere cargar el fichero `mmproj` correspondiente).
- Generacion de texto conversacional (etiqueta `conversational` en el Hub).
- Capacidades multilingues limitadas a aleman, frances e italiano.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Modo thinking o etiquetas think: no disponible en la informacion.
- Audio: no disponible.

## Casos de uso

- Extraccion automatizada de datos de facturas: el modelo puede procesar imagenes de facturas (alemanas, francesas o italianas) y devolver campos estructurados como importe, fecha, emisor o numero de factura, gracias a su especializacion en document AI y su componente de vision.
- Digitalizacion de recibos de gastos: en aplicaciones de gestion de gastos o contabilidad, el modelo puede leer tickets y recibos en imagen y convertirlos en registros estructurados, ejecutandose localmente en cuantizaciones Q4_K_S o Q4_K_M de unos 2,7-2,8 GB.
- Procesamiento de facturas electronicas ZUGFeRD: al estar entrenado para este formato hibrido (PDF con XML embebido), puede extraer y normalizar informacion de facturas electronicas alemanas en un pipeline de facturacion.
- Lectura de QR-Bill suizas: el modelo esta etiquetado para QR-Bill, el estandar suizo de facturas con codigo QR, lo que permite integrarlo en flujos de pago o conciliacion bancaria.
- Pipelines de OCR en entornos con requisitos de privacidad: al poder ejecutarse con llama.cpp u Ollama en hardware local, es adecuado para procesar documentos financieros sensibles sin enviar imagenes a APIs externas.
- Clasificacion y enrutado documental: puede usarse como primer paso para identificar el tipo de documento (factura, recibo, factura electronica) y decidir a que proceso interno derivarlo, aprovechando su caracter conversacional.
- Asistencia en back-office contable multilingue: para equipos que operan en Alemania, Francia e Italia, el modelo cubre los tres idiomas declarados en un unico despliegue ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, segun cuantizacion): Q2_K ~2,1 GB; Q4_K_S / IQ4_XS ~2,7 GB; Q4_K_M ~2,8 GB; Q5_K_M ~3,2 GB; Q6_K ~3,6 GB; Q8_0 ~4,6 GB; f16 ~8,5 GB. A esto hay que sumar el fichero `mmproj` (0,5 GB en Q8_0 o 0,8 GB en f16) para el procesamiento de imagenes, mas el margen para la cache KV.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM es suficiente para cuantizaciones Q4-Q5 con vision; para Q8_0 o f16 se recomienda 8-12 GB. En entornos de servidor, A100, H100 o L40S permiten mayor concurrencia y throughput, aunque el modelo es pequeno y no las requiere.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, e incluso en GPUs de 6-8 GB con cuantizaciones Q4.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y servidores compatibles con GGUF como llama-cpp-python o text-generation-webui. Para el modelo base en transformers se usaria la libreria transformers con los pesos originales.
- Latencia y throughput estimados: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| belegant-4b (este, GGUF) | ~4,2 B | no disponible | de, fr, it | Apache 2.0 | GGUF |
| Modelos OCR/document AI comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos sobre modelos alternativos de la misma categoria (OCR documental multilingue europeo de ~4 B) para establecer una comparativa cuantitativa fiable. Las alternativas habituales del espacio (modelos de vision-lenguaje genericos de 2-8 B) no estan documentadas en esta ficha y no se comparan aqui para no introducir datos no verificados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion; al estar especializado en documentos financieros de Alemania, Francia e Italia, su comportamiento fuera de ese dominio (otros tipos de documento, otros idiomas) es incierto.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar campos o cifras en la extraccion de documentos; en produccion conviene validar los campos extraidos con reglas o comprobaciones de consistencia (sumas, formatos de fecha, checksums de QR-Bill).
- Limitaciones de contexto e idioma: solo se declaran aleman, frances e italiano; no hay datos sobre la longitud de contexto soportada, lo que es relevante para documentos largos o multipagina.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene revisar la licencia del modelo base `keyvan-ai/belegant-4b` por si hubiera condiciones adicionales no reflejadas en esta ficha.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la precision en tareas de OCR/extraccion; se recomienda Q4_K_M o superior para uso real. El repositorio ocupa 40,3 GB en total por incluir todas las cuantizaciones, pero solo hay que descargar el fichero GGUF y el `mmproj` elegidos. El modelo fue creado en diciembre de 2026 con 0 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.
- No se ha publicado informacion sobre benchmarks, contexto o arquitectura interna, lo que dificulta evaluar su calidad frente a alternativas antes de desplegarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/belegant-4b-GGUF
- Modelo base: https://huggingface.co/keyvan-ai/belegant-4b
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/belegant-4b-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#belegant-4b-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de comparacion de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
