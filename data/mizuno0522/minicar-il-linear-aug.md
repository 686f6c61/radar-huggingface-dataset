# mizuno0522/minicar-il-linear-aug

## Resumen

`minicar-il-linear-aug` es una política de conducción autónoma para un minicoche (mini-car) entrenada mediante *behavior cloning* (imitación de un conductor experto) dentro del simulador `jetracer_sim`, en el contexto del "Mini-car Imitation Lab" (AI Programming Lab 2026). El modelo no es una red neuronal profunda ni un LLM: es un modelo lineal de regresión Ridge implementado con scikit-learn y serializado en formato skops, con tan solo 16 pesos y un fichero de 19 KB.

Resuelve un problema muy concreto: mapear 7 observaciones tabulares (error transversal, error de rumbo, velocidad y cuatro curvaturas a distintas distancias de anticipación) a 2 acciones (ángulo de dirección y velocidad objetivo). Su relevancia es fundamentalmente didáctica y metodológica: sirve como línea base mínima para estudiar *covariate shift*, comparar tamaños de modelo (lineal frente a MLP y gradient boosting) y demostrar que las métricas offline no bastan para elegir una política de conducción.

El entrenamiento se realizó sobre 819 muestras en movimiento (827 filas a 20 Hz, 41,3 s, 2 vueltas) grabadas del demostrador "Good driver (sim)", con aumento por desplazamiento lateral y entrenamiento en 0,00 s en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion lineal (Ridge regression) sobre 7 observaciones estandarizadas + sesgo, un modelo por salida |
| Parametros totales | 16 pesos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular sin contexto; entrada de 7 caracteristicas) |
| Tipos de cuantizacion | no disponible (no aplica; formato skops de 19 KB) |
| Idiomas soportados | en, ja (documentacion); el modelo no procesa texto |
| Licencia | MIT |
| Formato de pesos | skops (`model.skops`) |
| Libreria | scikit-learn (`sklearn`) |
| Pipeline | tabular-regression |
| Entradas | 7 observaciones: cross-track error [m], heading error [rad], speed [m/s], curvatura a +0,3 / +0,6 / +1,0 / +1,5 m [1/m] |
| Salidas | 2 acciones: angulo de direccion [rad] y velocidad objetivo a 0,3 s [m/s] |
| Tamano de fichero | 19 KB |

## Arquitectura y entrenamiento

El modelo es una combinación lineal de las 7 observaciones más un término de sesgo, ajustada con regresión Ridge de scikit-learn y con las entradas estandarizadas. No hay capas ocultas, ni atención, ni mecanismo de memoria: cada decisión se calcula a partir de una única fila tabular. El fichero ocupa 19 KB y contiene 16 pesos en total (7 por cada una de las 2 salidas más los sesgos correspondientes).

Los datos provienen de una grabación del demostrador "Good driver (sim)" (`sim_good.zip`) en el simulador `jetracer_sim` (modelo cinemático con retardo de dirección de primer orden y límite de aceleración lateral) sobre el circuito M-05. El dataset tiene 827 filas a 20 Hz (41,3 s, 2 vueltas), de las que 819 muestras en movimiento (> 0,3 m/s) se usaron para entrenar. La división reserva la vuelta 3 para validación, con 3871 muestras de entrenamiento y 266 de validación. El demostrador logró una mejor vuelta de 13,60 s, 0 contactos con pared y un RMS de error transversal de 1,8 cm.

La innovación técnica destacable es el aumento por desplazamiento lateral: las observaciones se desplazan ±6 y ±12 cm lateralmente y ±8° en rumbo, etiquetándose con un término de dirección correctiva. El entrenamiento es prácticamente instantáneo (0,00 s en CPU, semilla 0, ejecución única). El bag original no está publicado.

## Capacidades

- Regresión tabular: mapea 7 observaciones de estado a ángulo de dirección y velocidad objetivo.
- Conducción imitada: reproduce el comportamiento del demostrador en el circuito M-05 de `jetracer_sim`.
- Control en lazo cerrado: la política se ejecuta a aproximadamente 17 Hz dentro del simulador.
- Aumento de datos integrado en el entrenamiento (desplazamiento lateral y de rumbo con etiqueta correctiva).
- Serialización segura mediante skops, con inspección de tipos no confiables antes de la carga.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni procesamiento de lenguaje natural.
- No procesa imágenes: las observaciones se calculan a partir de la pose y el mapa del circuito.

## Casos de uso

- Docencia de imitation learning: el modelo sirve como ejemplo mínimo de behavior cloning para explicar cómo se aprende una política a partir de demostraciones y por qué el error offline no garantiza buen comportamiento en lazo cerrado.
- Estudio de covariate shift: al ser un modelo lineal, es fácil analizar cómo crece el error cuando el coche entra en estados no visitados por el demostrador, y comparar con modelos MLP de mayor capacidad.
- Línea base en comparativas de tamaño de modelo: permite contrastar 16 pesos frente a MLP de 82 a 134.146 pesos y gradient boosting de 24.400 nodos, todos entrenados con la misma demostración y partición.
- Validación de pipelines de simulación: se integra en `jetracer_sim` para verificar que el bucle de control, el retardo de dirección de 80 ms y el límite de aceleración lateral de 4,41 m/s² funcionan correctamente.
- Prototipado rápido en hardware limitado: con 19 KB y 0,65 ms por decisión en CPU, cabe en cualquier microcontrolador o SBC, lo que permite probar la lógica de control antes de entrenar modelos mayores.
- Evaluación de técnicas de aumento de datos: permite medir el efecto del desplazamiento lateral (±6/±12 cm) y de rumbo (±8°) comparando el modelo con y sin aumento.
- Referencia para análisis de seguridad en robótica: los 6 contactos con pared y el RMS de 17,9 cm frente a los 0 contactos y 1,8 cm del demostrador ilustran el riesgo de desplegar políticas imitadas sin validación en lazo cerrado.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| Steering MAE, vuelta reservada, offline [deg] | 2,996 |
| Target-speed MAE, vuelta reservada, offline [m/s] | 0,161 |
| Mejor vuelta, simulacion en lazo cerrado, hasta 3 vueltas [s] | 15,45 |
| Vueltas completadas, simulacion en lazo cerrado | 2 |
| Contactos con pared, simulacion en lazo cerrado | 6 |

