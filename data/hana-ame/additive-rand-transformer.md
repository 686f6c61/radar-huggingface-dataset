# Hana-ame/additive-rand-transformer

## Resumen

Additive-Rand-Transformer es un proyecto de investigacion publicado en Hugging Face por el usuario Hana-ame que no consiste en un modelo de lenguaje de proposito general, sino en un kit de herramientas ("toolkit") para entrenar, sondear, evaluar y cuantizar transformadores autorregresivos compactos denominados TinyGPT. El modelo se entrena sobre tareas de suma y resta de varios digitos generadas dinamicamente, con secuencias delimitadas por STX/ETX y cadenas de resolucion de acarreo. El rango de parametros de las configuraciones exploradas va de aproximadamente 62K a 1,9M, lo que lo situa en la categoria de modelos juguete para investigacion educativa y de mecanismos internos.

La relevancia del artefacto es metodologica: incluye un generador de datos dinamico, una matriz de barrido de mas de 200 configuraciones (profundidad 1-10, anchura 32-512, pasos de entrenamiento hasta 1024K, tasas de dropout), cuantizacion post-entrenamiento INT8 dinamica e INT4 simulada, y pipelines de aprendizaje por refuerzo con self-play y GRPO con seguimiento de novedad y memoria. Todo ello bajo licencia MIT y con un cuaderno de Google Colab para ejecucion en CPU o GPU gratuita.

El repositorio ocupa 0,4 GB y no registra descargas ni likes en el momento de la consulta. No se trata de un modelo para produccion ni de un asistente conversacional: es un entorno reproducible para estudiar capacidades aritmeticas, generalizacion de longitud y efectos de la cuantizacion en redes muy pequenas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (TinyGPT) con atencion causal estandar, atencion dispersa dinamica (DSA), sesgos posicionales relativos ALiBi, Mixture of Experts (MoE) y LoRA configurables |
| Parametros totales | Aproximadamente 62K a 1,9M segun configuracion |
| Parametros activos | No disponible (el soporte MoE es configurable, sin cifras publicadas) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 dinamica de PyTorch e INT4 simulada |
| Idiomas soportados | No disponible (vocabulario ASCII-128, token id igual a valor de byte) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`.pt`, cargados con `torch.load`) |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo decoder-only con vocabulario ASCII-128 completo, donde cada token corresponde a un byte. La configuracion es parametrizable en profundidad (1 a 10 capas) y anchura de canales (32 a 512), e incorpora variantes de atencion: atencion causal estandar, atencion dispersa dinamica (DSA), sesgos posicionales relativos ALiBi, mezcla de expertos (MoE) y adaptacion de bajo rango (LoRA). El checkpoint destacado en la model card se denomina `rope_l4_d128_bias05_final_chain_neg_s40000.pt`, lo que sugiere 4 capas, dimension 128, un sesgo de 0,5 y 40.000 pasos de entrenamiento sobre datos con cadenas y resultados negativos.

Los datos se generan dinamicamente: expresiones planas `a op b = c` y cadenas de resolucion de acarreo `a op b = a1 op b1 = ... = c`, resolviendo un acarreo o prestamo por paso desde el digito menos significativo. La resta no intercambia operandos, de modo que aparecen resultados negativos (`a-b=-k`). Se incluyen contraejemplos generados con `gen_negative` y un verificador de reglas para mezclar ejemplos positivos y negativos. El entrenamiento se complementa con pipelines de aprendizaje por refuerzo: self-play y Group Relative Policy Optimization (GRPO) con seguimiento de novedad y memoria. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO fuera de los pipelines de RL mencionados.

## Capacidades

