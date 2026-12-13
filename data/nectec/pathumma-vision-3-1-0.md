# nectec/Pathumma-vision-3.1.0

## Resumen

Pathumma-vision-3.1.0 es un modelo de OCR y parsing de documentos tailandeses desarrollado por NECTEC (Centro Nacional de Electronica y Tecnologia Informatica de Tailandia). Toma como entrada la imagen de una pagina (escaneo, foto o pagina de PDF renderizada) y devuelve Markdown con el texto en orden de lectura, los encabezados y las tablas convertidas a HTML con celdas combinadas preservadas. Ademas, para cada bloque devuelve su bounding box y su clase de layout.

El modelo parte de nvidia/Nemotron-3.5-Parse, un modelo de 0,63 mil millones de parametros con encoder de vision y decoder de texto, sobre el que se ha realizado un fine-tuning completo con 83.547 imagenes de paginas y lineas tailandesas. La relevancia actual reside en que cubre un nicho poco atendido: el OCR estructurado de documentos tailandeses con tablas complejas, un idioma con alfabeto propio y escasez de recursos de parsing de alta calidad.

Con 630.800.504 parametros, un contexto de generacion de hasta 8.744 tokens nuevos por pagina y licencia OpenMDW-1.1, se posiciona como una alternativa especializada frente a modelos OCR genericos y frente al propio modelo base, al que supera en los conjuntos de prueba tailandeses publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-encoder + text-decoder (derivada de nvidia/Nemotron-3.5-Parse) |
| Parametros totales | 630.800.504 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; maximo de 8.744 tokens nuevos por pagina en generacion |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | tailandes (th), con ingles mezclado (en) |
| Licencia | OpenMDW-1.1 (tokenizer: MIT) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del base nvidia/Nemotron-3.5-Parse: un encoder de vision que procesa la imagen de la pagina y un decoder de texto autorregresivo que genera la salida estructurada. La generacion se controla mediante un prompt especializado que activa la prediccion de bounding boxes, clases de layout, salida en Markdown y texto dentro de imagenes. El post-procesado que renderiza el Markdown final proviene del codigo propio del modelo base, incluido en el directorio `nemotron_parse/`.

El entrenamiento consistio en un fine-tuning completo durante 2 epocas con learning rate 2e-5 (la mitad en el encoder de vision), sobre 4 GPU A100 de 40 GB durante unas 6 horas. El corpus consta de 83.547 imagenes con etiquetas exactas de texto: 15.749 paginas reales entrenadas con cajas (las etiquetas no traian cajas, por lo que se alinearon por similitud de texto con la lectura del modelo base, tomando siempre el texto de la etiqueta), 11.457 paginas sinteticas con cajas y 56.341 muestras entrenadas solo como Markdown (paginas sinteticas, lineas manuscritas y formularios). Los pesos publicados son una media por tensor de 70% pesos fine-tuneados y 30% pesos base, ya que los pesos puramente fine-tuneados obtenian peores resultados en conjuntos externos por bucles de repeticion. Se incorpora un loop guard (procesador de logits) que bloquea el token que perpetuaria un ciclo de hasta 32 tokens repetido al menos 12 veces.

## Capacidades

- OCR de texto tailandes en orden de lectura, con encabezados y estructura de parrafos.
- Reconocimiento de tablas con salida en HTML, preservando celdas combinadas.
- Deteccion de layout: bounding box y clase para cada bloque de la pagina.
- Extraccion de texto dentro de imagenes presentes en la pagina.
- Manejo de documentos mixtos tailandes-ingles.
- Procesamiento de escaneos, fotografias y paginas de PDF renderizadas.
- Salida estructurada en Markdown lista para downstream.
- Decodificacion controlada con loop guard para evitar repeticiones infinitas.
- Interfaz programatica (`ThaiOCR`) y CLI para procesar archivos o carpetas completas.

## Casos de uso

- Digitalizacion de archivos administrativos tailandeses: el modelo convierte escaneos de expedientes en Markdown estructurado, preservando tablas como HTML, lo que facilita su indexacion y busqueda posterior en sistemas de gestion documental.
- Extraccion de datos de facturas y formularios: gracias a la prediccion de bounding boxes y clases de layout, se pueden localizar campos concretos y alimentar pipelines de contabilidad o ERP con datos estructurados.
- Construccion de corpus para entrenamiento de LLM en tailandes: al producir Markdown limpio con tablas en HTML, el modelo sirve para generar datasets de alta calidad a partir de PDFs y escaneos.
- Accesibilidad y lectura asistida: la salida en orden de lectura con estructura de encabezados permite alimentar lectores de pantalla o sistemas de sintesis de voz para documentos tailandeses.
- Procesamiento por lotes de bibliotecas digitales: la CLI acepta carpetas completas y genera un `.md` por pagina, lo que permite digitalizar colecciones a gran escala con una sola GPU A100 a 7-9 segundos por pagina densa.
- Analisis de documentos financieros con tablas: el TEDS de 83,4 en Pathumma TableBench indica que es adecuado para extraer estados financieros y tablas contables con estructura compleja.
- Integracion en pipelines RAG: el Markdown resultante, con tablas en HTML y bloques delimitados, se puede fragmentar y vectorizar directamente para sistemas de recuperacion aumentada.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos con su propio script de evaluacion (no son los scorers oficiales de los benchmarks). Texto = 100 x (1 - CER) por pagina, promediado; tablas = TEDS. Mayor es mejor. Intervalos bootstrap del 95% entre parentesis.

