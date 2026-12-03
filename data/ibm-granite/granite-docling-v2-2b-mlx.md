# ibm-granite/granite-docling-v2-2b-mlx

## Resumen

Granite Docling V2 2B MLX es la version cuantizada a 8 bits y adaptada a MLX del modelo vision-lenguaje compacto Granite Docling V2 2B, desarrollado por el equipo Docling de IBM Research. Su funcion es convertir la imagen de una pagina de documento en DocLang, un vocabulario XML que registra el tipo, la posicion (bounding box) y el orden de lectura de cada elemento, ademas de su contenido: titulos, parrafos, listas, tablas con celdas combinadas, formulas en LaTeX, codigo, imagenes con sus pies y el texto impreso dentro de ellas, y cabeceras y pies de pagina.

El modelo sucede a SmolDocling-256M y a Granite-Docling 258M y esta pensado para pipelines de parsing documental de alta fidelidad. Con 2.201.851.376 parametros, una unica generacion produce una representacion estructurada y validable mecanicamente que se convierte sin perdida a `DoclingDocument` y de ahi a Markdown, HTML o JSON mediante `docling-core`. Frente a su predecesor de 258M reduce la distancia de edicion del 23,3 % al 4,2 % en un conjunto agregado de 20.502 paginas de diez benchmarks.

