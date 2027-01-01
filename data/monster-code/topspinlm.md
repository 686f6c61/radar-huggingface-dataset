# Monster-Code/TopspinLM

## Resumen

TopspinLM es un modelo de reinforcement learning de codigo abierto desarrollado por Monster-Code que aprende a jugar a tenis de mesa 3D desde cero. No es un modelo de lenguaje de proposito general: es una politica neuronal de muy pequeno tamano (350.406 parametros en su configuracion maxima) que combina una arquitectura de transformer causal de 3 capas con un token QUERY cotidiano para mapear observaciones fisicas (17 numeros) a acciones discretas (5 movimientos de pala). El modelo forma parte de un proyecto mayor denominado Topspin Court, un simulador de tenis de mesa de ~250 lineas escrito en numpy con fisica realista (gravedad, drag cuadratico, efecto Magnus, botes y friccion).

La relevancia de TopspinLM radica en dos factores. Primero, demuestra que un transformer diminuto puede entrenarse mediante aprendizaje por refuerzo (PPO) combinado con destilacion de conocimiento desde una politica MLP mas simple (TopspinNano, 71.942 parametros), alcanzando un 88,7% de devoluciones legales en saques de validacion. Segundo, el entrenamiento completo cabe en una CPU en 20-30 minutos dentro de un unico notebook de Colab, lo que lo convierte en una referencia practica para experimentar con RL, transformers y destilacion sin infraestructura GPU.

El contexto es especialmente corto: cada "frase" de entrada se limita a 17 tokens. Este dato es destacable: no se trata de un modelo para lenguajes naturales ni para tareas de generacion abierta, sino para secuencias de estado numerico cuantizadas. Su licencia MIT permite uso libre, incluido el comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de 3 capas, 4 cabezas, dimension oculta d=96, con token QUERY aprendido; complementado por cabezas actor/critic |
| Parametros totales | 350.406 (configuracion TopspinLM); 71.942 para TopspinNano (MLP) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 17 tokens (una sentencia de estado por decision) |
| Tipos de cuantizacion | No se documenta formato de cuantizacion de pesos; los estados numericos se cuantizan en 128 "palabras" para la entrada |
| Idiomas soportados | Ingles (documentacion); el modelo no procesa lenguaje natural |
| Licencia | MIT |
| Formato de pesos | no disponible (no se especifica safetensors, GGUF ni otro; se menciona PyTorch y JavaScript para el demo de navegador) |

## Arquitectura y entrenamiento

TopspinLM es un transformer causal de 3 capas con d=96 y 4 cabezas de atencion. Cada uno de los 17 numeros del estado fisico (posicion, velocidad y efecto de la pelota; posicion y velocidad de la pala; conteo de botes; tres caracteristicas de "coach" que incluyen delta y, delta z y tiempo de llegada) se recorta y cuantiza en 128 valores discretos, formando una "frase" de 17 tokens. Al final se anade un token QUERY aprendido; su embedding de salida alimenta las cabezas actor y critic para decidir la accion entre 5 opciones (`stay`, `left`, `right`, `up`, `down`). La idea subyacente es tratar la prediccion del siguiente token como la prediccion del golpe, con acciones discretas y una politica determinista en evaluacion.

El entrenamiento sigue un esquema en dos fases. Primero, TopspinNano (MLP `17 -> 256 -> 256 -> 5` mas cabeza de valor) se entrena desde cero con PPO durante 1,2 millones de pasos de entorno, alcanzando un 89,8% de devoluciones legales y un 100% de toques de pelota en saques de validacion. Despues, se graban 150.000 estados con sus logits de accion y se destila en TopspinLM mediante KL divergence durante 3 epocas, lo que eleva las devoluciones a ~58%. Finalmente, TopspinLM se afina con PPO durante 400.000 pasos (lr 3e-4) hasta llegar al 88,7% de devoluciones y un 98,0% de toques. El motivo de la destilacion es que un transformer entrenado exclusivamente con RL aprende muy despacio al inicio (~8% de toques tras 250.000 pasos). Las recompensas por punto son: +1,0 por devolucion legal (+0,2 si es profunda), +0,15 por tocar la pelota, -0,25 si la pelota va a la red o fuera tras el golpe, -1,0 por fallar y -0,001 por paso.

## Capacidades

- Control de politica en un entorno fisico 3D: devolver saques de tenis de mesa con efecto (topspin, backspin y sidespin).
- Razonamiento secuencial sobre estados numericos: las 3 capas causales procesan la trayectoria como una secuencia de 17 tokens.
- Toma de decisiones discreta: selecciona entre 5 acciones de movimiento de pala.
- Evaluacion determinista: con politica greedy alcanza el 88,7% de devoluciones en 256 saques de validacion (dificultad 0,0).
- Ejecucion en navegador: los pesos se incrustan en un unico archivo `play.html` de ~2,2 MB y se ejecutan en JavaScript puro, sin servidor.
- Soporte de RL y destilacion: reproducible en CPU (~20-30 minutos) y con modo `QUICK = True` (~3 minutos) para pruebas rapidas.
- No dispone de generacion de texto, codigo, matematicas, vision, audio, tool calling ni capacidad multilingue, ya que no es un modelo de lenguaje general.

## Casos de uso

