# HaomingLuo/AgentFEM-DENIM

## Resumen

AgentFEM-DENIM es un modelo constitutivo neuronal para plasticidad J2 dependiente de la trayectoria, desarrollado por HaomingLuo en el marco del proyecto AgentFEM. A diferencia de los enfoques de aprendizaje automático que sustituyen por completo el solver mecánico, DENIM mantiene explícitos la elasticidad y el return mapping, y delega en componentes neuronales únicamente la evolución de la ley de endurecimiento. El resultado es un modelo híbrido de plasticidad computacional con un número muy reducido de parámetros (8.477 en la versión condicional v2.2).

El checkpoint recomendado, `capability_v4/`, se entrenó sobre un protocolo pre-sellado de 3.660 trayectorias y se evaluó de forma prospectiva sobre 128 trayectorias selladas, alcanzando un RMSE macro de 0,486 MPa y un error relativo L2 del 0,246% sobre 92.928 estados. La relevancia actual del modelo reside en su carácter *physics-informed*: preserva la consistencia con el return mapping (residuo máximo de 96 Pa) y ofrece un rendimiento de ingeniería verificable sin necesidad de GPUs de gran tamaño.

Se distribuye bajo licencia Apache 2.0, con pesos en safetensors y un adaptador `denim.conditional.v2` para su ejecución dentro de AgentFEM. No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones, sino tensores de estado mecánico (tensiones, deformaciones, variables internas) en problemas de plasticidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo constitutivo neuronal híbrido: elasticidad y return mapping explícitos + componentes neuronales para la ley de endurecimiento |
| Parametros totales | 8.477 (checkpoint condicional v2.2); 918 en la línea legacy de material fijo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de punto material, no secuencial) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`weights.safetensors`), JSON de modelo (`model.json`), checkpoint PyTorch (`denim.pt`, `denim-expanded.pt`) |

## Arquitectura y entrenamiento

DENIM combina un núcleo mecánico determinista con una red neuronal de pequeña dimensión. La respuesta elástica y el algoritmo de return mapping se implementan de forma explícita, mientras que la red aprende la evolución de la variable de endurecimiento en función del estado y de la historia de carga. La versión condicional v2 incorpora además acondicionamiento por material, lo que permite al mismo modelo representar distintos conjuntos de parámetros constitutivos sin reentrenar. El checkpoint `capability_v4` mantiene la arquitectura de 8.477 parámetros y añade *balanced replay* sobre el protocolo pre-sellado.

El entrenamiento se realizó sobre 3.660 trayectorias, con particiones estrictas de roles (1.484 de entrenamiento, 407 de validación y 769 de test para la versión condicional v2). Las 128 trayectorias del conjunto sellado se publicaron con posterioridad y se excluyen permanentemente del entrenamiento y de la selección de modelo. La evaluación sellada reporta ocho familias de trayectorias sin solapamiento de nombres con el conjunto de entrenamiento y cero colisiones exactas en entradas completas o pares entrada/objetivo. No se documenta uso de RLHF ni DPO, por tratarse de un modelo de regresión física.

## Capacidades

- Predicción de la evolución del endurecimiento en plasticidad J2 isótropa con retorno al dominio elástico consistente.
- Modelado de trayectorias dependientes de la historia con memoria de carga, incluyendo ciclos de 150 y 200 repeticiones dentro del dominio declarado (`PEEQ <= 0.10`).
- Acondicionamiento por material: un único conjunto de pesos representa varios materiales mediante la entrada condicional.
- Generalización a familias de trayectorias no vistas globalmente, con RMSE macro de 0,333 MPa en el cohorte sellado de caminos no vistos.
- Robustez frente a cambios de amplitud y media de carga (RMSE macro de 0,912 MPa en el cohorte sellado correspondiente).
- Ejecución dentro de AgentFEM con adaptador `denim.conditional.v2`, verificada en tres casos globales implícitos en 3D.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo generativo de texto.

## Casos de uso

- Simulación de componentes estructurales bajo carga cíclica: el modelo predice la evolución del endurecimiento en cada punto de integración dentro de un solver de elementos finitos, manteniendo el return mapping explícito para garantizar consistencia mecánica.
- Análisis de fatiga de bajo ciclo: con el cohorte sellado de 150/200 ciclos y RMSE de 0,365 MPa, el modelo es adecuado para estimar la acumulación de deformación plástica en regimenes dentro de `PEEQ <= 0.10`.
- Calibración inversa de parámetros constitutivos: al estar condicionado por material, permite explorar familias de parámetros sin reentrenar, útil en flujos de identificación de propiedades a partir de ensayos.
- Sustitución parcial de leyes de endurecimiento en códigos de elementos finitos: el adaptador `denim.conditional.v2` permite integrar el modelo en AgentFEM para casos implícitos 3D, reduciendo el coste de evaluación de la ley interna.
- Validación cruzada de modelos constitutivos clásicos: los residuos de return mapping (máximo 96 Pa) y las métricas normalizadas frente al límite elástico de 280 MPa permiten usar DENIM como referencia en estudios comparativos.
- Docencia e investigación en plasticidad computacional: el reducido tamaño (8.477 parámetros) y la disponibilidad de código de entrenamiento y evaluación facilitan la reproducibilidad en entornos académicos sin infraestructura GPU dedicada.
- Estudios de extrapolación controlada: el modelo documenta explícitamente su frontera de dominio, lo que permite analizar el comportamiento fuera de `PEEQ <= 0.10` (hasta 5,582 en el ensayo histórico de 100 ciclos) como caso de acumulación extrema.

