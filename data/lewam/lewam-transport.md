# LeWAM/lewam-transport

## Resumen

LeWAM Transport es un checkpoint de tipo goal-reaching (alcance de objetivos) publicado por el autor LeWAM dentro del denominado formato LeWAM v1. No se trata de un modelo de lenguaje generativo al uso, sino de un modelo de aprendizaje de dinamica y prediccion de acciones condicionadas por objetivo, orientado presumiblemente a tareas de control o planificacion sobre datos de transporte. El repositorio contiene unicamente dos ficheros: los pesos `lewam_best.pt` y la configuracion `lewam_config.json`, con un tamano total de aproximadamente 0,1 GB.

El modelo se distribuye bajo licencia MIT y se ha verificado la carga estricta de pesos, las mascaras de atencion, la salida del codificador, la prediccion de acciones condicionada por objetivo y la prediccion de dinamica contra el checkpoint original. No incluye estado del optimizador, por lo que esta pensado exclusivamente para inferencia y evaluacion, no para reanudar entrenamiento.

La informacion publica disponible es muy limitada: no se especifican arquitectura, numero de parametros, longitud de contexto, idiomas ni resultados de benchmarks. Esta ficha documenta lo que puede confirmarse a partir de la model card y marca explicitamente como "no disponible" todo aquello que el autor no ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de aprendizaje de dinamica y prediccion de acciones condicionadas por objetivo, formato LeWAM v1) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch, sin variantes GGUF/AWQ publicadas) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`lewam_best.pt`) + configuracion JSON (`lewam_config.json`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna. Lo que si se explicita es que el checkpoint implementa tres componentes funcionales verificados: un codificador (encoder) con mascaras de atencion, un cabezal de prediccion de acciones condicionada por objetivo (goal-conditioned action prediction) y un cabezal de prediccion de dinamica (dynamics prediction). Esta combinacion es caracteristica de modelos de mundo o world models para control, donde el modelo aprende a predecir transiciones de estado y a seleccionar acciones que acerquen el sistema a un objetivo dado.

El entrenamiento se realizo sobre el dataset `LeWAM/lewam-transport`, alojado tambien en Hugging Face, aunque no se publican en la model card el numero de tokens, episodios o muestras, la composicion del dataset ni si se emplearon tecnicas de ajuste como RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, mezcla de expertos) mas alla de la propia formulacion goal-reaching. Los pesos se preservan exactamente y se valido la coincidencia con el checkpoint fuente mediante carga estricta; se incluye el SHA256 de `lewam_best.pt` (`4b64b89159f1f664698b6ad83db6e2f39af7ac9f9227ce4c0134e94a53c12281`) para verificar integridad.

## Capacidades

- Prediccion de acciones condicionada por objetivo: dado un estado y un objetivo, el modelo genera acciones orientadas a alcanzarlo.
- Prediccion de dinamica: modela la transicion entre estados, lo que permite simular o anticipar la evolucion del entorno.
- Codificacion de observaciones con mascaras de atencion, apta para secuencias con elementos enmascarados.
- Carga estricta de pesos compatible con el codigo de evaluacion v1 (`scripts/eval_lewam.py`).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling, agentes conversacionales ni multilingues.
- No se documenta modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Planificacion de rutas y transporte: el modelo puede emplearse para predecir acciones que lleven un sistema de transporte desde un estado actual hasta un objetivo definido, aprovechando su cabezal goal-conditioned.
- Simulacion de dinamica de flotas: con el cabezal de prediccion de dinamica se pueden anticipar transiciones de estado en entornos de transporte para evaluar politicas antes de desplegarlas.
- Evaluacion de politicas en investigacion: util como checkpoint de referencia para comparar algoritmos de world models o de control basado en objetivos sobre el dataset `LeWAM/lewam-transport`.
- Reproducibilidad de experimentos: al preservarse los pesos exactos y publicarse el SHA256, sirve para replicar resultados de un pipeline LeWAM v1 en entornos de investigacion.
- Integracion en bucles de control offline: el modelo puede alimentar un planificador que consulte predicciones de accion y dinamica sin necesidad de interaccion con el entorno real.
- Docencia y prototipado: su tamano reducido (0,1 GB) facilita desplegarlo en maquinas modestas para experimentar con formulaciones goal-reaching.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 0,1 GB, por lo que los pesos caben holgadamente en cualquier GPU consumer actual (por ejemplo, RTX 3060 en adelante).
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no se especifican requisitos minimos.
- Cabe en GPU consumer: si, dado el tamano del repositorio.
- Opciones de despliegue: el autor indica evaluacion mediante `python scripts/eval_lewam.py --config-name transport policy=<run_name>` con el codigo LeWAM v1; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan establecer una comparacion rigurosa.

## Limitaciones y advertencias

- Informacion muy escasa: no se publican arquitectura, parametros, contexto ni idiomas, lo que dificulta evaluar su idoneidad sin inspeccionar el codigo y la configuracion.
- No incluye estado del optimizador: no es posible reanudar entrenamiento desde este checkpoint, solo inferencia o evaluacion.
- Dependencia del codigo LeWAM v1: requiere descargar los ficheros en `$STABLEWM_HOME/checkpoints/<run_name>/` y usar el script de evaluacion del proyecto; no es un modelo autonomo.
- Sin garantias de rendimiento: al no haber benchmarks publicados, no puede afirmarse su calidad frente a alternativas.
- Riesgo de sobreajuste al dataset `LeWAM/lewam-transport`: al no documentarse la composicion del dataset, la generalizacion a otros dominios de transporte es incierta.
- Licencia MIT: permite uso comercial y modificacion, pero conviene verificar las dependencias del codigo LeWAM v1 y del dataset, que pueden tener condiciones distintas.
- Sin datos sobre sesgos: no se documentan sesgos conocidos, aunque al no ser un modelo linguistico el riesgo de sesgo textual es bajo; si puede heredar sesgos presentes en los datos de transporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeWAM/lewam-transport
- Dataset asociado: https://huggingface.co/datasets/LeWAM/lewam-transport
