# braindecode/mtm-replicated-bci2a

## Resumen

`braindecode/mtm-replicated-bci2a` es un checkpoint supervisado de replicacion del modelo MtM (Masked Time-series Model), asociado al pull request `braindecode/braindecode#2112` y entrenado con el framework NeuralBench sobre el dataset BCI Competition IV-2a (referencia Tangermann2012Review), una tarea de imaginería motora sobre senales EEG. Lo publica la organizacion `braindecode`, proyecto de referencia para decodificacion de senales neuronales con aprendizaje profundo. El modelo no es un modelo de lenguaje: es una red neuronal para clasificacion de series temporales EEG.

El checkpoint se entrena desde cero (inicializacion aleatoria, sin pesos preentrenados del modelo base) con una particion cross-subject (SklearnSplit por sujeto, val=0.2, test=0.2) y una ventana de 3,0 s a partir del segundo 2,5, con frecuencia de muestreo de 120 Hz. El repositorio contiene un unico checkpoint de PyTorch Lightning (`best.ckpt`, 49,39 MB) con 12.338.486 parametros totales, correspondiente a la semilla 34 de una ejecucion de tres semillas.

Su relevancia es metodologica: sirve como referencia reproducible de un protocolo estandarizado (NeuralBench) para evaluar modelos fundacionales de senales neuronales y documenta explicitamente que un modelo entrenado desde cero sin pesos preentrenados rinde cerca del azar en una tarea de cuatro clases (exactamente 0,25 de azar; aqui 0,4028 de accuracy media en tres semillas). Es util para comparar setups dependientes del sujeto frente a setups cross-subject.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MtM (modelo de series temporales para EEG, `braindecode/braindecode#2112`); detalles internos no disponibles |
| Parametros totales | 12.338.486 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 3,0 s a 120 Hz (desde t=2,5 s) |
| Tipos de cuantizacion | no disponible (checkpoint en precision de entrenamiento PyTorch Lightning) |
| Idiomas soportados | no aplica (modelo de senales EEG, no de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 49,39 MB) + `config.yaml` |

## Arquitectura y entrenamiento

El modelo pertenece a la familia MtM, asociada al articulo "Towards a universal translator for neural dynamics at single-cell, single-spike resolution" (NeurIPS 2024, arXiv:2407.14668). En este repositorio concreto se trata de una replicacion supervisada: el backbone MtM se inicializa de forma aleatoria, sin cargar los pesos del modelo base `braindecode/mtm-pretrained`, y se entrena de extremo a extremo sobre la tarea de imaginería motora de BCI Competition IV-2a.

El protocolo de entrenamiento usa hasta 50 epocas con parada temprana (paciencia 10) sobre `val/bal_acc`, con ventanas de 3,0 s que comienzan en el segundo 2,5 y senales remuestreadas a 120 Hz. La particion es cross-subject mediante `SklearnSplit` agrupando por sujeto (20 % validacion, 20 % test). Los commits de referencia son `neuralbench`/`neuraltrain` `a70d83f546228b706e474f8d3342e82c2894f63e` y `braindecode` `7b062b84f0b71730967f36e7dde620da3a297d75`. No se documenta en la informacion disponible el numero de tokens (o muestras) de entrenamiento, la composicion detallada del dataset ni si se aplico RLHF/DPO, algo por otra parte ajeno a este tipo de modelo.

## Capacidades

- Clasificacion de imaginería motora en EEG (cuatro clases en BCI Competition IV-2a) a partir de ventanas de 3,0 s.
- Decodificacion cross-subject: el modelo se evalua en sujetos no vistos durante el entrenamiento.
- Extraccion de caracteristicas de series temporales neuronales mediante un backbone de tipo MtM.
- Integracion con el ecosistema Braindecode y con el pipeline de evaluacion NeuralBench.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision, audio ni capacidades multilingues.
- No soporta tool calling, function calling ni uso como agente.
- No dispone de modo de razonamiento (thinking mode) ni de etiquetas think.

## Casos de uso

- Reproduccion de resultados de investigacion: sirve como checkpoint de referencia para verificar el protocolo NeuralBench sobre BCI Competition IV-2a con la semilla 34 y comparar frente a las semillas 33 y 35.
- Linea base en estudios cross-subject: permite comparar modelos fundacionales preentrenados frente a un modelo entrenado desde cero, documentando la brecha de rendimiento (0,4028 de accuracy media frente al 0,25 de azar en cuatro clases).
- Desarrollo de interfaces cerebro-computadora: se puede integrar como modulo de clasificacion en un pipeline de decodificacion de imaginería motora, siempre que se respete el preprocesado y la ventana de 3,0 s a 120 Hz.
- Validacion de pipelines de preprocesado EEG: al estar acompanado de `config.yaml` con la configuracion completa de `exca`, permite comprobar que un pipeline propio reproduce las mismas metricas que el publicado.
- Docencia y formacion: ejemplo real de un flujo completo con Braindecode, PyTorch Lightning y NeuralBench, con splits por sujeto y metricas balanceadas.
- Auditoria metodologica de benchmarks: permite ilustrar por que los resultados cross-subject no son comparables con los setups within-subject o subject-dependent del articulo original.
- Pruebas de infraestructura de entrenamiento: con 12,3 M de parametros y un checkpoint de 49,39 MB, es un caso ligero para validar entornos de experimentacion y trazabilidad de commits.

