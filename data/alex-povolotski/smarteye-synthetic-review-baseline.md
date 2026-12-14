# alex-povolotski/smarteye-synthetic-review-baseline

## Resumen

SmartEye synthetic safety-review triage baseline es un clasificador tabular experimental publicado por el usuario alex-povolotski. No es una red neuronal ni un modelo de lenguaje: se trata de un clasificador Gaussian Naive Bayes que recibe cuatro puntuaciones numericas (support, contradiction, visible_fraction y coverage) y devuelve una de tres recomendaciones de triaje para un revisor humano: review_likely_event, review_likely_no_event o insufficient_evidence. Su proposito es exclusivamente demostrativo y pedagogico, dentro de un flujo de revision de seguridad laboral con intervencion humana.

El modelo no procesa video ni imagenes, no detecta personas ni equipos de proteccion y no determina lo que ha ocurrido. El autor lo presenta explicitamente como una demostracion escrita de forma independiente y no como el modelo comercial SmartEye ni su detector Core ML. Los pesos se almacenan en un artefacto JSON inspeccionable (triage-model.json) que contiene priors, medias y varianzas por clase, acompanado de un script en Python de biblioteca estandar que aplica reglas explicitas de abstencion.

Su relevancia es limitada pero concreta: sirve como linea base reproducible para detectar regresiones en pipelines de triaje sintetico y como ejemplo de diseno con abstención explicita en entornos de seguridad critica. No hay datos publicados sobre arquitectura transformer, parametros, contexto ni cuantizacion, porque no aplica a este tipo de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gaussian Naive Bayes tabular con reglas explicitas de abstencion |
| Parametros totales | no disponible (el artefacto son priors, medias y varianzas por clase en JSON) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 4 campos numericos) |
| Tipos de cuantizacion | no aplica (artefacto JSON en coma flotante) |
| Idiomas soportados | en (etiquetas y documentacion en ingles) |
| Licencia | no disponible |
| Formato de pesos | JSON (triage-model.json), sin pickle ni pesos externos |
| Entradas | support, contradiction, visible_fraction, coverage (valores 0-1) |
| Salidas | review_likely_event, review_likely_no_event, insufficient_evidence |
| Requisitos de ejecucion | Python 3.10 o superior, solo biblioteca estandar, sin GPU ni red |

## Arquitectura y entrenamiento

El clasificador es un Gaussian Naive Bayes que modela la distribucion de cada una de las cuatro variables de entrada de forma condicionalmente independiente dada la clase, con priors de clase, medias y varianzas almacenadas en triage-model.json. Sobre esa salida probabilistica se aplican reglas de abstencion explicitas: el modelo devuelve insufficient_evidence cuando la visibilidad o la cobertura son bajas, cuando las senales entran en conflicto o cuando no logra separar las clases. Esta capa de reglas es parte del diseno y no un postprocesado opcional.

Los datos de entrenamiento son completamente sinteticos: un generador original de numeros inventados produce 720 filas de entrenamiento y 360 filas de validacion retenida, balanceadas entre clases. Distintas semillas deterministas instancian las mismas distribuciones disenadas. No se usaron fotos, clips grabados, identidades de trabajadores, datos de clientes, ficheros previos de SmartEye ni modelos externos. El entrenamiento es reproducible mediante el script train_synthetic.py, que regenera tanto el modelo como el fichero de evaluacion.

## Capacidades

