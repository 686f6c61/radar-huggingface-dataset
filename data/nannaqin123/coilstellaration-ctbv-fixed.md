# NannaQin123/coilstellaration-ctbv-fixed

## Resumen

CoilStellaration CTBV es un modelo de inferencia en formato ONNX desarrollado por el usuario NannaQin123 para la pista Fixed Shape del benchmark CoilStellaration, organizado por Proxima Fusion. No es un modelo de lenguaje: resuelve un problema de ingenieria inversa en el ambito de la fusion nuclear, concretamente la generacion de configuraciones de bobinas magneticas para reactores estelarator. Dada una frontera de plasma representada en serie de Fourier y cuatro requisitos de ingenieria, devuelve cinco bobinas independientes con sus corrientes para una configuracion de tres periodos de campo.

El modelo combina tres componentes: un predictor neuronal, un modulo de validacion fisica y un solver de respaldo basado en el algoritmo de Levenberg-Marquardt. La innovacion principal es la optimizacion para CPU, con reutilizacion de la base de Fourier entre iteraciones del solver y precalculo de matrices fijas para las funciones de base y sus derivadas, lo que reduce calculos fisicos redundantes. El artefacto `model.onnx` ocupa 45,79 MiB y es autocontenido.

Es relevante porque aborda un cuello de botella real en el diseno de estelaradores: la optimizacion de bobinas es computacionalmente costosa y tradicionalmente requiere GPU o clusters. Este modelo demuestra que es posible obtener configuraciones validas con inferencia en CPU, lo que democratiza la experimentacion en diseno de reactores de fusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: predictor neuronal + validacion fisica + solver Levenberg-Marquardt |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (artefacto ONNX de 45,79 MiB) |
| Idiomas soportados | no aplica |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`) |
| Entrada | Frontera de plasma en serie de Fourier + 4 requisitos de ingenieria |
| Salida | 5 bobinas independientes con sus corrientes |
| Configuracion | 3 periodos de campo (three-field-period) |
| Tamano del repositorio | 0,0 GB (artefacto de 45,79 MiB) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de tres etapas. Primero, un predictor neuronal genera una configuracion inicial de bobinas. Esta configuracion se somete a un modulo de validacion fisica; si supera los criterios, se acepta directamente. En caso contrario, se pasa a un solver de Levenberg-Marquardt que refina la solucion. El predictor neuronal y sus pesos provienen del modelo phanerozoic Direct, el modulo de validacion fisica es una adaptacion del modelo Carbon787 Interior Portfolio LM, y el solver LM de respaldo procede del modelo a-hernandez Net LM.

Las modificaciones propias de CTBV se centran en eficiencia computacional: reutilizacion de la base de Fourier entre iteraciones del solver LM y calculo mediante matrices fijas de las funciones de base y sus derivadas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, ya que no es un modelo de lenguaje. El dataset referenciado es `proxima-fusion/coilstellaration`.

## Capacidades

- Prediccion de configuraciones de bobinas magneticas para estelaradores a partir de una frontera de plasma en representacion de Fourier.
- Manejo de cuatro requisitos de ingenieria como entrada adicional.
- Generacion de cinco bobinas independientes con sus corrientes asociadas.
- Validacion fisica integrada de las soluciones generadas.
- Refinamiento mediante solver Levenberg-Marquardt cuando la prediccion neuronal no supera la validacion.
- Inferencia optimizada para CPU, sin necesidad de GPU.
- Formato ONNX autocontenido, portable entre frameworks (ONNX Runtime, etc.).
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni modos de pensamiento, al no ser un modelo de lenguaje.

## Casos de uso

- Diseno preliminar de bobinas para estelaradores: el modelo genera rapidamente una configuracion inicial de cinco bobinas a partir de una frontera de plasma dada, sirviendo como punto de partida para refinamiento posterior con codigos de fisica de mayor fidelidad.
- Exploracion de espacio de diseno en CPU: investigadores sin acceso a GPU pueden iterar sobre distintas fronteras de plasma y requisitos de ingenieria usando unicamente CPU, gracias a la optimizacion del artefacto ONNX.
- Validacion cruzada de soluciones: el modulo de validacion fisica integrado permite descartar configuraciones invalidas antes de invertir tiempo en simulaciones costosas, actuando como filtro de primer nivel.
- Benchmarking de metodos de optimizacion: al integrar predictor neuronal, validacion y solver LM en un unico pipeline, sirve como referencia para comparar estrategias de resolucion en la pista Fixed Shape de CoilStellaration.
- Prototipado rapido en entornos con recursos limitados: el tamano de 45,79 MiB y la inferencia en CPU permiten desplegarlo en portatiles o contenedores ligeros para experimentacion educativa o de investigacion inicial.
- Generacion de datasets sinteticos de configuraciones de bobinas: el modelo puede producir pares entrada-salida (frontera de plasma, requisitos, bobinas) para entrenar o evaluar otros modelos de diseno de estelaradores.
- Integracion en pipelines de optimizacion multiobjetivo: como generador de soluciones iniciales dentro de bucles de optimizacion que combinen objetivos fisicos y de ingenieria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para inferencia en CPU.
- GPU: no requiere GPU; puede ejecutarse en CPU. No se especifican GPU recomendadas porque el diseno es explicitamente CPU-optimized.
- Cabe en cualquier equipo consumer: el artefacto ONNX ocupa 45,79 MiB.
- Despliegue: ONNX Runtime (principal opcion dada la libreria `onnx`); compatible con cualquier runtime que soporte el formato ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card menciona mejoras de eficiencia en CPU (reutilizacion de base de Fourier, matrices fijas) pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| CoilStellaration CTBV | Hibrido (NN + validacion + LM) | CPU-optimized, pista Fixed Shape | MIT | Hugging Face |
| phanerozoic Direct | Predictor neuronal | Base del predictor de CTBV | MIT | Hugging Face |
| Carbon787 Interior Portfolio LM | Validacion fisica + LM | Base del modulo de validacion de CTBV | MIT | Hugging Face |
| a-hernandez Net LM | Solver LM | Base del solver de respaldo de CTBV | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en la pista Fixed Shape de CoilStellaration con configuracion de tres periodos de campo; no generaliza a otras configuraciones sin reentrenamiento o adaptacion.
- No es un modelo de lenguaje: no soporta generacion de texto, codigo, razonamiento general ni ninguna tarea de NLP.
- No se han publicado metricas de rendimiento ni benchmarks, por lo que no es posible evaluar su calidad relativa frente a alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- El modelo incorpora componentes de tres modelos MIT; aunque la licencia es MIT, es responsabilidad del usuario verificar el cumplimiento de las atribuciones en los avisos incluidos (`notices/Carbon787-LICENSE.txt`).
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (en el sentido de soluciones fisicamente invalidas que superen la validacion) ni limites de contexto, al no ser un modelo de lenguaje.
- La fecha de creacion indicada (2026-12-12) es futura respecto a la fecha habitual de consulta; conviene verificar la vigencia del repositorio.
- Para uso en produccion, la validacion fisica integrada es un filtro, pero no sustituye a simulaciones de mayor fidelidad; las soluciones deben verificarse con codigos de fisica de plasma antes de cualquier aplicacion real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NannaQin123/coilstellaration-ctbv-fixed
- Benchmark CoilStellaration (Space): https://huggingface.co/spaces/proxima-fusion/coilstellaration-bench
- Modelo phanerozoic Direct: https://huggingface.co/phanerozoic/coilstellaration-direct
- Modelo Carbon787 Interior Portfolio LM: https://huggingface.co/Carbon787/coilstellaration-interior-portfolio-lm
- Modelo a-hernandez Net LM: https://huggingface.co/a-hernandez/coilstellaration-net-lm
- Dataset: https://huggingface.co/datasets/proxima-fusion/coilstellaration