## Benchmarks y rendimiento

Metricas obtenidas en NeuralBench para la semilla 34 subida y la media de tres semillas (33, 34, 35):

| Metrica | Semilla 34 (subida) | Media ± desviacion (n=3) |
|---|---:|---:|
| `test/acc` | 0,4262 | 0,4028 ± 0,0203 |
| `test/bal_acc` | 0,4262 | 0,4028 ± 0,0203 |
| `test/f1_score_macro` | 0,4228 | 0,4001 ± 0,0197 |
| `test/f1_score_micro` | 0,4262 | 0,4028 ± 0,0203 |
| `test/auroc` | 0,6855 | 0,6701 ± 0,0142 |
| `test/auprc` | 0,4208 | 0,4057 ± 0,0143 |
| `test/loss` | 1,8135 | 2,4185 ± 0,6775 |
| `val/bal_acc` | 0,4323 | 0,4256 ± 0,0062 |

La model card menciona ademas resultados del articulo en IBL Repeated Site (39 sesiones, Neuropixels) con backbones NDT1-stitch y NDT2 usando MtM con prompting (tablas 2 y 5 del articulo), pero los valores numericos no estan disponibles en la informacion proporcionada. No hay datos de MMLU, HumanEval ni GSM8K porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de decenas de MB en fp32 para 12,3 M de parametros (unos 49 MB de pesos), mas el espacio de activaciones de la ventana de 3,0 s a 120 Hz, muy reducido.
- GPU recomendadas: cualquier GPU moderna es sobrada; el modelo cabe en GPU de consumo, incluidas RTX 3060, RTX 4060, RTX 4090 o incluso CPU.
- Cabe en GPU de consumo: si, sin restricciones practicas.
- Opciones de despliegue: carga directa del checkpoint PyTorch Lightning con Braindecode; exportacion a TorchScript u ONNX no documentada en la informacion disponible. No aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Metrica relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `braindecode/mtm-replicated-bci2a` | 12.338.486 | Ventana de 3,0 s a 120 Hz (BCI IV-2a) | `test/bal_acc` 0,4028 ± 0,0203 (3 semillas) | MIT | Hugging Face |
| `braindecode/mtm-pretrained` | no disponible | no disponible | Base preentrenada del mismo backbone | no disponible | Hugging Face (espejo del base) |
| Otras replicaciones de NeuralBench | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base `braindecode/mtm-pretrained` no es un competidor directo: es el checkpoint preentrenado del que esta replicacion prescinde deliberadamente (inicializacion aleatoria). No se dispone de resultados de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo: la accuracy media de 0,4028 frente al 0,25 de azar en cuatro clases indica que el modelo entrenado desde cero sin pesos preentrenados captura una senal limitada; la propia model card advierte que los modelos fundacionales entrenados desde cero a menudo rinden cerca del azar.
- No comparable con el articulo: NeuralBench usa preprocesado estandarizado y particiones cross-subject; los resultados no son comparables con configuraciones within-subject o subject-dependent del paper.
- Dependencia de la particion y la semilla: la desviacion entre semillas (0,0203 en accuracy) y la dispersion de `test/loss` (0,6775) muestran sensibilidad al entrenamiento; la semilla subida es la mejor de tres, lo que introduce sesgo de seleccion.
- Restricciones de dominio: el modelo solo es valido para EEG con la ventana (inicio 2,5 s, duracion 3,0 s) y la frecuencia (120 Hz) de entrenamiento; fuera de ese marco los resultados no estan garantizados.
- No soporta texto, vision ni audio; no debe usarse para tareas linguisticas ni como asistente.
- Licencia MIT: permite uso comercial y modificaciones, pero sin garantia de idoneidad; en un contexto clinico o sanitario requiere validacion independiente.
- No se documentan sesgos, comportamiento en poblaciones diversas ni riesgos de alucinacion aplicables (no genera texto).
- Riesgo de malinterpretacion: sus metricas no deben presentarse como evidencia de utilidad clinica ni de superioridad del backbone MtM en imaginería motora.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/braindecode/mtm-replicated-bci2a
- Modelo base preentrenado: https://huggingface.co/braindecode/mtm-pretrained
- Articulo de referencia (NeurIPS 2024): https://arxiv.org/abs/2407.14668
- Pull request de MtM en Braindecode: `braindecode/braindecode#2112`
- Repositorio Braindecode (commit `7b062b84f0b71730967f36e7dde620da3a297d75`)
- Framework NeuralBench / `neuraltrain` (commit `a70d83f546228b706e474f8d3342e82c2894f63e`)
- Ejecucion de referencia: `wave2b/mtm_bci2a` (semillas 33, 34, 35)
