# berkimren/tanzania-malaria-blood-smears-yolo26s-640-v1

## Resumen

`tanzania-malaria-blood-smears-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S, en su variante "s" y con resolucion de entrenamiento de 640 px, publicado por el usuario `berkimren`. Resuelve la deteccion de parasitos de la malaria (genero Plasmodium) y de globulos blancos en frotis sanguineos de microscopia recogidos en Tanzania, formulandolo como una tarea de deteccion en dos clases.

El modelo se ha obtenido a partir de pesos preentrenados en COCO y se ha afinado durante hasta 100 epocas en una unica GPU sobre el conjunto `berkimren/tanzania-malaria-blood-smears-yolo`, compuesto por 5.453 recortes de 750x750 px capturados con un iPhone 6s a traves de un microscopio y con 24.255 cajas anotadas. Sobre ese conjunto declara un mAP@50 del 91,5 % y un mAP@50-95 del 61,8 %.

Su relevancia practica reside en la escasez de detectores publicos y abiertos para control de malaria sobre imagenes de microscopia optica: el modelo ofrece una linea base reproducible (codigo de uso, dataset y pesos con licencia AGPL-3.0) que permite a grupos de investigacion evaluar pipelines de conteo asistido de parasitos y globulos blancos, siempre con fines de investigacion y sin valor diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN detectora de la familia YOLO (Ultralytics YOLO26S), deteccion en dos clases |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, deteccion sobre imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card no documenta idiomas; la salida son coordenadas de cajas y etiquetas de clase) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `best.pt` (Ultralytics); el repositorio pesa 0.0 GB en la pagina de Hugging Face |
| Resolucion de inferencia | 640 px (imgsz=640) |
| Clases | 2: `Plasmodium` y `white blood cell` |
| Tarea (pipeline) | object-detection |
| Libreria | ultralytics |
| Fecha de creacion / actualizacion | 26 de diciembre de 2026 |

## Arquitectura y entrenamiento

Se trata de un detector YOLO26S de Ultralytics, una red convolucional de deteccion de objetos en una sola pasada, ajustada desde pesos preentrenados en COCO ("trained from COCO-pretrained weights"). La red toma imagenes a 640 px y devuelve cajas con las clases `Plasmodium` y `white blood cell`; segun la model card, el entrenamiento se ejecuto durante hasta 100 epocas en una unica GPU en la plataforma EVREN.

Los datos de entrenamiento provienen de `berkimren/tanzania-malaria-blood-smears-yolo` (CC BY 4.0, DOI 10.5281/zenodo.4314960): 5.453 recortes de 750x750 px capturados con un iPhone 6s a traves de microscopio, con 24.255 cajas en total (21.798 de Plasmodium y 2.457 de globulo blanco). Las seis etiquetas del origen con distinta grafia se fusionaron en una sola clase `Plasmodium`, casi todas trofozoitos y un gametocito. El conjunto original carece de particion: el autor mantiene juntas las imagenes de una misma fotografia en los splits 3.854 / 827 / 772, advirtiendo que no hay informacion de paciente y que un mismo paciente puede aparecer en varios splits. No se documenta uso de RLHF, DPO, decodificacion especulativa ni tecnicas de atencion lineal; no aplican a esta tarea.

## Capacidades

- Deteccion de objetos sobre imagenes de microscopia optica de frotis sanguineo, con dos clases: `Plasmodium` y `white blood cell`.
- Localizacion mediante cajas delimitadoras (coordenadas y confianza por caja).
- Inferencia a 640 px mediante `ultralytics` (`YOLO(...).predict(..., imgsz=640)`).
- Trazabilidad completa de pesos (Hugging Face) y dataset asociado con DOI citable.
- No incluye vision multimodal generativa: la salida no es texto explicativo, solo cajas y clases.
- No soporta tool calling, function calling, planificacion de agentes ni modo "think".
- No hay evidencia de soporte multilingue: los identificadores de clase estan en ingles.

## Casos de uso

- Linea base de investigacion en deteccion de malaria: sirve como punto de partida reproducible (mAP@50 91,5 %) para comparar arquitecturas, resoluciones o aumentos de datos en el mismo conjunto de Tanzania.
- Conteo asistido de parasitos y globulos blancos para estudios epidemiologicos: la salida por caja permite calcular ratios parasito/leucocito en imagenes de microscopia, agilizando la revision manual sin sustituir al especialista.
- Reentrenamiento con datos locales: los mismos pesos `best.pt` y el flujo Ultralytics permiten ajustar el modelo a nuevas colecciones de frotis con las mismas dos clases.
- Prototipos en entornos con recursos limitados: al ser una variante "s" de 640 px, encaja en GPUs de gama media o incluso en portatiles con CUDA para inferencia por lotes.
- Aplicacion docente y de validacion de anotadores: el modelo puede compararse contra etiquetas manuales para detectar cajas olvidadas o clases erroneas.
- Filtro previo en tubos de imagen: descarta imagenes sin globulos blancos ni parasitos (o con densidad anomala) antes de pasar a revision humana o a un clasificador mas costoso.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index y model card); no verificados externamente.

| Metrica | Valor |
|---|---|
| box mAP@50 | 91,5 % (0,91489) |
| box mAP@50-95 | 61,8 % (0,6178) |
| Precision (global) | 83,4 % |
| Recall (global) | 88,7 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| white blood cell | 97,5 % | 91,0 % | 95,9 % |
| Plasmodium | 84,2 % | 73,7 % | 80,9 % |

Dataset evaluado: `berkimren/tanzania-malaria-blood-smears-yolo` (deteccion en frotis sanguineos, Tanzania, 2 clases).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de una variante YOLO "s" a 640 px, el consumo tipico de este tipo de modelos se situa en el rango de pocos GB, pero no hay dato medido en la ficha.
- GPU recomendadas: no proporcionadas; el autor menciona entrenamiento en una unica GPU durante hasta 100 epocas en la plataforma EVREN.
- Compatibilidad con GPU de consumo: previsible en tarjetas con CUDA de gama media, aunque no se documenta una medicion concreta (por ejemplo, RTX 4090).
- Opciones de despliegue: `ultralytics` (libreria declarada). No se documentan exportaciones a otros formatos (ONNX, TensorRT, OpenVINO) ni integracion con vLLM, llama.cpp, Ollama o TGI, que no aplican a un detector YOLO.
- Latencia y throughput: no disponibles.
- Software necesario: `ultralytics` y `huggingface_hub` para descargar `best.pt`.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (detectores de parasitos de malaria en frotis sanguineos) con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card indica expresamente "Research use only, not for diagnosis"; no debe emplearse para decidir tratamientos ni para diagnostico clinico.
- Posible fuga entre splits por paciente: no hay informacion de paciente y un mismo paciente puede aparecer en varios splits, de modo que el rendimiento declarado puede ser optimista frente a una evaluacion por paciente.
- Sesgo de dominio: las imagenes se capturaron con un iPhone 6s a traves de microscopio en Tanzania; el rendimiento en otros microscopios, tinciones, resoluciones o paises no esta documentado.
- Clases limitadas a dos (`Plasmodium` y `white blood cell`); no distingue especies, estadios (salvo que trofozoitos y un gametocito son la mezcla de origen) ni otros elementos celulares, y el AP@50 de Plasmodium (84,2 %) es sensiblemente inferior al de los globulos blancos (97,5 %).
- Riesgo de alucinacion de detecciones: no se reporta temperatura ni umbrales de confianza recomendados; en aplicacion practica conviene filtrar por umbral de confianza.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics, segun la propia model card.
- Licencia del dataset CC BY 4.0: obliga a citar a los autores (Shaka et al., 2020, DOI 10.5281/zenodo.4314960) en cualquier reutilizacion.
- El repositorio ocupa 0.0 GB en la pagina de Hugging Face, por lo que no se publica el tamano real de `best.pt` desde esta ficha.
- No hay informacion publica sobre descargas ni valoraciones (0 descargas, 0 likes en la fecha de consulta), por lo que se desconoce su adopcion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/tanzania-malaria-blood-smears-yolo26s-640-v1
- Dataset asociado: https://huggingface.co/datasets/berkimren/tanzania-malaria-blood-smears-yolo
- DOI del dataset original: https://doi.org/10.5281/zenodo.4314960
- Plataforma EVREN (entrada del entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/kan-yaymasinda-sitma-paraziti-ve-akyuvar-tesp-yolo26s
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
