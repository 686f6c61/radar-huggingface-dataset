# cstr/nuqta-arabic-ocr-4b-crispembed-gguf

## Resumen

Nuqta Arabic OCR 4B es un modelo multimodal de reconocimiento optico de caracteres (OCR) especializado en arabe, afinado por Salah AlHaismawi sobre una base Qwen3.5 y con un tamano de pesos de aproximadamente 4750 millones de parametros (4,754.234.880 segun los metadatos del Hub). Esta publicacion concreta, `cstr/nuqta-arabic-ocr-4b-crispembed-gguf`, es una conversion experimental a formato GGUF realizada por CrispEmbed orientada a ejecucion en CPU, en la que se ha excluido la cabeza de prediccion multi-token del checkpoint BF16 original y se han aplicado sobrescrituras de precision mixta por tensor.

El modelo resuelve la extraccion de texto arabe desde imagenes (PNG acotados en las pruebas de paridad del autor) combinando pesos de decodificador y de vision en el mismo fichero GGUF. Es relevante ahora porque permite desplegar un OCR arabigo de 4B en entornos sin GPU, aunque con caveats importantes: requiere un cargador especifico y experimental (CrispEmbed Nuqta loader) junto con el fichero `nuqta-4b-tokenizer.json` en el mismo directorio, y la propia model card advierte de que los saltos de linea, el orden de lectura y la precision de los tensores intermedios son experimentales.

Se trata de un repositorio con 0 descargas y 0 likes en el momento de la consulta, publicado el 28 de diciembre de 2026 y actualizado el mismo dia, con un tamano de 6,6 GB. La licencia declarada es Apache 2.0 y el unico idioma soportado segun las etiquetas es arabe (`ar`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador + torre de vision), derivada de Qwen3.5; no se detalla la configuracion exacta en la informacion disponible |
| Parametros totales | 4.754.234.880 (segun metadatos de pesos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con sobrescrituras de precision mixta por tensor (experimental, orientada a CPU); no se listan los niveles concretos (Q4_K_M, Q8_0, etc.) |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 6,6 GB); tokenizer sin modificar, en `nuqta-4b-tokenizer.json` |
| Modelo base | SalahALHaismawi/Nuqta-Arabic-OCR-4B (checkpoint BF16, revision `fc8aea831e4280bbe6bd34418ad7d4bcd321e516`) |
| Cabeza de prediccion multi-token | Excluida en la conversion GGUF |
| Tamano del repositorio | 6,6 GB |
| Manifiesto de ficheros | `artifacts.json` con digests SHA-256 y tamanos |

## Arquitectura y entrenamiento

El checkpoint original, `SalahALHaismawi/Nuqta-Arabic-OCR-4B`, es un ajuste fino de Qwen3.5 orientado a OCR en arabe. La model card disponible no detalla la configuracion de capas, el numero de cabezas de atencion, la resolucion de entrada de vision ni la longitud de contexto del modelo. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de alineacion como RLHF o DPO.

La publicacion de CrispEmbed es exclusivamente una conversion de formato y precision: toma el checkpoint BF16 fijado a una revision concreta, lo convierte a GGUF, elimina la cabeza de prediccion multi-token (una tecnica de decodificacion especulativa presente en modelos tipo Qwen) y aplica sobrescrituras de precision mixta por tensor. El tokenizer no se modifica. Los pesos del decodificador y de la torre de vision se almacenan juntos en el mismo fichero, lo que simplifica el despliegue pero obliga a usar el cargador Nuqta especifico de CrispEmbed. Las pruebas de paridad de referencia se realizaron con imagenes PNG de tamano acotado, y el autor califica como experimental la precision de los tensores intermedios, los saltos de linea y el orden de lectura, es decir, los elementos que mas afectan a la fidelidad del texto extraido de documentos arabes.

## Capacidades

- OCR en arabe: extraccion de texto a partir de imagenes, con decodificador y torre de vision integrados en un unico GGUF.
- Reconocimiento de documento completo, con consideraciones experimentales sobre saltos de linea y orden de lectura (de derecha a izquierda).
- Inferencia en CPU gracias a la cuantizacion GGUF de precision mixta (el autor la califica como experimental).
- Suporte de un unico idioma declarado: arabe.
- Capacidades de tool calling, function calling, agentes, razonamiento multi-paso, generacion general de codigo o matematicas: no disponibles o no documentadas para este afinamiento concreto de OCR.
- Vision: integrada para la tarea de OCR, sin otras capacidades visuales documentadas (VQA, deteccion, grounded captioning no se mencionan).
- Sin modo de pensamiento (thinking) documentado ni etiquetas think en la model card.

## Casos de uso

