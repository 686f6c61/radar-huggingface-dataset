# AJx64/linear-recurrence-signal-repro

## Resumen

`AJx64/linear-recurrence-signal-repro` no es un modelo de lenguaje, sino un repositorio de reproduccion cientifica publicado en Hugging Face. Contiene el esqueleto de codigo (spec, regla de decision pre-registrada y matriz de experimentos) para replicar el resultado de la Figura 2(b) del articulo *"How Long Does Infinite Width Last? Signal Propagation in Long-Range Linear Recurrences"* de Mariia Seleznova (arXiv:2605.05113v2), enmarcado en la track de reproduccion NeurIPS 2026 ML Intern.

El objeto de estudio es una recurrencia lineal h(k) = W^k x con pesos gaussianos complejos de varianza 1/n (n entre 100 y 2000). La afirmacion a testear es que la energia de senal Monte Carlo Q_{n,k} a profundidad k = c·√n sigue el perfil critico (2/c²)·sinh(c²/2), alcanzando ~10 en c = 3 y ~190 en c = 4, en lugar de la prediccion de ancho infinito (Glorot) Q = 1. La metrica es Q_{n,k} = E‖W^k x‖²/n en escala logaritmica, con barras de error basadas en el error estandar Monte Carlo sobre 10^5 muestras.

Es relevante para investigadores interesados en propagacion de senal en arquitecturas recurrentes de largo alcance y en practicas de reproducibilidad pre-registrada. El estado actual del repositorio es "skeleton only": no se ha ejecutado ningun experimento todavia. No es un modelo entrenado ni desplegable, por lo que las secciones de capacidades, benchmarks de modelo y requisitos de hardware de inferencia no aplican en sentido estricto; se documentan a continuacion con las salvedades correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (repositorio de reproduccion cientifica; no es un modelo neuronal entrenado) |
| Parametros totales | no disponible (no es un modelo con pesos) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (documentacion en ingles) |
| Licencia | no disponible |
| Formato de pesos | no aplica (ficheros `spec.md`, `decision-rule.md`, `runs/experiment.json`, `requirements.txt`, `CITATION.cff`) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Su contenido es una especificacion experimental que reproduce el setup de las secciones 1.1 y 4 del paper: una recurrencia lineal h(k) = W^k x con W una matriz gaussiana compleja de varianza 1/n, evaluada sobre una rejilla de valores de n entre 100 y 2000 y profundidades k = c·√n. La cantidad observada es Q_{n,k} = E‖W^k x‖²/n, estimada por Monte Carlo con 10^5 muestras y reportada en escala logaritmica con errores estandar.

La innovacion metodologica del repositorio es la regla de decision pre-registrada (`decision-rule.md`), que clasifica el resultado como soportado, falsado o parcial segun si la estimacion Monte Carlo cae dentro de unos pocos errores estandar de la formula (2/c²)·sinh(c²/2). El experimento minimo consta de 6 puntos de rejilla y se ejecuta en CPU de nivel gratuito en menos de una hora, usando solo numpy y matplotlib. El codigo de referencia del autor original esta fijado al commit `78e8af7619770c9a94f2e12f88de992b6029feb4` del repositorio `mselezniova/long-range-rnn`.

## Capacidades

- Simulacion de matrices gaussianas complejas y calculo de Q_{n,k} mediante Monte Carlo (previsto, aun no implementado en el repositorio).
- Comparacion automatica de la estimacion Monte Carlo con el perfil critico (2/c²)·sinh(c²/2) y con la prediccion Glorot Q = 1.
- Aplicacion de una regla de decision pre-registrada con umbrales de soporte, falsacion y resultado parcial.
- Generacion de la figura completa (matriz de extension mas alla del gate minimo de 6 puntos).
- No soporta generacion de texto, codigo, vision, tool calling, agentes ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking ni de ninguna capacidad de inferencia neuronal.

## Casos de uso

- Reproducibilidad de resultados teoricos: un investigador puede ejecutar el gate de 6 puntos para verificar si la prediccion de ancho infinito se rompe en la practica segun el perfil critico del paper, con un coste de CPU inferior a una hora.
- Docencia en teoria de aprendizaje profundo: sirve como ejercicio introductorio de simulacion Monte Carlo y comparacion teoria-experimento para estudiantes que se inician en propagacion de senal en redes recurrentes.
- Auditoria metodologica: la regla de decision pre-registrada permite evaluar de forma objetiva y no sesgada si una replica confirma o falsa la afirmacion, evitando analisis post hoc.
- Extension de la figura original: la matriz de extension del fichero `runs/experiment.json` permite cubrir un rango mas amplio de n y c que el gate minimo, util para explorar el regimen de validez de la aproximacion de ancho infinito.
- Punto de partida para nuevas replicas: el repositorio fija versiones (commit del codigo del autor, paper v2) y dependencias minimas, lo que facilita que otros grupos partan de una base reproducible.
- Referencia para la track NeurIPS 2026 ML Intern: sirve como ejemplo de estructura de replica (spec, decision rule, matriz de runs, citation) que otros participantes pueden adoptar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio esta en estado de esqueleto y no se ha ejecutado ningun run, por lo que no existen estimaciones Monte Carlo propias que comparar con la formula del paper.

## Requisitos de hardware

- VRAM: no aplica; el experimento no usa GPU.
- GPU recomendadas: ninguna; el autor indica explicitamente que se ejecuta en CPU de nivel gratuito.
- CPU: suficiente con un nucleo; el gate minimo de 6 puntos esta "well under one CPU-hour".
- Dependencias: numpy y matplotlib unicamente (`requirements.txt`).
- Opciones de despliegue: ejecucion local con Python; no aplican vLLM, llama.cpp, Ollama ni TGI porque no hay pesos de modelo.
- Latencia y throughput: no disponibles; dependen de la implementacion del simulador, que aun no existe en el repositorio.

## Comparativa con modelos similares

No disponible. No existen modelos comparables en el sentido habitual porque este repositorio no es un modelo entrenado. Como referencia de categoria, se puede comparar con otros repositorios de reproduccion de la track NeurIPS 2026 ML Intern y con el codigo original del autor (`mselezniova/long-range-rnn`), pero no se dispone de datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Estado "skeleton only": no se ha ejecutado ningun experimento, por lo que no hay resultados que validen ni refuten la afirmacion del paper.
- No es un modelo desplegable: no contiene pesos, tokenizador ni pipeline de inferencia; no puede usarse para generacion de texto ni ninguna tarea de NLP.
- Licencia no especificada: no se indica licencia en la informacion disponible, lo que impide conocer las restricciones de uso comercial o redistribucion.
- Dependencia de un unico paper y un unico commit: la replica esta acoplada a arXiv:2605.05113v2 y al commit `78e8af76...` del codigo del autor; cambios en versiones posteriores pueden invalidar la comparacion.
- Ambito limitado: solo cubre la Figura 2(b); no reproduce el resto de resultados del paper.
- Riesgo de interpretacion: la distincion entre resultado "parcial" y "soportado" depende de los umbrales pre-registrados en `decision-rule.md`, que deben revisarse antes de sacar conclusiones.
- Sin datos de sesgo ni alucinacion: al no ser un modelo de lenguaje, estas categorias de riesgo no aplican, pero tampoco hay garantias de correccion del codigo del simulador, que aun no existe.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AJx64/linear-recurrence-signal-repro
- Paper original (arXiv): https://arxiv.org/abs/2605.05113v2
- Codigo del autor: https://github.com/mselezniova/long-range-rnn (commit `78e8af7619770c9a94f2e12f88de992b6029feb4`)
- Entrada en la track NeurIPS 2026 ML Intern: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/papers
- Datos de la track para este paper: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/papers (data/p/2605.05113.json)
