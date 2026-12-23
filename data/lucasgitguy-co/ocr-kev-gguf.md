# Lucasgitguy-co/OCR-KEV-GGUF

## Resumen

OCR-KEV-GGUF es la distribucion en formato GGUF de OCR-KEV, un modelo de clasificacion de documentos desarrollado por Lucasgitguy-co. Su proposito es clasificar documentos escaneados o con OCR dentro de categorias de documentos (document classification), una tarea tipica en pipelines de gestion documental. El modelo se ha entrenado sobre el dataset `nielsr/rvl_cdip_10_examples_per_class` y se publica bajo licencia Apache 2.0.

Se trata de un modelo de arquitectura personalizada (custom), no basada en una arquitectura estandar de transformer reconocible por los runtimes habituales. Por ello, los ficheros GGUF publicados no son ejecutables directamente con llama.cpp, Ollama ni mlx-lm; el autor proporciona un script `tensor_export.py` para cargar los pesos como arrays de MLX o como `state_dict` de PyTorch y ejecutarlos con el codigo del proyecto.

La relevancia de esta ficha es acotada: el modelo tiene un uso muy especifico (clasificacion documental) y un ecosistema de ejecucion limitado, pero su licencia permisiva y su publicacion en varios formatos (original, GGUF y MLX) lo hacen evaluable para tareas de clasificacion documental en entornos controlados. El repositorio tiene un tamano de 0.0 GB y 308 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Personalizada (custom); no compatible con runtimes GGUF estandar |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor indica que los GGUF son contenedores sin perdida de los tensores originales) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, MLX y checkpoint original (adapter_model) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo, salvo que se trata de una arquitectura personalizada que no puede cargarse con llama.cpp, Ollama ni mlx-lm. El autor indica que los ficheros GGUF son contenedores sin perdida de los tensores entrenados, conservando nombres, formas y dtypes originales, y que cada tensor incluye su SHA-256 en `parameters.json`, verificado tras la escritura. Se verifico el 8 de diciembre de 2026 que los 376 tensores del repositorio (2 ficheros) son identicos valor a valor al checkpoint original de OCR-KEV en el commit `ed09625`.

El entrenamiento se realizo sobre el dataset `nielsr/rvl_cdip_10_examples_per_class`, orientado a clasificacion de documentos (RVLC-DIP). No se dispone de informacion sobre numero de tokens, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El autor remite a `training/` y a `calibration/README.md` del repositorio para detalles de entrenamiento, ajuste fino y calibracion.

## Capacidades

- Clasificacion de documentos (document classification) a partir de contenido OCR.
- Clasificacion de texto (pipeline `text-classification`).
- Trabajo en ingles unicamente (`language: en`).
- Carga de pesos mediante `tensor_export.py` como arrays MLX o `state_dict` de PyTorch.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, generacion de texto libre, vision, audio ni modo de pensamiento.

## Casos de uso

- Clasificacion de documentos en un pipeline de digitalizacion: el modelo recibe texto extraido por OCR de facturas, formularios o correspondencia y asigna una categoria documental, lo que permite enrutar documentos a departamentos o sistemas de archivo.
- Enrutamiento de correo y correspondencia entrante: integrado en un sistema de gestion documental, clasifica el texto OCR de cartas y formularios para dirigirlos al flujo de tramitacion adecuado.
- Etiquetado masivo de archivos historicos: procesa lotes de documentos escaneados para asignar categorias antes de la indexacion en un repositorio o base de datos documental.
- Preprocesado para modelos de extraccion de informacion: la salida de clasificacion se usa como filtro previo para decidir que extractores especificos (facturas, contratos, formularios) se aplican a cada documento.
- Validacion de calidad de OCR: al clasificar el texto extraido, permite detectar documentos cuyo OCR ha degradado el contenido hasta un punto en que la categoria asignada resulta incoherente.
- Prototipado de investigacion en clasificacion documental: sirve como linea base reproducible (pesos verificados por SHA-256) para comparar con otros clasificadores sobre el dataset RVLC-DIP.
- Despliegue en entornos con MLX: en equipos Apple Silicon, la variante MLX y la carga via `tensor_export.py` permiten ejecutar el modelo sin depender de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de la tarjeta de OCR-KEV aplican sin cambios a esta copia GGUF porque los pesos son identicos, pero no se incluyen cifras concretas (precision, recall, F1, accuracy) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible. El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable con los datos disponibles.
- Opciones de despliegue: no es ejecutable con llama.cpp, Ollama ni mlx-lm. La carga se realiza con `tensor_export.py` (`load_weights` para arrays MLX, `torch_state` para `state_dict` de PyTorch) y el codigo del proyecto en `github.com/Gitguy268/ocr-kev`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OCR-KEV-GGUF | no disponible | no disponible | Apache 2.0 | Hugging Face (GGUF, MLX, original) |
| Alternativas de clasificacion documental | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Arquitectura personalizada: los GGUF no son contenedores estandar ejecutables por llama.cpp, Ollama ni mlx-lm; requieren el codigo del proyecto y `tensor_export.py`.
- Idioma: solo ingles (`en`); no se documenta soporte multilingue.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica de forma directa al ser un clasificador, pero no se documenta la calibracion de confianza de las predicciones.
- Licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de licencia.
- Caveat de produccion: el recuento de parametros no esta verificado y el tamano del repositorio es de 0.0 GB; no debe asumirse un perfil de recursos concreto sin medirlo en el entorno objetivo.
- El modelo depende de la calidad del texto OCR de entrada; no se documenta comportamiento ante OCR degradado.
- No se documentan capacidades de generacion, razonamiento, tool calling ni agentes; su uso debe limitarse a clasificacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/OCR-KEV-GGUF
- Modelo original: https://huggingface.co/Lucasgitguy-co/OCR-KEV
- Variante MLX: https://huggingface.co/Lucasgitguy-co/OCR-KEV-MLX
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/ocr-kev
- Scripts de verificacion de contenedores: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Dataset: https://huggingface.co/datasets/nielsr/rvl_cdip_10_examples_per_class