- Clasificacion tabular de triaje: asigna una de tres recomendaciones a partir de cuatro puntuaciones de evidencia en el rango 0-1.
- Abstención explicita: devuelve insufficient_evidence ante baja visibilidad, baja cobertura, conflicto entre senales o clases no separables.
- Ejecucion totalmente offline: no requiere cuenta, GPU, imagen, subida ni conexion de red.
- Inspeccionabilidad: el artefacto JSON es legible y auditable, sin pickle ni formato ejecutable.
- Integracion como biblioteca: se importa la funcion predict desde triage.py pasando un diccionario con los cuatro campos.
- Interfaz de linea de comandos: acepta un JSON con los cuatro valores y devuelve la recomendacion junto con human_review_required: true.
- Pruebas unitarias incluidas: se ejecutan con python3 -B -m unittest -v.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio, thinking mode ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Deteccion de regresiones en pipelines de triaje sintetico: el modelo sirve como referencia fija contra la que comparar cambios en generadores de datos o en reglas de negocio, gracias a su evaluacion reproducible sobre 360 filas retenidas.
- Prototipado de flujos human-in-the-loop: permite ensayar la interfaz y la logica de un sistema que siempre exige revision humana, incluida la ruta de abstención, antes de invertir en modelos reales.
- Docencia y divulgacion sobre abstención en IA: ilustra con codigo minimo como un clasificador puede declinar decidir en lugar de forzar una etiqueta, un patron relevante en seguridad critica.
- Pruebas de integracion en entornos sin red: al ejecutarse solo con la biblioteca estandar de Python, encaja en entornos air-gapped o en contenedores minimos para validar contratos de datos.
- Validacion de esquemas de entrada: sirve para comprobar que un sistema aguas arriba produce los cuatro campos en rango 0-1 y con la semantica esperada antes de conectarlo a un modelo real.
- Ejemplo de empaquetado seguro de artefactos: demuestra como distribuir pesos en JSON inspeccionable en lugar de pickle, util como referencia para revisiones de seguridad de la cadena de suministro de modelos.
- Generacion de casos de prueba para revisores: combinado con el dataset de vinetas ficticias, permite construir escenarios de formacion sobre cuando un revisor debe pedir mas evidencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision en holdout sintetico (307/360) | 85,28 % |
| Fallos totales | 53, todos abstenciones en casos direccionales |
| Reversiones entre etiquetas direccionales | 0 |
| Filas de entrenamiento | 720 |
| Filas de validacion retenida | 360 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) porque no aplican a este tipo de modelo. El autor advierte que esta prueba sirve para detectar regresiones, no para estimar seguridad real.

## Requisitos de hardware

- VRAM: no aplica; el modelo no usa GPU.
- GPU recomendadas: ninguna; la inferencia es puramente CPU.
- Cabe en cualquier maquina con Python 3.10 o superior, incluidos portatiles modestos y contenedores minimos.
- Despliegue: ejecucion directa con python3 triage.py o importando predict desde triage.py; no hay endpoint de inferencia alojado ni integracion con vLLM, llama.cpp, Ollama o TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles de forma publicada; por la naturaleza del artefacto (cuatro operaciones gaussianas y reglas de abstención) se espera un coste despreciable por peticion, aunque el autor no reporta cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmartEye synthetic review baseline | Gaussian Naive Bayes tabular | 4 puntuaciones 0-1 | 3 clases con abstención | no disponible | Hugging Face, ejecucion offline |
| Clasificadores tabulares tipo scikit-learn (p. ej. GaussianNB, LogisticRegression) | Estadisticos | Vector de caracteristicas | Etiqueta de clase | BSD-3-Clause (scikit-learn) | PyPI, ampliamente extendido |
| Modelos de triaje comercial SmartEye | No disponible | Video y sensores | No disponible | Propietaria | Producto comercial |

No se dispone de comparaciones publicadas frente a alternativas especificas de triaje de seguridad laboral. La comparacion con utilidades genericas de clasificacion tabular es orientativa: la diferencia principal de este modelo es la capa de abstención integrada y el empaquetado en JSON inspeccionable.

## Limitaciones y advertencias

- No debe usarse para alarmas de seguridad en tiempo real, vigilancia de trabajadores, decisiones de empleo, cumplimiento normativo, adjudicacion de incidentes ni sustitucion de personal formado.
- Las entradas numericas dependen de juicios subjetivos; la condicion ambiental, la geometria de camara y la informacion faltante no estan validadas.
- No debe introducirse informacion identificativa: nombres, identificadores, grabaciones privadas de instalaciones u otros datos personales.
- El autor no reclama validacion externa; la precision del 85,28 % procede de datos sinteticos generados por el propio autor y no es extrapolable a rendimiento real.
- La puntuacion del modelo, cuando existe, refleja solo las puntuaciones relativas de clase del modelo sintetico; no es una confianza calibrada ni una estimacion de riesgo.
- Licencia no especificada en la informacion disponible: verificar condiciones antes de cualquier uso, incluido el comercial.
- Idioma unico en ingles; sin soporte multilingue.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de interpretar la etiqueta como conclusion definitiva cuando el diseno exige revision humana en los tres casos.
- El modelo no fue entrenado ni probado con los recursos complementarios (Space de demostracion ni dataset de vinetas de evaluacion).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alex-povolotski/smarteye-synthetic-review-baseline
- Space de demostracion: https://huggingface.co/spaces/alex-povolotski/smarteye-demo
- Dataset de vinetas ficticias de evaluacion: https://huggingface.co/datasets/alex-povolotski/smarteye-safety-review-eval
- Paper: no disponible
- Blog o repositorio adicional: no disponible
