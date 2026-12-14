# Lawless1987/spiking-experiments

## Resumen

Spiking experiments es un repositorio de experimentos de redes neuronales de impulsos (spiking neural networks, SNN) desarrollados desde cero por el autor independiente Lawless1987, publicados bajo licencia Apache 2.0. No se trata de un modelo generativo preentrenado ni de un checkpoint de pesos, sino de una coleccion de scripts reproducibles que implementan y evaluan distintos mecanismos de aprendizaje en redes de impulsos sobre tareas de juguete (principalmente clasificacion de digitos MNIST y aprendizaje no supervisado por temporizacion de spikes). El repositorio esta disenado para ejecutarse en CPU de portatil, sin hardware neuromorfico especializado.

El interes del proyecto es metodologico mas que de rendimiento: cada experimento de aprendizaje fija su criterio de exito antes de ejecutarse, y los resultados nulos y los fallos se conservan junto a los exitos. Se documentan correcciones explicitas (por ejemplo, la deteccion de un bug de sinapsis en exp5/exp6 identificado en exp7) y se incluyen controles y pruebas de nulo para descartar artefactos. El experimento mas destacado, exp1, alcanza un 91,2 por ciento de precision en MNIST tras dos pasadas cortas en 19 segundos, con solo el 9,1 por ciento de los pasos neurona-oculta generando spikes.

El repositorio usa snnTorch 1.0.0 sobre PyTorch 2.14.1 (build CPU) y Brian2 2.10.1, con versiones fijadas en `requirements.txt`. No publica pesos, no define un pipeline de inferencia y no declara idiomas soportados. Su valor para desarrolladores e investigadores es como banco de pruebas reproducible de reglas de aprendizaje STDP, normalizacion sinaptica, olvido y competencia winner-take-all en redes de impulsos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de impulsos (SNN) con neuronas LIF; experimentos con STDP, winner-take-all y normalizacion sinaptica |
| Parametros totales | no disponible (depende del experimento; exp1 es una red de 2 capas sobre MNIST) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (no se publican pesos) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de codigo; no se distribuyen checkpoints) |

## Arquitectura y entrenamiento

Los experimentos se construyen sobre snnTorch y Brian2. exp1 implementa una red de dos capas con neuronas de tipo LIF en la que la informacion se transmite exclusivamente como spikes a lo largo de 25 pasos temporales, entrenada durante dos pasadas cortas sobre MNIST. exp2 modela diez neuronas LIF de estilo biologico en Brian2 con entrada creciente, para ilustrar el comportamiento de umbral. exp3 explora aprendizaje no supervisado por temporizacion de spikes (STDP) con una neurona de salida que escucha 100 entradas, de las cuales 20 disparan de forma sincronizada de manera oculta.

El resto de experimentos (exp5 a exp19) investigan mecanismos de competicion y plasticidad: normalizacion de pesos por neurona segun Diehl y Cook (2015), curriculos de bloqueo temprano, olvido uniforme y olvido consolidado que preserva sinapsis reforzadas recientemente, poblaciones inhibitorias dedicadas, un nodo inhibitorio global al estilo de Mahowald (winner-take-all de orden O(N)), umbrales de potenciacion a largo plazo (LTP) y variaciones en el jitter de las rafagas. Se incluyen pruebas de nulo (exp14, exp15) y un reescalado de mediciones (exp16). El entrenamiento se realiza en CPU, sin RLHF ni DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Clasificacion de digitos manuscritos MNIST con una SNN de dos capas (91,2 por ciento de precision en exp1).
- Simulacion de dinamica de neuronas LIF biologicas con umbral de disparo (exp2).
- Aprendizaje no supervisado por temporizacion de spikes mediante STDP (exp3, con un ratio de 3,1x sobre el grupo oculto).
- Implementacion de competicion winner-take-all con inhibicion global o poblacional (exp11, exp12).
- Mecanismos de normalizacion sinaptica, olvido y consolidacion de pesos (exp6, exp8, exp9, exp10).
- Evaluacion con criterios de exito preinscritos, controles y pruebas de nulo (exp14, exp15, exp17).
- Ejecucion completa en CPU de portatil, sin hardware neuromorfico.
- No soporta tool calling, agentes, vision general, audio ni capacidades multilingues: no es un modelo de lenguaje ni multimodal.

