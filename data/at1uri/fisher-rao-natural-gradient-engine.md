# At1uri/fisher-rao-natural-gradient-engine

## Resumen

El Fisher-Rao Natural Gradient Engine, publicado por At1uri (Ramprasad Atluri), es un motor de red neuronal probabilistica de caracter investigador que implementa descenso de gradiente natural de Amari con precondicionamiento K-FAC (Kronecker-Factored Approximate Curvature). No es un modelo de lenguaje: es una red MLP de regresion tabular que predice los parametros de una gaussiana heteroscedastica (media y log-desviacion tipica) y almacena, junto a los pesos, los factores de covarianza de Fisher de Kronecker exactos (`A_cov`, `G_cov`) dentro del propio fichero `model.safetensors`.

El problema que aborda es el mal condicionamiento numerico del descenso de gradiente estandar en el espacio euclideo: sobre entradas con una disparidad de escala de 25x entre caracteristicas, el gradiente plano converge mal, mientras que la metrica de informacion de Fisher-Rao adapta la direccion de actualizacion a la curvatura estadistica del manifold. La arquitectura es minima (4 -> 32 con tanh -> 2), con solo 2294 parametros totales, y su interes es fundamentalmente didactico y de investigacion sobre geometria de la informacion, no de produccion.

Su relevancia actual es acotada: se trata de un artefacto de investigacion con una unica descarga y ningun like en el momento de la consulta, sin pipeline declarado ni idiomas especificados, y con resultados de benchmark no verificados por terceros. Resulta util como referencia reproducible de K-FAC y de la metrica de Fisher-Rao para distribuciones gaussianas, y como ejemplo de empaquetado de factores de curvatura en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `KFACGaussianManifoldEngine`: MLP 4 -> 32 (tanh) -> 2 (mu, log_sigma) |
| Parametros totales | 2294 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; salida numerica) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, incluye `kfac.A*_cov` y `kfac.G*_cov`) |
| Optimizador | Gradiente natural con K-FAC, lambda = 0.05 |
| Entrada | Vector de 4 caracteristicas tabulares |
| Salida | Parametros gaussianos (mu, sigma) y distancia geodesica Fisher-Rao |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

La red es un perceptron multicapa de dos capas: una capa oculta de 32 unidades con activacion tanh y una capa de salida de 2 unidades que emite la media y el logaritmo de la desviacion tipica de una gaussiana, lo que permite modelar heteroscedasticidad (varianza dependiente de la entrada). El entrenamiento no usa descenso de gradiente estandar, sino gradiente natural de Amari, donde el gradiente se precondiciona por la inversa de la matriz de informacion de Fisher: la actualizacion efectiva por capa se calcula como `(G + lambda I)^-1 * gradW * (A + lambda I)^-1`, con los factores de Kronecker `A` (activaciones) y `G` (gradientes de salida) y una regularizacion de amortiguamiento lambda = 0.05.

La innovacion principal es el empaquetado de los factores de covarianza de Fisher de Kronecker exactos junto a los pesos en el mismo safetensors, de modo que el artefacto permite reproducir el precondicionamiento sin recalcular la curvatura. Para la familia predictiva gaussiana, la metrica de informacion de Fisher de salida coincide con la metrica del semiplano superior hiperbolico, con matriz diagonal `diag(1/sigma^2, 2/sigma^2)`, lo que habilita el calculo de distancias geodesicas Fisher-Rao entre distribuciones predichas. No se especifican en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO (no aplicables en este contexto de regresion).

## Capacidades

- Regresion tabular probabilistica: predice media y desviacion tipica de una gaussiana condicionada a un vector de 4 caracteristicas.
- Modelado de heteroscedasticidad: la varianza de salida depende de la entrada, no es constante.
- Precondicionamiento K-FAC: aplica curvatura de Fisher factorizada por capa para robustez ante entradas mal condicionadas.
- Calculo de distancia geodesica Fisher-Rao entre dos distribuciones gaussianas mediante el metodo `fisher_rao_distance`.
- Persistencia de factores de curvatura: los tensores `kfac.A*_cov` y `kfac.G*_cov` quedan almacenados y reutilizables.
- API Python minima: carga con `from_pretrained` y prediccion con `predict_distribution`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues; no es un modelo generativo de texto.

## Casos de uso

