# madim1827/WALoMA

## Resumen

WALoMA (Wireless Adaptive Low-Rank Masked Autoencoder) es un modelo fundacional de dominio especifico para canales inalambricos, desarrollado por Madi Makin, Asmaa Abdallah, Abdulkadir Celik y Ahmed M. Eltawil. Se publica como pesos preentrenados en Hugging Face bajo licencia Apache 2.0 y se describe en el preprint arXiv:2607.25763. No es un modelo de lenguaje: es un codificador transformer de tipo masked autoencoder (MAE) que procesa tensores complejos de canal con forma (antena x subportadora) y produce representaciones latentes reutilizables para tareas de radiofrecuencia.

La arquitectura es deliberadamente compacta: d_model de 64, 12 capas de encoder con 8 cabezas de atencion, un decoder de 4 capas usado solo en el preentrenamiento y un total de 807.328 parametros (0,81 M). La innovacion principal es una codificacion posicional 2D aprendida (una tabla por eje de antena y otra por eje de subportadora, con rejilla maxima de 32 x 16 parches) que se redimensiona con `F.interpolate` a la rejilla de cada entrada, de modo que un unico checkpoint acepta cualquier tamano de canal y cualquier forma de parche.

El modelo es relevante porque aborda una carencia tipica en el aprendizaje automatico para comunicaciones: la mayoria de soluciones se entrenan por tarea y por escenario, mientras que WALoMA se preentrena de forma auto-supervisada sobre 24 escenarios ray-tracing de DeepMIMO en sub-6 GHz (3,5 GHz) y luego se adapta con LoRA y una cabeza ligera por tarea. Con solo 0,81 M de parametros obtiene un compuesto de 0,875 en el desafio LWM 2025 de Wi-Lab, lo que lo convierte en una referencia util para investigacion en estimacion de canal, prediccion de haces y localizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer masked autoencoder (MAE) para canales complejos (antena x subportadora); encoder de 12 capas, 8 cabezas, d_model 64; decoder de 4 capas solo para preentrenamiento |
| Parametros totales | 807.328 (0,81 M) segun safetensors |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; la entrada es una rejilla de parches con maximo 32 x 16 parches en la codificacion posicional |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth; el tamano es de 0,0 GB, por lo que la cuantizacion no es relevante en la practica) |
| Idiomas soportados | no aplica (modelo de senal, no de texto); no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), PyTorch (`model_checkpoint.pth`, md5 6e71954a6ee5d603b34e6234f1044694) y safetensors por tarea en `finetuned/task_{1..5}.safetensors` |

## Arquitectura y entrenamiento

WALoMA es un masked autoencoder transformer que opera sobre tensores de canal complejos con forma (batch, N_ant, N_sub). Un tokenizador `patchify` divide la matriz de canal en parches (1 x 16 en los experimentos downstream; 4 x 4 en el preentrenamiento) y el encoder de 12 capas y 8 cabezas procesa la secuencia de parches. La codificacion posicional 2D aprendida se interpola con `F.interpolate` para adaptarse a la rejilla de cada entrada, lo que permite reutilizar el mismo checkpoint con tamanos de canal y formas de parche distintos. El decoder de 4 capas solo se usa durante el preentrenamiento y no forma parte de la adaptacion downstream. No hay token [CLS]: las cabezas de tarea usan el primer embedding de parche o todos los embeddings.

El preentrenamiento es auto-supervisado sobre 24 escenarios DeepMIMO sub-6 GHz (3,5 GHz): `city_0` a `city_19`, `asu_campus_3p5`, `o1_3p5`, `boston5G_3p5` y `o1b_3p5`. Se aplica enmascaramiento aleatorio del 75 % de los parches y la perdida se calcula solo sobre los parches enmascarados. El optimizador es AdamW con lr 5e-4 y weight decay 0,05, con 5 epocas de warmup seguidas de decaimiento coseno y batch size 128. Los pesos publicados corresponden a la mejor epoca de validacion por reconstruccion (epoca 275). La adaptacion downstream se realiza con LoRA y una cabeza de tarea especifica, segun las definiciones en `downstream/train_heads_config.py` del repositorio de GitHub.

## Capacidades