- Educacion en reinforcement learning: el notebook de Colab permite entrenar una politica desde cero en CPU, ilustrando PPO, destilacion KL y transformers pequenos sin necesidad de GPU.
- Investigacion en modelos diminutos: base de referencia para estudiar cuantizacion de entradas numericas (128 palabras), atencion causal con token QUERY y eficiencia de parametros (350K frente a presupuesto de 10M).
- Prototipado de agentes en simuladores: Topspin Court sirve como entorno de pruebas para politicas de control en fisica realista (gravedad, drag, efecto Magnus) que se puede ejecutar en cualquier maquina.
- Demos interactivas en navegador: `play.html` incrusta los pesos y ofrece juego real contra el bot en JavaScript, util para presentaciones, aulas y divulgacion tecnica sin servidor.
- Comparacion de paradigmas de aprendizaje: permite contrastar MLP con PPO frente a transformer con destilacion y PPO, usando la tasa de retorno y el porcentaje de toques como metricas controladas.
- Generacion de politicas para juegos arcade: el modelo puede adaptarse como bot para juegos de tenis con acciones discretas y estados de 17 dimensiones, con requisitos minimos de computo.
- Validacion de tecnicas de distribucion: los pesos embebidos en HTML demuestran un caso extremo de empaquetado de modelos (2,2 MB) para distribucion sin dependencias externas.

## Benchmarks y rendimiento

| Cerebro | Parametros | Entrenamiento | Tasa de retorno | Toque de pelota |
|---|---:|---|---:|---:|
| Pala aleatoria | 0 | — | 0,0% | 2,5% |
| TopspinNano (MLP) | 71.942 | PPO, 1,2M pasos | 89,8% | 100% |
| TopspinLM | 350.406 | destilacion 150k estados + PPO 400k pasos | 88,7% | 98,0% |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo completo corre en CPU; el entrenamiento en un unico notebook de Colab tarda ~20-30 minutos (modo `QUICK = True`: ~3 minutos).
- VRAM estimada: no disponible; con 350.406 parametros en punto flotante de 32 bits la huella de pesos es inferior a 2 MB, pero la documentacion no especifica requisitos de VRAM.
- GPU recomendadas: no aplica; no se proporcionan datos de GPU especificos.
- Cabe en GPU de consumo: si, cualquier GPU consumer (incluso integradas) podria ejecutar la inferencia por el tamano del modelo, aunque no se documenta.
- Opciones de despliegue: ejecucion nativa en PyTorch, demo aislada en navegador mediante `play.html` (JavaScript puro) y notebook de Colab; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| TopspinLM | 350.406 | 17 tokens | 88,7% devoluciones | MIT | Hugging Face + GitHub |
| TopspinNano | 71.942 | 17 numeros (sin contexto secuencial) | 89,8% devoluciones | MIT | Incluido en el repo |
| Pala aleatoria | 0 | — | 0,0% devoluciones | no disponible | — |

No se identifican modelos equivalentes publicados de tenis de mesa con transformer diminuto en la informacion disponible. Las alternativas mas cercanas son politicas MLP entrenadas con PPO sobre simuladores similares, pero no se proporcionan datos de otros proyectos para comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Especializacion extrema: el modelo solo resuelve tenis de mesa 3D en el simulador Topspin Court; no generaliza a tareas de lenguaje, vision ni control fuera de ese entorno.
- Contexto reducido: la ventana es de 17 tokens (un estado por decision); no hay memoria de largo plazo ni procesamiento de secuencias extendidas.
- Dependencia de caracteristicas de "coach": tres de los 17 numeros de entrada son calculos de balistica (delta y, delta z, tiempo de llegada); sin ellas el aprendizaje se degrada y la politica asume un observador con prediccion de trayectoria.
- Simulador arcade: Topspin Court (~250 lineas de numpy) no es una simulacion de robots; las metricas (88,7%) son sobre 256 saques de validacion con dificultad 0,0 y politica greedy, no sobre entornos reales.
- Riesgo de sobreajuste al entorno: los autores no reportan evaluacion con perturbaciones de fisica, distintos niveles de dificultad ni variaciones de parametros.
- Sesgos: no se documentan sesgos eticos, pero el modelo hereda la distribucion del simulador y del profesor TopspinNano; no se han analizado fallos sistematicos.
- Licencia MIT: permite uso comercial sin restricciones; no supone un obstaculo para produccion, aunque el alcance del modelo es muy limitado.
- Formato de pesos no documentado: no se indica si se publican pesos en safetensors, PyTorch ni otro formato; la integracion en pipelines requiere revisar el repositorio.
- Sin datos de benchmarks externos comparables, la evaluacion queda restringida a las metricas internas de retorno y toque de pelota.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Monster-Code/TopspinLM)
- [Repositorio GitHub topspin-lm](https://github.com/mcoder-dev/topspin-lm)
- [Notebook de Colab](https://colab.research.google.com/github/mcoder-dev/topspin-lm/blob/main/notebooks/TopspinLM_Colab.ipynb)
- [Demo en navegador play.html](https://huggingface.co/Monster-Code/TopspinLM/blob/main/play.html)
- [Descarga directa de play.html](https://huggingface.co/Monster-Code/TopspinLM/resolve/main/play.html)
- [Paper arXiv:2408.03906](https://arxiv.org/abs/2408.03906)
