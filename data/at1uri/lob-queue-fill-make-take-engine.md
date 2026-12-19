# At1uri/lob-queue-fill-make-take-engine

## Resumen

`At1uri/lob-queue-fill-make-take-engine` es un modelo de regresión tabular publicado por el usuario At1uri en Hugging Face, orientado a finanzas cuantitativas y, mas concretamente, a la ejecucion de ordenes en libros de ordenes limitados (LOB). Su tarea es predecir el diferencial de valor esperado entre colocar una orden pasiva en cola (make) y cruzar el spread de forma agresiva (take), expresado en puntos basicos (`EV(Make) - EV(Take)` en bps). El signo de la prediccion determina la ruta optima de ejecucion: positivo favorece MAKE, negativo favorece TAKE.

El modelo combina un proceso de Markov absorbente bidimensional para modelar la probabilidad de ejecucion segun la posicion en cola con un MLP residual con compuertas (`hidden_dim = 40`) que incorpora adverse selection, rebates de maker, comisiones de taker y alfa de corto horizonte. No es un modelo de lenguaje: es un regresor tabular de 2.581 parametros serializado en `safetensors` y con runtime en NumPy puro, lo que lo hace extremadamente ligero y facil de desplegar en entornos de baja latencia.

Su relevancia radica en que aborda un problema concreto de smart order routing en HFT con una arquitectura interpretable y un consumo de recursos minimo, y publica metricas out-of-sample declaradas por el autor sobre un conjunto de 1.500 estados de cola.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP residual con compuertas (`lob_queue_fill_make_take`) combinado con proceso de Markov absorbente 2D para posicion en cola |
| Parametros totales | 2.581 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular; entrada de 10 caracteristicas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) + `config.json` + runtime NumPy (`queue_policy_model.py`, `inference.py`) |

## Arquitectura y entrenamiento

El modelo es un regresor tabular que recibe 10 caracteristicas del estado del libro de ordenes: `queue_ahead_lots`, `queue_behind_lots`, `opposite_depth_lots`, `depletion_ratio`, `spread_bps`, `maker_rebate_bps`, `taker_fee_bps`, `short_alpha_bps`, `toxic_sweep_intensity` y `mid_vol_bps`. La salida es un unico escalar, `make_minus_take_edge_bps`, cuyo signo indica la ruta preferida. La parte neuronal es un MLP residual con compuertas de dimension oculta 40, y el componente de Markov absorbente 2D modela la probabilidad de que la orden en cola se ejecute antes de ser cancelada o de que el precio se mueva en contra.

No se dispone de informacion sobre el numero de tokens de entrenamiento (no aplica), la composicion del dataset de entrenamiento ni si se emplearon tecnicas de RLHF o DPO (no aplica a un regresor tabular). El autor publica un dataset de benchmarks asociado, `At1uri/lob-queue-make-take-benchmarks`, y una evaluacion out-of-sample sobre 1.500 estados de cola. No se detalla en la informacion disponible el proceso de ajuste, la funcion de perdida ni el esquema de validacion mas alla de la mencion a out-of-sample.

## Capacidades

- Prediccion del diferencial de valor esperado `EV(Make) - EV(Take)` en puntos basicos para un estado de libro de ordenes dado.
- Clasificacion implicita de la ruta optima de ejecucion (MAKE si la prediccion es mayor o igual que cero, TAKE en caso contrario).
- Modelado de probabilidad de ejecucion en cola mediante proceso de Markov absorbente bidimensional.
- Incorporacion de adverse selection, rebates de maker, comisiones de taker, alfa de corto horizonte, intensidad de barridos toxicos y volatilidad del mid.
- Inferencia en NumPy puro sin dependencias de frameworks de deep learning.
- No soporta generacion de texto, codigo, vision, audio, tool calling ni razonamiento multi-paso: es un regresor tabular especializado.
- No dispone de capacidades multilingues ni de modo de pensamiento.

## Casos de uso

- Smart order routing en HFT: el modelo evalua cada estado de cola y decide si conviene publicar una orden pasiva o cruzar el spread, usando el signo de `make_minus_take_edge_bps` como regla de enrutamiento con un umbral configurable.
- Optimizacion de ejecucion algoritmica: integrado en un motor de ejecucion que recibe actualizaciones del libro de ordenes y consulta al modelo en cada tick para ajustar la proporcion de ordenes maker frente a taker.
- Analisis de coste de ejecucion: estimar el coste esperado de una operacion en funcion de la posicion en cola y las condiciones de mercado, util para backtesting y para comparar venues.
- Investigacion de microestructura: usar el modelo como banco de pruebas para estudiar como varian las probabilidades de llenado de cola con la profundidad opuesta y la intensidad de barridos toxicos.
- Evaluacion de rebates y comisiones: cuantificar como cambios en `maker_rebate_bps` y `taker_fee_bps` desplazan el punto de indiferencia entre MAKE y TAKE.
- Sistemas de alerta de toxicidad: monitorizar `toxic_sweep_intensity` junto con la prediccion para detectar regimenes donde la ruta pasiva deja de ser ventajosa.
- Prototipado rapido en entornos con restricciones: al ser un modelo de 2.581 parametros con runtime NumPy, puede ejecutarse en CPU sin GPU y desplegarse en contenedores ligeros o en el borde.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 1.500 estados de cola out-of-sample (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Out-of-Sample Information Coefficient (Pearson IC) | 0.9940 |
| Make-vs-Take Optimal Routing Accuracy | 97.13% |
| Prediction MSE (bps^2) | 0.0703 |
| Passive-to-Aggressive Take Saves | +2.152 bps/take (785 takes) |
| Mean Routing Edge Over Suboptimal Leg | +1.985 bps |
| Mean Regret | 0.0056 bps |

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo tiene 2.581 parametros y el runtime es NumPy puro, por lo que cabe en memoria RAM convencional.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer o de datacenter es suficiente si se desea acelerar el bucle de inferencia.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y en CPU sin aceleracion.
- Opciones de despliegue: runtime NumPy incluido (`queue_policy_model.py`, `inference.py`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (regresores tabulares de make-vs-take en LOB) en la informacion proporcionada. El autor referencia un studio interactivo, un dataset de benchmarks y un vault de investigacion, pero no se listan modelos alternativos con los que comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Las metricas de benchmarks son declaradas por el autor y aparecen como no verificadas (`verified: false`); no hay validacion independiente.
- El modelo esta especializado en un unico problema (make-vs-take en LOB) y no es utilizable fuera de ese dominio.
- No se dispone de informacion sobre sesgos, regimenes de mercado cubiertos ni robustez ante cambios de microestructura.
- La evaluacion se limita a 1.500 estados de cola out-of-sample; el tamano de muestra es reducido para conclusiones de produccion.
- No se detalla el dataset de entrenamiento ni su composicion, por lo que el riesgo de sobreajuste a condiciones historicas concretas no puede descartarse.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; el uso en produccion con capital real requiere validacion propia.
- El modelo no es un modelo de lenguaje y no admite entradas en texto ni contexto conversacional; cualquier uso fuera de la firma tabular de 10 caracteristicas es invalido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/At1uri/lob-queue-fill-make-take-engine
- Dataset de benchmarks: https://huggingface.co/datasets/At1uri/lob-queue-make-take-benchmarks
- Studio interactivo: https://huggingface.co/spaces/At1uri/lob-queue-position-make-take-studio
- Vault de investigacion: https://huggingface.co/At1uri/quant-lob-queue-make-take-vault
