# Kasshaf/PneuSSLNet-Checkpoints

## Resumen

PneuSSLNet-Checkpoints es un repositorio de pesos preentrenados y ajustados para deteccion de neumonia en radiografias de torax, publicado por el usuario Kasshaf en Hugging Face. No se trata de un modelo de lenguaje, sino de un conjunto de checkpoints de vision por computador basados en dos backbones convolucionales (ResNet-50 y EfficientNet-B0) sometidos a cuatro paradigmas de aprendizaje autosupervisado (SimCLR, MoCo, BYOL y DINO) y posteriormente ajustados de forma supervisada para clasificacion binaria de neumonia.

El repositorio acompana al manuscrito identificado como IBMED-D-26-00897 y aporta, ademas de los pesos, artefactos de reproducibilidad poco habituales: manifiestos de particion paciente-disjunta con deduplicacion SHA-256, auditoria de duplicados, resumenes de metricas con media y desviacion tipica sobre tres semillas (17, 42 y 73), y comparaciones pareadas con tests de McNemar y DeLong corregidos por Holm-Bonferroni. El modelo campeon reportado es la combinacion DINO + EfficientNet-B0, con 4,01 millones de parametros en el backbone.

Su relevancia radica en el escenario de escasez de etiquetas: el preentrenamiento autosupervisado sobre radiografias sin anotar mejora de forma sustancial el rendimiento con muy pocas imagenes etiquetadas, un regimen comun en entornos clinicos reales. La licencia MIT facilita su reutilizacion, aunque se trata de un artefacto de investigacion sin pipeline declarado ni tarjeta de uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (ResNet-50 y EfficientNet-B0) con preentrenamiento autosupervisado (SimCLR, MoCo, BYOL, DINO) y cabecera de clasificacion binaria |
| Parametros totales | 4,01 M en el backbone EfficientNet-B0 (campeon); ResNet-50 no disponible en la informacion |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificacion de imagen); metadatos del repositorio sin idiomas declarados |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), incluyendo `final_stage_model.pt` y `best_validation_model.pt` |

## Arquitectura y entrenamiento

El repositorio contiene checkpoints de dos backbones convolucionales estandar, ResNet-50 y EfficientNet-B0, preentrenados de forma autosupervisada sobre radiografias de torax con cuatro metodos contrastivos y de auto-destilacion: SimCLR, MoCo, BYOL y DINO. Sobre cada combinacion metodo-backbone se realiza un ajuste supervisado para deteccion de neumonia, con variantes de fraccion de etiquetas disponibles (1 %, 10 %, 25 %, 50 % y 100 %) y tres semillas por configuracion. El repositorio incluye ademas ablaciones especificas sobre DINO + EfficientNet-B0: entrenamiento en una sola etapa, sin aumento de datos y con vista identica en DINO.

El protocolo de datos parte del conjunto Kermany de radiografias de torax, al que se aplica deduplicacion exacta por SHA-256 (32 duplicados eliminados) y una particion paciente-disjunta 70/15/15 que resulta en 4.076 imagenes de entrenamiento, 874 de validacion y 874 de test (469 pacientes no vistos). La evaluacion externa se realiza sobre la cohorte RSNA (N = 26.684). El repositorio incluye `resolved_config.json` con la configuracion exacta de hiperparametros y protocolo, y `paired_comparisons.json` con tests estadisticos pareados a nivel de paciente.

## Capacidades

- Clasificacion binaria de radiografias de torax en las clases neumonia y normal.
- Extraccion de caracteristicas visuales mediante backbones preentrenados de forma autosupervisada sobre dominio radiografico.
- Aprendizaje con muy pocas etiquetas: el ajuste con un 1 % de las etiquetas (41 imagenes) alcanza un 92,03 % de exactitud segun el autor.
- Generalizacion cero-disparo a una cohorte externa (RSNA) para la tarea de opacidad pulmonar frente a normal.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo de razonamiento explicito, vision multimodal ni audio; es un clasificador de imagen puro.

## Casos de uso

