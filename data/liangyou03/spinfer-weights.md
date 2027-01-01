# liangyou03/SPInfer-Weights

## Resumen

SPInfer-Weights es un repositorio de pesos que contiene el checkpoint `allgt_cpsam`, un modelo Cellpose-SAM anotado completamente, desarrollado por liangyou03 como parte del flujo de trabajo del paquete SPInfer. El modelo resuelve la segmentación de cuerpos celulares en imágenes de inmunofluorescencia de tipo DAPI más marcadores, un paso previo necesario para inferencia de proteómica espacial en tejido cerebral.

Se distribuye bajo licencia MIT y esta orientado a un nicho concreto: el analisis de tejido cerebral en el contexto del articulo SPInfer, que aborda el cuello de botella de segmentacion en proteomica espacial a escala de poblacion. No es un modelo de lenguaje generico, sino un checkpoint de vision especializado que debe usarse con el paquete Python `spinfer`. El repositorio ocupa 0.6 GB e incluye el checkpoint, un manifiesto con tamaños y sumas SHA256, y un JSON de metadatos.

La relevancia actual reside en que la segmentacion celular fiable en inmunofluorescencia es un requisito critico para estudios de transcriptomica y proteomica espacial, y este checkpoint se ofrece como pesos preentrenados listos para desplegar dentro de ese pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cellpose-SAM |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | checkpoint Cellpose-SAM (`allgt_cpsam`) |

## Arquitectura y entrenamiento

El checkpoint se presenta como un modelo **Cellpose-SAM**, es decir, la variante de Cellpose basada en Species-Agnostic Model / Segment Anything adaptada a la libreria `cellpose`. El repositorio no documenta el numero de parametros, la composicion del dataset de entrenamiento, el numero de imagenes ni si hubo fases de refinamiento específicas. Tampoco se detalla si el entrenamiento se realizo por fine-tuning sobre un checkpoint Cellpose-SAM existente o desde cero.

La unica informacion sobre entrenamiento es que se trata de un checkpoint "full-annotation" (`allgt_cpsam`) usado para despliegue en el flujo SPInfer, orientado a segmentacion de cuerpos celulares en inmunofluorescencia DAPI + marcadores. No consta informacion sobre funciones de perdida, aumentos de datos, resolucion de imagen ni proceso de validacion.

## Capacidades

- Segmentacion de cuerpos celulares en imagenes de inmunofluorescencia DAPI + marcadores.
- Integracion directa con el paquete Python `spinfer` mediante `spinfer infer --config configs/paths.yaml --finetuned-model allgt_cpsam`.
- Carga como checkpoint de `cellpose` (la libreria declarada en el repositorio).
- Uso previsto en el flujo de proteomica espacial sobre tejido cerebral.
- Soporte de marcadores multiples en el mismo flujo de imagen, segun el uso descrito.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues.

## Casos de uso

- Segmentacion de tejido cerebral en estudios de proteomica espacial: el checkpoint se usa como paso de inferencia de celulas antes de extraer expresion de marcadores en un pipeline SPInfer, siempre que el tejido y los marcadores coincidan con el protocolo del articulo.
- Analisis de inmunofluorescencia DAPI en secciones histologicas: permite obtener mascaras de nucleos o cuerpos celulares para conteos y morfometria en placas de imagen de fluorescencia.
- Reproduccion de resultados del articulo SPInfer: investigadores que quieran replicar el flujo del paper pueden cargar `allgt_cpsam` en la ruta `data/checkpoints/allgt_cpsam/models/allgt_cpsam` y ejecutar `spinfer infer`.
- Validacion de pipelines de transcriptomica espacial: el modelo sirve como referencia de segmentacion cuando se compara con otros segmentadores (Cellpose estandar, Cellpose-SAM sin fine-tune) en el mismo dataset.
- Analisis de cohortes de tejido cerebral a escala de poblacion: la orientacion del trabajo a "population scale" lo hace adecuado para procesar lotes grandes de imagenes de un mismo protocolo.
- Control de calidad de imagenes de microscopia: las mascaras generadas permiten detectar imagenes con baja calidad de tincion, artefactos o regiones vacias antes de analisis biologica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio pesa 0.6 GB, lo que sugiere que el checkpoint cabe comodamente en GPUs de consumo, aunque no se documenta el pico de memoria durante la inferencia.
- GPU recomendadas: no disponible. Para una arquitectura tipo Cellpose-SAM de este tamaño, GPUs de consumo como RTX 4090 o incluso RTX 3090 son suficientes en la practica, pero el autor no publica recomendaciones.
- Cabida en GPU de consumo: probablemente si, dado el tamaño del repositorio (0.6 GB); no confirmado por el autor.
- Opciones de despliegue: el flujo documentado es via el paquete `spinfer` (`spinfer infer`) con checkpoint en `data/checkpoints/allgt_cpsam/models/allgt_cpsam`; tambien es cargable como modelo `cellpose` por la declaracion `library_name: cellpose`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de segmentacion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Contexto/tarea | Disponibilidad |
|---|---|---|---|---|
| SPInfer-Weights (`allgt_cpsam`) | Cellpose-SAM fine-tuned | MIT | Segmentacion IF DAPI+markers en tejido cerebral | Hugging Face (este repo) |
| Cellpose general (modelos base) | Cellpose / Cellpose-SAM | MIT/BSD segun version | Segmentacion celular generica | Disponible en repositorios de Cellpose |
| Segment Anything (SAM) | Vision foundation model | Apache 2.0 | Segmentacion generica de imagenes | Disponible ampliamente |
| StarDist | Modelo de deteccion de estrellas/nucleos | BSD-3 | Segmentacion de nucleos | Disponible en repositorios de StarDist |

Comparacion detallada: no disponible en la informacion proporcionada. Los tres modelos alternativos son ampliamente conocidos, pero la model card no ofrece cifras comparativas con ellos.

## Limitaciones y advertencias

- El autor indica explicitamente que el modelo se desarrollo para el flujo de inmunofluorescencia en cerebro descrito en el manuscrito SPInfer; usuarios externos deben validar el rendimiento en su propio tejido, marcadores y protocolo de imagen antes de cualquier interpretacion biologica.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma, al no ser un modelo de lenguaje.
- No se documenta el dominio de entrenamiento (especie, resolucion, tipo de microscopio), por lo que el rendimiento fuera de ese dominio es incierto.
- Restricciones de licencia: MIT permite uso comercial con atribucion; el autor pide citar el articulo SPInfer y la release del software.
- Para produccion, la principal advertencia es la falta de documentacion sobre metricas de calidad (IoU, Dice, etc.) y sobre la sensibilidad a cambios de protocolo de tincion.
- El repositorio tiene 0 descargas y 0 likes en la fecha de la ficha, lo que implica poca validacion comunitaria observable.
- El checkpoint debe cargarse con la version de `cellpose` compatible con la libreria `cellpose` declarada; no se especifica version minima.

## Enlaces

- Hugging Face: https://huggingface.co/liangyou03/SPInfer-Weights
- Articulo (bioRxiv): https://www.biorxiv.org/content/10.64898/2026.10.22.761199v2
- Repositorio de software SPInfer: https://github.com/liangyou03/SPInfer
- DOI del articulo: 10.64898/2026.10.22.761199
