# axioreth/pfx-benchmark-card

## Resumen

Axioreth PFX es un motor propietario de deteccion de anomalias en series temporales, disenado para ejecutarse exclusivamente en CPU con un consumo de memoria muy reducido (0,78 MB segun la model card). Lo desarrolla la empresa Axioreth y se distribuye como binarios compilados o APIs aisladas bajo NDA mutuo a socios OEM, no como pesos abiertos. Su propuesta de valor es la inferencia determinista y de baja huella para pipelines de observabilidad, gateways IIoT industriales, flotas de robotica, telemetria de satelites y flujos de riesgo financiero en tiempo real.

La ficha publicada en Hugging Face es una "benchmark card": documenta resultados de evaluacion verificados y protocolos, pero no incluye codigo fuente ni parametros del modelo. No se declara arquitectura de red neuronal, numero de parametros ni longitud de contexto, por lo que la evaluacion tecnica debe apoyarse en las metricas de rendimiento publicadas y en las condiciones de licencia.

El interes actual radica en que propone una alternativa CPU-only y determinista frente a detectores basados en transformers o autoencoders que requieren GPU, con cifras de throughput de decenas o cientos de miles de puntos por segundo en hardware commodity.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (motor propietario; no se declara transformer, MoE ni SSM) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (se evalua sobre series temporales, no sobre texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | axioreth-proprietary-oem (licencia `other` en Hugging Face) |
| Formato de pesos | No disponible (distribucion como binarios compilados o APIs aisladas bajo NDA) |
| Libreria | axioreth-pfx |
| Huella de memoria | 0,78 MB en la evaluacion de streams NAB |
| Hardware objetivo | CPU commodity (CPU-only) |
| Determinismo | Si, declarado determinista |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del motor: no se especifica si se trata de un modelo estadistico, un ensemble de detectores clasicos, una red neuronal ligera o un algoritmo propietario. Tampoco se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo tecnicas de ajuste como RLHF o DPO, algo esperable al no ser un modelo de lenguaje.

Lo que si se documenta es el protocolo de evaluacion en tres fases: streams publicos no vistos del benchmark NAB (46 streams), un conjunto interno de holdout y la suite TSB-AD-U con 350 series publicas y 18,16 millones de puntos. Se mencionan dos variantes del motor, `PFX_V9.1` y `PFX_V10_Fast`, con distintos compromisos entre precision y throughput. La innovacion declarada es la ejecucion determinista en CPU con memoria inferior al megabyte, orientada a entornos embebidos donde no hay GPU disponible.

## Capacidades

- Deteccion de anomalias en series temporales univariadas y multivariadas (segun la suite TSB-AD-U evaluada).
- Inferencia exclusivamente en CPU, sin dependencia de GPU ni aceleradores.
- Ejecucion determinista, con resultados reproducibles para el mismo flujo de entrada.
- Huella de memoria de 0,78 MB, apta para gateways y dispositivos con recursos limitados.
- Throughput declarado de 98.627 puntos por segundo en streams NAB y de hasta 392.384 puntos por segundo con la variante `PFX_V10_Fast` en TSB-AD-U.
- Integracion OEM mediante binarios compilados o APIs aisladas bajo NDA.
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling ni agentes, coherente con un motor de deteccion y no con un LLM.

## Casos de uso

- Monitorizacion de observabilidad en produccion: el motor procesa metricas de infraestructura (latencia, errores, saturacion) a casi 100.000 puntos por segundo en CPU commodity, lo que permite detectar desviaciones en tiempo real sin aprovisionar GPU.
- Gateways IIoT industriales: con 0,78 MB de memoria, PFX cabe en controladores industriales y PLCs con recursos restringidos para vigilar sensores de vibracion, temperatura o presion en planta.
- Telemetria de satelites: la housekeeping telemetry de un satelite se puede analizar a bordo con CPU de bajo consumo, detectando anomalias antes de transmitir datos a tierra y reduciendo ancho de banda.
- Flotas de robotica: cada robot puede ejecutar el detector localmente para identificar fallos de actuadores o sensores sin depender de conectividad con la nube.
- Riesgo financiero en tiempo real: el throughput de cientos de miles de puntos por segundo permite analizar flujos de transacciones en busca de patrones anomalos en ventanas de milisegundos.
- Evaluacion ciega en datos privados: el programa de 30 dias de evaluacion blind (5.000 a 15.000 USD, acreditable al 100% en la licencia OEM del primer ano) permite validar el motor sobre telemetria propia antes de comprometerse.
- Sistemas embebidos con requisitos de determinismo: en entornos donde la reproducibilidad es obligatoria (auditoria, certificacion), la ejecucion determinista en CPU simplifica la validacion.

## Benchmarks y rendimiento

| Evaluacion | Dataset | Metrica | Resultado | Throughput | Memoria | Hardware |
|---|---|---|---:|---:|---:|---|
| Streams publicos no vistos | 46 streams NAB no vistos | VUS-PR | 0,5224 (>2,1x frente a 6 baselines de CPU) | 98.627 pts/s | 0,78 MB | CPU commodity |
| Holdout interno (separado) | Suite interna de holdout | VUS-PR | 0,8952 | No disponible | No disponible | CPU commodity |
| Suite TSB-AD-U | 350 series publicas (18,16 M pts) | VUS-PR | 0,6946 (`PFX_V9.1`) / 0,6501 (`PFX_V10_Fast`) | 72.770 / 392.384 pts/s | No disponible | CPU commodity |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: 0 MB; el motor es CPU-only y no requiere GPU.
- Memoria RAM: 0,78 MB segun la evaluacion sobre streams NAB, compatible con dispositivos embebidos.
- GPU recomendadas: ninguna; el diseno excluye GPU.
- Cabe en cualquier CPU consumer y en microcontroladores o gateways industriales con memoria muy limitada.
- Opciones de despliegue: binarios compilados o APIs aisladas proporcionadas por Axioreth bajo NDA mutuo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 98.627 puntos por segundo en NAB y entre 72.770 y 392.384 puntos por segundo en TSB-AD-U segun la variante, siempre en CPU commodity.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Axioreth PFX | Detector de anomalias en series temporales, CPU-only | No disponible | No disponible | VUS-PR 0,5224 en NAB no visto; 0,6946 en TSB-AD-U | Propietaria OEM | Solo bajo NDA |
| Baselines de CPU citados en la model card (6) | Detectores de series temporales | No disponible | No disponible | Mas de 2,1x por debajo de PFX en NAB no visto | No disponible | No disponible |
| Alternativas open source de deteccion de anomalias (p. ej. suites TSB-AD) | Detectores de series temporales | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible | No disponible |

La model card solo compara PFX con seis baselines de CPU sin nombrarlos, indicando que PFX los supera por un factor superior a 2,1 en VUS-PR sobre streams NAB no vistos. No se dispone de comparativas con modelos concretos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es open source: el codigo fuente y los parametros propietarios no se publican; solo se accede mediante binarios compilados o APIs bajo NDA mutuo.
- La licencia `axioreth-proprietary-oem` restringe el uso comercial a un acuerdo OEM con Axioreth; no se permite uso libre ni redistribucion sin contrato.
- La evaluacion publica se limita a tres conjuntos (NAB no visto, holdout interno y TSB-AD-U); el holdout interno es un dato propio del fabricante y no verificable de forma independiente.
- El resultado en NAB no visto (VUS-PR 0,5224) es moderado en terminos absolutos, aunque supere a los baselines de CPU citados.
- No se documenta arquitectura, datos de entrenamiento ni proceso de validacion, lo que dificulta auditar sesgos o riesgos de sobreajuste a los conjuntos evaluados.
- No se especifican idiomas, tipos de series soportados ni limites de longitud de ventana, por lo que la adecuacion a un caso concreto requiere la evaluacion blind.
- Al ser un motor determinista sin componente generativo, no presenta riesgo de alucinacion en el sentido de los LLM, pero si puede producir falsos positivos o negativos en la deteccion segun la calibracion.
- La ficha de Hugging Face no incluye pipeline ni pesos descargables; las descargas y likes son cero, coherente con un producto comercial cerrado.

## Enlaces

- Hugging Face: https://huggingface.co/axioreth/pfx-benchmark-card
- Organizacion en Hugging Face: https://huggingface.co/axioreth
- Web corporativa: https://axioreth.com
- Contacto comercial y OEM: bilal@axioreth.com / hello@axioreth.com