| Conjunto de prueba | Metrica | Paginas | Pathumma-vision-3.1.0 | Nemotron-3.5-Parse (base) | OpenThai2.2-OCR-Markdown |
|---|---|---|---|---|---|
| SEA-DocBench (thai) | texto | 1.405 | 86,0 (84,8-87,1) | 85,2 | 84,6 |
| ThaiOCRBench, parsing de documentos | texto | 211 | 90,8 (88,9-92,4) | 76,8 | 88,2 |
| ThaiOCRBench, parsing de documentos | TEDS tablas | 118 | 74,2 (67,8-80,0) | 73,6 | 70,0 |
| ThaiOCRBench, tablas | TEDS tablas | 192 | 78,6 (74,6-82,3) | 75,1 | 72,6 |
| Pathumma DocBench | texto | 300 | 93,7 (91,6-95,5) | 91,6 | 92,8 |
| Pathumma TableBench | TEDS tablas | 299 | 83,4 (80,3-86,4) | 74,7 | 78,6 |

Notas del autor: la diferencia frente a OpenThai2.2-OCR-Markdown es claramente positiva en cinco de las seis filas; en TEDS de tablas de ThaiOCRBench el intervalo incluye cero (+4,2; de -1,5 a +10,3) y en Pathumma DocBench el margen es pequeno (+1,0; de +0,03 a +2,0). El 30% de pesos base se eligio mirando estos mismos conjuntos, lo que puede inflar ligeramente los resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo se ejecuta en bfloat16; con 0,63B parametros, los pesos ocupan aproximadamente 1,3 GB, mas memoria para el encoder de vision y las activaciones. No se especifica un minimo oficial, pero el autor indica que se necesita GPU.
- GPU probada por el autor: NVIDIA A100, con transformers 5.19, a 7-9 segundos por pagina en una muestra pequena de paginas de texto denso.
- Cabe en GPU de consumo: no confirmado por el autor; por tamano de pesos es plausible en tarjetas con 8 GB o mas, pero no hay validacion publicada.
- Opciones de despliegue: el modelo se distribuye con codigo propio (`thai_ocr.py`) sobre transformers; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 7-9 s por pagina densa en A100 segun el autor; no hay datos de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / limite | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pathumma-vision-3.1.0 | 0,63B | 8.744 tokens nuevos por pagina | OCR tailandes con layout y tablas | OpenMDW-1.1 | Hugging Face |
| nvidia/Nemotron-3.5-Parse (base) | 0,63B | no disponible | Parsing de documentos generico | no disponible | Hugging Face |
| OpenThai2.2-OCR-Markdown | no disponible | no disponible | OCR tailandes a Markdown | no disponible | no disponible |

Frente al modelo base, Pathumma mejora el texto en los tres conjuntos con metrica de texto (por ejemplo, 90,8 frente a 76,8 en ThaiOCRBench) y el TEDS en Pathumma TableBench (83,4 frente a 74,7). Frente a OpenThai2.2-OCR-Markdown, la ventaja es consistente en texto y en la mayoria de metricas de tablas, con la salvedad del intervalo que incluye cero en TEDS de ThaiOCRBench.

## Limitaciones y advertencias

- Algunas paginas no terminan de generarse ni con el loop guard: 6 de 2.409 paginas de prueba alcanzaron el limite de longitud; el campo `truncated` las marca y deben revisarse manualmente.
- Las paginas con secuencias largas de contenido identico (tablas vacias grandes, filas de casillas) son los puntos problematicos habituales.
- El loop guard intervino en aproximadamente el 1,5% de las paginas de prueba (36 de 2.409); desactivarlo puede degradar la calidad.
- Cargar los pesos con ajustes de generacion por defecto, en lugar de usar `thai_ocr.py`, produce peor calidad.
- Los benchmarks son del propio autor con su propio script, no con los scorers oficiales; no son comparables con cifras publicadas de otros modelos.
- El 30% de pesos base se selecciono mirando los mismos conjuntos de prueba, lo que puede inflar ligeramente los resultados.
- Entrenado principalmente con documentos tailandeses; el soporte de ingles es como idioma mezclado, no como OCR principal.
- No hay informacion publicada sobre sesgos, tasas de alucinacion en texto no visible ni comportamiento con documentos de otros alfabetos.
- La licencia OpenMDW-1.1 debe revisarse para uso comercial; el tokenizer tiene licencia MIT segun `TOKENIZER_ATTRIBUTION.md`.
- Los PDFs deben renderizarse a imagenes de pagina antes de la inferencia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nectec/Pathumma-vision-3.1.0
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse
