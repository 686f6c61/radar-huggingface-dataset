# husnainbinmunawar/verireason-evidence-token-calibrator-experimental

## Resumen

VeriReason evidence-token calibrator es un artefacto experimental publicado por el desarrollador independiente husnainbinmunawar dentro del proyecto VeriReason. No se trata de un modelo de lenguaje generativo, sino de un calibrador de 129 parametros que se acopla a un clasificador de inferencia de lenguaje natural (NLI) congelado para recalibrar las puntuaciones de evidencia a nivel de token. El problema que aborda es la sobreconfianza y la baja precision en la seleccion de fragmentos de evidencia que justifican una prediccion de entailment, contradiccion o neutralidad.

La relevancia del artefacto es metodologica mas que de producto: documenta un protocolo estricto de particion de datos (entrenamiento solo con las filas oficiales de train de SNLI, seleccion de umbral en dev y test de 6.000 filas reservado hasta el informe final), con verificacion reproducible mediante hash SHA-256 del checkpoint. El autor reporta una mejora de F1 de evidencia de 0,891411 a 0,994399 sin degradar la exactitud de clasificacion, que se mantiene en 0,639500.

El alcance es deliberadamente limitado: los objetivos de evidencia son heuristicas lexicas de soporte, no anotaciones humanas de spans, y el autor advierte explicitamente de que el resultado no establece recuperacion tipo FEVER, factualidad general ni verificacion segura. El repositorio tiene 0,0 GB, 11 descargas y ningun like en el momento de la consulta, lo que es coherente con su naturaleza de candidato experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Calibrador de tokens de evidencia sobre clasificador NLI congelado (no disponible el detalle de la arquitectura base) |
| Parametros totales | 129 (solo el calibrador; el clasificador congelado no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los datos de entrenamiento son SNLI, en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (libreria PyTorch; el repo ocupa 0,0 GB) |

## Arquitectura y entrenamiento

El componente publicado es un calibrador de 129 parametros que se entrena de forma separada mientras el clasificador principal y las cabezas auxiliares permanecen congelados. El entrenamiento utiliza exclusivamente las filas oficiales del split de train de SNLI; el split de dev oficial se emplea para seleccionar el umbral de decision y el split de test oficial de 6.000 filas se mantiene intacto hasta el informe final. El experimento se identifica como `verireason-evidence-token-calibration-1796268044981923000`, con checkpoint cuyo SHA-256 es `9332f2c3714b85f140c1dedcdc487e248dfe078d68f6ce1db0e73fae20dc5677`.

El autor declara verificacion fresca con resultado PASS y una bateria de puertas no regresivas: negacion, intercambio premisa/hipotesis, calibracion, contradiccion y estres. No se documentan en la informacion disponible ni el numero de tokens de entrenamiento, ni la composicion del dataset mas alla de SNLI, ni el uso de RLHF o DPO, ni innovaciones de decodificacion. La innovacion principal es el propio protocolo de calibracion de tokens de evidencia con particion estanca y verificacion criptografica del checkpoint.

## Capacidades

- Recalibracion de puntuaciones de evidencia a nivel de token sobre un clasificador NLI congelado.
- Inferencia de lenguaje natural en tres clases: entailment, contradiccion y neutralidad (accuracy reportada de 0,639500).
- Seleccion de fragmentos de evidencia lexica que soportan la prediccion, con F1 de 0,994399 en el conjunto de evaluacion reportado.
- Mantenimiento de puertas de no regresion en negacion, intercambio premisa/hipotesis, calibracion, contradiccion y estres.
- No soporta generacion de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso; no es un modelo de lenguaje.
- Capacidades multilingues: no disponibles; los datos de referencia son SNLI en ingles.

## Casos de uso

- Auditoria de sistemas NLI en produccion: el calibrador permite elevar la precision de los spans de evidencia (de 0,896627 a 0,989009) en un clasificador ya desplegado sin reentrenar el modelo base, lo que facilita explicar por que se emitio una prediccion de entailment.
- Investigacion reproducible en verificacion de hechos: sirve como referencia metodologica para experimentos con particion estanca train/dev/test y verificacion por hash, replicable en otros dominios con heuristicas lexicas equivalentes.
- Analisis de sesgos en tareas de contradiccion: las puertas de no regresion declaradas sobre negacion e intercambio premisa/hipotesis permiten usar el artefacto como banco de pruebas para detectar atajos lexicos en clasificadores NLI.
- Docencia y formacion: por su tamano (129 parametros) y su licencia Apache 2.0, es util para ilustrar calibracion de umbrales y evaluacion estanca en cursos de PLN sin requerir infraestructura de GPU.
- Preprocesado de pipelines de atribucion de citas: los tokens de evidencia calibrados pueden alimentar un paso posterior de resaltado de fragmentos en herramientas de revision documental, siempre que se acepte que los objetivos son heuristicas lexicas y no anotaciones humanas.
- Validacion de metodologia de evaluacion: equipos que construyen suites de evaluacion pueden reutilizar el esquema de puertas (negacion, contradiccion, calibracion, estres) como plantilla para sus propios informes de regresion.

## Benchmarks y rendimiento

| Metrica | Antes | Despues |
|---|---|---|
| F1 de evidencia | 0,891411 | 0,994399 |
| Precision de evidencia | 0,896627 | 0,989009 |
| Recall de evidencia | 0,886255 | 0,999848 |
| Accuracy de clasificacion | 0,639500 | 0,639500 |
| Macro-F1 de clasificacion | 0,639398 | 0,639398 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. Las cifras anteriores proceden del informe del autor sobre el conjunto de evaluacion descrito y no son comparables con benchmarks de modelos generativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 129 parametros en el calibrador, el cuello de botella es el clasificador NLI congelado, cuyo tamano no se especifica.
- GPU recomendadas: no disponibles; por el perfil del artefacto, la inferencia en CPU es plausible, pero no hay datos publicados de latencia ni throughput.
- Compatibilidad con GPU de consumo: no confirmada; el repo ocupa 0,0 GB, lo que sugiere que los pesos publicados son minimos y el modelo base debe obtenerse por separado.
- Opciones de despliegue: la libreria declarada es PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de calibracion de tokens de evidencia con este perfil (129 parametros, licencia Apache 2.0, evaluacion sobre SNLI con particion estanca). Los calibradores de temperatura clasicos y los modelos NLI de referencia no se detallan en la documentacion disponible.

## Limitaciones y advertencias

- Los objetivos de evidencia son heuristicas lexicas de soporte, no anotaciones humanas de spans; la F1 reportada mide concordancia con esas heuristicas, no calidad de evidencia real.
- El autor declara explicitamente que el resultado no establece recuperacion tipo FEVER, factualidad en dominios amplios ni verificacion segura.
- La accuracy de clasificacion se mantiene en 0,639500, un valor moderado que refleja la dificultad de SNLI y no debe interpretarse como rendimiento de produccion.
- No hay informacion sobre sesgos demograficos, linguisticos o culturales del clasificador subyacente.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la seleccion de evidencia puede amplificar atajos lexicos si se usa fuera del dominio SNLI.
- Idiomas: sin datos; el entrenamiento se limita a SNLI en ingles, por lo que el uso en castellano no esta validado.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero no se documentan garantias ni soporte; el estado es experimental y la aplicacion insignia del proyecto permanece sin cambios segun el autor.
- El checkpoint debe validarse contra el SHA-256 publicado antes de cualquier uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/husnainbinmunawar/verireason-evidence-token-calibrator-experimental
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos del autor.
