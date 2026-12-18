# DreamStarPaint/AetherSentry-V1-Omni

## Resumen

AetherSentry-V1-Omni es un modelo experimental publicado por el usuario DreamStarPaint en Hugging Face, presentado por su autor como un "modelo fisico de monitorizacion de anomalias de red en tiempo real" basado en una arquitectura propia denominada PMNN (Physical Matrix Neural Network) v0.1. El modelo se orienta a la deteccion y localizacion de intrusiones en red sobre datos tabulares de flujos (flows), entrenado con los conjuntos NSL-KDD y CIC-IDS2017. Su propuesta diferencial frente a aproximaciones clasicas de deteccion de anomalias es pasar de una puntuacion global por ventana a una localizacion por flow, con atribucion por dimension y agrupacion no supervisada de patrones de ataque.

La arquitectura descrita es un hibrido que combina codificacion en fase (representacion compleja z = a·e^iθ), un nucleo fisico con sincronizacion de Kuramoto, una red de resonancia-onda estacionaria, un campo de deriva y un termino termodinamico de entropia, integrado mediante solvers ODE (Heun/RK4). La salida se genera con un cabezal ELF de flow matching rectificado. El autor reporta resultados en tareas de localizacion por flow y clustering de modos de ataque, pero no hay informacion sobre parametros, contexto, idiomas ni pesos publicados.

La relevancia de este modelo es limitada en el ecosistema actual: el repositorio tiene 0 descargas, 0 likes y un tamano de 0.0 GB, lo que indica que no contiene pesos descargables en el momento de la consulta. Se trata, por tanto, de una publicacion de codigo y documentacion tecnica mas que de un modelo listo para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PMNN v0.1 (hibrido fisico): codificacion en fase, sincronizacion de Kuramoto, FNN resonante, campo de deriva, termodinamica-entropia, solver ODE Heun/RK4 y cabezal ELF de flow matching |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | no disponible (se mencionan ventanas de 64 flows, sin especificar tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a datos tabulares de red, no a texto) |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (se mencionan checkpoints .pt de PyTorch en la documentacion, pero el repo pesa 0.0 GB) |

## Arquitectura y entrenamiento

La arquitectura se describe en cuatro etapas encadenadas. La primera es una codificacion en fase que transforma la entrada x [B, T, D] en una representacion compleja z = a·e^iθ. La segunda es el nucleo fisico, que integra una ecuacion de estado unificada con cuatro terminos: un operador estructural M_κ(t), el gradiente de energia libre ∇_Z[-U + T·S], un campo de deriva v_φ y una fluctuacion η(t). Dentro de ese nucleo se distinguen cinco componentes: sincronizacion de fase (Kuramoto con matriz W), red de resonancia-onda estacionaria, campo de deriva V⁺ − λV⁻, termodinamica-entropia F = U − T·S, y discretizacion temporal con Heun o RK4. El autor senala una identidad matematica entre el gradiente de energia XY y el termino de acoplamiento de Kuramoto, de modo que ambos modulos comparten la misma energia libre.

La tercera etapa es un cabezal ELF de fusion con flow matching rectificado que aprende un campo de velocidad v_θ(x_t, t), y la cuarta es una etapa de anti-embedding con compuerta de modo g(t). El entrenamiento se realiza solo con muestras normales (no supervisado) sobre CIC-IDS2017, con 30 epocas y batch 48 como configuracion de referencia, en un entorno Python 3.12 con PyTorch 2.5.1 y una GPU RTX 3050 Laptop de 4 GB. La documentacion menciona un pipeline de etiquetado por flow reconstruido desde los CSV originales (build_flow_labels.py) y evaluaciones con validacion cruzada repetida por mitades y test t pareado para fijar los pesos de fusion.

## Capacidades

- Deteccion de anomalias de red a nivel de ventana y de flow individual, con puntuaciones separadas para cada flow dentro de una ventana de 64 flows.
- Localizacion espacial: identificacion de que flow concreto de la ventana es anomalo mediante residual de reconstruccion (r_flow), desincronizacion de fase (d_sync) y energia de campo (e_flow).
- Localizacion por caracteristica: atribucion por dimension (attrib [B, T, D]) con seleccion top-k de caracteristicas anomalas.
- Agrupacion no supervisada de patrones de ataque (mode_lock.py) mediante clustering de firmas residuales, con reporte de pureza, NMI y ARI.
- Evidencia fisica interpretable: valores de sincronizacion y energia que justifican la decision.
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni agentes.
- No se reporta soporte multilingue ni capacidad conversacional.

## Casos de uso

- Monitorizacion de red en entornos de investigacion: el modelo puede procesar ventanas de flujos capturados y emitir una puntuacion por flow, permitiendo a un analista priorizar que conexion concreta revisar en lugar de inspeccionar la ventana completa.
- Sistemas de deteccion de intrusiones (IDS) academicos: sirve como banco de pruebas para comparar tecnicas de localizacion por flow frente a clasificadores de ventana, dado que el autor publica scripts de evaluacion y comparativa entre generaciones.
- Analisis forense de trafico: la atribucion por dimension (top-k de caracteristicas) permite identificar que campos del flujo (por ejemplo, varianza de longitud de paquete o conteo de flags PSH) disparan la alerta, lo que ayuda a caracterizar el ataque.
- Clasificacion no supervisada de familias de ataque: el modulo de mode_lock agrupa flujos anomalos por firma residual sin necesidad de etiquetas, util para descubrir patrones nuevos en trafico no etiquetado.
- Investigacion en arquitecturas fisicas: el codigo de PMNN (sincronizacion de Kuramoto, energia libre, flow matching) puede reutilizarse como referencia para experimentos en modelos hibridos fisico-neuronales sobre datos tabulares.
- Docencia y formacion en seguridad: los scripts de diagnostico y las figuras de arquitectura permiten ilustrar el paso de deteccion binaria a localizacion explicable en un curso de ML aplicado a ciberseguridad.
- Prototipado en hardware modesto: el autor entrena en una RTX 3050 Laptop de 4 GB, lo que sugiere que el modelo es ligero y puede ejecutarse en equipos de consumo para pruebas de concepto.

