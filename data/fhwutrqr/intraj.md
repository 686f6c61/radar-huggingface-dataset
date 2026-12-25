# FhwuTrqr/INTraJ

## Resumen

INTraJ es un modulo de prediccion de trayectorias humanas que se acopla sobre el backbone Resonance mediante un plugin de dos etapas: primero genera una trayectoria de referencia orientada a planificacion y despues recupera un residuo reactivo a partir de la diferencia entre la prediccion completa y esa referencia, inyectandolo de forma selectiva mediante una compuerta. El repositorio publicado por el usuario FhwuTrqr en Hugging Face libera unicamente la integracion Resonance + INTraJ, junto con checkpoints para los conjuntos ETH-UCY y scripts de entrenamiento.

El modelo resuelve el problema de la prediccion de trayectorias peatonales en escenarios de multitudes (ETH, Hotel, Univ, Zara1, Zara2 y SDD), un ambito donde los modelos de planificacion pura tienden a ignorar la reactividad social y los modelos reactivos puros carecen de coherencia a largo plazo. La propuesta combina ambos regimenes con una compuerta que decide cuando aplicar la correccion reactiva.

La relevancia actual del lanzamiento radica en que mejora ligeramente el backbone Resonance original en el promedio ADE/FDE de ETH-UCY (0.17 / 0.26 frente a 0.17 / 0.28) y en SDD (6.19 / 9.87 frente a 6.27 / 10.02), manteniendo la misma arquitectura de referencia. No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni los idiomas soportados, ya que no se trata de un modelo de lenguaje sino de un modelo de prediccion espacio-temporal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Resonance con plugin INtraJ de dos etapas (planificacion + residuo reactivo con compuerta) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de trayectorias, sin procesamiento de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | checkpoints del framework `qpid` (formato exacto no disponible) |

## Arquitectura y entrenamiento

La arquitectura combina el backbone Resonance (publicado en 2025) con un plugin de dos etapas implementado en el directorio `resonance/`. El plugin construye una trayectoria de referencia orientada a planificacion, calcula el residuo entre la prediccion completa y dicha referencia, y aplica una compuerta para inyectar la correccion reactiva de forma selectiva. El entrenamiento se realiza con el backbone congelado y desacoplado del plugin (`--freeze_backbone 1 --plugin_detach_backbone 1`), activando el plugin mediante `--use_two_stage_plugin 1`.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El repositorio no incluye los datasets brutos; el usuario debe preparar los datos con el formato esperado por el framework `qpid` y los `dataset_configs`. Los conjuntos evaluados son ETH-UCY (ETH, Hotel, Univ, Zara1, Zara2), SDD y NBA50K.

## Capacidades

- Prediccion de trayectorias peatonales en espacios publicos (multitudes).
- Prediccion de trayectorias en dominios deportivos (NBA50K) y de vigilancia (SDD).
- Planificacion de trayectorias de referencia con correccion reactiva selectiva mediante compuerta.
- Evaluacion best-of-20 en tiempo de test mediante el parametro `--K 20`.
- Entrenamiento y evaluacion por splits especificos (ETH, Hotel, Univ13, Zara1, Zara2).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo de vision, audio ni thinking mode.

## Casos de uso

- **Planificacion de robots sociales en espacios compartidos**: el modelo predice trayectorias de peatones para que un robot movil ajuste su ruta y evite colisiones; la correccion reactiva del plugin permite reaccionar a cambios de direccion sin perder la coherencia de la planificacion a largo plazo.
- **Sistemas de vigilancia y analitica de flujos peatonales**: con los conjuntos ETH-UCY se pueden anticipar trayectorias en entornos de camara fija (hoteles, universidades, calles) para detectar aglomeraciones o comportamientos anomalos.
- **Simulacion de evacuaciones y analisis de movilidad urbana**: el modelo aporta trayectorias realistas de peatones que alimentan simuladores de evacuacion o gemelos digitales de estaciones y espacios publicos.
- **Analisis tactico deportivo**: con los checkpoints de NBA50K se pueden predecir trayectorias de jugadores y balon para estudiar patrones de movimiento en posesion y defensa.
- **Vehiculos autonomos en entornos urbanos**: la prediccion de peatones con correccion reactiva se integra en modulos de percepcion-prediccion para planificar rutas seguras en cruces y zonas peatonales.
- **Investigacion en prediccion de trayectorias**: el framework `qpid` y los scripts de entrenamiento permiten reproducir resultados y experimentar con nuevas variantes del plugin sobre el backbone Resonance.

