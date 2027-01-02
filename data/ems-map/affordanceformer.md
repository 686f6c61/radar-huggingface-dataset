# EMS-Map/AffordanceFormer

## Resumen

AffordanceFormer es un checkpoint de pesos en formato safetensors publicado por el proyecto EMS-Map, orientado a tareas de comprension de escenas 3D (etiqueta `3d-scene-understanding`). El modelo cuenta con 10.223.622 parametros segun los metadatos del Hub y se distribuye como un unico archivo `model.safetensors` que se integra en el pipeline EMS-Map mediante la clave `models.affordance_checkpoint` del archivo `configs/paths.yaml`.

La model card es minima: no detalla la arquitectura interna, el dataset de entrenamiento ni los resultados de evaluacion. Su relevancia actual es limitada pero concreta: sirve como componente de prediccion de affordances dentro de un sistema mayor de comprension de escenas 3D, y su publicacion en el Hub facilita la reproducibilidad del proyecto EMS-Map para desarrolladores e investigadores que reconstruyan ese pipeline.

Al tratarse de un checkpoint de ~10,2 millones de parametros, su huella de memoria es reducida y es apto para ejecucion en GPU de consumo, aunque la ausencia de licencia explicita y de documentacion tecnica obliga a extremar la cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetada como `3d-scene-understanding`; no se especifica si es transformer, CNN o hibrida) |
| Parametros totales | 10.223.622 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors, sin versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`, con `config.json` opcional) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la documentacion disponible. La unica referencia tecnica es la etiqueta `3d-scene-understanding` y el nombre del checkpoint, `AffordanceFormer`, que sugiere un modelo dedicado a predecir affordances (posibilidades de interaccion) en escenas 3D, pero no se confirma si emplea un transformer, una red convolucional, una arquitectura hibrida o un backbone preentrenado con una cabeza especifica.

Tampoco hay datos sobre el volumen de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El unico dato de entrenamiento verificable es el numero de parametros (10.223.622) y el formato de serializacion (safetensors).

## Capacidades

- Prediccion de affordances en escenas 3D, segun la etiqueta `3d-scene-understanding` del repositorio.
- Integracion como componente de un pipeline mayor: se carga indicando la ruta del checkpoint en `configs/paths.yaml` bajo la clave `models.affordance_checkpoint`.
- Carga mediante la libreria `safetensors`, con `config.json` opcional.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision 2D.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.
- No se documentan capacidades multilingues.
- No se documenta ningun modo especial (thinking, audio, etc.).

## Casos de uso

- Prediccion de affordances en escenas 3D: el checkpoint se cargaria en el pipeline EMS-Map para inferir, dada una escena 3D, que regiones u objetos admiten interacciones (agarre, soporte, apertura, etc.). Es el uso directo para el que se publica.
- Reproduccion de experimentos de EMS-Map: investigadores que reconstruyan el sistema completo pueden fijar `models.affordance_checkpoint` a la ruta local del archivo y reproducir los resultados del proyecto.
- Investigacion en robotica y manipulacion: un modulo de affordances permite a un planificador identificar puntos de agarre o superficies de apoyo antes de generar trayectorias; el tamano de ~10,2 M de parametros facilita la iteracion rapida en experimentos de laboratorio.
- Prototipado de escenas interactivas: en pipelines de simulacion 3D o videojuegos, el modelo puede etiquetar objetos con posibles interacciones para generar contenido jugable o anotaciones automaticas.
- Anotacion asistida de datasets 3D: el checkpoint puede preetiquetar affordances en nuevas escenas y reducir el coste de anotacion manual, siempre que se valide la calidad de las predicciones.
- Evaluacion comparativa de checkpoints: al ser un archivo unico y ligero, resulta practico para pruebas A/B frente a otras versiones de AffordanceFormer dentro del marco de EMS-Map.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 10.223.622 parametros, en precision completa (FP32, 4 bytes por parametro) el peso ocupa aproximadamente 41 MB, y en FP16/BF16 unos 20 MB, a lo que habria que sumar la memoria de activaciones y del backbone o entorno 3D del pipeline EMS-Map.
- GPU recomendadas: no se especifican; por tamano del checkpoint, cualquier GPU con al menos unos pocos GB de VRAM deberia poder alojar los pesos.
- GPU de consumo: el checkpoint cabe con holgura en GPU consumer (por ejemplo, RTX 3060, RTX 4060, RTX 4090), aunque la memoria total dependera del resto del pipeline de comprension 3D.
- Opciones de despliegue: carga directa con la libreria `safetensors` dentro del pipeline EMS-Map; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que en principio no aplican a un checkpoint de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada; no es posible construir una comparativa fiable con parametros, contexto, rendimiento o licencia de alternativas.

## Limitaciones y advertencias

- La model card no documenta la arquitectura, el dataset de entrenamiento ni la metodologia de evaluacion, lo que impide valorar su robustez y sus sesgos.
- No hay licencia declarada: no debe asumirse permisividad para uso comercial hasta que el autor la explicite.
- No se especifican idiomas ni dominios de aplicacion; la etiqueta `3d-scene-understanding` sugiere un uso acotado a escenas 3D y no a tareas de texto general.
- Riesgo de alucinacion y errores de prediccion no cuantificado: al no haber benchmarks ni metricas publicadas, no se puede estimar la fiabilidad de las affordances inferidas.
- El repositorio muestra 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria practicamente nula.
- El tamano del repo figura como 0.0 GB en los metadatos del Hub, lo que puede reflejar un problema de indexado o de empaquetado; conviene verificar la integridad del archivo `model.safetensors` al descargarlo.
- Es un checkpoint de pesos, no un modelo autonomo: requiere el codigo y la configuracion del proyecto EMS-Map para ejecutarse.

## Enlaces

- Hugging Face: https://huggingface.co/EMS-Map/AffordanceFormer
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion disponible.