- Triaje radiologico asistido: el modelo puede preclasificar radiografias de torax en neumonia o normal para priorizar la revision del radiologo, aprovechando su AUROC interno de 99,52 % en la particion paciente-disjunta.
- Investigacion en aprendizaje autosupervisado medico: los checkpoints de SimCLR, MoCo, BYOL y DINO sobre dos backbones permiten comparar paradigmas de preentrenamiento en un dominio concreto con protocolo reproducible.
- Entornos con escasez de anotaciones: el ajuste con un 1 % de etiquetas (41 imagenes) facilita prototipos en hospitales que no disponen de grandes conjuntos anotados, con una exactitud reportada del 92,03 %.
- Validacion externa y estudios de generalizacion: la evaluacion cero-disparo sobre RSNA (26.684 imagenes) sirve como referencia para medir la transferibilidad entre cohortes y fabricantes de equipos.
- Reproduccion de resultados academicos: los manifiestos de particion, la auditoria de duplicados y los tests pareados permiten replicar exactamente los experimentos del manuscrito IBMED-D-26-00897.
- Docencia y formacion en vision medica: el conjunto de checkpoints y configuraciones sirve para ilustrar el impacto del preentrenamiento autosupervisado y de la deduplicacion de datos en la evaluacion de modelos clinicos.
- Analisis de ablaciones: las variantes de una sola etapa, sin aumento de datos y con vista identica en DINO permiten estudiar la contribucion de cada componente del pipeline.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (media ± desviacion tipica sobre 3 semillas):

| Evaluacion | Metrica | Resultado |
|---|---|---|
| Test interno paciente-disjunto (N = 874) | Exactitud | 97,67 ± 0,29 % |
| Test interno paciente-disjunto (N = 874) | Macro-F1 | 97,11 ± 0,36 % |
| Test interno paciente-disjunto (N = 874) | AUROC | 99,52 ± 0,19 % |
| Escasez de etiquetas (1 %, 41 imagenes) | Exactitud | 92,03 ± 4,63 % (+6,60 pp frente a EfficientNet-B0 solo ImageNet) |
| RSNA cero-disparo, opacidad pulmonar vs normal (N = 26.684) | AUROC | 88,29 ± 1,76 % |
| RSNA cero-disparo, cohorte completa | AUROC | 75,15 ± 1,19 % |
| RSNA cero-disparo, cohorte completa | Sensibilidad / Especificidad | 95,53 % / 33,48 % |

No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K) porque el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 4,01 M parametros en el backbone campeon, el modelo cabe holgadamente en cualquier GPU consumer (menos de 1 GB en FP32 para los pesos, mas el coste de activaciones de una imagen).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4090 o T4 es mas que suficiente. Para entrenamiento o ajuste fino, una RTX 3090 o A100 acelera el proceso pero no es imprescindible.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo (carga directa de los `.pt`), TorchServe, ONNX Runtime tras exportacion, o integracion en pipelines de imagen medicos tipo MONAI. No se proporcionan artefactos GGUF ni compatibilidad declarada con llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PneuSSLNet (DINO + EfficientNet-B0) | 4,01 M (backbone) | no aplica | AUROC 99,52 % interno; 88,29 % RSNA cero-disparo | MIT | Hugging Face (Kasshaf/PneuSSLNet-Checkpoints) |
| EfficientNet-B0 solo ImageNet (baseline del autor) | ~5,3 M (estandar) | no aplica | Inferior en 6,60 pp con 1 % de etiquetas segun el autor | Apache-2.0 (torchvision) | Ampliamente disponible |
| ResNet-50 preentrenado en ImageNet | ~25,6 M | no aplica | No disponible en la informacion para esta tarea | BSD-3 / Apache-2.0 segun implementacion | Ampliamente disponible |
| Modelos de radiologia tipo CheXNet (DenseNet-121) | ~7 M | no aplica | No disponible en la informacion | Variable | Repositorios de investigacion |

La comparacion con alternativas de la misma categoria se limita a los baselines citados por el autor; no se dispone de resultados homogeneos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un artefacto de investigacion: no se declara validacion clinica regulatoria ni uso diagnostico, y la licencia MIT no exime de las obligaciones regulatorias aplicables a software medico.
- El rendimiento cero-disparo en RSNA muestra una especificidad baja (33,48 %) con sensibilidad alta (95,53 %), lo que indica un sesgo hacia la clase positiva en cohortes externas y un riesgo alto de falsos positivos.
- La evaluacion interna se realiza sobre una unica fuente de datos (Kermany) tras deduplicacion; la generalizacion a otros equipos, protocolos y poblaciones no esta garantizada.
- Riesgo de sesgo demografico y de adquisicion no cuantificado en la informacion disponible: no se reportan analisis por subgrupos de edad, sexo o etnia.
- No se proporcionan datos de calibracion, umbrales operativos recomendados ni analisis de incertidumbre mas alla de la variabilidad entre semillas.
- La model card no incluye informacion sobre cuantizacion, latencia ni requisitos de despliegue en produccion.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, y el pipeline no esta declarado; conviene verificar la integridad de los pesos antes de reutilizarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kasshaf/PneuSSLNet-Checkpoints
- Manuscrito de referencia: IBMED-D-26-00897 (identificador citado en la model card; no se proporciona URL directa)
- Conjunto de datos Kermany chest X-ray: no se proporciona enlace en la informacion disponible
- Cohorte RSNA Pneumonia Detection Challenge: no se proporciona enlace en la informacion disponible
