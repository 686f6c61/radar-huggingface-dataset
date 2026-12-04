# LucasThil/splice

## Resumen

SPLICE es una red de operadores preentrenada para la simulacion de flujos regidos por las ecuaciones de Navier-Stokes, desarrollada por LucasThil y publicada bajo licencia MIT. El modelo se presenta como un operator network (aprendizaje de operadores) entrenado exclusivamente sobre trayectorias puras de Euler y de difusion del dataset disco-ns, sin haber visto nunca flujos de Navier-Stokes acoplados durante el entrenamiento. Esta restriccion de diseno es el nucleo del proyecto: evalua la capacidad de generalizacion de un operador entrenado sobre regimenes fisicos simplificados cuando se le aplica a dinamicas acopladas mas complejas.

El repositorio ocupa aproximadamente 0,1 GB y contiene checkpoints en formato `.pt` (PyTorch), con nombres como `navier_stokes/r256_s0.pt`. La model card es muy escueta y no detalla arquitectura, numero de parametros ni composicion exacta del dataset de entrenamiento; la informacion disponible se limita a la procedencia de los datos y al flujo de evaluacion mediante el modulo `navier_stokes.score`.

Por su naturaleza, no es un modelo de lenguaje ni un modelo generativo de proposito general, sino un componente de simulacion cientifica orientado a investigacion en aprendizaje de operadores y fisica computacional. Su relevancia actual reside en la linea de trabajo sobre generalizacion fuera de distribucion en neural operators aplicados a mecanica de fluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de operadores (neural operator); familia concreta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo fisico, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoints en punto flotante `.pt`) |
| Idiomas soportados | no aplica |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) |
| Tamano del repositorio | ~0,1 GB |
| Dataset de entrenamiento | disco-ns (trayectorias puras de Euler y difusion) |
| Dominio | Ecuaciones de Navier-Stokes / mecanica de fluidos |

## Arquitectura y entrenamiento

La informacion disponible indica que SPLICE es una "pretrained operator network", es decir, un modelo de aprendizaje de operadores que mapea funciones de entrada a funciones de salida en el espacio de soluciones de ecuaciones en derivadas parciales. La model card no especifica la familia concreta de operador (Fourier Neural Operator, DeepONet u otra), el numero de capas ni la dimension de los espacios latentes.

El dato de entrenamiento mas relevante es negativo por diseno: el modelo se entrena solo con trayectorias puras de Euler y de difusion del dataset disco-ns y nunca ve flujos de Navier-Stokes acoplados. Esto convierte al modelo en un banco de pruebas para medir hasta que punto un operador aprendido sobre fisicas desacopladas transfiere a regimenes acoplados. No se documenta en la informacion proporcionada si hubo etapas de ajuste fino, regularizacion adicional ni el volumen de tokens o muestras empleado.

## Capacidades

- Prediccion de campos de solucion para flujos descritos por las ecuaciones de Navier-Stokes a partir de checkpoints preentrenados.
- Evaluacion de generalizacion fuera de distribucion: el modelo se aplica a flujos acoplados pese a haberse entrenado solo con Euler y difusion.
- Integracion con el ecosistema de evaluacion del proyecto mediante el modulo `navier_stokes.score`.
- Carga de librerias de flujos acoplados (`coupled_flows_s0.pt`) para puntuar el rendimiento del checkpoint.
- Uso como referencia o baseline en experimentos de neural operators para mecanica de fluidos.
- No dispone de generacion de texto, codigo, vision, tool calling ni capacidades de agente.

## Casos de uso

- Investigacion en aprendizaje de operadores: usar SPLICE como baseline preentrenado para comparar nuevas arquitecturas de neural operators sobre los mismos flujos acoplados de disco-ns.
- Estudio de generalizacion fuera de distribucion: cuantificar la degradacion al pasar de regimenes de Euler y difusion a Navier-Stokes acoplado, midiendo la brecha con el script de scoring incluido.
- Reproducibilidad de experimentos: el flujo de descarga y evaluacion documentado permite replicar resultados en un entorno controlado con el dataset disco-ns.
- Docencia en fisica computacional: ilustrar como un operador entrenado en fisicas simplificadas se comporta en regimenes mas complejos, con metricas objetivas.
- Desarrollo de pipelines de simulacion cientifica: integrar el checkpoint como componente de un sistema mayor de prediccion de flujos, siempre que el regimen de interes este cubierto por el entrenamiento.
- Pruebas de infraestructura de evaluacion: validar el modulo `navier_stokes.score` y las librerias de flujos acoplados antes de incorporar modelos propios.
- Comparativa de estrategias de entrenamiento: contrastar el rendimiento de un modelo entrenado solo con fisicas puras frente a uno entrenado con datos acoplados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas numericas de error, ni comparaciones con otros operadores, ni resultados del script de scoring sobre los flujos acoplados.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio pesa ~0,1 GB, lo que sugiere que la inferencia puede caber en GPU de consumo, pero no se confirma el consumo real en memoria.
- GPU recomendadas: no disponibles; por el tamano del checkpoint, es plausible su ejecucion en GPUs consumer (serie RTX) o incluso en CPU, sin datos oficiales que lo respalden.
- Cabe en GPU de consumo: probable por el tamano del artefacto, no confirmado.
- Opciones de despliegue: ejecucion nativa en PyTorch mediante el modulo `navier_stokes.score`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros neural operators comparables ni datos de rendimiento que permitan una comparacion rigurosa con alternativas como FNO, DeepONet u otros operadores preentrenados para Navier-Stokes.

## Limitaciones y advertencias

- Entrenado exclusivamente con trayectorias puras de Euler y difusion: no ha visto flujos de Navier-Stokes acoplados, por lo que su rendimiento en esos regimenes puede degradarse de forma significativa.
- Model card muy escasa: no se documentan arquitectura, parametros, datos exactos de entrenamiento ni metricas, lo que dificulta evaluar su calidad antes de usarlo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su precision frente a alternativas.
- Cero descargas y cero likes en Hugging Face: no hay senales de validacion por parte de la comunidad.
- No es un modelo de lenguaje: no admite prompts en texto ni tareas generativas; cualquier uso fuera de simulacion de flujos es inadecuado.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias sobre la idoneidad del modelo para produccion.
- Dependencia del ecosistema del proyecto: requiere el repositorio SPLICE, el dataset disco-ns y las librerias de flujos acoplados para funcionar segun lo documentado.
- Riesgo de extrapolacion fisica: aplicar el modelo a regimenes fuera del rango de Euler y difusion puede producir predicciones no fisicas sin aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LucasThil/splice
- Repositorio del proyecto SPLICE: https://github.com/LucasStill/SPLICE
- Pagina del proyecto: https://lucasandrei.com/pages/splice.html
- Dataset disco-ns: https://huggingface.co/datasets/sogeeking/disco-ns