## Benchmarks y rendimiento

Resultados ADE / FDE (valores mas bajos son mejores) en ETH-UCY y SDD:

| Metodo | ETH | Hotel | Univ | Zara1 | Zara2 | Promedio | SDD |
|---|---|---|---|---|---|---|---|
| Resonance (2025) | 0.23 / 0.35 | 0.10 / 0.15 | 0.24 / 0.41 | 0.17 / 0.29 | 0.13 / 0.22 | 0.17 / 0.28 | 6.27 / 10.02 |
| INTraJ (Resonance) | 0.23 / 0.35 | 0.10 / 0.15 | **0.23 / 0.34** | 0.17 / 0.29 | 0.14 / **0.21** | **0.17 / 0.26** | **6.19 / 9.87** |

La mejora es notable en FDE promedio (0.26 frente a 0.28) y en SDD (6.19 / 9.87 frente a 6.27 / 10.02), mientras que en Zara2 el ADE empeora ligeramente (0.14 frente a 0.13). No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (los pesos del repo ocupan 0.1 GB, por lo que la inferencia cabe con holgura en GPU consumer, aunque no se especifica el consumo real).
- GPU recomendadas: no disponible; por el tamano del checkpoint, cualquier GPU consumer moderna (RTX 3060 o superior) deberia ser suficiente para evaluacion.
- Cabe en GPU consumer: si, segun el tamano del repositorio (0.1 GB).
- Opciones de despliegue: ejecucion directa con Python 3.10 y `python main.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ADE/FDE promedio ETH-UCY | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| INTraJ (Resonance) | no disponible | no disponible | 0.17 / 0.26 | no disponible | Hugging Face (checkpoints ETH-UCY) |
| Resonance (2025) | no disponible | no disponible | 0.17 / 0.28 | no disponible | upstream del proyecto Resonance |
| QCNet + INTraJ | no disponible | no disponible | no disponible (proximamente) | no disponible | no publicado |
| DeMo + INTraJ | no disponible | no disponible | no disponible (proximamente) | no disponible | no publicado |

Las variantes QCNet + INTraJ y DeMo + INTraJ estan anunciadas como "coming soon" y no se han liberado en este repositorio.

## Limitaciones y advertencias

- Solo se libera la integracion Resonance + INTraJ; las variantes QCNet y DeMo no estan disponibles.
- El repositorio no incluye datasets brutos; el usuario debe preparar los datos con el formato de `qpid` y `dataset_configs`.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor.
- No se dispone de informacion sobre sesgos, riesgos de alucinacion (no aplica a modelos de trayectorias) ni limitaciones de idioma.
- El rendimiento empeora ligeramente en ADE de Zara2 respecto al backbone Resonance (0.14 frente a 0.13).
- Requiere Python 3.10 y las dependencias de `requirements.txt`; no se documentan versiones fijas de las librerias.
- Los checkpoints publicados corresponden a los conjuntos ETH-UCY; no se mencionan checkpoints para SDD ni NBA50K en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/FhwuTrqr/INTraJ
- Checkpoints ETH-UCY: https://huggingface.co/FhwuTrqr/INTraJ/tree/main/weights
- Repositorio GitHub: https://github.com/11isnotavailable/INTraJ.git
