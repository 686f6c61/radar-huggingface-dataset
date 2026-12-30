# kurbanintelligencelab/MatTune

## Resumen

MatTune es un modelo de lenguaje compacto de 5,2 millones de parametros especializado en diseno inverso de materiales, desarrollado por Kurban Intelligence Lab. Recibe una densidad objetivo en g/cm³ y genera propuestas de composicion quimica y parametros de celda unidad de forma autorregresiva, guiando la seleccion de atomos con el presupuesto de masa restante y el equilibrio de cargas.

El modelo esta pensado para la generacion y el filtrado de candidatos cristalinos en flujos de descubrimiento de materiales. Su tamano reducido (checkpoints de 20,83 MB cada uno) permite inferencia en CPU sin GPU, lo que lo hace accesible para experimentacion rapida. Se publica bajo licencia MIT junto con tres checkpoints entrenados de forma independiente.

La relevancia actual radica en que combina un modelo neuronal de generacion con restricciones fisicas explicitas (equilibrio de cargas, orden de electronegatividad y volumen por atomo) y una correccion acotada de conteos de atomos, un enfoque que reduce el numero de candidatos invalidos sin renunciar a la generacion libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje autorregresivo con enmascaramiento de gramatica (transformer) |
| Parametros totales | 5,2 millones (5,2M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio cientifico / materiales) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt); checkpoints model-0.pt, model-1.pt, model-2.pt, mas guidance.json y config.json |

## Arquitectura y entrenamiento

MatTune es una red autorregresiva de 5,2M de parametros entrenada con enmascaramiento de gramatica (grammar-masked autoregressive training) para generar secuencias validas de composicion y parametros de celda. Cada corrida de entrenamiento uso 6.000 pasos de este entrenamiento autorregresivo enmascarado, seguidos de 800 pasos con ponderacion quimica y features de conteo aprendidas. Se entrenaron tres redes de forma independiente sobre el split de entrenamiento de MP-20 (training seed 0, 1 y 2).

La innovacion tecnica clave es la guia (guidance) ajustada sobre los datos de entrenamiento: durante la generacion se emplea el presupuesto de masa restante y el equilibrio de cargas para guiar la eleccion de atomos. Adicionalmente, el codigo de inferencia aplica cambios acotados a los conteos enteros de atomos (correccion de conteos) y filtra los candidatos con cribados quimicos. No se menciona el uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion autorregresiva de propuestas de composicion y parametros de celda unidad.
- Control de densidad: recibe una densidad objetivo en g/cm³ y genera candidatos ajustados a ella.
- Guia fisica durante la generacion basada en presupuesto de masa y equilibrio de cargas.
- Correccion acotada de conteos enteros de atomos en la inferencia.
- Cribado de candidatos: tolerancia de densidad de +/-10%, equilibrio de cargas, orden de electronegatividad y cribado de volumen por atomo.
- Inferencia en CPU sin GPU y sin el dataset MP-20.
- Muestreo controlado mediante semilla (--seed) y numero de intentos (--attempts).
- Salida en JSON con intentos crudos y candidatos tras correccion de conteos.
- No se documentan capacidades de vision, audio, tool calling ni agentes.

## Casos de uso

- Diseno inverso por densidad en cribado de materiales: dado un objetivo de densidad (por ejemplo, 3 g/cm³), el modelo genera composiciones y celdas candidatas y aplica cribados quimicos para descartar las que no cumplen equilibrio de cargas y orden de electronegatividad.
- Generacion masiva de candidatos en pipelines de descubrimiento: con 64 intentos por densidad objetivo, se generan decenas de formulas cribadas (37,46 de media por intento en la evaluacion), lo que permite alimentar etapas posteriores de construccion y relajacion de estructura.
- Experimentacion rapida sin GPU: la inferencia en CPU con checkpoint de 20,83 MB permite probar hipotesis de densidad y composicion en entornos sin acelerador, con coste de recurso minimo.
- Comparativa y reproducibilidad metodologica: los tres checkpoints con semillas independientes y las semillas de muestreo fijas permiten estudiar la variabilidad del modelo y reproducir resultados de referencia.
- Ensenanza y prototipado de modelos de lenguaje aplicados a ciencia: el modelo sirve como ejemplo compacto de generacion restringida por gramatica con guia fisica, util para laboratorios docentes.
- Filtrado de candidatos previo a DFT: los candidatos que superan los cribados de densidad, carga, electronegatividad y volumen por atomo pueden seleccionarse como entrada para calculos de relajacion de estructura y evaluacion de estabilidad.

## Benchmarks y rendimiento

Los unicos datos de evaluacion en la informacion disponible son del propio autor, sobre formulas cribadas (tolerancia de +/-10% de densidad, equilibrio de cargas, orden de electronegatividad y cribado de volumen por atomo):

| Metrica | Valor |
|---|---|
| Formulas distintas cribadas por 64 intentos (media, 10 densidades objetivo) | 37,46 |
| Formulas distintas cribadas con correccion de conteos emparejada | 42,53 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es de 5,2M de parametros y los checkpoints pesan 20,83 MB, por lo que la inferencia esta disenada para ejecutarse en CPU (`--device cpu`).
- GPU recomendadas: no disponible; no se requiere GPU en el quickstart documentado.
- Caben en consumer GPU: si, dado el tamano del modelo (20,83 MB por checkpoint), aunque no se documentan pruebas en GPU.
- Opciones de despliegue: codigo de inferencia propio del repositorio (CLI `mattune generate`), distribuido con `uv` y PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la evaluacion reporta 37,46 a 42,53 formulas cribadas por 64 intentos sin desglose de tiempo.

## Comparativa con modelos similares

No se identifican modelos comparables en la informacion proporcionada; la model card no incluye referencias a modelos alternativos ni datos de comparativa externa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MatTune | 5,2M | no disponible | 37,46-42,53 formulas cribadas por 64 intentos | MIT | Hugging Face, GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los cribados quimicos y la densidad objetivo no establecen estabilidad ni sintetizabilidad: el modelo produce propuestas que requieren construccion y relajacion de estructura por metodos posteriores (por ejemplo, DFT).
- Puede producir candidatos invalidos; parte del sesgo se mitiga con el enmascaramiento de gramatica y la correccion de conteos, pero no se garantiza validez.
- La guia de densidad y quimica esta ajustada sobre datos de entrenamiento de MP-20, lo que puede introducir sesgos hacia la distribucion de ese dataset.
- Riesgo de alucinacion en el sentido de proponer composiciones plausibles pero no fisicamente estables; no se reporta tasa de exito final de relajacion.
- Contexto, idiomas y tipos de cuantizacion no estan documentados; cualquier despliegue en produccion requiere validacion propia.
- No se mencionan restrictiones de licencia adicionales: el autor indica MIT para pesos y guia.

## Enlaces

- Hugging Face: https://huggingface.co/kurbanintelligencelab/MatTune
- Paper: https://arxiv.org/abs/2612.25489
- Codigo y resultados: https://github.com/KurbanIntelligenceLab/MatTune
- Documentacion de validacion: docs/validation.md en el repositorio
- Documentacion del modelo: docs/model.md en el repositorio
- Resultados de comparativa externa: results/external_comparison/comparison.json en el repositorio
