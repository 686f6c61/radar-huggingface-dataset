# mradermacher/BaichuanMed-OCR-72B-GGUF

## Resumen

BaichuanMed-OCR-72B-GGUF es la version cuantizada en formato GGUF de BaichuanMed-OCR-72B, un modelo multimodal especializado en OCR y procesamiento de documentos medicos, desarrollado originalmente por Baichuan Inc. y cuantizado por mradermacher. El modelo combina capacidades de vision por computador con comprension de texto para extraer, interpretar y estructurar informacion de imagenes y documentos clinicos, con soporte para ingles y chino.

Con 72.706.203.648 parametros (aproximadamente 72,7 mil millones), se trata de un modelo de gran escala disenado para tareas que requieren alta precision en la transcripcion y comprension de documentos medicos, como informes clinicos, recetas, resultados de laboratorio o historiales. Su relevancia actual radica en que permite desplegar localmente un modelo de OCR medico de gran tamano mediante cuantizacion GGUF, facilitando su uso en entornos con requisitos de privacidad de datos sanitarios.

Las cuantizaciones disponibles abarcan desde Q2_K (29,9 GB) hasta Q8_0 (77,4 GB), lo que permite ajustar el equilibrio entre calidad y requisitos de hardware segun el entorno de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con componente de vision) |
| Parametros totales | 72.706.203.648 (aproximadamente 72,7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (tambien disponibles variantes i1/imatrix en repositorio separado) |
| Idiomas soportados | en, zh |
| Licencia | other |
| Formato de pesos | GGUF (transformers como libreria declarada; el modelo base en formato Hugging Face) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. Los metadatos indican que se trata de un modelo multimodal especializado en ambito medico con capacidad de OCR, base sobre el modelo BaichuanMed-OCR-72B de Baichuan Inc. El etiquetado como multimodal implica la existencia de un codificador de vision acoplado a un modelo de lenguaje de 72,7 mil millones de parametros.

No se han especificado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas concretas. La cuantizacion GGUF ha sido realizada por mradermacher mediante un proceso de conversion tipo "hf" con cuantizacion de tensores de salida (output_tensor_quantised: 1), y existe una version con cuantizacion ponderada/imatrix publicada en un repositorio separado.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre documentos e imagenes, con aplicacion especifica al dominio medico.
- Procesamiento multimodal: combinacion de entrada visual y textual.
- Comprension de documentos clinicos, informes medicos y material sanitario.
- Generacion de texto conversacional (etiqueta "conversational" en metadatos).
- Soporte bilingue en ingles y chino.
- Compatible con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales adicionales (modo pensamiento, audio, etc.): no disponibles en la informacion proporcionada.

## Casos de uso

- Digitalizacion de historiales clinicos: el modelo puede extraer texto estructurado de informes medicos escaneados en ingles o chino, lo que resulta adecuado para proyectos de conversion de archivos fisicos a registros electronicos en entornos hospitalarios.
- Procesamiento de resultados de laboratorio: permite transcribir y comprender tablas y valores analiticos presentes en imagenes de informes, facilitando su incorporacion a sistemas de gestion clinica.
- Lectura de recetas y prescripciones: el modelo puede interpretar documentos manuscritos o impresos de prescripciones medicas, util para farmacias y sistemas de verificacion de medicacion.
- Extraccion de informacion de articulos cientificos medicos: al combinar OCR con comprension multimodal, puede procesar figuras, tablas y texto de publicaciones para su indexacion en bases de conocimiento.
- Analisis de imagenes diagnosticas con texto asociado: el modelo puede procesar imagenes que contengan anotaciones clinicas y generar descripciones o extraer datos relevantes para assistencia diagnostica.
- Despliegue local con requisitos de privacidad: la disponibilidad en GGUF permite ejecutar el modelo en infraestructura propia, lo que es adecuado para organizaciones sanitarias que deben cumplir normativas de proteccion de datos y no pueden enviar informacion de pacientes a servicios en la nube.
- Automatizacion de formularios medicos: puede extraer campos de formularios escaneados y convertirlos en datos estructurados para su volcado en bases de datos o sistemas de informacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (con overhead adicional para el componente de vision y contexto):
  - Q2_K: aproximadamente 30-34 GB.
  - Q3_K_S / Q3_K_M / Q3_K_L: aproximadamente 35-42 GB.
  - IQ4_XS: aproximadamente 40-45 GB.
  - Q4_K_S: aproximadamente 44-48 GB (recomendado por el autor como rapido).
  - Q4_K_M: aproximadamente 47-52 GB (recomendado por el autor como rapido).
  - Q5_K_S / Q5_K_M: aproximadamente 52-58 GB.
  - Q6_K: aproximadamente 64-68 GB.
  - Q8_0: aproximadamente 77-82 GB.
- GPU recomendadas: A100 80GB, H100 80GB, A6000 48GB (para cuantizaciones bajas Q2-Q3), o configuraciones multi-GPU para cuantizaciones medias y altas (Q4 a Q8).
- Cabida en GPU de consumo: las cuantizaciones Q2_K (29,9 GB) y Q3_K_S (34,6 GB) podrian ejecutarse en GPUs consumer de gama alta con 24-32 GB (RTX 3090, RTX 4090 con 24 GB requeririan offload parcial a CPU; configuraciones con 48 GB como RTX 6000 Ada permitirian Q3). Para cuantizaciones Q4 o superiores no es viable en una unica GPU consumer.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y sistemas compatibles con GGUF; para el modelo base sin cuantizar, transformers; vLLM y TGI no estan confirmados como soportados en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| BaichuanMed-OCR-72B-GGUF (este) | 72,7B | no disponible | other | GGUF | Modelo multimodal OCR medico, en/zh |
| BaichuanMed-OCR-72B (base) | 72,7B | no disponible | other | Hugging Face | Version original sin cuantizar |
| Otros modelos OCR/medicos comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos suficientes en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables de la misma categoria o tamano en la documentacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la informacion disponible; al ser un modelo entrenado principalmente en ingles y chino, su rendimiento en otros idiomas, incluido el espanol, puede ser limitado o inexistente.
- Riesgo de alucinacion: como todo modelo de lenguaje de gran escala, puede generar contenido incorrecto, especialmente en contextos medicos, donde errores de transcripcion o interpretacion pueden tener consecuencias criticas. En cualquier uso clinico, el modelo debe utilizarse con supervision humana.
- Limitaciones de contexto e idioma: solo soporta en y zh; la longitud de contexto no esta disponible, lo que limita la planificacion de documentos extensos.
- Restricciones de licencia: la licencia es "other" sin detalle en la informacion proporcionada, por lo que no se confirma si el uso comercial es libre; es necesario consultar la licencia del modelo base baichuan-inc/BaichuanMed-OCR-72B antes de un uso en produccion.
- Caveats para produccion: el repo ocupa 520,4 GB debido a las multiples cuantizaciones; las versiones Q5 y superiores estan divididas en dos archivos (part1of2, part2of2) y requieren concatenacion previa; el modelo no esta cuantizado con imatrix en este repositorio (disponible en repositorio separado), por lo que las cuantizaciones bajas (Q2/Q3) pueden degradar mas la calidad.
- Fecha de actualizacion reciente (2026-12-27) sugiere mantenimiento activo de las cuantizaciones, aunque las descargas registradas son bajas (294), lo que indica una adopcion limitada y menor validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/BaichuanMed-OCR-72B-GGUF
- Modelo base: https://huggingface.co/baichuan-inc/BaichuanMed-OCR-72B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/BaichuanMed-OCR-72B-i1-GGUF
- Pagina de resumen y descarga: https://hf.tst.eu/model#BaichuanMed-OCR-72B-GGUF
- Solicitudes de modelos / FAQ: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa de soporte del cuantizador: https://www.nethype.de/
