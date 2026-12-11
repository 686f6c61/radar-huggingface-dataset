# Abuudiii/fpv-gate-racing

## Resumen

FPV gate racing es un modelo de aprendizaje por refuerzo (reinforcement learning) publicado por el usuario Abuudiii en Hugging Face. Consiste en una red neuronal convolucional (CNN) pequena que pilota un cuadricoptero a traves de circuitos de seis puertas usando unicamente la imagen de una camara FPV como entrada, emitiendo los cuatro comandos de mando que un piloto humano accionaria (empuje y velocidades de alabeo, cabeceo y guinada) a 50 Hz. No es un modelo de lenguaje: es una politica de control entrenada mediante imitacion de un profesor basado en estado (una politica PPO) y refinada con DAgger.

Todo el entrenamiento y la evaluacion ocurren en simulacion. La fisica la resuelve Crazyflow y el renderizado de la imagen de camara corre a cargo de Project AirSim sobre Unreal Engine 5. El modelo se distribuye en dos variantes: un estudiante afinado especificamente sobre dos circuitos (figura de ocho y subida-picado) y un estudiante entrenado solo con circuitos aleatorios y congelado, que se evalua en cuatro circuitos no vistos durante el entrenamiento.

La relevancia de esta publicacion es acotada pero concreta: documenta un caso de destilacion de politica estado-a-imagen para pilotaje de drones con metricas de exito y choque por circuito, videos de vuelo y un checkpoint de 2,44 M de parametros con latencia de 3,1 ms por llamada en una H100. Es material util para quien investigue imitation learning aplicado a robotica aerea, no para quien busque un modelo generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (red convolucional) que procesa las ultimas 5 imagenes FPV y emite 4 comandos de mando; politica de control, no un transformer |
| Parametros totales | 2,44 M (checkpoint `tracks/student_two/ckpt.pkl`) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; usa las ultimas 5 frames de la camara como ventana de observacion |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `.pkl` (checkpoints de Flax/JAX) |
| Frecuencia de control | 50 Hz |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es una CNN de 2,44 M de parametros implementada en JAX/Flax. Recibe las ultimas cinco imagenes de la camara FPV, con la siguiente puerta a atravesar dibujada en verde (el resto en magenta), y produce cuatro acciones continuas de mando a 50 Hz. La fisica del cuadricoptero la calcula Crazyflow y el renderizado de las imagenes lo genera Project AirSim sobre Unreal Engine 5.

El entrenamiento combina aprendizaje por imitacion con DAgger sobre un profesor basado en estado entrenado previamente con PPO. El estudiante volaba, el profesor etiquetaba la accion correcta para cada estado y el estudiante se reentrenaba de forma iterativa. La variante afinada (`student_two`) partio del checkpoint entrenado con circuitos aleatorios y se ajusto sobre dos circuitos concretos, usando aproximadamente 447.000 frames de Unreal volados en cuatro rondas, mezclados al 30% de cada lote con frames anteriores de circuitos aleatorios. La variante congelada (`student_asis`) se entreno solo con circuitos generados aleatoriamente y no se ajusto despues.

## Capacidades

- Pilotaje autonomo de un cuadricoptero a traves de circuitos de seis puertas usando solo imagen de camara FPV.
- Emision de cuatro comandos de mando (empuje, velocidad de alabeo, velocidad de cabeceo, velocidad de guinada) a 50 Hz.
- Generalizacion a circuitos no vistos durante el entrenamiento, con degradacion medible segun la dificultad del trazado.
- Tolerancia a aleatorizacion de fisica del dron, posiciones de puertas (±0,3 m, ±0,2 rad por puerta) y puntos de aparicion.
- Deteccion implicita de la siguiente puerta mediante el resaltado en verde en la imagen de entrada.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingues, vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en imitation learning para robotica aerea: sirve como referencia reproducible de destilacion estado-a-imagen con DAgger, con checkpoints y videos publicados para comparar metodologias.
- Desarrollo de pilotos automaticos en simulacion: el modelo puede integrarse en un pipeline de Crazyflow + Project AirSim para validar controladores antes de trasladarlos a hardware real.
- Benchmark de generalizacion en navegacion visual: los cuatro circuitos no vistos (circuit, slalom, clockwise, sprint into a hairpin) permiten medir la caida de rendimiento de una politica visual ante trazados fuera de distribucion.
- Docencia y divulgacion de RL aplicado: los videos con vista del piloto, camara de persecucion y vista cenital facilitan explicar como una politica visual imita a un profesor basado en estado.
- Estudio de robustez ante aleatorizacion de fisica: el modelo esta evaluado con fisica del dron y posiciones de puertas aleatorizadas, lo que lo hace util para analizar sensibilidad a perturbaciones.
- Base para fine-tuning en circuitos especificos: el flujo documentado (partir del checkpoint aleatorio y afinar sobre dos pistas con cuatro rondas de DAgger) es replicable para nuevos trazados.
- Analisis de modos de fallo en vuelo visual: el caso del circuito con horquilla, donde 31 de 35 choques ocurren en el tramo posterior a la horquilla por perdida de vision de la siguiente puerta, es un ejemplo concreto de fallo por oclusion para estudiar.

