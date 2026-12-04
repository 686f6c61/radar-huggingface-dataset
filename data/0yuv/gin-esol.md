# 0yuv/gin-esol

## Resumen

gin-esol es una red neuronal de grafos de tipo GIN (Graph Isomorphism Network) disenada para predecir la solubilidad acuosa de moleculas pequenas, expresada como log10 de la solubilidad molar (log mol/L), a partir unicamente de su estructura molecular. Lo desarrolla el usuario 0yuv y se distribuye con licencia MIT. El modelo se entrena y evalua sobre el conjunto de datos ESOL (Delaney), compuesto por 1.128 moleculas pequenas con solubilidad acuosa medida experimentalmente.

No es un modelo de lenguaje ni un transformer: es un modelo de regresion sobre grafos moleculares. Su relevancia es metodologica, ya que el autor documenta de forma rigurosa el pipeline (semillas fijas, entorno con versiones fijadas, reproduccion con un solo comando) y una comparacion controlada frente a una linea base de huellas de Morgan con RandomForest. Sobre un test de 113 moleculas con particion por esqueleto de Bemis-Murcko, el GIN alcanza un RMSE de 0,909 ± 0,069 frente a 1,603 ± 0,082 de la linea base.

El propio autor lo califica explicitamente como una demostracion de investigacion y advierte de que no debe usarse para descubrimiento de farmacos, dosificacion ni decisiones de seguridad. Se trata, por tanto, de una pieza de referencia reproducible mas que de una herramienta lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph Isomorphism Network (GIN) con 5 capas de paso de mensajes |
| Parametros totales | no disponible (no se indica el recuento; con 64 unidades ocultas es del orden de decenas de miles) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo sobre grafos; entrada = grafo molecular) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible (libreria pytorch; pesos probablemente en .pt/.pth, no confirmado en la model card) |

## Arquitectura y entrenamiento

La arquitectura es una GIN con 5 capas de paso de mensajes, 64 unidades ocultas por capa, agregacion por suma (sum pooling) y una cabeza MLP de 2 capas. La representacion de cada atomo se construye con unas 28 dimensiones de caracteristicas: elemento, grado, carga formal, hibridacion, pertenencia a anillo y aromaticidad. El modelo produce una unica salida escalar: el log10 de la solubilidad molar.

El entrenamiento usa el optimizador Adam con tasa de aprendizaje 1e-3, tamano de lote 64 y parada temprana. Los datos provienen de ESOL (Delaney), 1.128 moleculas pequenas; el CSV crudo no se redistribuye y el codigo de entrenamiento lo descarga registrando un checksum sha256. La particion se hace por esqueleto de Bemis-Murcko, de modo que los esqueletos del test nunca aparecen en entrenamiento. No se menciona uso de RLHF ni DPO (no aplica a este tipo de modelo). Como control de fuga de datos, el autor aplica una prueba de aleatorizacion de etiquetas (y-randomization) que arroja un RMSE de test de 2,18, muy superior al 0,91 real, lo que respalda la ausencia de fuga en el pipeline.

## Capacidades

- Prediccion de solubilidad acuosa (log mol/L) de moleculas pequenas a partir de su estructura.
- Procesamiento de moleculas representadas como grafos atomicos con caracteristicas quimicas basicas.
- Regresion de una unica propiedad fisicoquimica; no soporta multiples tareas.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo de razonamiento (thinking), vision ni audio.

## Casos de uso

- Filtrado temprano en cribado virtual: estimar la solubilidad de candidatos antes de sintetizarlos, usando el modelo como heuristica rapida dentro de una bateria de filtros de propiedades ADME.
- Docencia y demostracion de GNN: servir como ejemplo reproducible de pipeline completo (particion por esqueleto, control de fuga, comparacion con linea base) en cursos de quimica computacional o machine learning.
- Reproduccion de resultados: validar implementaciones propias de GIN frente a una referencia con semillas fijas y entorno anclado.
- Linea base para experimentos: punto de partida para comparar arquitecturas alternativas (MPNN, GAT, transformers de grafos) sobre el mismo conjunto ESOL.
- Analisis de sensibilidad a la particion: estudiar como varia el rendimiento entre semillas (desviacion de ±0,069 en RMSE) para entender la variabilidad del dataset.
- Pruebas de infraestructura de ML: usar el modelo como caso de prueba ligero para verificar pipelines de entrenamiento, versionado de entornos y checksums de datos.

## Benchmarks y rendimiento

Particion por esqueleto de Bemis-Murcko, test de 113 moleculas, cinco semillas (media ± desviacion tipica):

| Modelo | RMSE test | MAE test | R² test |
|---|---|---|---|
| Huella de Morgan + RandomForest | 1,603 ± 0,082 | 1,240 ± 0,048 | 0,395 |
| GIN (este modelo) | 0,909 ± 0,069 | 0,700 ± 0,045 | 0,806 ± 0,031 |
| Control de aleatorizacion (etiquetas barajadas) | 2,18 | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: minima; con 64 unidades ocultas y moleculas pequenas, la inferencia cabe en CPU y en cualquier GPU con unos pocos cientos de MB.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU consumer (por ejemplo GTX/RTX de gama baja) es suficiente. Para entrenamiento, una GPU modesta acelera el proceso.
- Cabe en GPU consumer: si, practicamente en cualquiera.
- Opciones de despliegue: inferencia directa con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | RMSE test (ESOL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gin-esol | GIN | Grafo atomico | 0,909 ± 0,069 | MIT | Hugging Face |
| Huella de Morgan + RandomForest | ML clasico | Huella molecular | 1,603 ± 0,082 | no aplica | linea base del propio autor |
| Otras GNN para ESOL | GNN | Grafo | no disponible | no disponible | no disponible |

La unica comparacion documentada es frente a la linea base del propio autor. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Conjunto de test muy pequeno (113 moleculas) y de un unico ensayo; la dispersion entre semillas forma parte de la propia afirmacion de resultados.
- Entrenado y evaluado solo sobre ESOL; no dice nada sobre otras propiedades ni sobre moleculas de mayor tamano.
- No validado para ningun uso quimico real; el autor lo declara explicitamente no apto para descubrimiento de farmacos, dosificacion ni seguridad.
- Sesgos conocidos: no documentados; al limitarse a ESOL, hereda los sesgos de cobertura quimica de ese conjunto.
- Riesgo de extrapolacion: al particionar por esqueleto, el rendimiento fuera de la distribucion de ESOL es incierto.
- Licencia MIT permite uso comercial, pero el dataset ESOL upstream debe verificarse antes de su redistribucion (el autor no incluye el CSV crudo).
- No es un modelo de lenguaje: no admite prompts en lenguaje natural ni conversacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0yuv/gin-esol
- Repositorio de entrenamiento y resultados: https://github.com/0yuv/solubility-gnn
- Referencia del metodo GIN (Xu et al., 2019): no disponible como enlace directo en la informacion proporcionada
- Referencia de esqueletos de Bemis-Murcko (1996): no disponible como enlace directo en la informacion proporcionada
- Referencia de huellas de Morgan (Rogers y Hahn, 2010): no disponible como enlace directo en la informacion proporcionada
- Dataset ESOL (Delaney), distribuido con MoleculeNet/DeepChem: no disponible como enlace directo en la informacion proporcionada