## Benchmarks y rendimiento

Los datos reportados por el autor en la model card se refieren a tareas de localizacion y clustering, no a benchmarks estandar de LLM.

| Metrica | Valor reportado | Contexto |
|---|---|---|
| AUROC de r_flow (residual de reconstruccion) | 0.78 | Componente individual de localizacion por flow |
| Resultado del checkpoint de entrega (omni_cic_14ep.pt) | 0.8244 / 0.8239 / 0.5658 | Tres metricas reportadas en result_omni_cic.json, sin especificar cuales |
| Pureza de clustering de modos de ataque | 0.7237 | 11 clases de ataque, 127.072 flows |
| Pureza aleatoria de referencia | 0.4086 | Linea base (1.77x mejora) |
| NMI | 0.3161 | Clustering de modos |
| ARI | 0.1711 | Clustering de modos |
| Accuracy de sonda supervisada (cota superior) | 0.6694 | Referencia supervisada para comparar con la pureza no supervisada |
| Numero natural de clusters (silhouette) | k* = 2 | Escaneo de silhouette; el autor agrupa en 3 familias mecanisticas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, lo cual es coherente con la naturaleza no textual del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor entrena y evalua en una RTX 3050 Laptop con 4 GB de VRAM, lo que indica que el modelo cabe en GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para entrenamiento segun la documentacion; no se especifican requisitos para inferencia en produccion.
- Cabe en GPU de consumo: si, segun la evidencia del entorno de desarrollo (RTX 3050 Laptop 4 GB).
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI. El despliegue se realiza mediante scripts de PyTorch (train.py, smoke_test.py, mode_lock.py) y checkpoints .pt.
- Latencia y throughput: no disponibles.
- Nota: el repositorio de Hugging Face pesa 0.0 GB, por lo que los pesos no estan disponibles para descarga directa en el momento de la consulta.

## Comparativa con modelos similares

No se dispone de una comparativa con modelos de terceros en la informacion proporcionada. El autor incluye una comparativa interna entre cuatro generaciones de su propia familia:

| Modelo | Ruta | Salida | Capacidad |
|---|---|---|---|
| Flash | Seis componentes fisicos + capa externa doble | Una puntuacion de anomalia | Alarma |
| Pro | MoE embebido (tronco compartido + cuatro expertos) | Una puntuacion de anomalia | Alarma |
| Max | OFSS quintupla, fisica como tronco | Una puntuacion de anomalia | Alarma |
| Omni | PMNN v0.1 completo (tronco fisico + cabezal generativo ELF) | Puntuacion por flow + atribucion por dimension + evidencia fisica | Localizacion |

Frente a modelos de deteccion de intrusiones clasicos (Random Forest, XGBoost, autoencoders sobre CIC-IDS2017) no se ofrecen cifras comparativas en la documentacion disponible.

## Limitaciones y advertencias

- Repositorio vacio en cuanto a pesos: 0.0 GB y 0 descargas, por lo que no es posible reproducir los resultados sin acceso al codigo y checkpoints completos.
- Documentacion mayoritariamente en chino: la model card esta redactada en chino, lo que puede dificultar su uso a equipos no sinohablantes.
- Modelo altamente especializado: solo aplica a trafico de red tabular; no sirve para tareas de lenguaje, vision ni proposito general.
- Sin datos de parametros ni de contexto: no se puede estimar el coste real de despliegue ni la escalabilidad.
- Riesgo de sobreajuste a los datasets de entrenamiento (NSL-KDD y CIC-IDS2017): no se reportan evaluaciones en trafico real de produccion ni en conjuntos externos.
- Riesgo de alucinacion en el sentido de falsos positivos: la puntuacion de localizacion se basa en residuales de reconstruccion, y el autor reconoce que el componente de energia de campo invierte su direccion al controlar por r_flow, lo que exige pesos de fusion calibrados con validacion cruzada.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion, pero al no haber pesos publicados la aplicabilidad practica es nula en el estado actual.
- Ausencia de soporte multilingue y de interfaces estandar (API, servidor de inferencia): la integracion requeriria adaptar los scripts de PyTorch.
- El autor documenta fracasos y regresiones en su propio proceso (seccion de analisis de fallos), lo que sugiere que la configuracion de entrega es el resultado de ajustes empiricos y no de un diseno cerrado.

## Enlaces

- Hugging Face: https://huggingface.co/DreamStarPaint/AetherSentry-V1-Omni
- Dataset NSL-KDD (referenciado): https://huggingface.co/datasets/DreamStarPaint/NSL-KDD
- Dataset CIC-IDS2017 (referenciado): https://huggingface.co/datasets/DreamStarPaint/CIC-IDS2017
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo adicionales ni demos.