- Extraccion de caracteristicas de canales inalambricos complejos: el pipeline declarado es `feature-extraction` y produce embeddings de forma (batch, 64, 64) a partir de tensores (batch, N_ant, N_sub).
- Clasificacion LoS/NLoS (linea de vista / sin linea de vista) mediante adaptacion con LoRA y cabeza de clasificacion.
- Prediccion de haces (beam prediction) de sub-6 GHz a mmWave con 64 haces.
- Interpolacion de canal: reconstruccion de subportadoras o posiciones no observadas.
- Estimacion de canal: recuperacion del canal a partir de observaciones parciales o ruidosas.
- Localizacion: regresion de la posicion del usuario a partir del canal.
- Adaptacion eficiente con LoRA: no requiere reentrenar el encoder completo en cada tarea.
- Acepta multiples tamanos de canal y formas de parche gracias a la interpolacion de la codificacion posicional.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Estimacion de canal en receptores 5G: el modelo obtiene un NMSE de -19,9 dB en la tarea del desafio LWM 2025, por lo que puede integrarse como estimador basado en aprendizaje en un receptor que necesite reconstruir la respuesta del canal a partir de pilotos escasos.
- Prediccion de haces en sistemas mmWave: con una F1 top-1 ponderada de 0,800 en 64 haces, sirve para seleccionar el haz de transmision a partir de observaciones sub-6 GHz, reduciendo el barrido exhaustivo de haces.
- Clasificacion LoS/NLoS para gestion de movilidad: con F1 ponderada de 0,967, puede alimentar decisiones de traspaso y planificacion de recursos en redes celulares.
- Localizacion de dispositivos: con un error medio de 24,7 m, es util para servicios de posicionamiento aproximado en interiores y campus donde no hay GPS.
- Interpolacion de canal para reduccion de overhead de pilotos: con NMSE de -17,2 dB, permite reconstruir subportadoras no pilotadas y disminuir la carga de senalizacion de referencia.
- Investigacion en modelos fundacionales de comunicaciones: al ser un checkpoint de 0,81 M de parametros con codigo y scripts de reproduccion, sirve como base para experimentar con preentrenamiento auto-supervisado y adaptacion LoRA en nuevos escenarios DeepMIMO.
- Prototipado rapido en entornos con recursos limitados: el modelo cabe en cualquier GPU consumer e incluso en CPU, lo que facilita pruebas en estaciones base de laboratorio o en simuladores.

## Benchmarks y rendimiento

Resultados en el split publico de test del LWM 2025 Challenge de Wi-Lab, con fine-tuning LoRA y los datos etiquetados limitados del desafio:

| Tarea | Metrica | Resultado |
|---|---|---|
| Clasificacion LoS/NLoS | F1 ponderada | 0,967 |
| Prediccion de haces sub-6 GHz a mmWave (64 haces) | F1 top-1 ponderada | 0,800 |
| Interpolacion de canal | 1 - (NMSE dB + 20)/20 | 0,858 (-17,2 dB) |
| Estimacion de canal | 1 - (NMSE dB + 20)/20 | 0,996 (-19,9 dB) |
| Localizacion | 1 - error (m)/100 | 0,753 (24,7 m) |
| Compuesto | media | 0,875 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en benchmarks estandar de machine learning (MMLU, HumanEval, GSM8K, etc.), ya que no aplican a este dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 0,81 M de parametros en precision completa el peso ronda los 3 MB, por lo que cualquier GPU con al menos 1 GB es suficiente.
- GPU recomendadas: cualquier GPU moderna, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo no aprovecha la capacidad de calculo de las GPU de gama alta y el cuello de botella sera el preprocesado de datos.
- Cabe en GPU consumer: si, en cualquier GPU consumer e integrada; tambien es viable en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo (el modelo se carga con `load_pretrained` del paquete `waloma` incluido en el repo); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dado el tamano, se espera que sean muy bajos, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WALoMA | 0,81 M | Rejilla de parches hasta 32 x 16; canales de cualquier tamano | 5 tareas inalambricas via LoRA | Apache 2.0 | Hugging Face y GitHub |
| Modelos especificos por tarea (baselines del LWM 2025) | no disponible | no disponible | Una tarea por modelo | no disponible | no disponible |
| Modelos fundacionales de lenguaje de proposito general | miles de millones | decenas de miles de tokens | texto, codigo, razonamiento | variable | amplia |

No se dispone en la informacion proporcionada de resultados numericos de modelos comparables de la misma categoria (modelos fundacionales inalambricos) para establecer una comparacion cuantitativa. La comparativa con modelos de lenguaje no es pertinente porque WALoMA no procesa texto.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente con canales ray-tracing de DeepMIMO; no se ha validado con datos medidos en campo, por lo que el rendimiento en despliegues reales puede degradarse.
- El preentrenamiento cubre solo sub-6 GHz (3,5 GHz); las tareas mmWave se abordan mediante transferencia desde sub-6 GHz y no con preentrenamiento directo en mmWave.
- El fine-tuning en GPU no es determinista bit a bit, por lo que los resultados reproducidos pueden diferir ligeramente, especialmente en localizacion.
- El encoder se entreno con magnitudes de canal DeepMIMO en bruto, con media de |H| aproximadamente entre 5 y 15 en las tareas del desafio; canales con escala muy distinta deben reescalarse.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece ninguna garantia ni soporte; el autor no documenta un proceso de validacion en produccion.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.
- El numero de descargas (30) y de likes (0) indica una adopcion muy temprana; la comunidad de usuarios es practicamente inexistente y el soporte dependera del repositorio del autor.
- No se documentan sesgos en el sentido de modelos de lenguaje, pero el modelo hereda los sesgos de los escenarios DeepMIMO utilizados, que no representan todas las geometrias ni bandas de frecuencia.

## Enlaces

- Hugging Face: https://huggingface.co/madim1827/WALoMA
- Paper: https://arxiv.org/abs/2607.25763
- Repositorio de codigo: https://github.com/madim1827/WALoMA
- Desafio LWM 2025 de Wi-Lab: https://huggingface.co/wi-lab/lwm-competition-2025
- Dataset DeepMIMO: no disponible como enlace directo en la informacion proporcionada
