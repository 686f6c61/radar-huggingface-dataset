# Kangshiqi/preamble

## Resumen

Preamble es una familia de decodificadores causales disenados especificamente para clasificacion de trafico de red. Desarrollada por Kangshiqi, la familia comprende cinco tamanos (1M, 3M, 10M, 25M y 64M parametros) que comparten un mismo tokenizador de bytes por pares (BPE) de 3.000 entradas, un mismo corpus y un mismo objetivo de entrenamiento. El modelo lee bytes en orden de llegada y predice el siguiente token, primero dentro de un paquete y despues entre paquetes de un flujo.

El repositorio principal contiene Preamble-10M (9.949.888 parametros), un transformer causal de 4 capas y anchura 448 con atencion GQA (14 cabezas de consulta y 7 de clave-valor) y embeddings rotatorios con base 1.000.000. El entrenamiento se divide en dos etapas: una etapa de paquetes con ventanas de hasta 64 tokens y una etapa de flujo con ventanas de hasta 1.024 tokens. Para clasificacion se aplica LoRA de rango 8 sobre las proyecciones de atencion y feed-forward, actualizando menos de 216.000 parametros.

Su relevancia radica en que aborda la clasificacion de trafico cifrado o de red mediante un modelo de lenguaje de bytes entrenado de forma auto-regresiva, con resultados declarados de macro-F1 superiores al 95% en cuatro conjuntos de datos (VPN6, USTC Benign, USTC Malware y CTU-13) y latencias de inferencia de 0,73 ms por flujo en una RTX 3090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) con GQA, RoPE (base 1.000.000), RMSNorm y embeddings de entrada/salida atados |
| Parametros totales | 9.949.888 (Preamble-10M); familia de 1M a 64M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens en etapa de paquete; 1.024 tokens en etapa de flujo; 512 bytes por flujo en clasificacion |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta `en` en la model card); el modelo opera sobre bytes, no sobre texto natural |
| Licencia | No disponible |
| Formato de pesos | safetensors (`stage1.safetensors`, `stage2.safetensors`), configuracion en `config.json` |

## Arquitectura y entrenamiento

Preamble-10M consta de 4 capas de anchura 448, 14 cabezas de consulta, 7 cabezas de clave-valor, dimension de cabeza 32 y anchura de feed-forward con compuerta de 1.152. Los bloques emplean embeddings rotatorios con base 1.000.000, normalizacion RMS y embeddings de entrada y salida atados. El entrenamiento se estructura en dos fases: la etapa de paquete (packet step) entrena sobre ventanas de hasta 64 tokens y la etapa de flujo (flow step) continua desde ese checkpoint sobre ventanas de hasta 1.024 tokens. Los presupuestos declarados de pasos son 264.000 en etapa de paquete y 620.000 en etapa de flujo para el modelo de 10M.

El tokenizador es un BPE de 3.000 entradas compartido por toda la familia. El corpus de preentrenamiento no se ha publicado. Para la tarea de clasificacion, los bytes de los paquetes se concatenan en orden de captura y se recortan a los primeros 512 bytes de como maximo cuatro paquetes; la cabeza lineal lee el ultimo token visible. Se aplica LoRA de rango 8 sobre las proyecciones de atencion y feed-forward, actualizando menos de 216.000 parametros de Preamble-10M. En el presupuesto de etapa de flujo igualado, la perdida de validacion cae de 0,758 en el modelo de 1M a 0,503 en el de 64M.

## Capacidades

- Clasificacion de trafico de red a partir de bytes crudos en orden de llegada.
- Modelado auto-regresivo de secuencias de bytes (prediccion del siguiente token dentro y entre paquetes).
- Clasificacion con ventana fija de hasta 512 bytes y como maximo cuatro paquetes por flujo.
- Adaptacion mediante LoRA de rango 8 para tareas downstream de clasificacion.
- Inferencia optimizada con CUDA Graph replay y fusion de pesos LoRA en el backbone.
- Procesamiento por lotes con ordenacion por longitud de token para mejorar el throughput.
- No se declaran capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Deteccion de trafico VPN: el modelo clasifica flujos en seis clases sobre el conjunto VPN6 con un macro-F1 declarado de 98,12%, adecuado para sistemas de monitorizacion que necesitan distinguir trafico tunelizado del resto.
- Clasificacion de trafico benigno y malicioso: sobre USTC Benign (99,98% macro-F1) y USTC Malware (98,64%) el modelo puede integrarse en pipelines de analisis de seguridad para separar flujos legitimos de muestras maliciosas a partir de los primeros cuatro paquetes.
- Analisis de capturas de botnet: el conjunto CTU-13 (95,10% macro-F1) permite usar el modelo para identificar flujos asociados a actividad de botnet en trazas de red, con la ventaja de operar sobre bytes sin necesidad de ingenieria de caracteristicas manual.
- Clasificacion de flujos cortos: el modelo obtiene 98,71% en VPN6 y 99,49% en USTC Benign para flujos naturalmente cortos (uno o dos paquetes), lo que lo hace util en escenarios donde la mayoria del trafico es efimero, como sondas de conectividad o peticiones DNS.
- Monitorizacion de red en tiempo real: con una latencia mediana de 0,73 ms por flujo (batch 1) en una RTX 3090, el modelo es apto para inspeccion en linea de flujos individuales sin cuello de botella apreciable.
- Procesamiento de alto volumen: con un throughput de 2.534 flujos/s en orden original y 3.970 flujos/s tras ordenar por longitud de token (batch 32), puede desplegarse en puntos de agregacion de trafico con requisitos de miles de clasificaciones por segundo.
- Adaptacion a dominios especificos: la arquitectura LoRA permite reentrenar un adaptador de menos de 216.000 parametros sobre datos propios de una organizacion sin modificar el backbone preentrenado.

