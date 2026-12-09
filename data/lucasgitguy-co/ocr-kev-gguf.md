# Lucasgitguy-co/OCR-KEV-GGUF

## Resumen

OCR-KEV-GGUF es la distribucion en contenedores GGUF del modelo OCR-KEV, un modelo de clasificacion de documentos orientado a tareas de OCR y clasificacion (tag `document-classification`) desarrollado por el usuario Lucasgitguy-co. Con 10.822.656 parametros totales (aproximadamente 10,8 millones), se trata de un modelo de tamano muy reducido, disenado para ejecutarse en entornos con recursos limitados y para tareas especificas de procesamiento documental.

La particularidad principal de esta publicacion es que los ficheros GGUF no son pesos cuantizados en el sentido habitual, sino contenedores sin perdida (lossless) de los tensores originales del checkpoint OCR-KEV. El autor conserva nombres, formas y dtypes originales de cada tensor y verifica su integridad mediante SHA-256 registrado en `parameters.json`. La arquitectura es personalizada, por lo que llama.cpp, Ollama y mlx-lm no pueden cargar estos ficheros directamente: es necesario usar el script `tensor_export.py` incluido junto con el codigo del proyecto.

El modelo es relevante para desarrolladores que necesiten un componente ligero de clasificacion documental dentro de un pipeline OCR, con licencia Apache 2.0 y pesos identicos al checkpoint original (verificados el 2026-12-08 sobre 376 tensores en 2 ficheros). No obstante, la informacion publica disponible es escasa en cuanto a idiomas, datos de entrenamiento y resultados de benchmarks en esta misma ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Personalizada (custom); no compatible con llama.cpp, Ollama ni mlx-lm |
| Parametros totales | 10.822.656 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Contenedores GGUF sin perdida (lossless); no se documentan niveles de cuantizacion con perdida |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (contenedor lossless), con exportacion a MLX y PyTorch via `tensor_export.py` |

## Arquitectura y entrenamiento

La model card indica que la arquitectura es personalizada y que los tensores se conservan con sus nombres, formas y dtypes originales. El repositorio contiene 376 tensores distribuidos en 2 ficheros, y el autor verifico que son identicos, valor por valor, al checkpoint original de OCR-KEV en el commit `ed09625`. Esto implica que cualquier resultado de evaluacion publicado en la ficha del modelo base aplica sin cambios a esta copia GGUF.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. La model card remite a los directorios `training/` y `calibration/README.md` del repositorio para obtener informacion sobre el entrenamiento, el ajuste fino y la calibracion aplicable a este repositorio, asi como a la herramienta `lvw-calibrate`. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de documentos (tag `document-classification`), presumiblemente en el contexto de pipelines OCR.
- Procesamiento OCR dentro de un flujo documental, segun los tags del repositorio.
- Carga de pesos mediante `tensor_export.py`, con salida en arrays MLX (`load_weights`) o en state dict de PyTorch (`torch_state`) para la red original.
- Verificacion de integridad de tensores mediante SHA-256 registrado en `parameters.json`.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Clasificacion de documentos en pipelines OCR: el modelo puede integrarse como etapa de clasificacion tras la extraccion de texto, aprovechando su tamano reducido (10,8 M de parametros) para ejecutarse en CPU o GPU de baja capacidad.
- Preprocesado documental en entornos con recursos limitados: al ser un modelo de ~10,8 M de parametros, es viable desplegarlo en dispositivos edge o contenedores con poca memoria.
- Verificacion de integridad en produccion: el esquema de SHA-256 por tensor permite auditar que los pesos cargados coinciden con el checkpoint publicado antes de desplegar en un pipeline critico.
- Investigacion y experimentacion: los scripts de exportacion a MLX y PyTorch facilitan probar el modelo en distintos frameworks sin depender de llama.cpp u Ollama.
- Ajuste fino sobre dominios especificos: la model card remite a `training/` para el proceso de fine-tuning, lo que permite adaptar el clasificador a un corpus documental propio.
- Integracion en flujos de clasificacion documental con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial y modificacion sin restricciones copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que, al ser los pesos identicos al checkpoint original, los resultados de la ficha de OCR-KEV aplican sin cambios a esta copia, pero no se incluyen cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamano del modelo (10,8 M de parametros); no se dispone de cifras oficiales.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna seria suficiente, aunque no se documenta soporte oficial.
- Cabe en GPU consumer: previsiblemente si, dado el reducido numero de parametros, aunque no se confirma en la documentacion.
- Opciones de despliegue: no compatible con llama.cpp, Ollama ni mlx-lm de forma directa; requiere `tensor_export.py` y el codigo del proyecto (repositorio `github.com/Gitguy268/ocr-kev`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (clasificacion documental con arquitectura personalizada y ~10,8 M de parametros).

## Limitaciones y advertencias

- Los ficheros GGUF no son ejecutables directamente en llama.cpp, Ollama ni mlx-lm; requieren el codigo del proyecto y `tensor_export.py`.
- No se documentan sesgos conocidos, pero al no publicarse la composicion del dataset de entrenamiento no es posible evaluarlos.
- Riesgo de alucinacion: no disponible; al ser un modelo de clasificacion, el riesgo se manifiesta como errores de etiquetado mas que como texto generado.
- Limitaciones de contexto e idioma: no documentadas.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar los ficheros de licencia del repositorio y del modelo base.
- El repositorio tiene un tamano de 0.0 GB y solo 97 descargas y 1 like en el momento de la consulta, lo que sugiere una validacion comunitaria muy limitada.
- La fecha de creacion indicada (2026-12-06) es posterior a la fecha actual en muchos entornos; conviene verificar la vigencia de los enlaces y del commit referenciado.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Lucasgitguy-co/OCR-KEV-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/OCR-KEV
- Version MLX: https://huggingface.co/Lucasgitguy-co/OCR-KEV-MLX
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/ocr-kev
- Script de verificacion (verify_container.py / verify_pair.py): https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
