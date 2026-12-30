# LibreYOLO/LibreYOLO26m-cls

## Resumen

LibreYOLO26m-cls es el modelo de tamano medio de la familia LibreYOLO26 orientado a clasificacion de imagenes. Lo desarrolla LibreYOLO (autor de la ficha: Xuban Ceccon) y clasifica las 1.000 clases de ImageNet-1K a partir de entradas de 224 x 224 pixeles. Pertenece a una coleccion mas amplia que cubre deteccion, segmentacion, pose, orientacion y clasificacion en cinco escalas (n, s, m, l, xl).

El modelo emplea un backbone HGNetv2 (concretamente `hgnetv2_b2.ssld_stage2_ft_in1k`, pesos PaddleClas publicados por timm) afinado sobre ImageNet-1K. Con 7,55 millones de parametros y 2,3 GFLOPs, alcanza un 79,9 % de Top-1, lo que lo situa como una opcion de baja latencia (0,63 ms en una T4 segun el autor) para pipelines de vision en tiempo real.

Su relevancia ahora radica en que se publica bajo licencia Apache 2.0, con pesos de 30,5 MB y una libreria propia (`libreyolo`, disponible desde la version 1.10.0), lo que facilita su integracion en entornos comerciales donde los modelos de clasificacion con licencias mas restrictivas no son viables. El repo de Hugging Face tiene 80 descargas y 1 like, y fue actualizado el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con backbone HGNetv2 (cabezal de clasificacion de LibreYOLO26) |
| Parametros totales | 7,55 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen 224 x 224 px |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision; sin datos de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | .pt (PyTorch, `LibreYOLO26m-cls.pt`, 30,5 MB) |
| FLOPs | 2,3 G |
| Latencia (T4) | 0,63 ms |
| Tarea | image-classification (ImageNet-1K, 1.000 clases) |
| Libreria | libreyolo (>= 1.10.0) |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional cuyo backbone es HGNetv2 (`hgnetv2_b2`), una familia de CNN eficiente de PaddleClas. Sobre ese backbone se anade un cabezal de clasificacion para las 1.000 clases de ImageNet-1K. No es un transformer ni un modelo MoE: el diseno prioriza coste computacional bajo (2,3 GFLOPs, 7,55 M de parametros) y latencia sub-milisegundo en GPU de datacenter.

El entrenamiento parte de los pesos `hgnetv2_b2.ssld_stage2_ft_in1k` de timm, preentrenados con el esquema SSLD de PaddleClas, y se afina sobre ImageNet-1K para producir este checkpoint. La model card no detalla el numero de tokens/ejemplos, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF/DPO (poco habituales en clasificacion de imagenes). Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal en esta variante de clasificacion.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1K con entrada de 224 x 224 px.
- Inferencia de baja latencia (0,63 ms en T4) apta para vision en tiempo real.
- Integracion sencilla via la libreria `libreyolo`: `LibreYOLO("LibreYOLO26m-cls.pt")`.
- Soporte de guardado de resultados (`save=True`) en el flujo de ejemplo.
- No dispone de tool calling, function calling, agentes, razonamiento multi-paso, generacion de texto, codigo ni matematicas: es un modelo puramente de vision/clasificacion.
- No se declaran capacidades multilingues ni de audio.
- No se declara modo "thinking" ni ninguna capacidad especial adicional.

## Casos de uso

- Moderacion de contenido en plataformas de imagenes: el modelo clasifica cada imagen en una de las 1.000 categorias de ImageNet, lo que permite construir filtros previos de contenido no deseado y enrutar el resto a revisores humanos. Su baja latencia (0,63 ms en T4) encaja con colas de ingesta de alto volumen.
- Etiquetado automatico de catalogos de producto: para articulos cuya categoria coincide con clases de ImageNet, se puede pre-etiquetar en lote antes de la revision manual, reduciendo coste de anotacion.
- Clasificacion en sistemas de videovigilancia y analitica de video: al procesar frames a 224 x 224, sirve para disparar alertas por categoria (por ejemplo, presencia de determinados objetos) con un presupuesto computacional minimo.
- Pipeline de triaje en aplicaciones moviles o edge: con 7,55 M de parametros y 30,5 MB de pesos, puede desplegarse en dispositivos con recursos limitados para pre-clasificar capturas antes de enviar solo las relevantes a la nube.
- Componente auxiliar en sistemas de recuperacion de imagenes: como extractor/clasificador previo para particionar un indice por categoria antes de la busqueda semantica o el matching de caracteristicas.
- Deteccion de deriva en modelos de vision: usar el clasificador como referencia para monitorizar cambios en la distribucion de categorias de las imagenes producidas por otros sistemas o camaras.
- Filtrado rapido en datasets: limpiar o depurar colecciones de imagenes etiquetando lo que no pertenece a las categorias de interes antes de entrenar otros modelos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre ImageNet-1K val:

