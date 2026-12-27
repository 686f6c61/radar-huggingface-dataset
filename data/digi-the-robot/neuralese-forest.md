# digi-the-robot/neuralese-forest

## Resumen

Neuralese Forest (The Grove) es un modelo de investigacion sobre comunicacion emergente: una unica red neuronal de aproximadamente 110.000 parametros se replica en 64 "arboles" simulados que deben aprender a intercambiar senales para reducir el dano colectivo del bosque. El autor es digi-the-robot y el modelo se ha construido desde cero en PyTorch, sin exposicion alguna a lenguaje humano; se publica bajo licencia Apache 2.0 en Hugging Face.

El modelo no es un LLM ni tiene interfaz conversacional. Su relevancia es experimental: demuestra que un transformer diminuto puede descubrir un protocolo simbolico compartido (apodado "neuralese") cuando la unica senal de aprendizaje es el coste agregado de la simulacion. El repositorio incluye tres variantes entrenadas: `mol` (32 moleculas ficticias por tick), `free` (8 numeros reales por tick) y `none` (linea base sin raices).

No se dispone de datos sobre idiomas, longitud de contexto en el sentido habitual de un LLM ni cuantizaciones. El tamano del repositorio en Hugging Face figura como 0.0 GB, pese a incluir ficheros `model.safetensors` en cada carpeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer diminuto (aprox. 110.000 parametros), entrenado desde cero en PyTorch |
| Parametros totales | Aproximadamente 110.000 |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el modelo opera por ticks secuenciales de simulacion |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors |
| Idiomas soportados | No disponibles; el modelo no procesa lenguaje humano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) acompanado de `config.json` por variante |

## Arquitectura y entrenamiento

Se trata de una red neuronal tipo transformer de un orden de magnitud cercano a los 110.000 parametros que se copia en 64 agentes ("arboles" simulados como aspens). Cada agente percibe unicamente su parche de terreno y en cada tick puede emitir una senal por sus "raices": una de 32 moleculas sinteticas en la variante `mol`, u 8 numeros reales en la variante `free`. La unica retroalimentacion es el dano total del bosque, sin supervision sobre el significado de las senales.

El entrenamiento cubre 144.000 "veranos" simulados. El entorno tiene reglas escritas a mano y el resultado es un protocolo emergente de ocho palabras en la variante `mol`, deducido por escucha entre agentes (M-22 indica "nada ocurre"; M-12, M-31 y M-04 corresponden a escarcha, escarabajos y alce sobre el propio arbol; M-18, M-28 y M-15 a amenazas en el vecino; M-26 a escarabajos a dos arboles de distancia). No se han publicado detalles sobre datos de entrenamiento, RLHF, DPO ni tecnicas como decodificacion especulativa.

Las metricas publicadas de dano por verano (menor es mejor), medidas sobre 512 veranos no vistos, son:

| Variante | Dano con raices intactas | Dano con raices cortadas |
|---|---|---|
| `mol` | 145.4 | 170.7 |
| `free` | 144.9 | 170.8 |
| `none` (baseline) | 170.5 | No aplica |
| Referencia: bosque sin defensa | 278.3 | No disponible |
| Referencia: arbol con vision global | 123.9 | No disponible |

## Capacidades

- Generacion de senales discretas (una de 32 moleculas) o continuas (8 numeros) por tick en un entorno de simulacion multiagente.
- Comunicacion emergente: los agentes desarrollan un vocabulario compartido sin etiquetas humanas (protocolo de ocho palabras en la variante `mol`).
- Cooperacion multiagente: el aprendizaje optimiza el dano agregado del bosque, no la recompensa individual.
- Razonamiento secuencial multitud de ticks: el modelo opera sobre pasos de simulacion, no sobre prompts en lenguaje natural.
- Capacidades multilingues: no disponibles; el modelo nunca ha visto lenguaje humano.
- Sin soporte de tool calling, agentes tipo ReAct, vision, audio ni modo "thinking". No hay interfaz conversacional ni prompt de usuario.

## Casos de uso

