# capsize/spikeforge-telemetry-anomaly-delta

## Resumen

`capsize/spikeforge-telemetry-anomaly-delta` es un checkpoint de red neuronal de impulsos (SNN, *spiking neural network*) publicado por el autor `capsize` dentro del ecosistema SpikeForge, un framework orientado a modelos neuromorficos. El modelo resuelve una tarea concreta de deteccion de anomalias sobre telemetria de la nave Curiosity de la NASA (conjunto de datos MSL), clasificando ventanas temporales de 25 pasos codificadas con nivel y delta.

Se trata de una arquitectura muy ligera (topologia `delta_lif_mlp`, es decir, un perceptron multicapa con neuronas LIF y codificacion delta), con un fichero de pesos de apenas 26 911 bytes en formato PyTorch (`.pt`), entrenada con `snntorch` y compatible con NIR/C11. Su relevancia radica en que sirve como referencia reproducible y verificable para inferencia neuromorfica de bajo coste en entornos de monitorizacion industrial o aeroespacial, y por su licencia permisiva BSD-3-Clause.

El modelo declara una precision del 83,84 % sobre 885 ventanas de test (MSL), aunque con un F1 de 0,2741 y una precision balanceada del 58,82 %, lo que indica un fuerte desequilibrio de clases y un rendimiento limitado en la clase minoritaria (anomalias).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SNN, topologia `delta_lif_mlp` (Linear + LIF, reset=zero) |
| Parametros totales | no disponible (pesos de 26 911 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (ventanas fijas de 25 pasos temporales) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | BSD-3-Clause (pesos); datos de entrenamiento CC-BY-4.0 |
| Formato de pesos | PyTorch (`.pt`), fichero `telemetry-anomaly-delta.pt` |

## Arquitectura y entrenamiento

El modelo es una red neuronal de impulsos de topologia `delta_lif_mlp`, compuesta por capas `Linear` seguidas de neuronas LIF (*Leaky Integrate-and-Fire*) con reinicio a cero. La entrada son ventanas no solapadas de 25 pasos codificadas con nivel y delta, lo que reduce la dimensionalidad y enfatiza cambios bruscos en la senal de telemetria. Es compatible con NIR (Neuromorphic Intermediate Representation) y con el estandar C11, lo que facilita su despliegue en hardware neuromorfico o entornos embebidos.

El entrenamiento se realizo con `snntorch` sobre telemetria NASA MSL (Zenodo 12769004, CC-BY-4.0) con una particion estratificada 70/30 (2064 ventanas de entrenamiento, 885 de test), 40 epocas, semilla 0 y ejecucion en CPU. No se menciona uso de RLHF, DPO ni tecnicas de ajuste por preferencias, dado que no es un modelo generativo de lenguaje. La reproducibilidad esta documentada mediante el script `scripts/train_zoo_models.py --only telemetry --publish`.

## Capacidades

- Clasificacion binaria de anomalias en series temporales de telemetria (ventanas de 25 pasos).
- Deteccion de cambios abruptos mediante codificacion delta (nivel + diferencia).
- Inferencia de bajo coste energetico y computacional por su naturaleza SNN.
- Compatibilidad con NIR y C11 para despliegue en hardware neuromorfico o sistemas embebidos.
- No soporta generacion de texto, codigo, matematicas, vision, audio ni tool calling.
- No dispone de modo de razonamiento ni capacidades multilingues (no es un modelo linguistico).

## Casos de uso

- Monitorizacion de telemetria aeroespacial: el modelo clasifica ventanas de 25 pasos de sensores de la nave Curiosity para detectar anomalias operativas, aprovechando su entrenamiento especifico sobre el conjunto MSL.
- Deteccion de fallos en sensores industriales: al operar sobre series temporales codificadas con nivel y delta, puede integrarse en pipelines de mantenimiento predictivo donde los cambios bruscos son indicio de averia.
- Inferencia en hardware neuromorfico: su compatibilidad con NIR y C11 permite desplegarlo en chips neuromorficos o microcontroladores con presupuesto energetico reducido.
- Prototipado de referencia en investigacion SNN: sirve como checkpoint reproducible (semilla 0, script publico) para comparar tecnicas de codificacion delta frente a alternativas.
- Sistemas embebidos de bajo consumo: con un fichero de pesos de ~27 KB, cabe en memoria flash de microcontroladores y puede ejecutarse en CPU sin GPU.
- Validacion de pipelines de datos de telemetria: util como baseline para verificar la correcta codificacion de ventanas y la particion estratificada antes de entrenar modelos mayores.
- Educacion y formacion en SNN: ejemplo minimo y verificable de una red LIF con `snntorch` y trazabilidad completa (hash SHA-256, dataset y script).

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card:

| Dataset | Metrica | Valor | Muestras | Verificado |
|---|---|---|---|---|
| msl | accuracy | 83,84 % | 885 (held-out) | no |
| msl | F1 | 0,2741 | 885 (held-out) | no |
| msl | balanced accuracy | 58,82 % | 885 (held-out) | no |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. La discrepancia entre accuracy (83,84 %) y balanced accuracy (58,82 %) sugiere un fuerte desequilibrio de clases, con buen rendimiento en la clase mayoritaria y limitado en la minoritaria.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el fichero de pesos ocupa 26 911 bytes y la topologia es un MLP LIF de pequeno tamano, ejecutable en CPU.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU. No se han documentado requisitos especificos para A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, en cualquier GPU consumer e incluso en microcontroladores con C11.
- Opciones de despliegue: `spikeforge` / `spikeforge-hub` (libreria oficial), `snntorch` (PyTorch), exportacion via NIR a hardware neuromorfico. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada. Se trata de un checkpoint de referencia muy especifico (SNN LIF sobre telemetria MSL) sin alternativas documentadas en la ficha.

| Modelo | Parametros | Contexto | Rendimiento (MSL acc) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| capsize/spikeforge-telemetry-anomaly-delta | no disponible (~27 KB pesos) | ventanas de 25 pasos | 83,84 % | BSD-3-Clause | Hugging Face |
| Alternativas SNN sobre MSL | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento desequilibrado: F1 de 0,2741 y balanced accuracy de 58,82 % indican deteccion pobre de la clase minoritaria (anomalias), pese al 83,84 % de accuracy global.
- Resultados no verificados: el `model-index` marca `verified: false`; las cifras son declaradas por el autor.
- Dominio muy restringido: entrenado exclusivamente sobre telemetria NASA MSL; no se garantiza generalizacion a otros sensores o dominios sin reentrenamiento.
- Ventana fija de 25 pasos: no admite contexto temporal variable ni secuencias mas largas sin cambios en la arquitectura.
- Modelo no linguistico: no soporta texto, codigo, vision, tool calling ni agentes; no debe evaluarse con benchmarks de LLM.
- Licencia BSD-3-Clause permisiva para uso comercial de los pesos, pero los datos de entrenamiento son CC-BY-4.0 y requieren atribucion (Hundman et al., KDD 2018; Zenodo 12769004).
- Sin informacion sobre cuantizacion, sesgos ni comportamiento fuera de distribucion; en produccion conviene validar con datos propios antes de desplegar.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que limita la evidencia de uso en la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/capsize/spikeforge-telemetry-anomaly-delta
- SpikeForge: https://spikeforge.net/
- SpikeForge model hub: https://spikeforge.net/hub/
- GitHub SpikeForge: https://github.com/Capsize-Games/spikeforge
- Dataset NASA MSL (Zenodo): https://zenodo.org/records/12769004
- Paper de referencia del dataset: Hundman, K. et al. "Detecting Spacecraft Anomalies Using LSTMs and Nonparametric Dynamic Thresholding", ACM SIGKDD 2018, doi:10.1145/3219819.3219845