- Docencia de geometria de la informacion: sirve como ejemplo ejecutable de gradiente natural de Amari y de la metrica de Fisher-Rao, con un modelo lo bastante pequeno (2294 parametros) para inspeccionar a mano cada tensor de curvatura.
- Reproduccion de experimentos K-FAC: al incluir los factores `A_cov` y `G_cov` en el safetensors, permite comparar el precondicionamiento exacto frente a aproximaciones sin recalcular la curvatura.
- Referencia de robustez ante mal condicionamiento: util para validar tecnicas de escalado de caracteristicas comparando el resultado del gradiente natural contra el gradiente euclideo en entradas con disparidad de escala.
- Prototipado de regresion con incertidumbre: como base para tareas tabulares pequenas donde interese una estimacion de varianza por instancia antes de escalar a modelos mayores.
- Calculo de divergencias entre distribuciones: la distancia Fisher-Rao implementada puede emplearse en validacion de calibracion o en comparaciones entre predicciones probabilisticas.
- Pruebas de infraestructura de safetensors: por su tamano minimo, es un caso de prueba comodo para verificar cargas, serializacion y metadatos de factores de curvatura en pipelines de ML.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados por terceros):

| Metrica | Tarea / dataset | Valor | Verificado |
|---|---|---|---|
| Ill-Conditioned Test Mean RMSE | Heteroscedastic Probabilistic Manifold Regression / `At1uri/statistical-manifold-geodesic-benchmarks` | 0.0844 | No |
| KL Fisher 2nd-Order Taylor Ratio | misma tarea / mismo dataset | 0.999513 | No |
| K-FAC Kronecker Symmetry Error | misma tarea / mismo dataset | 0.0 | No |

La model card anade ademas una Gaussian NLL de -0.6614 sobre el conjunto de test con disparidad de escala de 25x. El ratio de Taylor de 0.999513 se situa practicamente en el limite teorico de 1.0, y el error de simetria de Kronecker es cero exacto. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB; el modelo completo ocupa 2294 parametros y el repositorio pesa 0.0 GB.
- GPU recomendadas: no requiere GPU; se ejecuta en CPU sin problema.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, e incluso en entornos sin acelerador) y en dispositivos de bajos recursos.
- Opciones de despliegue: Python con NumPy y la clase `FisherRaoManifoldEngine` del modulo `natural_grad_model`; no aplican vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; por el tamano, la inferencia es practicamente instantanea en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| At1uri/fisher-rao-natural-gradient-engine | 2294 | no aplica | MLP gaussiano con K-FAC y gradiente natural | MIT | Hugging Face |
| Implementaciones de referencia K-FAC (p. ej. las de frameworks de investigacion) | variable | no aplica | Precondicionamiento K-FAC generico | variable | Repositorios de codigo |
| Modelos de regresion tabular con incertidumbre (p. ej. NGBoost, Gaussian Processes) | variable | no aplica | Regresion probabilistica | variable | Librerias de codigo abierto |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada; la comparacion se limita a enfoque, licencia y disponibilidad.

## Limitaciones y advertencias

- Resultados de benchmark declarados por el autor y marcados como no verificados; no hay validacion independiente.
- Modelo de investigacion con una unica descarga y ningun like en el momento de la consulta; sin mantenimiento ni comunidad demostrados.
- Entrada fija de 4 caracteristicas y salida gaussiana univariante: no generaliza a otras dimensionalidades ni a familias distribucionales distintas sin reentrenar.
- Sin pipeline declarado, sin idiomas especificados y sin datos de entrenamiento publicados; imposible auditar el dataset.
- No es un modelo de lenguaje ni generativo de texto: no debe emplearse para tareas de NLP, codigo o conversacion.
- Riesgo de sobreajuste y de extrapolacion pobre fuera del dominio del dataset sintetico `statistical-manifold-geodesic-benchmarks`.
- La licencia MIT permite uso comercial, pero la ausencia de garantias y de validacion externa desaconseja su uso en produccion sin evaluacion propia.
- El rendimiento depende de que la entrada respete la escala esperada (disparidad de 25x en el benchmark); no se documentan protocolos de normalizacion.

## Enlaces

- Hugging Face: https://huggingface.co/At1uri/fisher-rao-natural-gradient-engine
- Dataset de benchmarks: https://huggingface.co/datasets/At1uri/statistical-manifold-geodesic-benchmarks
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
