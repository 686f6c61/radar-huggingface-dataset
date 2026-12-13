# fparodi/primategaze-weights

## Resumen

PrimateGaze es un conjunto de pesos para un estimador de mirada en 3D diseñado especificamente para primates no humanos. Lo publica el autor fparodi en Hugging Face bajo el identificador `fparodi/primategaze-weights`. El modelo resuelve el problema de estimar la direccion de la mirada de animales (primates) a partir de imagenes, una tarea con aplicaciones en etologia, neurociencia cognitiva y estudios de conducta animal, y que no queda bien cubierta por los estimadores de gaze orientados a rostros humanos.

El repositorio contiene tres checkpoints con roles distintos: un modelo de fotograma unico (`primategaze_anycue_v4.pt`, unos 27 MB) que predice mirada 3D junto con un cono de incertidumbre; un modelo temporal bidireccional offline (`primategaze_temporal_bi_v2.pt`, unos 1,09 MB) y un modelo temporal causal u online (`primategaze_temporal_causal_v2.pt`, unos 1,09 MB). La separacion entre modelo de fotograma unico y modelos temporales sugiere un pipeline en dos etapas: extraccion por frame y agregacion temporal.

La informacion publicada es muy escasa: no hay model card extendida, no se declaran licencia, idiomas ni pipeline, y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta. Ademas, el pipeline completo depende de frontends externos (`fparodi/primateface-models` y `microsoft/moge-3-vitl`, este ultimo bajo CC BY-NC-SA 4.0), lo que condiciona el uso comercial del sistema completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos neuronales en PyTorch; checkpoint de fotograma unico con cabeza de mirada 3D + cono de incertidumbre; dos modelos temporales) |
| Parametros totales | no disponible (no se declara el numero de parametros; el checkpoint mayor pesa 27.089.824 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (modelo de vision, no de texto; el modelo temporal procesa secuencias de frames) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`; no se publican versiones cuantizadas) |
| Idiomas soportados | no disponible (tarea de vision, no linguistica) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de las redes. Por los nombres y tamanos de los checkpoints se deduce una estructura en dos niveles. El modelo `primategaze_anycue_v4.pt` (27 MB) opera sobre fotogramas individuales y produce una estimacion de mirada 3D mas una cabeza de incertidumbre expresada como cono, lo que permite cuantificar la confianza de cada prediccion. Los modelos `primategaze_temporal_bi_v2.pt` y `primategaze_temporal_causal_v2.pt` (unos 1,09 MB cada uno) son modelos temporales ligeros que agregan predicciones a lo largo del tiempo: el primero es bidireccional (offline, usa contexto futuro y pasado) y el segundo es causal (online, solo usa el pasado), apto para inferencia en tiempo real.

No se publican datos sobre el numero de tokens o muestras de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste fino supervisado o RLHF. El pipeline completo depende de dos frontends externos: `fparodi/primateface-models` (deteccion y modelado de rostro de primate) y `microsoft/moge-3-vitl` (estimacion de geometria/monocular, bajo CC BY-NC-SA 4.0). La innovacion destacable es la prediccion explicita de incertidumbre mediante cono de mirada y la separacion entre modo offline y online.

## Capacidades

- Estimacion de mirada 3D en primates no humanos a partir de imagenes.
- Prediccion de incertidumbre asociada a cada estimacion (cono de mirada) en el modelo de fotograma unico.
- Procesamiento temporal bidireccional offline para secuencias de video ya grabadas.
- Procesamiento temporal causal online para inferencia en tiempo real sobre flujo de video.
- Integracion con frontends de deteccion de rostro de primate y de geometria monocular.
- Capacidades de texto, codigo, matematicas, tool calling, agentes o multilingues: no disponibles (no es un modelo de lenguaje).
- Vision general fuera del dominio de primates: no disponible.

## Casos de uso

- Estudios de conducta animal en laboratorio: analisis de la direccion de mirada de primates durante tareas cognitivas, usando el modelo de fotograma unico para obtener mirada 3D e incertidumbre por frame y el modelo temporal bidireccional para agregar la secuencia completa.
- Etologia de campo con video grabado: procesamiento offline de grabaciones para reconstruir patrones de atencion visual, aprovechando el modelo temporal bidireccional que usa contexto pasado y futuro.
- Seguimiento de mirada en tiempo real en recintos o experimentos interactivos: el modelo temporal causal permite inferencia online sin acceso a frames futuros, adecuado para sistemas de respuesta en vivo.
- Neurociencia cognitiva: correlacion de la mirada estimada con registros neuronales o tareas de preferencia visual, donde el cono de incertidumbre ayuda a filtrar predicciones poco fiables.
- Bienestar animal y monitorizacion: deteccion de patrones de atencion anomalos en primates cautivos mediante analisis continuo de video.
- Investigacion comparada humano-primate: uso del estimador como referencia especifica de primate frente a estimadores humanos, en estudios de evolucion de la atencion visual.
- Docencia y reproduccion de experimentos: el pipeline descargable via `hf download` y la variable `PRIMATEGAZE_WEIGHTS_DIR` facilitan replicar el montaje en laboratorios academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Por el tamano de los checkpoints (27 MB el mayor, ~1 MB los temporales) el modelo cabe holgadamente en cualquier GPU consumer, pero el consumo real depende de los frontends externos (`primateface-models` y `moge-3-vitl`), que no se detallan.
- GPU recomendadas: no disponible. Cualquier GPU con soporte PyTorch deberia bastar para los checkpoints propios; para el frontend MoGE ViT-L se recomienda una GPU con memoria suficiente, aunque no se especifica la cifra.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de los pesos, condicionado por los frontends.
- Opciones de despliegue: PyTorch nativo; descarga via `huggingface_hub` (`hf download` o `hf_hub_download`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de estimacion de mirada en primates no humanos ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Informacion muy escasa: no se declara licencia, lo que impide determinar si el uso comercial esta permitido. Antes de usarlo en produccion hay que contactar con el autor o consultar la pagina del proyecto.
- El pipeline completo incorpora `microsoft/moge-3-vitl` bajo CC BY-NC-SA 4.0, lo que restringe el uso a fines no comerciales y exige compartir bajo la misma licencia las obras derivadas.
- Modelo de nicho: entrenado para primates no humanos; su comportamiento fuera de ese dominio (rostros humanos, otros animales) no esta documentado.
- Riesgo de alucinacion o predicciones erroneas: como todo estimador de vision, puede producir miradas incorrectas en condiciones de oclusion, baja resolucion o angulos extremos; el cono de incertidumbre del modelo de fotograma unico mitiga pero no elimina este riesgo.
- Sin datos publicados de sesgos, benchmarks ni evaluacion independiente; no hay evidencia de validacion externa.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que sugiere poca adopcion y ausencia de comunidad de soporte.
- Dependencia de frontends externos que hay que descargar por separado y cuya version puede cambiar.
- No es un modelo de lenguaje: no soporta texto, codigo, tool calling ni agentes; cualquier ficha que lo trate como tal seria incorrecta.

## Enlaces

- Hugging Face: https://huggingface.co/fparodi/primategaze-weights
- Pagina del proyecto: https://pipeparodi.com/primategaze/
- Frontend de rostro de primate: https://huggingface.co/fparodi/primateface-models
- Frontend de geometria monocular: https://huggingface.co/microsoft/moge-3-vitl
