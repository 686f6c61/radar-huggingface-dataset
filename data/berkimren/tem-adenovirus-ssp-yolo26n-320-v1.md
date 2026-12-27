# berkimren/tem-adenovirus-ssp-yolo26n-320-v1

## Resumen

`tem-adenovirus-ssp-yolo26n-320-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26N, publicado por el usuario `berkimren` en Hugging Face. Su proposito declarado es detectar particulas de adenovirus en parches de microscopia electronica de transmision (TEM), con una unica clase (`adenovirus`), a una resolucion de entrada de 320 px. Se trata de un baseline entrenado desde pesos preentrenados en COCO durante 1 epoca sobre el dataset `berkimren/tem-adenovirus-ssp-yolo` (145 parches, 327 cajas, split 87/26/32).

El propio autor advierte de forma explicita en la model card que esta ejecucion no aprendio un detector utilizable y que se publica unicamente por transparencia, sin que deba emplearse para realizar predicciones. Los resultados de validacion son coherentes con esa advertencia: mAP@50 del 0,6 % y mAP@50-95 del 0,3 %, con una precision del 0,3 % y un recall del 17,4 %. El valor de la ficha es, por tanto, documental y metodologico: sirve como referencia negativa y como ejemplo de pipeline reproducible de entrenamiento (dataset en Zenodo, plataforma EVREN, artefacts de Ultralytics) para quien necesite construir un detector funcional de particulas virales en TEM.

Por su naturaleza, el modelo no es un modelo de lenguaje ni un modelo generativo: es un detector convolutional de cajas delimitadoras orientado a un dominio cientifico muy concreto (virologia y microscopia electronica). Su relevancia actual es limitada como herramienta de produccion, pero es util como trazabilidad de un experimento fallido y como punto de partida para reentrenamientos con mas epocas y datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26N (Ultralytics, detector de objetos de una etapa); tamano de entrada 320 px |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no textual) |
| Tipos de cuantizacion | no disponible (pesos en `best.pt`, formato PyTorch/Ultralytics) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics) |
| Tarea | Object detection |
| Clases | 1 (`adenovirus`) |
| Tamano del repositorio | 0,0 GB |
| Libreria | `ultralytics` |

## Arquitectura y entrenamiento

El modelo es una instancia de YOLO26N, la variante nano de la familia YOLO26 de Ultralytics, un detector de objetos de una sola etapa con cabeza de prediccion densa y cajas delimitadoras. Se entrenó a partir de pesos preentrenados en COCO, con imagenes de entrada de 320 x 320 px, durante un maximo de 1 epoca y sobre una unica GPU. No se especifican en la informacion disponible detalles como el optimizador, el learning rate, el esquema de aumento de datos o la funcion de perdida empleada.

Los datos de entrenamiento provienen del dataset `berkimren/tem-adenovirus-ssp-yolo` (CC BY 4.0), generado con la herramienta SSP a partir de la clase adenovirus del TEM Virus Dataset (Matuszewski & Sintorn, 2021) y depositado en Zenodo con DOI 10.5281/zenodo.23402752. El conjunto contiene 145 parches y 327 cajas, manteniendo el split original de 87/26/32 y verificando que los parches procedentes de una misma imagen fuente no cruzan entre particiones. El entrenamiento se ejecuto en la plataforma EVREN. No se mencionan fases de refinamiento, ajuste de hiperparametros ni tecnicas adicionales como decodificacion especulativa, atencion lineal o modulos hibridos (no aplicables a este tipo de detector).

## Capacidades

- Deteccion de objetos en imagenes de microscopia electronica de transmision (TEM) en parches de 320 px.
- Deteccion de una unica clase: particulas de adenovirus.
- Salida de cajas delimitadoras con puntuaciones de confianza y etiquetas de clase (formato estandar de Ultralytics).
- Integracion directa con la libreria `ultralytics` mediante `YOLO(...).predict(..., imgsz=320)`.
- Carga desde Hugging Face mediante `huggingface_hub.hf_hub_download` del fichero `best.pt`.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingues, vision generativa, audio ni modo de pensamiento (etiquetas think): no es un modelo de lenguaje.
- No entrenado ni validado para otras clases virales, otros tipos de microscopia o imagenes fuera de dominio.

## Casos de uso

- Referencia negativa en experimentos de deteccion en TEM: sirve para documentar que un entrenamiento de 1 epoca con YOLO26N a 320 px sobre 145 parches no converge, y para comparar frente a ejecuciones con mas epocas o resolucion superior.
- Reproducibilidad de pipelines: el enlace al dataset en Zenodo y a la plataforma EVREN permite reconstruir el flujo completo (preprocesado SSP, split sin fuga entre imagenes, entrenamiento Ultralytics) en un entorno propio.
- Linea base para reentrenamiento: los pesos preentrenados en COCO de YOLO26N son un punto de partida razonable para ajustar con mas epocas, mayor resolucion (por ejemplo, 640 px) y un dataset ampliado de particulas virales en TEM.
- Docencia y formacion en vision por computador aplicada a ciencias de la vida: permite ilustrar el impacto de un numero insuficiente de epocas y de datos en las metricas mAP y recall.
- Validacion de infraestructura de despliegue: el modelo es lo bastante ligero (YOLO26N, 320 px) para probar tuberias de inferencia con Ultralytics, ONNX o TensorRT antes de sustituirlo por un detector funcional.
- Pruebas de integracion con la API de Hugging Face (`hf_hub_download` + `ultralytics`): util para verificar el flujo de descarga y carga de pesos `.pt` en entornos de CI o servidores de inferencia.
- Auditoria de licencias: sirve como caso practico para evaluar las implicaciones de AGPL-3.0 en pesos derivados de Ultralytics y la necesidad de una licencia enterprise para uso comercial.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el `model-index` de la model card son los siguientes (todos marcados como no verificados, `verified: false`):

| Metrica | Valor (box) |
|---|---|
| mAP@50 | 0,00615 (0,6 %) |
| mAP@50-95 | 0,00339 (0,3 %) |

Desglose adicional publicado en la model card:

| Metrica | Box | Clase `adenovirus` |
|---|---|---|
| mAP@50 | 0,6 % | AP@50: 0,4 % |
| mAP@50-95 | 0,3 % | no disponible |
| Precision | 0,3 % | 0,3 % |
| Recall | 17,4 % | 17,4 % |

No se han publicado otros resultados de benchmarks en la informacion disponible. El autor indica explicitamente que esta ejecucion no aprendio un detector utilizable y que los pesos se publican solo por transparencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por la familia (YOLO26N, entrada 320 px) se trata de un modelo de muy baja huella, apto para GPU consumer e incluso CPU, aunque no hay cifras publicadas en la informacion proporcionada.
- GPU recomendadas: no especificadas en la model card; el entrenamiento se realizo en 1 GPU en la plataforma EVREN sin detallar el modelo.
- Cabida en GPU consumer: previsiblemente si, dado el tamano nano y la resolucion de 320 px, pero no se aportan mediciones.
- Opciones de despliegue: la model card solo documenta la via `ultralytics` con `hf_hub_download` y `model.predict(..., imgsz=320)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de objetos); la exportacion a ONNX o TensorRT no esta documentada en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Tamano / entrada | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `tem-adenovirus-ssp-yolo26n-320-v1` | Deteccion de particulas de adenovirus en TEM | YOLO26N, 320 px; 1 clase | no aplica | mAP@50 0,6 %; mAP@50-95 0,3 % | AGPL-3.0 | Hugging Face |
| Otros modelos de la familia YOLO26 (N/S/M/L/X) | Deteccion generica de objetos | No disponible en la informacion proporcionada | no aplica | no disponible | AGPL-3.0 / Enterprise | Ultralytics |
| Detectores especificos para TEM Virus Dataset (Matuszewski & Sintorn, 2021) | Deteccion de particulas virales en TEM | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados cuantitativos de modelos comparables en el mismo dataset, por lo que no es posible establecer una comparativa numerica.