## Casos de uso

- Docencia e investigacion en neurociencia computacional: el repositorio sirve como material reproducible para explicar STDP, umbrales LIF y competicion neuronal con resultados medidos y fallos documentados.
- Prototipado de reglas de aprendizaje bioinspiradas: un investigador puede partir de exp3 o exp17 para probar variantes de plasticidad sinaptica antes de escalar a simulaciones mayores.
- Validacion metodologica de experimentos: los criterios preinscritos, los controles y las pruebas de nulo de exp14 y exp15 son un ejemplo practico de diseno experimental riguroso aplicable a otros proyectos de ML.
- Benchmark de bajo coste en CPU: exp1 permite verificar en 19 segundos que un entorno snnTorch/PyTorch CPU esta correctamente instalado y que una SNN basica aprende.
- Estudio de eficiencia energetica de spikes: la metrica del 9,1 por ciento de pasos neurona-oculta con spike en exp1 es util para razonar sobre dispersion de activaciones en redes de impulsos.
- Base para comparar mecanismos de inhibicion: exp11 y exp12 permiten contrastar inhibicion poblacional frente a nodo global con los mismos datos y semillas.
- Reproduccion de resultados negativos: los fallos de exp5 a exp10 documentados con semillas y ratios sirven para evitar repetir enfoques que no funcionan en este montaje.

## Benchmarks y rendimiento

| Experimento | Metrica | Resultado |
|---|---|---|
| exp1 (MNIST, SNN 2 capas) | Precision antes de entrenar | 9,0 por ciento (azar) |
| exp1 (MNIST, SNN 2 capas) | Precision tras 2 pasadas | 91,2 por ciento en 19 s |
| exp1 (MNIST, SNN 2 capas) | Fraccion de pasos neurona-oculta con spike | 9,1 por ciento |
| exp2 (LIF, Brian2) | Tasa de disparo a 5-14 mV | 0 spikes/s |
| exp2 (LIF, Brian2) | Tasa de disparo a 17-32 mV | 45 a 155 spikes/s |
| exp3 (STDP, 120 s) | Ratio grupo patron / resto | 3,1x (patron 1,76; resto 0,56) |
| exp7 (curriculo) | Semillas que superan el criterio | 0/8 control, 0/8 curriculo |
| exp8 (olvido uniforme) | Semillas que superan el criterio | 0/8 normalizacion, 0/8 olvido |
| exp9 (consolidacion) | Semillas que superan el criterio | 0/8 normalizacion, 0/8 consolidacion |
| exp10 (warmup + olvido) | Semillas que superan el criterio | 0/8 normalizacion, 0/8 warmup |
| exp11 (inhibicion poblacional) | Semillas que superan el criterio | 0/8 directa, 0/8 poblacional |
| exp12 (nodo global WTA) | Semillas que superan el criterio | 0/8 directa, 0/8 nodo global |
| exp14 (nulo barajado) | Ratio | 1,64 frente a 1,84 |
| exp15 (nulo desincronizado) | Ratio | 1,07 (salidas casi silenciosas, 0-9 spikes) |
| exp16 (reescalado) | Ratio antes de aprender | 1,07 |
| exp17 (selectividad, semillas 9-16) | Criterio >= 2,0 | PASS en 7/8; por encima del inicio 8/8; por encima del nulo de 1000 reetiquetados 8/8 |
| exp18 (umbral LTP) | Semillas que superan el criterio | 0/8 control, 0/8 umbral; ratio medio 1,839 en ambos brazos |
| exp19 (jitter 0,5 ms) | Semillas que superan el criterio | 0/8 control, 4/8 jitter ajustado; ratio medio 2,130 frente a 1,839 |

