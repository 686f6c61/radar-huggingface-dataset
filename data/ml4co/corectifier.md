# ML4CO/CORectifier

## Resumen

CORectifier es un conjunto de checkpoints de enrutamiento (routing) preentrenados para resolver problemas de optimizacion combinatoria mediante tecnicas de aprendizaje por refuerzo, desarrollado por el equipo ML4CO (Laboratorio Thinklab, Universidad Jiao Tong de Shanghai). Acompana al articulo "CORectifier: Hierarchically Rectifying Policy Rollouts for Reinforcement Learning in Combinatorial Solvers", presentado en NeurIPS 2026, y proporciona politicas entrenadas para tres problemas clasicos: TSP (Problema del Viajante de Comercio), CVRP (Problema de Encaminamiento de Vehiculos con Capacidades) y ATSP (TSP Asimetrico).

No se trata de un modelo de lenguaje generativo, sino de pesos de redes neuronales para politicas de resolucion de solvers combinatorios. El repositorio Ocstiene 0,2 GB de checkpoints en formato PyTorch (.pt) para distintas escalas de instancias sinteticas (de 50 hasta 500 nodos), lo que permite evaluar y reproducir los resultados experimentales del articulo sobre el banco ML4CO-Bench-101-SL.

Su relevancia radica en que ofrece una implementacion de referencia reproducible para metodos de RL aplicados a problemas combinatorios, con pesos listos para cargar en PyTorch (weights_only=True) y evaluar directamente sobre datasets publicos. La licencia Apache 2.0 facilita su uso tanto academico como comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal para RL en solvers combinatorios (detalles arquitectonicos no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo no textual) |
| Tipos de cuantizacion | No disponible (checkpoints en precision PyTorch por defecto, no se especifica) |
| Idiomas soportados | No disponibles (el modelo no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch state dictionary (.pt, tensores y nombres de parametros) |

## Arquitectura y entrenamiento

Segun la model card, se trata de checkpoints de enrutamiento preentrenados para politicas de RL. El metodo CORectifier introduce una "rectificacion jerarquica de rollouts de politica" (Hierarchically Rectifying Policy Rollouts), una tecnica de estabilizacion del entrenamiento por refuerzo en entornos combinatorios. La informacion disponible no detalla el numero de parametros, el backbone neuronal, el numero de tokens ni la composicion del dataset de entrenamiento.

Los checkpoints estan organizados por tarea y tamano de instancia: TSP (50, 100, 500 nodos), CVRP (50, 100, 200 y 500 nodos) y ATSP (50, 100, 200 y 500 nodos). El modelo se evalua sobre el split de test de ML4CO-Bench-101-SL; en CVRP se incluye ademas el fichero `cvrp100_cvrplib.pt` para evaluacion sobre instancias de CVRPLIB.

## Capacidades

- Resolucion de TSP (Problema del Viajante de Comercio) en instancias de 50, 100 y 500 nodos.
- Resolucion de CVRP (encaminamiento de vehiculos con capacidades) para 50, 100, 200 y 500 nodos.
- Resolucion de ATSP (TSP asimetrico) para 50, 100, 200 y 500 nodos.
- Politicas entrenadas mediante RL para solvers combinatorios con rectificacion jerarquica de rollouts.
- Carga directa de pesos en PyTorch mediante `load_state_dict` (strict=True).
- Evaluacion estandarizada sobre ML4CO-Bench-101-SL y CVRPLIB.
- No dispone de capacidades de generacion de texto, razonamiento linguistico, vision ni tool calling.

## Casos de uso

- Investigacion en learning for combinatorial optimization: permite reproducir los experimentos de las tablas 1, 3 y 6 del articulo de NeurIPS 2026 y servir como baseline para nuevos metodos de RL.
- Evaluacion comparativa de solvers neuronales: los checkpoints de TSP/CVRP/ATSP a distintas escalas permiten medir escalabilidad de la politica frente a solvers heuristicos o exactos.
- Desarrollo de nuevas tecnicas de rectificacion de rollouts: el codigo y los pesos permiten modificar la capa de enrutamiento o el entrenamiento y comparar directamente sobre los mismos tamaños de instancia.
- Benchmark sobre instancias reales de CVRP: el fichero `cvrp100_cvrplib.pt` habilita evaluacion sobre CVRPLIB, un estandar en logistica y transporte.
- Punto de partida para fine-tuning en problemas combinatorios concretos: los pesos preentrenados reducen el coste de entrenar politicas desde cero para variantes de routing en logistica.
- Reproducibilidad de articulos cientificos: la descarga via `snapshot_download` con patrones de ficheros y el estado PyTorch simple facilitan la integracion en pipelines de investigacion.
- Integracion en pipelines de formacion: puede usarse como referencia docente para ilustrar RL aplicado a solvers y el flujo de evaluación sobre ML4CO-Bench-101-SL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las tablas 1, 3 y 6 del articulo de NeurIPS 2026 (OpenReview) para los resultados de evaluacion, pero dichos valores no estan incluidos en el material proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio completo ocupa 0,2 GB en disco, por lo que los checkpoints individuales son ligeros y probablemente caben en GPU consumer, aunque no se especifica la arquitectura ni el consumo real.
- GPU recomendadas: no disponibles. Por el tamaño del repositorio, es previsible que cualquier GPU con al menos 4 GB de VRAM pueda ejecutar la inferencia, pero no hay confirmacion en la model card.
- Cabe en GPU consumer: alta probabilidad segun el tamano de los ficheros (0,2 GB totales), sin dato oficial.
- Opciones de despliegue: carga directa en PyTorch (`torch.load(..., weights_only=True)` y `load_state_dict`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Dependencias: Python, PyTorch, huggingface_hub y el repositorio de codigo en GitHub (Thinklab-SJTU/CORectifier).

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria (politicas de RL para TSP/CVRP/ATSP). El campo se limita a senalar que la evaluacion se realiza sobre ML4CO-Bench-101-SL y CVRPLIB, sin lista de competidores.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene capacidades generativas, multilingues ni de agente; su uso esta restringido a problemas de optimizacion combinatoria concretos.
- Las escalas de instancia estan fijas (50 a 500 nodos segun tarea); el comportamiento fuera de esos rangos no esta documentado.
- Solo cubre tres problemas (TSP, CVRP, ATSP); no hay checkpoints para otras variantes combinatorias.
- No se especifican arquitectura, parametros ni calidad de resultados; la unica evaluacion recomendada es sobre ML4CO-Bench-101-SL y CVRPLIB.
- La carga con `strict=True` exige que la instancia del modelo coincida exactamente con la definicion del repositorio de codigo; cualquier cambio en la arquitectura provocara errores de carga.
- No se han documentado sesgos ni riesgos de alucinacion en el sentido habitual, pero los resultados dependen fuertemente de la distribucion de instancias de entrenamiento (sinteticas) y pueden degradarse en distribuciones reales no representadas.
- Licencia Apache 2.0: permite uso comercial y modificacion, con obligacion de mantener atribucion y avisos de licencia; no se han documentado restricciones adicionales.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: proyecto muy reciente (creado el 30/12/2026), sin comunidad consolidada ni documentacion ampliada.
- No hay datos de latencia, throughput ni requisitos de hardware verificados en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ML4CO/CORectifier
- Articulo (OpenReview, NeurIPS 2026): https://openreview.net/forum?id=bpt10w03zk
- Repositorio de codigo: https://github.com/Thinklab-SJTU/CORectifier
- Dataset de evaluacion: https://huggingface.co/datasets/ML4CO/ML4CO-Bench-101-SL/tree/main/test_dataset
- Subdirectorio TSP: https://huggingface.co/ML4CO/CORectifier/tree/main/tsp
- Subdirectorio CVRP: https://huggingface.co/ML4CO/CORectifier/tree/main/cvrp
- Subdirectorio ATSP: https://huggingface.co/ML4CO/CORectifier/tree/main/atsp