## Limitaciones y advertencias

- El autor advierte de que esta ejecucion no aprendio un detector utilizable: mAP@50 del 0,6 %, mAP@50-95 del 0,3 %, precision del 0,3 % y recall del 17,4 %. No debe usarse para predicciones reales.
- Entrenamiento de solo 1 epoca y sobre 145 parches (327 cajas): datos y regimen de entrenamiento insuficientes para converger.
- Riesgo elevado de falsos positivos y falsos negativos; las metricas de precision y recall son extremadamente bajas.
- Dominio muy restringido: una unica clase (`adenovirus`), imagenes de TEM en parches de 320 px; no se garantiza generalizacion a otros virus, otras modalidades de microscopia ni a imagenes de mayor resolucion.
- Licencia AGPL-3.0 en los pesos por haberse generado con Ultralytics YOLO; el uso comercial exige una licencia enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y obligan a citar a sus autores: Rukundo, O. (2026), SSP Adenovirus Dataset, Zenodo, DOI 10.5281/zenodo.23402752.
- No se documentan sesgos especificos, pero la ausencia de validacion externa y el reducido tamano muestral hacen que cualquier conclusion sobre el rendimiento en produccion sea invalida.
- No es un modelo de lenguaje: no ofrece generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.
- No se han publicado datos de latencia, throughput ni requisitos de VRAM medidos, lo que impide dimensionar un despliegue con cifras fiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/tem-adenovirus-ssp-yolo26n-320-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/tem-adenovirus-ssp-yolo
- Dataset original en Zenodo (DOI): https://doi.org/10.5281/zenodo.23402752
- Run de entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/transmisyon-elektron-mikroskobunda-adenovirus-tespiti-ssp-1-sinif-cc-by-40-yolo26n
- Repositorio de Ultralytics (libreria `ultralytics`, framework YOLO): https://github.com/ultralytics/ultralytics
