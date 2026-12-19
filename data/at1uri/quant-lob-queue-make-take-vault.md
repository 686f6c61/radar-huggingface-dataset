# At1uri/quant-lob-queue-make-take-vault

## Resumen

`At1uri/quant-lob-queue-make-take-vault` no es un modelo de lenguaje, sino un repositorio de investigacion en Python publicado en Hugging Face bajo la etiqueta `research-vault`. Su contenido es una biblioteca de microestructura de mercados de alta frecuencia (HFT) que implementa el calculo exacto de probabilidades de ejecucion de ordenes pasivas mediante un proceso de Markov bidimensional con estados absorbentes, junto con markouts de seleccion adversa y un enrutador inteligente de ejecucion (make vs. take vs. cancel).

El problema que aborda es la estimacion de la probabilidad de que una orden limitada en cola (queue position) sea ejecutada antes de que el precio se mueva en su contra, y la seleccion de la accion optima de ejecucion en funcion del valor esperado. El autor lo presenta como una libreria de investigacion "production Python HFT microstructure", con modulos separados para el solver de Markov, el enrutador make/take y un backtester orientado a eventos, ademas de una suite de verificacion y un manifiesto SHA-256 de integridad.

No se dispone de informacion sobre arquitectura de red neuronal, parametros, contexto ni idiomas: el repositorio no contiene pesos de modelo. La relevancia actual es acotada al ambito de investigacion cuantitativa y no debe confundirse con un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (libreria Python de investigacion; no es un modelo neuronal) |
| Parametros totales | No disponible (no es un modelo de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio contiene codigo fuente Python y un `MANIFEST.json` con hashes SHA-256) |

## Arquitectura y entrenamiento

El repositorio se organiza en tres modulos principales y una suite de evaluacion. `src/markov_queue.py` define `QueueState` y un solver exacto de programacion dinamica para un proceso de Markov bidimensional con estados absorbentes, con la recurrencia `P[i, j] = p*P[i-1, j] + (1-p)*P[i, j-1]`, donde `p` es la probabilidad de transicion y `(i, j)` representan las posiciones en cola relevantes. `src/make_take_router.py` implementa un selector de ejecucion por valor esperado que compara tres acciones: publicar en cola (`MAKE`), cruzar el spread (`TAKE`) y retirar la orden (`CANCEL`). `src/queue_backtest.py` es un backtester orientado a eventos multi-regimen que compara el enrutador inteligente frente a dos baselines: siempre pasivo y siempre taker.

La suite `benchmarks/eval_queue_router.py` valida identidades analiticas y propiedades estructurales: la identidad de tiempo de golpeo simetrico (`P(5,5) = 0.5`), la monotonicidad estricta respecto a `q_ahead` y `q_opp`, el cambio de regimen y la superioridad acumulada del enrutador. No se documenta entrenamiento con datos, ni numero de tokens, ni tecnicas de RLHF/DPO, porque no existe un modelo entrenado en el sentido habitual. El repositorio incluye un `MANIFEST.json` con hashes SHA-256 para verificar la integridad de los ficheros.

## Capacidades

- Calculo exacto de probabilidades de ejecucion de ordenes en cola mediante programacion dinamica de Markov 2D con estados absorbentes.
- Estimacion de markouts condicionales de seleccion adversa (toxic fill adverse selection).
- Enrutamiento inteligente de ordenes con comparacion de valor esperado entre MAKE, TAKE y CANCEL.
- Backtesting orientado a eventos con comparacion frente a baselines siempre pasivo y siempre taker.
- Verificacion automatica de propiedades analiticas (simetria, monotonicidad, cambio de regimen).
- No dispone de generacion de texto, razonamiento en lenguaje natural, codigo generativo, vision, audio, tool calling ni capacidades de agentes.
- No dispone de soporte multilingue ni de modo de razonamiento con etiquetas think.

## Casos de uso

- Investigacion de probabilidad de fill en cola: usar `src/markov_queue.py` para calcular, dado un estado `(i, j)` y una probabilidad de transicion `p`, la probabilidad exacta de que una orden pasiva sea ejecutada antes de que el mercado se mueva; es adecuado porque el solver es exacto y no aproximado.
- Diseno de estrategias de market making: emplear el enrutador de `src/make_take_router.py` para decidir en tiempo real si conviene publicar, cruzar el spread o cancelar segun el valor esperado calculado a partir de las probabilidades de fill y los markouts.
- Analisis de seleccion adversa: usar los markouts condicionales de toxic fill para cuantificar la perdida esperada cuando la orden pasiva es ejecutada por flujo informado, lo que permite calibrar filtros de flujo toxico.
- Evaluacion comparativa de politicas de ejecucion: ejecutar `src/queue_backtest.py` sobre datos de order flow multi-regimen para comparar el enrutador inteligente con baselines siempre pasivo y siempre taker.
- Validacion de implementaciones propias: usar `benchmarks/eval_queue_router.py` como suite de referencia para comprobar que una implementacion alternativa reproduce la identidad `P(5,5) = 0.5` y la monotonicidad estricta en `q_ahead` y `q_opp`.
- Reproducibilidad de investigacion: verificar la integridad de los ficheros del vault mediante los hashes SHA-256 de `MANIFEST.json` antes de ejecutar experimentos, lo que es util en entornos de investigacion regulada.
- Docencia y formacion en microestructura: ilustrar con codigo ejecutable conceptos de proceso de Markov absorbente, posicion en cola y enrutamiento de ordenes en un contexto de HFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion documentada es la suite `benchmarks/eval_queue_router.py`, que valida propiedades analiticas (identidad de simetria `P(5,5) = 0.5`, monotonicidad estricta, cambio de regimen y superioridad acumulada del enrutador) sin reportar cifras de rendimiento numericas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio contiene codigo Python sin pesos de modelo.
- GPU recomendadas: no aplica; el solver de programacion dinamica y el backtester son cargas de CPU.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: ejecucion directa con Python (`python benchmarks/eval_queue_router.py`); no se documentan opciones de servido como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio es una libreria de investigacion en microestructura de mercados y no existe en la informacion proporcionada una comparativa con modelos o librerias alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo generativo: no debe evaluarse con criterios de MMLU, HumanEval, GSM8K ni similares.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No se documentan datos de entrenamiento ni validacion empirica sobre datos de mercado reales en la model card; las verificaciones descritas son analiticas y sinteticas.
- El modelo de Markov asume una probabilidad de transicion `p` y una estructura de cola simplificada; no se detallan en la informacion disponible las hipotesis de calibracion ni el tratamiento de eventos de mercado complejos (cancelaciones masivas, subastas, huecos de liquidez).
- No se especifican requisitos de version de Python ni dependencias, lo que puede afectar a la reproducibilidad.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; el codigo se publica como vault de investigacion.
- Riesgo de uso indebido: aplicar directamente las salidas del enrutador en produccion sin calibracion sobre datos propios y sin controles de riesgo puede provocar perdidas; la model card no documenta limites de riesgo ni gestion de exposicion.
- No se dispone de informacion sobre sesgos, idiomas ni contexto porque no aplican a este tipo de artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/At1uri/quant-lob-queue-make-take-vault
- Studio interactivo: https://huggingface.co/spaces/At1uri/lob-queue-position-make-take-studio
- Policy Engine Model: https://huggingface.co/At1uri/lob-queue-fill-make-take-engine
- Dataset de benchmarks: https://huggingface.co/datasets/At1uri/lob-queue-make-take-benchmarks