## Benchmarks y rendimiento

Evaluación prospectiva sellada del checkpoint v2.2.0 sin reentrenamiento (128 trayectorias, 92.928 estados):

| Cohorte sellado | Trayectorias | RMSE macro (MPa) | L2 relativo | RMSE micro / límite elástico |
|---|---:|---:|---:|---:|
| Caminos globalmente no vistos | 64 | 0,333 | 0,099% | 0,127% |
| Horizontes de 150/200 ciclos | 32 | 0,365 | 0,478% | 0,156% |
| Cambio de amplitud y media | 32 | 0,912 | 0,255% | 0,339% |
| **Todos los tests sellados** | **128** | **0,486** | **0,246%** | **0,182%** |

Métricas agregadas adicionales: RMSE micro de 0,509 MPa sobre 92.928 estados, R² de 0,999994, intervalo bootstrap del 95% para el RMSE macro de trayectoria de 0,432–0,543 MPa, mediana de RMSE por trayectoria de 0,324 MPa, p95 de 1,184 MPa y máximo de 1,359 MPa. El error máximo de tensión pico es de 3,196 MPa (1,142% del límite elástico) y el residuo máximo de return mapping es de 96 Pa. La tensión de referencia RMS es de 206,814 MPa y el límite elástico de referencia, 280 MPa.

Comparación entre versiones del checkpoint:

| Versión | RMSE OOD 100 ciclos (MPa) | RMSE test estricto familia conocida (MPa) |
|---|---:|---:|
| v2.1 | 57,634 | 3,308 |
| v2.2 (`capability_v4`) | 5,599 | 3,450 |

La versión condicional v2 reporta 3,308 MPa sobre 537 trayectorias J2/Chaboche estrictas retenidas y reduce el RMSE de historia larga con material incompleto de 10,906 a 4,263 MPa, manteniendo 0,798 MPa en el test congelado original.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint tiene 8.477 parámetros y el repositorio ocupa 0,0 GB.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; no se requiere A100 ni H100. Una GTX 1650 o superior es más que suficiente.
- Cabe en cualquier GPU de consumo e incluso en CPU para inferencia de punto material; el cuello de botella real es el solver de elementos finitos que lo rodea.
- Opciones de despliegue: PyTorch nativo, el adaptador `denim.conditional.v2` dentro de AgentFEM y el bundle legacy `agentfem_bundle/`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| AgentFEM-DENIM (v2.2) | Constitutivo híbrido con mecánica explícita | 8.477 | No aplica | Apache 2.0 | Hugging Face |
| DENIM legacy material fijo | Constitutivo neuronal de material fijo | 918 | No aplica | Apache 2.0 | Hugging Face (mismo repo) |
| Modelos constitutivos neuronales puros | Red neuronal extremo a extremo sin return mapping explícito | No disponible | No aplica | No disponible | No disponible |
| Leyes analíticas J2/Chaboche clásicas | Formulación cerrada | 0 (paramétrica) | No aplica | No aplica | Implementadas en solvers FEM |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada, por lo que la comparación numérica se limita a las versiones del propio DENIM.

## Limitaciones y advertencias

- El benchmark sellado es sintético y prospectivo; no constituye validación experimental con probetas reales.
- El dominio de aplicación declarado es `PEEQ <= 0.10`. Los resultados del ensayo histórico de 100 ciclos (PEEQ entre 0,330 y 5,582) quedan fuera de ese dominio y no deben compararse en una misma escala con los del cohorte sellado.
- El uso del conjunto `sealed_test_v1` para desarrollar futuros checkpoints lo convierte en benchmark de desarrollo y exige una nueva versión sellada.
- MAPE se omite deliberadamente porque las reversiones de tensión cruzan cero y harían inestable la métrica.
- El modelo es de punto material; no resuelve por sí mismo problemas globales de contorno, que requieren un solver externo como AgentFEM.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni razonamiento multi-paso, y no tiene capacidades multilingües.
- No se documentan sesgos sociales ni riesgo de alucinación en el sentido habitual; el riesgo análogo es la extrapolación fuera del dominio de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantías de idoneidad para aplicaciones de seguridad estructural crítica.
- El demo del navegador ilustra el estudio anterior de material fijo, no el checkpoint recomendado; para inferencia de investigación debe usarse `capability_v4/`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HaomingLuo/AgentFEM-DENIM
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/HaomingLuo/AgentFEM-Material-Loading-Memory
- Revisión del dataset usada para la evaluación sellada: https://huggingface.co/datasets/HaomingLuo/AgentFEM-Material-Loading-Memory/commit/712756b9fb98b16376d8fd413709f09299a9fd1a
- Repositorio AgentFEM: https://github.com/haoming-luo/agentfem
- Demo de memoria de material: https://lab.haoming-luo.com/material-memory/
