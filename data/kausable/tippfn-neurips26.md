# kausable/tippfn-neurips26

## Resumen

TipPFN es un transformer con condicionamiento en contexto (prior-fitted network) disenado para estimar la proximidad de un sistema dinamico a una transicion critica o punto de inflexion (tipping point) a partir de una serie temporal corta observada. Lo desarrolla el autor kausable y corresponde a los pesos del articulo *In-context learning to predict critical transitions in dynamical systems*, presentado en NeurIPS 2026 (arXiv 2605.12308). El modelo no predice valores futuros de la serie, sino que emite una distribucion de cuantiles sobre la distancia relativa al punto critico (RDTC) en cada paso temporal.

La arquitectura es un transformer de 8 capas con `d_model` 1280, 8 cabezas de atencion, hasta 20 caracteristicas de entrada, 16 acciones y ventanas de 512 pasos temporales, con 210.663.779 parametros en fp32. La salida son 99 cuantiles de la RDTC por paso, lo que permite construir intervalos de incertidumbre sobre la proximidad al bifurcacion. El modelo es relevante porque aplica el paradigma de prior-fitted networks (estilo TabPFN) a un problema de alerta temprana en sistemas dinamicos, con aprendizaje en contexto a partir de episodios previos del mismo sistema.

El entrenamiento se realizo exclusivamente sobre sistemas dinamicos estocasticos simulados con bifurcaciones fold, Hopf y transcritical, sin datos reales. La licencia es Apache 2.0 y el repositorio pesa 0,8 GB. Su uso previsto es la investigacion en alerta temprana de transiciones criticas, no decisiones operativas ni de seguridad sin validacion independiente en el dominio objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (prior-fitted network, condicionamiento en contexto) |
| Parametros totales | 210.663.779 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 pasos temporales por ventana; hasta 20 caracteristicas; K = 4 episodios de contexto en entrenamiento |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32); config.json; reference_logits.npz; SHA256SUMS |

## Arquitectura y entrenamiento

TipPFN es un transformer con `d_model` 1280, 8 capas, 8 cabezas de atencion y MLP ratio 4. Acepta hasta 20 caracteristicas de entrada, 16 acciones y ventanas de 512 pasos temporales. La salida es una distribucion de 99 cuantiles (niveles `linspace(0, 1, 101)[1:-1]`) de la distancia relativa al punto critico (RDTC) en cada paso. La RDTC decrece hacia 0 conforme el sistema se aproxima a la bifurcacion y se vuelve negativa tras cruzarla. El preprocesado incluye escalado asinh de caracteristicas y escalado tanh del objetivo RDTC; el autor advierte que debe usarse `tippfn.preprocess` en lugar de reimplementarlo, ya que el orden de columnas y las constantes de preprocesado forman parte del formato de entrada.

El entrenamiento se realizo sobre 274.488 muestras simuladas de sistemas dinamicos estocasticos con bifurcaciones fold, Hopf y transcritical, organizadas en 167 shards, con K = 4 episodios de 256 pasos por muestra y 8 vistas de entrenamiento por muestra. En cada muestra, las 14 variables auxiliares se generan a partir de los estados `x` e `y`, el parametro de forzamiento lambda y el objetivo RDTC, con probabilidad 0,8 de conexion por variable, de modo que las entradas contienen una lectura ruidosa y filtrada del nivel de forzamiento. La receta usa 22.000 pasos (parada temprana de un schedule de 200.000), warmup lineal de 2.000 pasos, optimizador Muon (momentum Nesterov 0,95, 5 pasos Newton-Schulz) para parametros matriciales y AdamW (beta (0,9, 0,999), epsilon 1e-7) para el resto, lr pico 0,01, weight decay 0,01, batch global de 168 vistas por paso, bf16, gradient clipping a 1,0 y semilla 0. La perdida combina quantile loss sobre RDTC (peso 1,0) y perdida de senal auxiliar (peso 0,2).

## Capacidades

- Estimacion de la proximidad a una transicion critica (RDTC) en cada paso temporal, con 99 cuantiles que permiten intervalos de incertidumbre.
- Aprendizaje en contexto: acepta 0, 1 o 2 episodios de contexto del mismo sistema para mejorar la separacion entre episodios que se aproximan a una transicion y los que no.
- Procesamiento de series multivariantes de hasta 20 caracteristicas y ventanas de hasta 512 pasos.
- Manejo de sistemas con bifurcaciones fold, Hopf y transcritical (tanto inducidas por bifurcacion como por tasa de cambio).
- Capacidad de sim-to-real parcial: se evalua en conjuntos reales y semi-reales (AMOC, Daphnia, iEEG, combustor termoacustico).
- No es un modelo de lenguaje: no soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking ni de vision o audio.

## Casos de uso

- Investigacion en alerta temprana de puntos de inflexion climaticos: puntuar series de modelos reducidos de AMOC u otros sistemas con bifurcaciones para estimar la proximidad a un cambio de regimen, usando episodios de contexto del mismo modelo climatico.
- Analisis de extinciones en dinamica de poblaciones: aplicar el modelo a series de Daphnia o sistemas depredador-presa para detectar aproximaciones a colapso, con contexto de episodios historicos del mismo sistema.
- Estudios de estabilidad en combustores termoacusticos: usar la salida de cuantiles para caracterizar la cercania a transiciones de llama, siempre como herramienta de investigacion y no de control operativo.
- Investigacion en senales de aviso preictal: el modelo se ha evaluado en iEEG intracraneal (SWEC-iEEG) como caso sim-to-real; su rendimiento es cercano al azar, por lo que solo es adecuado como linea base de investigacion.
- Generacion de caracteristicas para modelos posteriores: las 99 cuantiles de RDTC por paso pueden servir como entrada a clasificadores o detectores de cambio en pipelines de analisis de series.
- Reproduccion y extension de resultados academicos: el repositorio incluye `reference_logits.npz` y pruebas de paridad para verificar la implementacion frente a los pesos publicados.
- Evaluacion comparativa de metodos de alerta temprana: sirve como baseline prior-fitted en estudios que comparen indicadores clasicos de critical slowing down con redes neuronales.