## Benchmarks y rendimiento

Resultados de la variante afinada (`student_two`), entrenada sobre los dos circuitos indicados. Episodios de 30 s con fisica y posiciones de puertas aleatorizadas, 96 episodios por circuito:

| Circuito (entrenado) | >= 3 vueltas [IC 95%] | Choques | Tiempo por vuelta | Circuito nominal, >= 3 vueltas (24 ep.) | Profesor, mismos episodios |
|---|---|---|---|---|---|
| Figura de ocho | 100% [96, 100] | 0% | 6,74 s | 100% | 100% (6,75 s) |
| Subida y picado | 100% [96, 100] | 0% | 5,10 s | 100% | 100% (5,09 s) |

Resultados de la variante congelada (`student_asis`), entrenada solo con circuitos aleatorios y evaluada en cuatro circuitos no vistos. 48 episodios por circuito:

| Circuito (no entrenado) | >= 3 vueltas [IC 95%] | Choques | Tiempo por vuelta | Circuito nominal, >= 3 vueltas (24 ep.) | Profesor, mismos episodios |
|---|---|---|---|---|---|
| Circuit | 91,7% [80, 97] | 10,4% | 4,97 s | 100% | 100% |
| Slalom | 79,2% [66, 88] | 27,1% | 6,62 s | 87,5% | 100% |
| Clockwise | 72,9% [59, 83] | 33,3% | 5,10 s | 100% | 100% |
| Sprint into a hairpin | 35,4% [23, 50] | 72,9% | 6,44 s | 8,3% | 100% |

Con cero choques en 96 episodios, el intervalo de confianza admite una tasa de choque de hasta aproximadamente el 4%. En el circuito con horquilla, 31 de los 35 choques se producen en el tramo inmediatamente posterior a la horquilla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 2,44 M de parametros el modelo es muy pequeno y cabe holgadamente en cualquier GPU moderna, aunque la cifra exacta no se publica.
- GPU recomendadas: el autor reporta 3,1 ms por llamada en una NVIDIA H100. Por el tamano del modelo, GPUs de consumo como RTX 4090 o RTX 3090 deberian ser suficientes, aunque no se aportan mediciones en esas tarjetas.
- Cabe en GPU de consumo: si, por el reducido numero de parametros, aunque no hay cifras publicadas de latencia en esas GPU.
- Opciones de despliegue: el modelo esta implementado en JAX/Flax (checkpoints `.pkl`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica de control.
- Latencia y throughput: 3,1 ms por llamada en H100, equivalente a unos 322 Hz de frecuencia de inferencia, muy por encima de los 50 Hz de control que requiere el pilotaje.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de pilotaje visual de drones con metricas publicadas en las mismas condiciones (mismos circuitos, misma aleatorizacion y mismo profesor). El unico punto de comparacion interno es el profesor basado en estado, que alcanza el 100% de exito en todos los episodios evaluados, frente al estudiante visual, que rinde entre el 35,4% y el 100% segun el circuito. No hay datos para comparar con alternativas externas.

## Limitaciones y advertencias

- Todo el entrenamiento y la evaluacion son en simulacion; no hay evidencia de transferencia a un dron real.
- La variante congelada falla de forma acusada en el circuito con horquilla (35,4% de exito en tres vueltas, 72,9% de choques), con un modo de fallo identificado: perdida de vision de la siguiente puerta tras la horquilla.
- El modelo depende de que la siguiente puerta este resaltada en verde en la imagen; sin esa marca, en circuitos no vistos la imagen por si sola no indica que puerta toca.
- La ventana de observacion es de solo cinco frames, lo que limita la memoria temporal ante oclusiones o maniobras largas.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial.
- No hay informacion sobre sesgos, alucinacion (concepto no aplicable a una politica de control) ni comportamiento fuera de los circuitos y condiciones de simulacion descritos.
- El intervalo de confianza con cero choques en 96 episodios admite una tasa real de hasta el 4%, por lo que las cifras de exito no deben interpretarse como garantia absoluta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abuudiii/fpv-gate-racing
- Codigo y write-up: https://github.com/Abuudiii/rl-experiments/tree/main/fpv-racing
- Crazyflow (motor de fisica): https://github.com/learnsyslab/crazyflow
- Project AirSim (renderizado): https://github.com/iamaisim/ProjectAirSim