- Digitalizacion de archivos y publicaciones periodicas arabes en sistemas con CPU: el modelo convierte imagenes de pagina a texto aprovechando la integracion de vision y decodificador en un unico GGUF, lo que reduce la complejidad del pipeline de despliegue.
- Extraccion de texto de formularios y documentos administrativos arabes: con PNG de entrada de tamano acotado (formato validado en las pruebas de paridad), permite poblar bases de datos documentales sin depender de GPU.
- Indexacion y busqueda full-text en corpus arabes: el texto OCR extraido alimenta motores de busqueda o bases vectoriales; es adecuado porque el idioma unico del modelo evita confusiones con otros alfabetos.
- Pipelines de OCR en servidores sin GPU ni servicios en la nube: la cuantizacion GGUF orientada a CPU permite procesar lotes de imagenes en entornos con restricciones de hardware o de privacidad de datos.
- Preprocesado para tareas posteriores de PLN en arabe (analisis de sentimiento, clasificacion documental): el modelo actua como primera etapa de transcripcion sobre documentos escaneados antes de pasar el texto a otro modelo.
- Prototipado e investigacion sobre OCR arabigo: al ser un repositorio experimental con manifiesto `artifacts.json` de SHA-256, resulta util como punto de partida reproducible para comparar cuantizaciones o evaluar el impacto de la precision mixta en la calidad de transcripcion.
- Revision asistida de documentos en contexto de arqueologia o patrimonio documental arabe: la ventana de contexto no esta documentada, por lo que debe validarse el rendimiento en paginas densas antes de una adopcion en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona pruebas de paridad de referencia con entradas PNG acotadas, sin valores numericos de CER, WER ni comparativas publicadas.

## Requisitos de hardware

- El fichero GGUF completo ocupa aproximadamente 6,6 GB en el repositorio, por lo que en disco se requiere ese espacio mas el tokenizer (`nuqta-4b-tokenizer.json`) y el manifiesto `artifacts.json`.
- El autor documenta las cuantizaciones como "experimental CPU quantizations", lo que indica que el objetivo de diseno es la inferencia en CPU.
- VRAM estimada para inferencia: no disponible. A modo de referencia general, un modelo de 4,75B parametros en BF16 ocupa alrededor de 9,5 GB, pero no se especifican los tamanos efectivos de los ficheros cuantizados publicados ni su carga en memoria RAM/VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada. La unica indicacion es el enfoque en CPU de estas cuantizaciones.
- Opciones de despliegue: llama.cpp u otras herramientas GGUF convencionales no estan confirmadas; la model card exige explicitamente el cargador experimental CrispEmbed Nuqta, junto con el tokenizer en el mismo directorio. No se documenta soporte para vLLM, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| cstr/nuqta-arabic-ocr-4b-crispembed-gguf | 4,754.234.880 | No disponible | GGUF de precision mixta (experimental, CPU) | Apache 2.0 | Requiere loader CrispEmbed Nuqta; cabeza MTP eliminada |
| SalahALHaismawi/Nuqta-Arabic-OCR-4B | ~4,75B (base BF16) | No disponible | BF16 (safetensors) | No disponible | Modelo base del anterior, afinado sobre Qwen3.5 |
| Otros modelos de OCR arabe | No disponible | No disponible | No disponible | No disponible | No se dispone de informacion comparable en el material proporcionado |

No se dispone de otros modelos comparables documentados en la informacion disponible (por ejemplo, modelos tipo Qari-OCR o Got-OCR2, o el propio Qwen3.5 base), por lo que la comparativa cuantitativa de rendimiento no puede elaborarse.

## Limitaciones y advertencias

- Experimentalidad: la propia model card califica la conversion como experimental y advierte de que los saltos de linea, el orden de lectura y la precision de los tensores intermedios son experimentales; esto afecta directamente a la calidad de la transcripcion.
- Dependencia de un cargador propietario: los ficheros requieren el cargador CrispEmbed Nuqta y el archivo `nuqta-4b-tokenizer.json` en el mismo directorio, lo que limita la interoperabilidad con el ecosistema GGUF estandar (llama.cpp, Ollama, LM Studio, etc.).
- Unico idioma: solo se declara arabe (`ar`); no hay soporte multilingue ni capacidad de traducir o transcribir otros idiomas.
- Entradas acotadas: las pruebas de paridad de referencia usan imagenes PNG de tamano acotado; no se documenta el rendimiento con imagenes de gran resolucion, PDF de multiples paginas o fotografias del mundo real.
- Riesgo de alucinacion: como modelo decodificador, puede generar texto no presente en la imagen; no se documentan medidas de mitigacion ni evaluaciones de tasa de error.
- Sin datos de contexto: se desconoce la longitud de contexto, lo que impide garantizar el procesamiento de documentos extensos sin segmentacion previa.
- Cabeza MTP eliminada: la decodificacion especulativa del modelo original no esta disponible en esta conversion.
- Licencia: Apache 2.0 permite uso comercial, pero la model card no detalla las condiciones del modelo base mas alla de mantener la atribucion; se recomienda revisar la licencia del checkpoint `SalahALHaismawi/Nuqta-Arabic-OCR-4B`.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, por lo que no existe una comunidad que haya validado el modelo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cstr/nuqta-arabic-ocr-4b-crispembed-gguf
- Modelo base: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-4B
- Revision concreta del modelo base citada en la model card: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-4B/tree/fc8aea831e4280bbe6bd34418ad7d4bcd321e516
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada.
