# hypercubelabs/sam2.1-hiera-tiny-onnx

## Resumen

SAM 2.1 Hiera Tiny ONNX es una exportación a formato ONNX del checkpoint oficial `sam2.1_hiera_tiny.pt` de Meta, realizada por Hypercube Labs para su producto Hyper Bots. El modelo original es SAM 2.1 (Segment Anything Model 2.1), un sistema de segmentación de imágenes y vídeo que, dado un prompt (caja o puntos), genera máscaras de objetos y puede propagarlas fotograma a fotograma a lo largo de un vídeo.

La conversión no modifica los pesos: el checkpoint se divide en cinco grafos ONNX (encoder, dos decodificadores, módulo de memoria y módulo de atención) para que el programa que lo ejecuta gestione la memoria entre fotogramas por sí mismo. Se ofrecen tres carpetas independientes según el lado de imagen fijado (512, 768 y 1024 píxeles), con un total de repositorio de aproximadamente 0,5 GB.

Su relevancia práctica radica en que permite ejecutar la segmentación y el seguimiento de un objeto en vídeo íntegramente en local con ONNX Runtime, sin Python y sin depender de infraestructura en la nube, lo que facilita integrarlo en aplicaciones de escritorio o pipelines ligeros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SAM 2.1 con backbone Hiera Tiny (transformer jerárquico para visión); exportado como 5 grafos ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); ventana de memoria de vídeo: fotograma actual, fotograma del prompt, 6 fotogramas anteriores y hasta 16 punteros de objeto |
| Tipos de cuantización | no disponible (exportación ONNX de los pesos sin cuantizar; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de visión, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (5 grafos por carpeta: `encoder.onnx`, `decoder_one.onnx`, `decoder_best.onnx`, `memory.onnx`, `attention.onnx`) |

Resoluciones de entrada disponibles: 512 (rápido), 768 (estándar) y 1024 (fino). Tamaño del repositorio: 0,5 GB.

## Arquitectura y entrenamiento

El modelo subyacente es SAM 2.1 de Meta Platforms (Ravi et al., arXiv:2408.00714), un modelo de segmentación de imágenes y vídeo con backbone Hiera Tiny. La exportación de Hypercube Labs reorganiza el checkpoint en cinco grafos ONNX independientes: un encoder que convierte la imagen en características; dos decodificadores (`decoder_one` y `decoder_best`) que, a partir de características y un prompt de caja o puntos, producen una máscara, un puntero de objeto y una puntuación; un módulo de memoria que resume las características y la máscara de cada fotograma; y un módulo de atención que lee el fotograma actual a la luz del fotograma del prompt, los seis fotogramas anteriores y hasta dieciséis punteros de objeto.

No hubo entrenamiento ni modificación de los pesos en esta conversión: es una exportación pura del checkpoint oficial `sam2.1_hiera_tiny.pt`, con un export por cada lado de imagen fijo. La innovación técnica de esta versión es la división en grafos que externaliza la gestión de la memoria entre fotogramas al programa anfitrión, lo que permite seguimiento de vídeo con ONNX Runtime sin Python. El autor reporta una verificación numérica frente al modelo original en un clip de 40 fotogramas: intersección sobre unión (IoU) media de 0,9999 a 512 y 768, y 0,9995 a 1024, con un peor fotograma de 0,9969.

## Capacidades

- Segmentación de un objeto en imagen a partir de un prompt de caja o de puntos.
- Seguimiento de ese objeto a lo largo de un vídeo, propagando la máscara fotograma a fotograma mediante el módulo de memoria.
- Selección automática de la mejor máscara candidata en el fotograma que lleva el prompt (`decoder_best`).
- Atención sobre el fotograma actual condicionada por el fotograma del prompt, los seis fotogramas previos y hasta dieciséis punteros de objeto.
- Tres niveles de resolución de entrada (512, 768, 1024) para equilibrar velocidad y precisión.
- Ejecución local con ONNX Runtime sin dependencia de Python.
- No es un modelo de texto: no genera lenguaje, no hace razonamiento textual, no soporta tool calling ni capacidades multilingües en sentido linguístico.
- No reconoce identidades: sigue un objeto a partir de un prompt, no identifica quién es una persona.

## Casos de uso

- Recorte de personas en vídeo en aplicaciones de escritorio: el usuario marca una caja sobre una persona en un fotograma y el modelo propaga la máscara durante todo el clip gracias a la ventana de memoria (fotograma actual, fotograma del prompt, 6 anteriores y hasta 16 punteros), ejecutándose en local con ONNX Runtime y sin Python.
- Edición de vídeo y postproducción: generación de máscaras de rotoscopia para aplicar efectos, correcciones de color o sustituciones de fondo sobre un sujeto concreto, eligiendo la resolución 1024 para bordes finos o 512 para previsualización rápida.
- Eliminación de fondo o sustitución de fondo en tiempo casi real: la carpeta de 512 píxeles ofrece el modo rápido para flujos interactivos, mientras que 768 actúa como ajuste estándar de equilibrio.
- Herramientas de anonimización de vídeo: seguimiento de una persona concreta para aplicar desenfoque o pixelado coherente entre fotogramas, sin enviar el material a la nube.
- Segmentación interactiva en aplicaciones de anotación de datos: el anotador coloca puntos o una caja y el modelo devuelve la máscara del objeto, acelerando el etiquetado de datasets de visión por computador.
- Integración en pipelines de automatización de escritorio o sistemas embebidos: al estar empaquetado como grafos ONNX con checksums SHA-256 publicados, puede verificarse la integridad de los archivos e integrarse en entornos sin intérprete de Python.
- Análisis de vídeo deportivo o de vigilancia (con las cautelas legales correspondientes): seguimiento de un jugador o de un objeto concreto a lo largo de una secuencia para extraer trayectorias o métricas de movimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es la fidelidad de la conversión frente al modelo original: IoU media de 0,9999 en 512 y 768, y 0,9995 en 1024 sobre un clip de 40 fotogramas, con un peor fotograma de 0,9969.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 0,5 GB y el grafo mayor (`encoder.onnx`, unos 109 MB) domina el peso en disco, por lo que la huella en memoria es moderada y compatible con GPU de consumo.
- GPU recomendadas: no disponible; al ser un modelo Tiny exportado a ONNX, es apto para GPU de gama media y para ejecución en CPU con ONNX Runtime, aunque el autor no publica recomendaciones concretas.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM; no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime (opción documentada por el autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación.
- Latencia y throughput estimados: no disponibles; el autor solo etiqueta las resoluciones como "fast" (512), "standard" (768) y "fine" (1024) sin cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución / entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| SAM 2.1 Hiera Tiny ONNX (este) | Segmentación y seguimiento en vídeo | 512 / 768 / 1024 fijas | Apache 2.0 | ONNX (5 grafos) | Hugging Face, repo de 0,5 GB |
| SAM 2.1 Hiera Tiny original (Meta) | Segmentación y seguimiento en vídeo | Resolución nativa del checkpoint | Apache 2.0 | PyTorch (`.pt`) | GitHub de facebookresearch/sam2 |
| SAM 2.1 (otras variantes Hiera: small, base, large) | Segmentación y seguimiento en vídeo | Resolución nativa | Apache 2.0 | PyTorch | GitHub de facebookresearch/sam2 |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada. La diferencia principal de esta ficha frente al checkpoint original es el empaquetado ONNX dividido en cinco grafos y la gestión externa de la memoria entre fotogramas, con pesos idénticos.

## Limitaciones y advertencias

- El resultado es sensible a cómo se redimensionan los fotogramas antes de entrar al modelo; el autor lo señala explícitamente.
- Sigue un único objeto a partir de un único prompt; no está pensado para segmentar múltiples objetos simultáneamente sin gestionar varios punteros.
- No reconoce identidades: no sabe quién es una persona, solo la sigue.
- No es un modelo de texto ni multilingüe; no tiene capacidades de generación de lenguaje, razonamiento textual ni tool calling.
- Riesgo de alucinación en el sentido de máscaras incorrectas: no se documentan tasas de error ni sesgos conocidos, pero al ser un modelo de segmentación puede producir máscaras erróneas en oclusiones, cambios bruscos de escena o prompts ambiguos.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; el autor indica que la licencia es la de SAM 2.1 y que los cambios son la conversión a ONNX y la división en grafos.
- Los checksums SHA-256 publicados permiten verificar la integridad de los archivos; conviene comprobarlos antes de desplegar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es una conversión reciente y poco validada por la comunidad, por lo que conviene probarla en el caso de uso concreto antes de llevarla a producción.
- El autor no documenta variantes cuantizadas ni requisitos de hardware detallados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hypercubelabs/sam2.1-hiera-tiny-onnx
- Repositorio oficial de SAM 2 (Meta): https://github.com/facebookresearch/sam2
- Paper SAM 2: Segment Anything in Images and Videos (arXiv:2408.00714): https://arxiv.org/abs/2408.00714
- Producto Hyper Bots: https://hyperbots.website