- Generacion autorregresiva de expresiones aritmeticas de suma y resta con operandos de 1 a 4 o mas digitos.
- Resolucion paso a paso mediante cadenas de acarreo y prestamo, con resultados negativos en la resta.
- Delimitacion de secuencias con STX (0x02) y ETX (0x03) y extraccion de respuestas conforme a reglas documentadas.
- Soporte de atencion causal estandar, atencion dispersa dinamica, ALiBi, MoE y LoRA como opciones de arquitectura.
- Cuantizacion post-entrenamiento INT8 dinamica e INT4 simulada para medir compresion y latencia.
- Entrenamiento por refuerzo con self-play y GRPO.
- Interfaz de inferencia interactiva (REPL) mediante script de shell y API de Python.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Investigacion educativa sobre mecanismos aritmeticos: permite entrenar modelos de 62K a 1,9M de parametros y analizar como emergen las estrategias de acarreo con profundidades y anchuras controladas.
- Estudio de generalizacion de longitud: el generador dinamico permite entrenar con operandos de 1 a 4 digitos y evaluar la extrapolacion a longitudes mayores sin reentrenar.
- Analisis de cuantizacion en modelos diminutos: los pipelines INT8 e INT4 permiten medir la perdida de precision aritmetica y la ganancia de latencia en un rango de tamanos donde el efecto es observable.
- Experimentos de aprendizaje por refuerzo: los pipelines de self-play y GRPO con seguimiento de novedad sirven para estudiar la exploracion en tareas con verificador objetivo y recompensa determinista.
- Docencia y practicas de PyTorch: el cuaderno de Colab y la instalacion local permiten ejecutar el ciclo completo de entrenamiento, evaluacion y cuantizacion en CPU o GPU gratuita.
- Pruebas de arquitecturas alternativas: la conmutacion entre atencion causal, DSA, ALiBi, MoE y LoRA facilita comparaciones controladas de coste y precision en un mismo entorno reproducible.
- Verificacion de pipelines de datos sinteticos: el generador con contraejemplos y verificador de reglas sirve como banco de pruebas para validar la calidad de datasets aritmeticos antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mas de 200 configuraciones y libros de Excel con matrices de experimentos (`EXPERIMENTS_ALL.xlsx`), pero no se incluyen cifras concretas de MMLU, HumanEval, GSM8K ni de exactitud aritmetica en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las configuraciones, dado el rango de 62K a 1,9M de parametros; el checkpoint se carga en CPU con `map_location="cpu"`.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en GPU de Colab. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es sobrada.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: inferencia directa con PyTorch mediante la API de Python o el script `use_model.sh`; cuantizacion dinamica con PyTorch (`quantize.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el repositorio incluye un benchmark de cuantizacion INT8, pero no se publican cifras en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Additive-Rand-Transformer (TinyGPT) | 62K-1,9M | No disponible | Aritmetica sintetica de suma y resta | MIT | Hugging Face, 0 descargas |
| GPT-2 small | 124M | 1024 tokens | Lenguaje general | MIT | Ampliamente disponible |
| TinyStories-1M | Aproximadamente 1M | No disponible | Generacion de cuentos infantiles | MIT | Hugging Face |
| Modelos aritmeticos tipo seq2seq (por ejemplo, NALU) | Variable | No disponible | Aritmetica y extrapolacion | Variable | Repositorios de investigacion |

La comparacion directa con modelos de lenguaje de proposito general no es significativa: el artefacto es un entorno de investigacion para una tarea cerrada y verificable. Frente a GPT-2 small o TinyStories-1M, el solapamiento se limita al orden de magnitud de parametros en el extremo inferior; frente a arquitecturas aritmeticas especializadas como NALU, la diferencia esta en el enfoque (transformer autorregresivo con cadenas de acarreo frente a capas con sesgo multiplicativo). No se dispone de datos de rendimiento comparables.

## Limitaciones y advertencias

- No es un modelo de lenguaje general: el vocabulario ASCII-128 y el entrenamiento sobre aritmetica sintetica limitan su uso a esa tarea y a experimentacion.
- Riesgo de alucinacion aritmetica: al ser un modelo autorregresivo diminuto, puede generar cadenas de acarreo incorrectas o resultados invalidos; se recomienda validar con el verificador de reglas incluido.
- Sesgos conocidos: no documentados; el dataset es sintetico y generado por reglas, sin corpus natural, por lo que los sesgos sociales tipicos no aplican, pero si posibles sesgos de distribucion en la generacion de operandos.
- Limitaciones de contexto e idioma: la longitud de contexto no esta especificada y no hay soporte multilingue en el sentido convencional.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion; no se documentan restricciones adicionales.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, no incluye cifras de benchmarks y su model card contiene referencias a rutas locales de la maquina del autor (`/mnt/d/WorkPlace/my_rl_project/venv/bin/python`), lo que indica un artefacto de desarrollo personal sin proceso de publicacion formal.
- El checkpoint se carga con `torch.load(..., weights_only=False)`, lo que implica ejecutar pickle; conviene auditar el origen de los ficheros antes de cargarlos en entornos no confiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hana-ame/additive-rand-transformer
- Cuaderno de Colab: https://colab.research.google.com/github/Hana-ame/agent/blob/hf-submodule/Colab_Run_Additive_Transformer.ipynb
- Repositorio de GitHub referenciado: https://github.com/Hana-ame/agent
- Documentacion de formato (docs/FORMAT.md): https://huggingface.co/Hana-ame/additive-rand-transformer/blob/main/docs/FORMAT.md
- Documentacion de experimentos (docs/EXPERIMENTS.md): https://huggingface.co/Hana-ame/additive-rand-transformer/blob/main/docs/EXPERIMENTS.md
- PyTorch: https://pytorch.org/
