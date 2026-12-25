# berkimren/electronic-connectors-disassembly-yolo26s-640-v1

## Resumen

El modelo `electronic-connectors-disassembly-yolo26s-640-v1`, publicado por el usuario berkimren, es un detector de objetos basado en Ultralytics YOLO26S entrenado para identificar conectores y bridas de cable en tareas de desmontaje automatizado de dispositivos electronicos. Forma parte de un esfuerzo por habilitar robots de reciclaje capaces de manipular componentes internos de productos electronicos de forma autonoma.

Se trata de un baseline entrenado desde pesos preentrenados en COCO, a una resolucion de 640 px y durante un maximo de 100 epocas en una unica GPU. El propio autor advierte de que las metricas son bajas (mAP@50 del 5,1 %) y recomienda tratarlo como punto de partida, no como un detector final. La arquitectura concreta (YOLO26S) y el pipeline de Ultralytics lo hacen facilmente desplegable en entornos de robotica e industria.

Su relevancia es limitada pero clara: sirve como referencia reproducible para el desarrollo de detectores especializados en desmontaje electronico, y documenta una primera iteracion de un dataset abierto con solo 263 imagenes y dos clases efectivas (plug y cable tie).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics), red de deteccion de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible (modelo visual, sin componente linguistico) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (PyTorch/Ultralytics) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO26S de Ultralytics, un detector de objetos de una sola etapa pensado para inferencia en tiempo real. Se entrena desde pesos preentrenados en COCO y se ajusta a 640 px durante un maximo de 100 epocas sobre una sola GPU. No se documentan innovaciones tecnicas adicionales, tecnicas de RLHF ni procesos especificos de destilacion o cuantizacion en la informacion disponible.

El conjunto de entrenamiento contiene 263 imagenes y 3.578 cajas etiquetadas, con dos clases: plug (3.146 cajas) y cable tie (432 cajas). Veinte imagenes no tienen ningun objeto etiquetado. El split se realizo por bloques contiguos segun numeracion de fichero (185 / 39 / 39) para mantener juntas tomas consecutivas del mismo dispositivo. Las anotaciones originales estaban en formato LabelMe y se convirtieron a formato YOLO; las imagenes PNG se convirtieron a JPEG con calidad 95. El entrenamiento se ejecuto en la plataforma EVREN.

Cabe destacar que, aunque el titulo y la descripcion mencionan 2 clases, la tabla por clase de la model card lista mas de 40 etiquetas distintas (en turco), varias con metricas cero. Esto sugiere que el dataset contiene anotaciones adicionales que no aportaron resultados utiles en este baseline.

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica conectores (plug) y bridas de cable (cable tie) en escenas de desmontaje electronico.
- Inferencia visual a 640 px con el pipeline `predict` de Ultralytics.
- Integracion con la libreria `ultralytics` y carga a traves de `huggingface_hub`.
- No dispone de capacidades de generacion de texto, razonamiento simbolico, tool calling, agentes, vision multimodal con lenguaje ni procesamiento de audio.
- No es multilingue ni ejecuta instrucciones en lenguaje natural: su unica tarea es object-detection.
- No se documentan modos especiales como thinking, chain-of-thought ni decodificacion especulativa.

## Casos de uso

- **Investigacion en desmontaje autonomo de electronicos**: sirve como baseline reproducible para experimentar con la deteccion de conectores y bridas en imagenes de dispositivos abiertos, antes de entrenar versiones mas refinadas.
- **Prototipado de robots de reciclaje**: un brazo robotico equipado con camara podria usar el modelo como primera etapa de percepcion para localizar conectores, aunque las metricas actuales requieren un detector mas entrenado para produccion.
- **Anotacion asistida semi-automatica**: como el mAP@50 del plug alcanza el 63,9 %, el modelo puede preanotar las cajas de conectores en nuevas imagenes para acelerar el etiquetado manual de un dataset adicional.
- **Educacion y reproduccion de pipelines**: el modelo y su dataset (263 imagenes, CC BY 4.0) permiten reproducir un flujo completo de entrenamiento con Ultralytics en una sola GPU.
- **Analisis de componentes en lineas de desmontaje industrial**: dentro de un pipeline de vision clasica, se puede combinar el modelo con heuristicas para identificar el tipo de dispositivo (aspiradora robot, por ejemplo, segun la model card).
- **Benchmark interno de detectores**: al ser un YOLO26S entrenado con un dataset pequeno y concreto, sirve como referencia para comparar futuras iteraciones (mas epocas, resolucion superior, aumentacion de datos) contra este baseline.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| mAP@50 (box) | 0,05082 (5,1 %) |
| mAP@50-95 (box) | 0,01985 (2,0 %) |
| Precision | 5,0 % |
| Recall | 4,5 % |

Resultados por clase declarados en la model card:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| plug | 63,9 % | 67,5 % | 58,7 % |
| cable tie | 0,8 % | 0,0 % | 0,0 % |
| Resto de clases listadas (mas de 40) | 0,0 % | 0,0 % | 0,0 % |

No se han publicado en la informacion disponible resultados frente a modelos comparables en el mismo dataset.

## Requisitos de hardware

- El modelo es un YOLO26S, lo que implica un tamano reducido (la variante "S" de la familia YOLO), pero la informacion proporcionada no desglosa el numero de parametros ni la VRAM necesaria.
- No se incluyen pesos en formatos alternativos (GGUF, ONNX, TensorRT), solo `best.pt`, por lo que la cuantizacion debe realizarse manualmente si se necesita.
- La model card indica que el entrenamiento se realizo en una sola GPU, lo que sugiere que la inferencia cabe en GPUs consumer (por ejemplo, RTX 3060 o superiores) y tambien en entornos CPU, aunque no se especifica.
- Opciones de despliegue razonables con el formato `.pt`: Ultralytics `YOLO(...)` en Python, exportacion a ONNX o TensorRT mediante la propia libreria; no se mencionan integraciones con vLLM, llama.cpp u Ollama porque no son aplicables a un detector visual.
- No se han publicado datos de latencia ni throughput en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye referencias a otros detectores comparables entrenados en el mismo dataset ni a modelos de la misma categoria con metricas comparativas publicadas.

## Limitaciones y advertencias

- Las metricas globales son muy bajas (mAP@50 de 5,1 %), lo que impide considerarlo un detector listo para produccion. El propio autor indica que debe tratarse como baseline.
- La clase `cable tie` presenta un rendimiento practicamente nulo (AP@50 de 0,8 %, precision y recall del 0,0 %), mientras que el rendimiento util se concentra en `plug`.
- La tabla por clase incluye mas de 40 etiquetas (en turco) con metricas cero, lo que sugiere inconsistencia entre las clases anotadas y las aprendidas en este entrenamiento.
- El dataset es muy pequeno (263 imagenes, 3.578 cajas) y no tiene un split oficial; los bloques por numeracion pueden introducir sesgos de generalizacion.
- Riesgo elevado de alucinacion de cajas en escenas distintas al dominio de entrenamiento (desmontaje de dispositivos electronicos).
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento (CC BY 4.0) obligan a citar a los autores del dataset.
- No se especifica el dominio visual exacto ni las condiciones de captura (camara, iluminacion, distancia), lo que limita su reproducibilidad sin consultar el dataset original.
- La model card no documenta sesgos demograficos, linguisticos ni de otro tipo, ni un analisis de errores por tipo de dispositivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/electronic-connectors-disassembly-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/electronic-connectors-disassembly-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.18267392
- Entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/elektronik-sokum-icin-konnektor-ve-kablo-bagi-yolo26s
