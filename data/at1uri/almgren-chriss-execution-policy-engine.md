# At1uri/almgren-chriss-execution-policy-engine

## Resumen

El Almgren–Chriss Execution Policy Engine es un modelo de regresion tabular publicado por el usuario At1uri en Hugging Face. No es un modelo de lenguaje: predice la velocidad optima de ejecucion normalizada (`u*(t) / u_TWAP`) de una orden institucional grande, bajo el compromiso cuadratico entre riesgo y varianza del marco de Almgren–Chriss, el impacto transitorio con decaimiento exponencial de Obizhaeva–Wang y una deriva adversa de alpha a corto plazo. El objetivo es sustituir heuristicas de ejecucion tipo TWAP o VWAP por una politica que minimiza el implementation shortfall.

Tecnicamente es una red MLP residual con compuertas de 40 dimensiones ocultas que recibe 10 caracteristicas de estado de la orden (inventario restante, tiempo restante, spread, volatilidad, impactos temporal y permanente, resiliencia, deriva de alpha, aversion al riesgo y profundidad de liquidez) y devuelve un multiplicador escalar sobre la velocidad uniforme de TWAP. Los pesos se serializan en `safetensors` y el runtime es NumPy puro, sin dependencias de frameworks de deep learning. El total de parametros es de 2.581, un tamano trivial que permite inferencia en CPU en microsegundos.

Su relevancia es acotada y muy especializada: se dirige a mesas de ejecucion algoritmica y equipos de investigacion cuantitativa que quieran una politica de ejecucion diferenciable y ligera, integrable en un motor de order routing. El modelo se publico en diciembre de 2026, no tiene descargas ni likes, y sus resultados de benchmark estan declarados por el autor sin verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP residual con compuertas (gated residual MLP), tipo `almgren_chriss_execution_policy` |
| Parametros totales | 2.581 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular; entrada fija de 10 caracteristicas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo numerico, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) + `config.json` + runtime NumPy (`execution_policy_model.py`, `inference.py`) |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal feedforward con conexiones residuales y mecanismo de compuertas, con `hidden_dim = 40`. Recibe un vector de 10 caracteristicas normalizadas que describen el estado de una orden padre (fraccion de inventario restante, fraccion de tiempo restante, spread en puntos basicos, volatilidad en puntos basicos, coeficiente de impacto temporal eta, coeficiente de impacto permanente gamma, tasa de resiliencia de Obizhaeva–Wang rho, deriva de alpha en puntos basicos, aversion al riesgo lambda y ratio de profundidad de liquidez) y emite un unico escalar: el multiplicador de velocidad de ejecucion relativo a TWAP. La formulacion subyacente es la condicion de Euler-Lagrange del problema de Almgren–Chriss, de modo que la red aproxima la tasa de trading optima convexa en lugar de resolver la EDO en tiempo real.

La model card no detalla el numero de tokens ni la composicion del dataset de entrenamiento, ni si hubo ajuste por RLHF o DPO (no aplica en este dominio). El benchmark declarado se evalua sobre 1.500 estados de orden padre fuera de muestra del dataset `At1uri/optimal-execution-impact-benchmarks`. No se especifica el optimizador, la funcion de perdida exacta ni el regimen de aumentacion de datos. La innovacion tecnica destacable es la serializacion en `safetensors` con runtime NumPy independiente, que elimina la dependencia de PyTorch y permite desplegar la politica en entornos de baja latencia o en sistemas embebidos de trading.

## Capacidades

- Prediccion de velocidad optima de ejecucion (multiplicador sobre TWAP) para ordenes padre grandes.
- Modelado conjunto de impacto temporal, impacto permanente y resiliencia transitoria de Obizhaeva–Wang.
- Incorporacion de aversion al riesgo (lambda) y deriva de alpha a corto plazo en la politica de ejecucion.
- Inferencia determinista y de baja latencia en CPU mediante NumPy, sin GPU.
- Serializacion portable en `safetensors` con `config.json` asociado.
- Capacidad de actuar como capa de politica dentro de un motor de ejecucion algoritmica (sustituyendo heuristicas TWAP/VWAP).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un regresor tabular, no un modelo generativo.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Ejecucion algoritmica de ordenes institucionales: la mesa de trading alimenta el estado de la orden (inventario restante, spread, volatilidad, impactos) y obtiene un multiplicador de velocidad que ajusta el slice respecto a TWAP, reduciendo el implementation shortfall medido en puntos basicos.
- Backtesting de estrategias de ejecucion: al ser un runtime NumPy sin dependencias pesadas, se puede integrar en simuladores de ejecucion historicos para comparar la politica aprendida contra TWAP, VWAP y POV sobre el dataset de benchmarks.
- Gestion de riesgo de ejecucion en tiempo real: la aversion al riesgo lambda es una entrada explicita, lo que permite a un desk de riesgo recalibrar la agresividad de la ejecucion segun el apetito de riesgo del dia sin reentrenar el modelo.
- Routing inteligente en brokers y EMS: el motor puede consultar la politica por cada orden padre y distribuir el volumen entre venues o brokers en funcion de la urgencia predicha (hit rate direccional del 97,6 % declarado).
- Investigacion cuantitativa sobre microestructura: sirve como baseline reproducible para estudiar el efecto de la resiliencia de Obizhaeva–Wang y la deriva de alpha en la forma de la trayectoria de ejecucion.
- Despliegue en entornos de baja latencia o edge: con 2.581 parametros y runtime NumPy, la inferencia cabe en microsegundos en CPU y no requiere GPU, lo que facilita su inclusion en colocalizacion o en sistemas con restricciones de hardware.
- Educacion y prototipado: el codigo de `inference.py` y el studio interactivo permiten experimentar con la politica sin infraestructura de deep learning.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index, evaluados sobre 1.500 estados fuera de muestra del dataset `At1uri/optimal-execution-impact-benchmarks`. Ninguno esta verificado de forma independiente (`verified: false`).