- Investigacion en comunicacion emergente: reproducir o extender el experimento de los tres bosques (`mol`, `free`, `none`) y analizar como un transformer minimo converge a un protocolo simbolico sin supervision semantica.
- Estudio de protocolos multiagente con buzón compartido limitado: el marco permite variar el numero de senales (32 en `mol`, 8 continuas en `free`) y medir la compression del protocolo frente al dano.
- Analisis de ablaciones de las raices ("roots cut"): cuantificar la contribucion real de la comunicacion comparando 145.4 frente a 170.7 de dano por verano en `mol`.
- Prototipado de simulaciones de sistemas multiagente: usar `sim.py` y `model.py` como base para entornos con reglas hechas a mano y recompensa agregada.
- Experimentos didacticos y divulgativos: el material incluye un video explicativo de cuatro minutos y un demo en navegador, adecuados para introducir conceptos de comunicacion emergente.
- Reproducibilidad de investigacion sobre "neuralese": la palabra proviene de Translating Neuralese (Andreas, Dragan y Klein, 2017) y el repositorio permite reentrenar siameses con variantes de mundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en el formato habitual (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no es un LLM ni gestiona tareas de lenguaje. Los unicos datos cuantitativos publicados son las metricas de dano por verano ya recogidas en la seccion de arquitectura.

## Requisitos de hardware

- VRAM estimada: el modelo tiene aproximadamente 110.000 parametros, por lo que su huella de memoria es minima (orden de megabytes). No se ha publicado una estimacion concreta.
- GPU recomendadas: no disponibles; cualquier GPU consumer (incluso integradas) deberia ser suficiente, aunque la informacion no especifica requisitos.
- Uso en CPU: viable por el tamano y el ejemplo de carga (`python load_example.py mol`), que reproduce 64 veranos en local.
- Opciones de despliegue: carga directa con PyTorch y safetensors mediante el script de ejemplo del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y dichos motores no son aplicables a este formato de simulacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables publicados en la misma categoria (transformers minimos de comunicacion emergente entrenados desde cero con simulacion cooperative). A modo de referencia, se citan las referencias internas del propio experimento:

| Sistema | Parametros | Naturaleza | Rendimiento (dano/verano) | Licencia |
|---|---|---|---|---|
| Neuralese Forest `mol` | ~110.000 | Transformer, comunicacion emergente | 145.4 | Apache 2.0 |
| Neuralese Forest `free` | ~110.000 | Transformer, senales continuas | 144.9 | Apache 2.0 |
| Bosque sin defensa | No aplica | Referencia de simulacion | 278.3 | No disponible |
| Arbol con vision global | No aplica | Referencia de simulacion | 123.9 | No disponible |

## Limitaciones y advertencias

- No es un LLM: no hay prompt, no genera lenguaje y no es aplicable a tareas de chat, codigo o razonamiento simbolico general.
- El entorno tiene reglas escritas a mano y el resultado corresponde a una unica ejecucion de entrenamiento por variante; los hallazgos pueden no generalizar a otras configuraciones.
- El tamano de la red es diminuto (~110.000 parametros), lo que limita la complejidad de las estrategias aprendidas.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero las "palabras" del protocolo son convenciones internas sin garantia de estabilidad fuera de la simulacion de entrenamiento.
- Sesgos conocidos: no disponibles; el modelo no trata datos humanos ni lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso practico del modelo esta acotado al entorno de simulacion.
- El repositorio figura con 0.0 GB de tamano en Hugging Face pese a contener pesos `safetensors`; conviene verificar la descarga antes de reproducir experimentos.
- No se dispone de informacion sobre idiomas, contexto, cuantizacion ni benchmarks estandar.

## Enlaces

- Hugging Face: https://huggingface.co/digi-the-robot/neuralese-forest
- Repositorio GitHub (codigo, entrenamiento y guia): https://github.com/digi-the-robot/neuralese-forest
- Demo en navegador: https://digi-the-robot.github.io/neuralese-forest/
- Video explicativo (4 minutos): https://x.com/digi_dot_exe/status/2137097883442663892
- Paper de referencia sobre neuralese: https://arxiv.org/abs/1704.06960