## Benchmarks y rendimiento

Resultados declarados por el autor (macro-F1 en %, media sobre semillas 0, 1 y 2; ventana de cuatro paquetes y 512 bytes por flujo):

| Conjunto | Todos los flujos de test | Flujos naturalmente cortos |
|---|---:|---:|
| VPN6 | 98,12 | 98,71 |
| USTC Benign | 99,98 | 99,49 |
| USTC Malware | 98,64 | 87,87 |
| CTU-13 | 95,10 | 85,80 |

En tareas de entorno cruzado, la mejor escala preentrenada alcanza 26,40% macro-F1 en PARROT y 29,68% en ITC. Preamble-64M lidera las cinco escalas en las tres tareas de entorno cruzado y en la media de cuatro tareas sobre flujos completos; Preamble-10M lidera en flujos cortos.

Rendimiento de inferencia (clasificador VPN6 de seis clases, LoRA fusionado, CUDA Graph replay, RTX 3090, PyTorch 2.4.1, BF16 autocast, 256 flujos de validacion):

| Tamano de lote | Medicion | Resultado |
|---:|---|---:|
| 1 | Latencia mediana | 0,73 ms |
| 1 | Latencia percentil 95 | 0,83 ms |
| 32 | Throughput en orden original | 2.534 flujos/s |
| 32 | Throughput tras ordenar por longitud de token | 3.970 flujos/s |

Las mediciones incluyen la cabeza de clasificacion y la seleccion de clase, asi como las copias de buffer del graph replay; excluyen recogida de paquetes, tokenizacion, transferencias host, encolado, ordenacion, fusion de pesos y captura del grafo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9,95M parametros el backbone en BF16 ocupa aproximadamente 20 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: la model card reporta mediciones en una RTX 3090; por el tamano del modelo, cualquier GPU NVIDIA con soporte de CUDA y CUDA Graphs deberia ser suficiente.
- Cabe en GPU consumer: si, incluida la gama baja, dado el reducido numero de parametros.
- Opciones de despliegue: codigo propio en PyTorch 2.4 o superior con `safetensors`, `tokenizers` y NumPy; el repositorio incluye `backbone.py`, `inference.py` y `ClassifierRunner`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,73 ms de latencia mediana por flujo (batch 1) y hasta 3.970 flujos/s (batch 32, ordenado por longitud de token) en RTX 3090.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card unicamente compara Preamble-10M con el mismo decoder entrenado desde cero, indicando que el modelo preentrenado supera a ese baseline en las cuatro tareas, pero no ofrece cifras de ese baseline ni referencias a otros sistemas de clasificacion de trafico.

| Modelo | Parametros | Contexto | Macro-F1 (VPN6) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Preamble-10M | 9,95M | 512 bytes / 1.024 tokens | 98,12 | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`); no han sido reproducidos de forma independiente.
- El corpus de preentrenamiento no se ha publicado, lo que impide auditar la composicion de los datos y evaluar sesgos de dominio.
- La licencia no esta especificada, por lo que no puede confirmarse si se permite el uso comercial.
- El rendimiento cae de forma notable en flujos naturalmente cortos para USTC Malware (87,87% frente a 98,64%) y CTU-13 (85,80% frente a 95,10%).
- En tareas de entorno cruzado el macro-F1 es bajo (26,40% en PARROT y 29,68% en ITC), lo que indica una generalizacion limitada a capturas y regiones no vistas durante el entrenamiento.
- La ventana de clasificacion esta fija en 512 bytes y como maximo cuatro paquetes, lo que descarta informacion de flujos mas largos.
- El modelo esta orientado a bytes de trafico de red, no a texto natural; la etiqueta de idioma `en` no implica capacidades linguisticas generales.
- Las mediciones de latencia y throughput excluyen tokenizacion, recogida de paquetes y transferencias host, por lo que el rendimiento real en produccion sera inferior.
- El repositorio no incluye adaptadores de tarea ni cabezas de clasificacion entrenadas; el usuario debe aportar su propio adaptador, cabeza y flujos.

## Enlaces

- Hugging Face: https://huggingface.co/Kangshiqi/preamble
- Codigo de entrenamiento y evaluacion: https://github.com/TrafficClassification/preamble
