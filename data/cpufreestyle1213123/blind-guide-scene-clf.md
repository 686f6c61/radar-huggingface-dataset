# cpufreestyle1213123/blind-guide-scene-clf

## Resumen

Blind-Guide Scene Classifier es un clasificador binario experimental desarrollado por el usuario cpufreestyle1213123 que mapea la salida estructurada de un modelo de visión-lenguaje (VLM) a una decisión binaria street / not_street, orientada a asistencia a personas con discapacidad visual. No es un modelo de lenguaje ni una red neuronal profunda: se trata de una regresión logística de 6 características de entrada implementada en numpy puro, ejecutable en CPU en cuestión de segundos.

El modelo ocupa una posición muy concreta dentro de una tubería mayor: recibe el JSON estructurado que emite un VLM (Qwen3.5-35B en el proyecto original) con campos como scene, objects y confidence, y decide si la escena es transitable. Su propósito declarado es corregir falsos negativos del VLM, que tiende a clasificar como no transitables escenas de exterior con escaleras o escaleras mecánicas.

El autor es explícito sobre el carácter no productivo del artefacto: se entrenó con 64 muestras (solo 25 con etiqueta humana confirmada), su validación cruzada leave-one-out se queda en 60 por ciento sobre el subconjunto humano y no supera a la capa de reglas heurísticas del mismo proyecto (89 por ciento). Es, por tanto, una demostración de flujo de trabajo y no un componente apto para decisiones de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica binaria sobre 6 caracteristicas (implementacion numpy) |
| Parametros totales | 7 (6 pesos mas sesgo), segun la descripcion de caracteristicas y pesos del README |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de 6 caracteristicas) |
| Tipos de cuantizacion | no disponible (pesos en JSON de precision completa) |
| Idiomas soportados | no disponible (el modelo no procesa texto libre; consume JSON con campos en ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | JSON (model.json autocontenido con pesos, parametros de estandarizacion y definicion de caracteristicas) |

## Arquitectura y entrenamiento

La arquitectura es una regresion logistica clasica: seis caracteristicas derivadas de la salida del VLM (si el modelo dice street, numero de elementos de transitabilidad, numero de palabras de primer plano u objetos, presencia de red de suelo, numero de objetos y baja confianza del modelo) combinadas linealmente y pasadas por una sigmoide para producir prob_street. No hay capas ocultas, atencion ni mecanismo de secuencia; la implementacion es numpy puro y el entrenamiento se ejecuta en CPU en segundos.

El conjunto de entrenamiento procede del dataset blind-guide-vlm-eval: 64 muestras en total, de las cuales solo 25 tienen etiqueta humana confirmada y las 52 restantes son preetiquetados debiles (weak supervision). No se documenta uso de RLHF, DPO ni tecnicas de alineacion. Los pesos aprendidos tienen direccion coherente con la intuicion del dominio (modelo dice street +1,06, presencia de suelo +0,86, palabras de primer plano -0,65), pero el volumen de datos impide capturar los priors humanos codificados en la capa de reglas, que es precisamente lo que el autor senala como causa de que el clasificador no la supere.

## Capacidades

- Clasificacion binaria de escena en street / not_street a partir de la salida estructurada de un VLM.
- Consumo de JSON con campos scene, objects y confidence; devuelve etiqueta y probabilidad de street.
- Inferencia en CPU sin dependencias de GPU ni frameworks de deep learning (solo numpy).
- Entrenamiento reproducible en segundos mediante train.py.
- Autocontenido: model.json incluye pesos, parametros de estandarizacion, definicion de caracteristicas y metricas.
- No soporta tool calling, agentes, razonamiento multi-paso, vision directa ni procesamiento de lenguaje natural.
- No tiene capacidades multilingues: opera sobre campos JSON en ingles.

## Casos de uso

- Demostracion didactica de tuberias VLM mas clasificador ligero: sirve para ilustrar como se encadena la salida estructurada de un VLM con una etapa de decision supervisada en un curso o tutorial.
- Prototipado de asistentes de movilidad: como paso intermedio en un sistema de guiado por voz para personas ciegas, aportando una segunda opinion binaria sobre la transitabilidad de una escena capturada con movil o gafas.
- Analisis de errores de un VLM: el clasificador y sus pesos permiten estudiar que caracteristicas del JSON del VLM correlacionan con aciertos y fallos, util para depurar prompts o esquemas de salida.
- Referencia de linea base en evaluacion: util como baseline trivial frente al que medir futuros clasificadores entrenados con mas datos en el mismo proyecto blind-guide-vlm-eval.
- Ejemplo de weak supervision: el desglose entre 25 etiquetas humanas y 52 preetiquetados sirve para discutir el impacto de la supervision debil en conjuntos pequenos.
- Prueba de infraestructura de inferencia en CPU: al ejecutarse en segundos y sin GPU, puede usarse para validar el cableado de una tuberia de datos antes de sustituir el clasificador por uno mas capaz.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| LOOCV del clasificador (64 muestras) | 81% |
| LOOCV del clasificador (25 etiquetas humanas) | 60% |
| Linea base de reglas (64 muestras) | 89% |
| Linea base de escena directa del VLM (64 muestras) | 81% |
| Ajuste sobre el conjunto de entrenamiento | 89% |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las cifras anteriores son metricas internas de validacion cruzada leave-one-out sobre un conjunto de 64 muestras y no constituyen indicadores de producto.

## Requisitos de hardware

- VRAM: 0 GB; la inferencia es exclusivamente en CPU.
- GPU recomendadas: ninguna; no requiere acelerador.
- Cabe en cualquier GPU de consumo y en cualquier CPU moderna; el cuello de botella es el parseo de JSON, no el computo.
- Despliegue: script Python con numpy (predict.py); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: el autor describe el entrenamiento como de segundos en CPU; no se publican cifras de latencia de inferencia, aunque por la naturaleza del modelo (producto escalar de 6 dimensiones) es despreciable frente a la llamada al VLM.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Blind-Guide Scene Classifier | Regresion logistica sobre caracteristicas del VLM | 7 | no aplica | CC BY 4.0 | Experimental, 64 muestras, LOOCV 81% |
| Capa de reglas del mismo proyecto | Heuristica manual | 0 | no aplica | no disponible | Linea base a superar, 89% en las mismas 64 muestras |
| VLM Qwen3.5-35B (etapa previa) | Modelo vision-lenguaje | 35B (segun denominacion del autor) | no disponible | no disponible | Genera el JSON de entrada; su clasificacion directa rinde 81% |

No se dispone de informacion sobre otros clasificadores comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Conjunto de entrenamiento minimo: 64 muestras, de las cuales solo 25 con etiqueta humana; el autor advierte que se necesitarian cientos o miles para superar la capa de reglas.
- Rendimiento inferior a la linea base de reglas (81% frente a 89% en el total; 60% en el subconjunto humano), por lo que no debe usarse como componente de decision.
- Riesgo elevado de sobreajuste: el ajuste en entrenamiento (89%) supera la validacion cruzada, sintoma de varianza alta con tan pocos datos.
- No apto para decisiones criticas de seguridad: la propia model card lo declara explicitamente; un falso positivo de transitabilidad en un asistente para personas ciegas puede tener consecuencias graves.
- Dependencia total de la calidad del VLM aguas arriba: si el JSON de entrada es erroneo o el esquema cambia, las caracteristicas dejan de ser validas.
- Sin soporte documentado de otros idiomas ni de entradas distintas del esquema JSON esperado.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero solo cubre pesos y documentacion; las imagenes de entrenamiento conservan sus licencias originales.
- Proyecto sin descargas ni likes en el momento de la consulta y creado en diciembre de 2026; no hay senales de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cpufreestyle1213123/blind-guide-scene-clf
- Dataset referenciado en la model card: blind-guide-vlm-eval (no se proporciona URL directa en la informacion disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