Comparativa con el demostrador y con modelos hermanos entrenados sobre la misma demostración y partición:

| Modelo | Tamano | Fichero | Latencia | Steering MAE | Mejor vuelta | Contactos con pared |
|---|---|---|---|---|---|---|
| Linear + aug | 16 pesos | 19 KB | 0,65 ms | 3,00° | 15,45 s | 6 |
| MLP-tiny + aug | 82 pesos | 43 KB | 0,75 ms | 2,46° | 14,00 s | 6 |
| MLP-small + aug | 434 pesos | 47 KB | 0,52 ms | 1,64° | 13,90 s | 0 |
| MLP-base + aug | 4.802 pesos | 81 KB | 0,52 ms | 1,16° | 14,05 s | 2 |
| MLP-large + aug | 134.146 pesos | 1093 KB | 0,60 ms | 1,02° | 14,10 s | 3 |
| Gradient boosting + aug | 24.400 nodos | 3226 KB | 5,98 ms | 1,03° | 13,90 s | 0 |
| Demostrador | no disponible | no disponible | no disponible | no disponible | 13,60 s | 0 |

El autor senala que el error offline baja al crecer el modelo, pero que en lazo cerrado, velocidad y tamano de fichero, el modelo mas grande no es necesariamente el mejor.

## Requisitos de hardware

- VRAM: no aplica; el modelo es tabular y se ejecuta en CPU (19 KB en disco).
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU.
- Cabe en GPU consumer: si, aunque no es necesario; tambien cabe en microcontroladores y SBC.
- Opciones de despliegue: carga directa con `skops.io` (scikit-learn); no es compatible con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia: 0,65 ms por decision (1 fila a accion) medida en la CPU de la maquina de entrenamiento (por ejemplo, Colab); un ordenador de a bordo pequeno sera mas lento.
- Frecuencia de ejecucion en simulacion: aproximadamente 17 Hz.
- Entrenamiento: 0,00 s en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Steering MAE | Mejor vuelta | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| minicar-il-linear-aug | 16 pesos | no aplica | 3,00° | 15,45 s | MIT | Hugging Face |
| minicar-il-mlp-small-aug | 434 pesos | no aplica | 1,64° | 13,90 s | no disponible | Hugging Face |
| minicar-il-mlp-large-aug | 134.146 pesos | no aplica | 1,02° | 14,10 s | no disponible | Hugging Face |
| minicar-il-gbm-aug | 24.400 nodos | no aplica | 1,03° | 13,90 s | no disponible | Hugging Face |

Los modelos comparables son los hermanos de la misma familia, entrenados con la misma demostración y partición. La licencia de los hermanos no se indica en la informacion disponible; solo la del modelo lineal consta como MIT.

## Limitaciones y advertencias

- Covariate shift: cuando el coche deriva hacia estados que el demostrador nunca visito, la politica puede no saber recuperarse y el error crece.
- Evaluacion solo en simulacion: no esta validado para conducir un coche real tal cual.
- Fuera de alcance: otros circuitos distintos del M-05 y cualquier entorno con personas u obstaculos.
- Las metricas offline no bastan para elegir modelo: el modelo lineal tiene mejor error offline relativo que su capacidad real en lazo cerrado, con 6 contactos con pared frente a 0 del demostrador.
- Error transversal en lazo cerrado de 17,9 cm frente a 1,8 cm del demostrador.
- No procesa imagenes: depende de observaciones calculadas a partir de pose y mapa, por lo que no es aplicable a pipelines basados en vision.
- Entrenamiento con una unica ejecucion y semilla 0, sin intervalos de confianza.
- El bag de demostracion no esta publicado, lo que limita la reproducibilidad exacta.
- La latencia medida corresponde a la CPU de la maquina de entrenamiento; en hardware de a bordo sera mayor.
- Licencia MIT: permite uso comercial, pero el modelo no esta pensado para produccion real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mizuno0522/minicar-il-linear-aug
- MLP-tiny + aug: https://huggingface.co/mizuno0522/minicar-il-mlp-tiny-aug
- MLP-small + aug: https://huggingface.co/mizuno0522/minicar-il-mlp-small-aug
- MLP-base + aug: https://huggingface.co/mizuno0522/minicar-il-mlp-base-aug
- MLP-large + aug: https://huggingface.co/mizuno0522/minicar-il-mlp-large-aug
- Gradient boosting + aug: https://huggingface.co/mizuno0522/minicar-il-gbm-aug
- Datasheet del dataset: DATASHEET.md (referenciado en la model card del repositorio)
- Paper de referencia (end-to-end learning for self-driving cars): https://arxiv.org/abs/1604.07316
- Paper de referencia (behavior cloning / DAgger): https://arxiv.org/abs/1011.0686
- Paper de referencia (model cards): https://arxiv.org/abs/1810.03993
- Paper de referencia (datasheets for datasets): https://arxiv.org/abs/1803.09010