Esta variante concreta esta empaquetada para MLX-VLM sobre Apple silicon, con pesos de 8 bits de unos 3 GB y decodificacion especulativa basada en las propias cabeceras de prediccion multi-token del modelo. El checkpoint original en safetensors esta disponible en `ibm-granite/granite-docling-v2-2b`. La licencia es Apache 2.0 y cubre doce idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer (modelo base Granite Docling V2 2B); pesos en formato MLX |
| Parametros totales | 2.201.851.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (esta variante MLX); el checkpoint base admite otras cuantizaciones, no detalladas |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`); el modelo base en safetensors |

## Arquitectura y entrenamiento

Se trata de un modelo vision-lenguaje compacto de 2,2 mil millones de parametros que recibe una imagen de pagina y emite DocLang. DocLang es un vocabulario XML en el que cada etiqueta y cada coordenada ocupan un unico token: cada elemento se abre con su tipo, seguido de su bounding box como cuatro tokens de localizacion (`x0 y0 x1 y1` sobre una rejilla de 512 x 512 desde la esquina superior izquierda) y despues su contenido. Las tablas emplean los tokens de celda OTSL (`<ched/>` para cabecera, `<fcel/>` para celda con contenido, `<nl/>` para salto de fila y tokens de combinacion), las formulas se emiten en LaTeX y el formato en linea (negrita, superindices, escritura manual) se marca dentro del texto. Al ser cada tag y cada coordenada un solo token, la estructura completa de una pagina cuesta bastantes menos tokens que un HTML equivalente.

El modelo incorpora cabeceras de prediccion multi-token (MTP) que habilitan decodificacion especulativa con el propio modelo como drafter, lo que aumenta el throughput sin modelo auxiliar. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Esta variante concreta no introduce entrenamiento adicional: es una conversion a 8 bits del checkpoint `ibm-granite/granite-docling-v2-2b` para el runtime MLX-VLM.

## Capacidades

- Conversion de imagen de pagina a DocLang con tipos de elemento, bounding boxes y orden de lectura.
- Reconocimiento de layout: titulos, parrafos, listas numeradas y no numeradas, cabeceras y pies de pagina, notas al pie.
- Tablas con estructura completa de celdas, incluidas celdas combinadas y de cabecera, en notacion OTSL.
- Formulas matematicas en LaTeX, incluidas formulas en linea dentro del texto.
- Reconocimiento de codigo y de formato en linea (negrita, superindices, subindices).
- Descripcion de imagenes: tipo, pie de foto y texto impreso dentro de la imagen; el prompt `[<detailed>]` anade una descripcion generada.
- Decodificacion selectiva: permite pedir solo tablas, solo formulas o solo texto con cajas, y el modelo no genera el resto.
- OCR multilingue con especial refuerzo en chino, japones, coreano, hindi, ruso y arabe, y en paginas mixtas chino-ingles.
- Lectura de escritura manual en notas y formularios, con precision inferior a la del texto impreso.
- Salida convertible a Markdown, HTML o JSON mediante `docling-core`, con validacion mecanica del formato.
- Capacidad conversacional segun el pipeline `image-text-to-text`.

## Casos de uso

- Digitalizacion de archivos historicos y administrativos: el modelo procesa cada pagina escaneada y la convierte en DocLang, que se exporta a JSON estructurado para indexacion posterior, conservando posiciones y orden de lectura.
- Extraccion de tablas financieras: con el prompt selectivo de tablas, el modelo emite unicamente la estructura OTSL de las tablas de la pagina, incluidas celdas combinadas, lo que reduce el coste de decodificacion y facilita el volcado a hojas de calculo.
- Conversion de articulos cientificos a Markdown: reconoce formulas LaTeX, secciones, figuras con pie y referencias, lo que permite generar versiones HTML o Markdown listas para publicacion o para alimentar un RAG.
- Procesamiento de facturas y formularios con escritura manual: la mejora en lectura de notas manuscritas respecto a Granite-Docling 258M lo hace util para digitalizar formularios rellenados a mano, aunque el texto impreso sigue siendo mas fiable.
- Pipelines de ingesta documental multilingue: al cubrir doce idiomas y funcionar bien en paginas mixtas chino-ingles, sirve para normalizar documentacion corporativa internacional a un formato unico antes de su analisis.
- Procesamiento local en Mac para equipos de investigacion: con unos 3 GB de pesos en 8 bits y MLX-VLM, se puede ejecutar parsing de documentos en un portatil Apple silicon sin enviar documentos sensibles a la nube.
- Enriquecimiento de repositorios documentales con descripciones de imagenes: usando el prompt `[<detailed>]` se generan descripciones de las figuras que mejoran la accesibilidad y la recuperacion semantica.

## Benchmarks y rendimiento

La model card proporciona una metrica agregada de precision y datos de throughput, pero no una tabla por benchmark individual (MMLU, HumanEval, GSM8K no aplican a esta tarea).

| Metrica | Resultado |
|---|---|
| Precision de contenido (1 - NED agrupada, 20.502 paginas, 10 benchmarks) | 95,8 % |
| Distancia de edicion frente a Granite-Docling 258M | 4,2 % frente a 23,3 % |
| Throughput en una H100 (2B, con decodificacion especulativa MTP) | ~10 paginas/s |
| Throughput en una H100 (edicion Flash 2B) | ~12 paginas/s |
| Throughput en una H100 (hermano 500M) | ~18,5 paginas/s, 94,0 % de precision |

Segun la model card, el modelo supera a todos los sistemas comparados, incluidos modelos de mas del doble de tamano, y queda por delante de dots.mocr, MinerU 2.5 Pro, Chandra, Unlimited-OCR 2 y LightOnOCR 3 en precision o velocidad. Las cifras corresponden al checkpoint base; no se publican mediciones especificas de esta variante MLX de 8 bits.

## Requisitos de hardware

- VRAM/unificada estimada: unos 3 GB para los pesos de 8 bits, mas overhead de runtime y de imagenes de entrada.
- GPU recomendadas: el checkpoint base se evalua en H100; esta variante esta pensada para Apple silicon mediante MLX-VLM.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM para el checkpoint base cuantizado; en Mac con memoria unificada de 8 GB o superior para esta variante MLX.
- Opciones de despliegue: MLX-VLM en Apple silicon para esta variante; vLLM, TGI o llama.cpp para el checkpoint base, segun disponibilidad de soporte.
- Latencia y throughput: en una H100, aproximadamente 10 paginas/s para el 2B y 12 paginas/s para la edicion Flash; no se publican cifras para MLX en Apple silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (1 - NED) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 2B | 2,2B | no disponible | 95,8 % | Apache 2.0 | Hugging Face (base y MLX) |
| Granite-Docling 258M | 258M | no disponible | distancia de edicion 23,3 % | Apache 2.0 | Hugging Face |
| Granite Docling V2 500M | 500M | no disponible | 94,0 % | Apache 2.0 | Hugging Face (incl. MLX) |
| SmolDocling-256M | 256M | no disponible | no disponible | no disponible | Hugging Face |

Frente a los modelos de 256-258M, el salto de precision es el principal argumento; frente al hermano de 500M, gana en precision (95,8 % frente a 94,0 %) a costa de menor throughput (10 frente a 18,5 paginas/s en H100).

## Limitaciones y advertencias

- La lectura de texto impreso sigue siendo mas precisa que la de escritura manual, segun la propia model card.
- El rendimiento en idiomas distintos del ingles mejora mucho respecto a Granite-Docling 258M, pero la model card no cuantifica la precision por idioma.
- No se detallan sesgos conocidos, composicion del dataset de entrenamiento ni tasas de alucinacion; conviene validar la salida en dominios especializados.
- La salida DocLang debe validarse mecanicamente antes de usarse en produccion, ya que una generacion puede contener elementos mal formados.
- La longitud de contexto no esta documentada, lo que dificulta planificar paginas de densidad extrema.
- Las cifras de throughput publicadas corresponden a H100 y al checkpoint base; no hay mediciones para esta variante MLX de 8 bits.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de los modelos y herramientas del ecosistema Docling que se usen junto al modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibm-granite/granite-docling-v2-2b-mlx
- Checkpoint base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Hermano de 500M en MLX: https://huggingface.co/ibm-granite/granite-docling-v2-500m-mlx
- Informe tecnico: https://arxiv.org/abs/2611.37727
- Paper OTSL: https://arxiv.org/abs/2305.03393
- Explorador de benchmarks: https://docling.ai/benchmarks
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Repositorio Docling: https://github.com/docling-project/docling
- Docling Core: https://github.com/docling-project/docling-core
- MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Predecesor SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Predecesor Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