## Requisitos de hardware

- Inferencia y entrenamiento en CPU de portatil: el autor indica explicitamente que no se necesita hardware especial.
- No requiere GPU; exp1 completa el entrenamiento en 19 segundos en CPU.
- VRAM estimada: no aplica (ejecucion en CPU).
- GPU recomendadas: no aplica; el proyecto no esta optimizado para aceleracion GPU.
- Opciones de despliegue: ejecucion directa con Python mediante un entorno virtual (`python -m venv .venv`) e instalacion desde `requirements.txt`, que incluye `--extra-index-url https://download.pytorch.org/whl/cpu` para resolver los builds `+cpu` de PyTorch y torchvision.
- Latencia y throughput: solo se reporta el tiempo de exp1 (19 s para dos pasadas sobre MNIST); no hay datos de throughput para el resto.
- Dependencias fijadas: snnTorch 1.0.0, PyTorch 2.14.1 (CPU), Brian2 2.10.1.

## Comparativa con modelos similares

| Proyecto | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Lawless1987/spiking-experiments | Repositorio de experimentos SNN | no disponible | no aplica | 91,2 por ciento en MNIST (exp1) | Apache 2.0 | Hugging Face, 0 descargas |
| snnTorch (ejemplos oficiales) | Libreria y tutoriales SNN | no aplica | no aplica | variable por tutorial | MIT (libreria) | GitHub, PyPI |
| Brian2 (ejemplos oficiales) | Simulador de redes biologicas | no aplica | no aplica | variable por ejemplo | CeCILL (segun version) | GitHub, PyPI |
| NorSe / Norse | Libreria SNN sobre PyTorch | no aplica | no aplica | variable | LGPL/Apache segun componente | GitHub |

No se dispone de datos de benchmarks comparativos directos entre este repositorio y otras librerias SNN en la informacion proporcionada; la comparativa es cualitativa y se basa en el tipo de proyecto, no en mediciones equivalentes.

## Limitaciones y advertencias

- No es un modelo preentrenado: no hay pesos, checkpoints ni pipeline de inferencia; el repositorio contiene codigo de experimentos.
- No es un modelo de lenguaje ni multimodal: no soporta generacion de texto, tool calling, agentes, vision general ni audio.
- Los resultados se limitan a tareas de juguete (MNIST, patrones sinteticos) y no demuestran escalabilidad a problemas reales.
- Varios experimentos fallan de forma explicita (exp5 a exp12, exp18): los mecanismos probados no superan el criterio preinscrito en ninguna semilla.
- El bug de sinapsis detectado en exp5/exp6 (SE-R1) afecta a esos experimentos y obliga a interpretar sus resultados con cautela.
- exp15 tiene salidas casi silenciosas (0-9 spikes), por lo que su veredicto sobre aprendizaje de patrones se descarta.
- En exp19 el mecanismo responsable del exito esta indeterminado, ya que los eventos de depresion en la rafaga aumentaron en 6/8 semillas.
- El repositorio tiene 0 descargas y 0 likes: no hay validacion externa de la comunidad.
- La licencia Apache 2.0 permite uso comercial del codigo, pero no hay garantia de correccion ni soporte.
- Las fechas de creacion y actualizacion del repositorio (2026) deben tratarse como metadatos de la plataforma y no como indicador de madurez.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lawless1987/spiking-experiments
- snnTorch: https://github.com/jeshraghian/snntorch
- Brian2: https://brian2.readthedocs.io/
- PyTorch (builds CPU): https://download.pytorch.org/whl/cpu
- Referencia citada Diehl y Cook (2015): no disponible enlace directo en la informacion proporcionada
- Articulo de Mahowald sobre winner-take-all: no disponible enlace directo en la informacion proporcionada
