# BurnyCoder/fastgrok-s4-candA-go-muon-pe5-clip175-s5

## Resumen

BurnyCoder/fastgrok-s4-candA-go-muon-pe5-clip175-s5 es un checkpoint experimental de investigacion sobre grokking publicado por Libor "Burny" Burian (Hypercurious Lab) dentro del proyecto "Faster Grokking of Modular Addition in Toy Transformers". No es un modelo de lenguaje de proposito general: es un transformer toy de 2 capas y 428.672 parametros entrenado para resolver una tarea algebraica concreta, el producto de permutaciones en el grupo no abeliano S_5 (modulo 120), a partir de un conjunto de entrenamiento parcial (50% de los pares).

Su relevancia no reside en la capacidad de generar texto, sino en la evidencia empirica sobre velocidad de generalizacion: el checkpoint alcanza un 100% de precision en entrenamiento y en test en 160 pasos de entrenamiento (99% en test en 340 pasos, 28,54 s de reloj) aplicando un metodo denominado "CandA Go-MUON" con regularizacion RowClip (c=1,75) y perdida log1p-CE. El checkpoint esta asociado a un experimento de mecanistica de la interpretabilidad (interpretabilidad mecanicista) del fenomeno de grokking.

Se trata de un artefacto de investigacion reproducible (torch, licencia MIT, 0 GB en el repo segun la metainformacion de Hugging Face) util para quien estudie circuitos internos, generalizacion tardia y tecnicas de aceleracion del grokking; no debe evaluarse como un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer toy `power_2l` (2 capas, d_model=128, 4 cabezas) |
| Parametros totales | 428.672 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch de investigacion) |
| Idiomas soportados | No disponibles; la tarea no es linguistica |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (segun el tag `pytorch`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

Arquitectura `power_2l`: transformer de 2 capas con dimension de modelo 128, 4 cabezas de atencion y 428.672 parametros, configurado como modelo "toy" especifico de la tarea `s5_power`. La tarea consiste en predecir el resultado de la composicion de permutaciones en S_5 con modulus=120, entrenando con `train_fraction=0.5` (la mitad de los pares) y `batch_size=960`.

El run identificado como `S4-02_s5_candA_go_muon_pe5_clip1.75_s101` (stage `stage4`, track `control`, semilla 101) aplica el metodo "S5: CandA Go-MUON" con PE5, K=4, learning rate 0,04, weight decay 0,25, regularizacion RowClip con c=1,75 y perdida log1p-CE. No se documentan datos de RLHF ni de preferencias, ni corpus textual: el dataset es el conjunto completo de combinaciones de S_5 particionado en train/test. Las metricas verificadas indican T_train99=160, T_first95/T_first99=300/340, T_sustained95/T_sustained99=300/340, 84,511 ms por paso, 25,04 s hasta 95% sostenido y 28,54 s hasta 99% sostenido. Tras el cruce (crossing) se registran 0 colapsos por debajo del 95%, con una precision minima posterior al cruce del 99,54%, y precision final de 100,00% en train y 100,00% en test.

## Capacidades

- Evaluacion de composicion de permutaciones en el grupo no abeliano S_5 con modulus=120, con precision del 100% en test segun la model card (8 ejemplos verificados con probabilidad top-1 de 1,0000).
- Tarea puramente simbolica/algebraica: no hay evidencia de generacion de texto libre, razonamiento general, codigo, matematicas mas alla de la tarea ni vision.
- No se documenta tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no aplica (entrada/salida expresada como indices de permutacion).
- Interes interpretativo: checkpoint disenado como objeto de estudio de grokking y de interpretabilidad mecanicista.

## Casos de uso

- Reproduccion de experimentos de grokking: sirve para verificar en local las metricas declaradas (T_train99=160, T_first99=340, 100% final) ejecutando el codigo del repositorio con la configuracion del run S4-02.
- Estudio de tecnicas de aceleracion: permite comparar el metodo Go-MUON + RowClip + log1p-CE frente a baselines de grokking (weight decay, regularizacion, etc.) en un entorno de 428.672 parametros, entrenable en CPU.
- Interpretabilidad mecanicista: base para analisis de circuitos y representaciones internas en un modelo de 2 capas con salida discreta verificable, donde cada prediccion tiene una etiqueta exacta de ground truth.
- Validacion de metodologia experimental: uso como punto de control (track `control`) para evaluar estabilidad post-cruce (colapsos, precision minima posterior al cruce) en pipelines de investigacion reproducibles.
- Docencia en aprendizaje profundo: ejemplo minimo y autocontenido de generalizacion tardia y de separacion algebraica no abeliana (S_5) lejos de un LLM de gran escala.
- Pruebas de infraestructura de entrenamiento: benchmark de latencia por paso (84,511 ms/step declarados) para perfilar scripts de PyTorch y verificacion determinista con semilla 101.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| T_train99 (pasos hasta 99% en train) | 160 |
| T_first95 / T_first99 (test) | 300 / 340 |
| T_sustained95 / T_sustained99 | 300 / 340 |
| Tiempo hasta 95% sostenido | 25,04 s |
| Tiempo hasta 99% sostenido | 28,54 s |
| Tiempo por paso | 84,511 ms |
| Colapsos post-cruce (<95%) | 0 |
| Precision minima en test post-cruce | 99,54% |
| Precision final train / test | 100,00% / 100,00% |

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible, ya que la tarea es `s5_power` y no existe comparacion con modelos de lenguaje en la model card. Ejemplos retenidos verificados (8 de 8 con match OK y probabilidad top-1 de 1,0000): `perm[73] o perm[100] (S5) = perm[42]`, `perm[25] o perm[91] (S5) = perm[114]`, entre otros.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de megabytes; un modelo de 428.672 parametros en FP32 ocupa aproximadamente 1,7 MB de pesos, por lo que la inferencia cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: cualquiera; el entrenamiento completo se declara en 25-29 segundos, probablemente en una GPU de consumo o incluso en CPU.
- Cabe en GPU consumer: si, incluidas GTX y RTX de cualquier generacion.
- Opciones de despliegue: PyTorch (formato nativo del checkpoint, tag `pytorch`), integracion desde el codigo del repositorio GitHub del proyecto. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y no hay pipeline de Hugging Face definido (no disponible).
- Latencia y throughput estimados: no disponibles para inferencia; la model card solo reporta 84,511 ms por paso de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder/fastgrok-s4-candA-go-muon-pe5-clip175-s5 | 428.672 | No disponible | Producto en S_5 (mod 120) | MIT | Hugging Face + GitHub |
| Otros checkpoints del mismo proyecto (faster-grokking-of-modular-addition-in-toy-transformer) | Similar (arquitecturas `power_2l`) | No disponible | Variantes de suma modular y S_5 | MIT | GitHub |
| Baselines clasicos de grokking (Transformer de 2 capas sobre suma modular, estilo Power et al. 2022) | ~10^5 - 10^6 | No disponible | Suma modular mod p | Licencias abiertas | Literatura y repos publicos |

No se dispone de datos comparativos de rendimiento entre este checkpoint y alternativas externas en la informacion proporcionada; las cifras de T_train99/T_first99 solo son validas dentro del set de experimentos del equipo. No disponible.

## Limitaciones y advertencias

- Modelo altamente especializado: no generaliza fuera de la tarea `s5_power` y no debe tratarse como un LLM utilizable para texto.
- No dispone de tokenizer ni de interfaz natural: la entrada se formula con notacion tipo `perm[a] o perm[b] (S5) = perm[c]`, ajena a lenguajes humanos.
- Riesgo de alucinacion no caracterizado en lenguaje; el riesgo relevante es extrapolar fuera del dominio de S_5, donde no hay garantia de correccion.
- El repositorio de Hugging Face indica 0 GB de tamano y 0 descargas y 0 likes: puede contener solo la model card y el enlace al codigo, sin pesos subidos; conviene verificar los ficheros antes de asumir disponibilidad de checkpoint.
- Sin restricciones comerciales por la licencia MIT, pero sin garantias de aptitud para produccion.
- Resultados medidos bajo una configuracion concreta (semilla 101, PE5, K=4, lr=0,04, wd=0,25, c=1,75): no estan caracterizados la variabilidad entre semillas ni la robustez ante cambios de hiperparametros.
- No se documentan benchmarking externo, evaluacion de sesgos ni pruebas fuera de distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/fastgrok-s4-candA-go-muon-pe5-clip175-s5
- Repositorio de codigo: https://github.com/BurnyCoder/faster-grokking-of-modular-addition-in-toy-transformer
- No se han encontrado otros enlaces (papers, blogs, demos) en la busqueda web disponible.