| Modelo | Top-1 (%) | Params (M) | FLOPs (G) | T4 (ms) |
|---|---|---|---|---|
| LibreYOLO26n-cls | 73,4 | 2,87 | 0,6 | 0,34 |
| LibreYOLO26s-cls | 75,4 | 3,21 | 1,0 | 0,39 |
| LibreYOLO26m-cls | 79,9 (79,88 en model-index) | 7,55 | 2,3 | 0,63 |
| LibreYOLO26l-cls | 82,4 | 15,58 | 5,5 | 1,02 |
| LibreYOLO26xl-cls | 84,3 | 35,33 | 13,1 | 2,00 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos ocupan 30,5 MB, por lo que la inferencia en FP32 ronda las centenas de MB incluyendo activaciones a 224 x 224.
- GPU recomendadas (por el autor): se reportan latencias en una Tesla T4 (0,63 ms). No se ofrecen mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, por el tamano del modelo (7,55 M de parametros, 2,3 GFLOPs es esperable que quepa en cualquier GPU consumer, aunque el autor no aporta mediciones concretas.
- Opciones de despliegue: la libreria oficial `libreyolo` (>= 1.10.0) via `pip install -U libreyolo`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM y no aplican directamente a este clasificador).
- Latencia y throughput: 0,63 ms por inferencia en T4 segun el autor; no se reportan valores de throughput.

## Comparativa con modelos similares

El autor publica la comparativa dentro de la propia familia LibreYOLO26 (ver tabla de benchmarks). Alternativas de terceros de la misma categoria no se han documentado en la informacion disponible.

| Modelo | Top-1 (%) | Params (M) | FLOPs (G) | Licencia |
|---|---|---|---|---|
| LibreYOLO26m-cls | 79,9 | 7,55 | 2,3 | Apache 2.0 |
| LibreYOLO26s-cls | 75,4 | 3,21 | 1,0 | Apache 2.0 |
| LibreYOLO26l-cls | 82,4 | 15,58 | 5,5 | Apache 2.0 |
| Otros clasificadores ImageNet-1K de terceros | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al entrenarse sobre ImageNet-1K hereda las limitaciones de cobertura y representatividad de ese dataset.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si puede producir clasificaciones erroneas con alta confianza en imagenes fuera de las 1.000 clases o con distribucion distinta.
- Limitaciones de contexto o idioma: entrada fija de 224 x 224 px; no se soportan otras resoluciones en la especificacion publicada. No hay datos de idiomas (la salida son etiquetas de clase).
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y conservacion del aviso de licencia; revisar el archivo NOTICE del repo para creditos de terceros (pesos PaddleClas/timm).
- Caveat de produccion: los resultados del model-index estan marcados como `verified: false`; las cifras son autoreportadas y no se han reproducido de forma independiente.
- No se documentan cuantizaciones (INT8, FP16, etc.), lo que puede afectar a planes de despliegue optimizado en hardware especifico.
- No se han divulgado detalles sobre preprocesado, normalizacion ni umbrales recomendados en la ficha; conviene consultar la documentacion oficial antes de integrarlo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/LibreYOLO/LibreYOLO26m-cls
- Repositorio GitHub de la libreria: https://github.com/LibreYOLO/libreyolo
- Repositorio GitHub del paper/modelo: https://github.com/LibreYOLO/libreyolo26
- Documentacion: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido (Colab): https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion Hugging Face con todos los modelos: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Backbone preentrenado (timm): https://huggingface.co/timm/hgnetv2_b2.ssld_stage2_ft_in1k
- Dataset: https://huggingface.co/datasets/ILSVRC/imagenet-1k
- DOI de la citacion: https://doi.org/10.5281/zenodo.25725781
- Modelos hermanos de la misma escala: https://huggingface.co/LibreYOLO/LibreYOLO26m , https://huggingface.co/LibreYOLO/LibreYOLO26m-seg , https://huggingface.co/LibreYOLO/LibreYOLO26m-pose , https://huggingface.co/LibreYOLO/LibreYOLO26m-obb , https://huggingface.co/LibreYOLO/LibreYOLO26m-obj365