## Benchmarks y rendimiento

AUROC medio balanceado por clase para separar episodios que se aproximan a una transicion critica de los que no, con 0, 1 o 2 episodios de contexto (Tabla 1 del articulo, columnas TipPFN). Las filas sinteticas usan las primeras 128 muestras de cada conjunto de evaluacion, solo ventanas completas.

| Dataset | 0 contexto | 1 contexto | 2 contextos |
|---|---|---|---|
| B-Fold | 0,876 | 0,929 | 0,955 |
| B-Hopf | 0,861 | 0,935 | 0,952 |
| B-Trans. | 0,864 | 0,925 | 0,950 |
| B-Harv. | 0,846 | 0,958 | 0,974 |
| B-RM TC | 0,815 | 0,951 | 0,963 |
| B-RM Hopf | 0,769 | 0,829 | 0,904 |
| B-SEIRx | 0,582 | 0,822 | 0,905 |
| B-AMOC | 0,853 | 0,898 | 0,940 |
| R-Bautin | 0,308 | 0,543 | 0,700 |
| R-SN | 0,644 | 0,802 | 0,892 |
| R-Compost | 0,767 | 0,623 | 0,665 |
| R-AMOC | 0,257 | 0,782 | 0,913 |
| SWEC-iEEG | 0,444 | 0,512 | 0,506 |
| TAC | 0,532 | 0,508 | 0,517 |
| DaphniaExt | 0,500 | 0,717 | 0,832 |

Las filas B- corresponden a transiciones inducidas por bifurcacion y las R- a transiciones inducidas por tasa; B-Fold, B-Hopf y B-Trans. son sistemas normal-form genericos y el resto son modelos reducidos semi-reales. SWEC-iEEG, TAC y DaphniaExt son conjuntos reales o sim-to-real. Las columnas de baselines y los comandos de reproduccion estan en `docs/reproduction.md` del repositorio de codigo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,85 GB solo para pesos (210,7 M de parametros), mas activaciones y buffers de atencion; en la practica, menos de 2 GB para lotes pequenos.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o mas de VRAM (por ejemplo RTX 3050, RTX 4060, RTX 4090) puede ejecutar el modelo en fp32.
- GPU recomendadas para investigacion con lotes grandes: A100, H100 o RTX 4090; no se requieren aceleradores de gama alta.
- Despliegue: al ser un modelo PyTorch con pesos safetensors, se puede cargar con `tippfn.from_pretrained`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TipPFN | 210,7 M | 512 pasos, hasta 20 caracteristicas | Prediccion de proximidad a transiciones criticas en series temporales | Apache 2.0 | Hugging Face y GitHub |
| TabPFN (referencia en la model card) | no disponible | no disponible | Clasificacion tabular con aprendizaje en contexto | no disponible | no disponible |
| Baselines de indicadores de critical slowing down (mencionados en el articulo) | no aplica | no aplica | Alerta temprana clasica | no aplica | Implementados en el repositorio |

La model card menciona explicitamente a TabPFN con 16 caracteristicas como comparador en los conjuntos sinteticos, pero no se proporcionan sus cifras en la informacion disponible. No se dispone de otros modelos comparables de la misma categoria en los datos facilitados.

## Limitaciones y advertencias

- Entrenado solo con sistemas simulados con bifurcaciones fold, Hopf y transcritical; la transferencia a otros mecanismos de transicion no esta garantizada.
- Sin contexto, las transiciones inducidas por tasa se separan mal: R-Bautin (0,308) y R-AMOC (0,257) quedan por debajo del azar con 0 contextos. El rendimiento depende fuertemente de disponer de episodios de contexto relevantes.
- En SWEC-iEEG y TAC el modelo esta cerca del azar en todas las configuraciones de contexto (AUROC entre 0,444 y 0,532).
- En los conjuntos sinteticos de evaluacion, las variables auxiliares estan impulsadas por el forzamiento y la RDTC ademas de por las variables de estado, por lo que TipPFN (y TabPFN con 16 caracteristicas) leen informacion sobre el nivel de forzamiento que los metodos univariantes no tienen; esto puede inflar la comparacion frente a baselines.
- No validado para decisiones operativas ni de seguridad critica (por ejemplo, alerta de crisis epilepticas, gestion climatica o de ecosistemas) sin validacion independiente en el dominio objetivo.
- No es un modelo de lenguaje: no procesa texto ni idiomas, y no soporta tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero la salida de cuantiles puede ser poco fiable fuera de la distribucion de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el autor restringe el uso previsto a investigacion y advierte contra decisiones de seguridad sin validacion.
- El conjunto SWEC-iEEG no se redistribuye; debe reconstruirse con `scripts/swec_preprocess.py` a partir de las grabaciones originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kausable/tippfn-neurips26
- Articulo (arXiv): https://arxiv.org/abs/2605.12308
- Codigo, preprocesado y evaluacion: https://github.com/kausable/tippfn-neurips26
- Dataset de entrenamiento: https://huggingface.co/datasets/kausable/tippfn-neurips26-train
- Dataset de evaluacion: https://huggingface.co/datasets/kausable/tippfn-neurips26-eval
