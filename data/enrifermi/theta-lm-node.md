# EnriFermi/theta-lm-node

## Resumen

Theta-lm-node es un paquete de entrenamiento autocontenido distribuido por el usuario EnriFermi en Hugging Face (13,2 GB de repositorio). No se trata de un modelo de lenguaje convencional listo para inferencia, sino de un archivo ejecutable que incluye codigo, un entorno Python 3.12 autonomo con PyTorch 2.11 y CUDA 12.6, los pesos de un modelo base denominado Theta-200M, un corpus de texto FineWeb con vocabulario de 2048 tokens y el codigo de una tarea llamada LONG_NANO. El objetivo del paquete es entrenar un "denoiser" (modelo de eliminacion de ruido) de hasta 600 millones de parametros en el espacio latente de Theta-200M, partiendo de un conjunto de redes neuronales pequenas generadas de forma sintetica.

El sistema se organiza en tres etapas: generacion de un "zoo" de redes LONG_NANO (perceptrones de dos capas 2x128 con vocabulario de 2048), entrenamiento del denoiser sobre las representaciones latentes producidas por el decodificador de Theta-200M, y evaluacion del denoiser sobre semillas de validacion comparandolo con un optimizador Adam ajustado. El diseno esta pensado para ejecutarse en un nodo con 8 GPU H100 de 80 GB, 128 GB de RAM y unos 90 GB de disco, con un tiempo total estimado de 44,5 horas.

La relevancia del artefacto es experimental: propone un enfoque de aprendizaje de optimizadores o de generacion de pesos en espacio latente (meta-learning sobre redes sinteticas) empaquetado como una receta reproducible de un solo comando. No hay model card en el sentido habitual (no declara pipeline, licencia ni idiomas), y el repositorio no ofrece pesos de un LLM utilizable directamente para generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible como modelo unico; el paquete entrena un denoiser (hasta 600 M de parametros) sobre el espacio latente de un transformer decoder Theta-200M; las redes objetivo son perceptrones 2x128 con vocabulario 2048 |
| Parametros totales | Denoiser configurable: 30, 85, 300 o 600 millones (por defecto 600 M); modelo base Theta-200M: no disponible con exactitud, la denominacion sugiere ~200 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el paquete distribuido usa pesos en punto flotante PyTorch, formato .pt) |
| Idiomas soportados | No disponible; el corpus de entrenamiento es FineWeb (predominantemente ingles) con vocabulario de 2048 tokens |
| Licencia | No disponible |
| Formato de pesos | .pt (PyTorch): final.pt, checkpoint.pt, snapshot_<update>.pt; el paquete se distribuye como archivos tar (theta_lm_node.tar, theta_lm_node_code.tar) |

## Arquitectura y entrenamiento

El componente central es un denoiser de 600 M de parametros (configurable a 30, 85, 300 o 600 M mediante la variable `SIZE`) que opera en el espacio latente de Theta-200M. El entrenamiento se realiza sobre un "zoo" de redes LONG_NANO generadas de forma sintetica: cada red es un perceptron de dos capas (2x128) con vocabulario de 2048 tokens, pesos iniciales propios, un segmento de texto distinto del corpus FineWeb y una permutacion propia de identificadores de token. El zoo se genera con `training/lm_zoo.py` durante 4096 pasos por red, usando el decodificador de Theta-200M y el optimizador MuonH sobre los vectores latentes.

El entrenamiento del denoiser (`training/lm_train_node.py`) procesa 32 redes por actualizacion, agregando gradientes entre GPUs, con un total de aproximadamente 100 000 actualizaciones en 37 horas sobre 8 H100. Se guardan snapshots cada 6 horas para monitorizar el sobreajuste. La evaluacion (`training/lm_through.py`) compara el denoiser contra un Adam ajustado como referencia, probando ocho configuraciones (regla de paso, tamano de paso, nivel de ruido) sobre las semillas de validacion 0-3. No se documentan detalles sobre RLHF, DPO ni composicion exacta del dataset mas alla de FineWeb con vocabulario reducido.

## Capacidades

- Entrenamiento reproducible de un denoiser en espacio latente sobre redes sinteticas, con un unico comando (`./run_lm.sh`).
- Generacion de un zoo de hasta 4096 redes LONG_NANO con pesos y datos independientes por red.
- Entrenamiento distribuido multi-GPU con agregacion de gradientes y tolerancia a reinicios (checkpoints cada 15 minutos).
- Reanudacion del entrenamiento en otra maquina o con distinto numero de GPUs, con finalizacion automatica de archivos del zoo pendientes.
- Evaluacion comparativa contra un optimizador Adam ajustado como linea base.
- Ajuste por variables de entorno (`ZOO_NETS`, `START_NETS`, `TRAIN_HOURS`, `UPDATE_NETS`, `BATCH`, `SIZE`, `GPUS`, entre otras).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; el paquete no es un modelo de inferencia de proposito general.