| Metrica | Valor |
|---|---|
| Information Coefficient fuera de muestra (Pearson IC) | 0,9941 |
| Urgency Direction Hit Rate (vs TWAP 1,0x) | 97,60 % |
| MSE de prediccion | 0,00076 |
| MAE de prediccion | 0,01978 |
| Ahorro medio de implementation shortfall vs TWAP | +3,273 bps/orden |
| Policy Win Rate sobre TWAP ingenuo | 87,13 % |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores, ni comparaciones con modelos de ejecucion alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo (2.581 parametros) ocupa unos pocos kilobytes y se ejecuta en CPU con NumPy.
- GPU recomendadas: no requiere GPU. Cualquier CPU moderna es suficiente; una GPU solo aportaria ventaja en escenarios de evaluacion masiva por lotes.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso en sistemas embebidos, aunque no es necesario.
- Opciones de despliegue: runtime NumPy propio (`execution_policy_model.py`, `inference.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo tabular.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamano del modelo, la inferencia por muestra deberia situarse en el orden de microsegundos en CPU, pero el autor no publica mediciones.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de politica de ejecucion optima publicados con el mismo formato. Las alternativas funcionales son heuristicas clasicas (TWAP, VWAP, POV) y solvers numericos del problema de Almgren–Chriss, pero no se han encontrado fichas de modelos tabulares equivalentes en la informacion proporcionada.

| Alternativa | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Almgren–Chriss Execution Policy Engine | MLP residual tabular | 2.581 | no aplica | MIT | Hugging Face |
| TWAP | Heuristica determinista | no aplica | no aplica | no aplica | universal |
| VWAP | Heuristica basada en perfil de volumen | no aplica | no aplica | no aplica | universal |
| Solver numerico Almgren–Chriss | Optimizacion convexa | no aplica | no aplica | no aplica | implementacion propia |

## Limitaciones y advertencias

- Resultados de benchmark no verificados: los valores del model-index estan marcados como `verified: false` y proceden del propio autor; deben tratarse como indicativos hasta su replicacion independiente.
- Dominio muy restringido: solo predice velocidad de ejecucion bajo los supuestos de Almgren–Chriss y Obizhaeva–Wang; no es aplicable a otras tareas de finanzas ni a generacion de texto.
- Dependencia de la calibracion de entradas: las 10 caracteristicas deben normalizarse y estimarse con cuidado (eta, gamma, rho, lambda); errores en su estimacion degradan la politica sin aviso.
- Riesgo de sobreajuste al dataset de benchmarks: con 2.581 parametros y un unico dataset declarado, la generalizacion a otros regimenes de mercado (alta volatilidad, baja liquidez, eventos de noticias) no esta demostrada.
- Sin soporte multilingue ni de contexto: no procesa lenguaje, por lo que no puede interpretar ordenes en texto ni integrarse en pipelines conversacionales.
- Licencia MIT: permite uso comercial y modificacion, pero sin garantias; el autor no ofrece soporte ni mantenimiento.
- Advertencia de produccion: cualquier uso en trading real exige validacion out-of-sample sobre datos propios, control de riesgo independiente y monitorizacion de deriva del modelo.
- Sin informacion sobre sesgos: al ser un modelo numerico, no aplican sesgos linguisticos, pero si posibles sesgos de regimen de mercado derivados de la composicion del dataset de entrenamiento, no documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/At1uri/almgren-chriss-execution-policy-engine
- Dataset de benchmarks: https://huggingface.co/datasets/At1uri/optimal-execution-impact-benchmarks
- Studio interactivo: https://huggingface.co/spaces/At1uri/optimal-execution-market-impact-studio
- Research Vault: https://huggingface.co/At1uri/quant-optimal-execution-vault
- Perfil del autor: https://huggingface.co/At1uri