## Casos de uso

- Investigacion en meta-aprendizaje de optimizadores: el paquete permite reproducir el experimento de aprender un denoiser que optimice redes en espacio latente, comparandolo con Adam sobre las mismas semillas de validacion.
- Estudio de generacion de pesos neuronales: el zoo de 4096 redes LONG_NANO con pesos y permutaciones de token independientes sirve como banco de pruebas para tecnicas de sintesis de parametros.
- Reproducibilidad de experimentos a gran escala: el archivo autocontenido (sin dependencia de internet) facilita replicar resultados en un nodo aislado con 8 H100.
- Benchmarking de infraestructura: la receta mide throughput concreto (36,5 redes por hora y por tarjeta en la etapa 1; 254 ms por red en la etapa 2; 112 horas-tarjeta para 4096 redes) y sirve para validar nodos GPU.
- Docencia y formacion en entrenamiento distribuido: el script gestiona deteccion de GPUs, agregacion de gradientes, checkpoints y reanudacion, y puede usarse como ejemplo didactico de pipeline multi-etapa.
- Experimentacion con presupuestos reducidos: con menos GPUs o tiempo, el usuario puede reducir `TRAIN_HOURS` y completar el zoo en otra maquina despues, manteniendo la validez del checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo proporciona metricas de rendimiento del entrenamiento (tiempos, throughput y horas-tarjeta), no resultados de calidad como MMLU, HumanEval o GSM8K.

| Metrica de ejecucion | Valor |
|---|---|
| Etapa 1 (zoo, 8xH100) | ~6 horas; 36,5 redes/hora/tarjeta |
| Etapa 2 (denoiser, 8xH100) | 37 horas (~100 000 actualizaciones) |
| Etapa 3 (evaluacion, 8xH100) | ~1,5 horas |
| Total estimado | ~44,5 horas (margen de 3,5 horas) |
| Coste del zoo | 112 horas-tarjeta para 4096 redes |
| Throughput etapa 2 | ~14 000 redes-ejemplo por tarjeta y hora (254 ms por red) |

## Requisitos de hardware

- GPU: 8 x H100 de 80 GB como configuracion de referencia; el script detecta automaticamente las GPUs disponibles y admite un numero distinto.
- Memoria RAM: minimo 128 GB.
- Disco: ~90 GB libres (13 GB de archivo, 13 GB desplegado, 25 GB de zoo, hasta 40 GB de checkpoint y snapshots).
- Sistema: Linux x86_64 con glibc 2.28 o superior, driver NVIDIA compatible con CUDA 12.
- Compilador C (gcc) recomendado: sin el, `torch.compile` no funciona y el calculo es notablemente mas lento.
- No cabe en GPU de consumo: el requisito de 80 GB por tarjeta y 128 GB de RAM descarta RTX 4090 y similares para la configuracion por defecto.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; el artefacto es un pipeline de entrenamiento PyTorch ejecutado mediante `run_lm.sh`.
- Latencia y throughput: 254 ms por red en la etapa 2; 36,5 redes/hora/tarjeta en la etapa 1.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo de lenguaje comparable con LLMs de la misma categoria; es un paquete de entrenamiento de un denoiser en espacio latente sobre redes sinteticas. No se dispone de informacion sobre proyectos equivalentes con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo listo para inferencia: no genera texto, no responde preguntas y no expone una API de chat ni de completado.
- Licencia no declarada: no se puede asumir uso comercial ni redistribucion sin consultar al autor.
- Idiomas no declarados: el corpus es FineWeb, predominantemente en ingles, con un vocabulario reducido de 2048 tokens que limita la cobertura linguistica.
- Requisitos de hardware muy altos: 8 H100, 128 GB de RAM y 90 GB de disco; no es viable en equipos de consumo.
- Riesgo de sobreajuste al zoo: la propia model card advierte que el modelo puede empezar a memorizar el conjunto y recomienda tomar snapshots anteriores.
- Dependencia de un modelo base con documentacion escasa (Theta-200M): no se detallan arquitectura exacta, datos de preentrenamiento ni licencia de ese componente.
- Ausencia de benchmarks de calidad: no hay evidencia publicada del rendimiento del denoiser frente a alternativas mas alla de la comparacion interna con Adam.
- El contenido de la model card esta en ruso y no sigue el formato habitual de una ficha de modelo; la metadata de Hugging Face (pipeline, idiomas, licencia) esta vacia.
- Fecha de creacion declarada en 2026, posterior a la fecha habitual de consulta; conviene verificar la integridad y procedencia del repositorio antes de ejecutarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EnriFermi/theta-lm-node
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados a este artefacto.
