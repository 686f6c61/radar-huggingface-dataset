# BurnyCoder/fastgrok-s4-candB-angmuown-pe5-power2l-p97-30pct

## Resumen

`BurnyCoder/fastgrok-s4-candB-angmuown-pe5-power2l-p97-30pct` es un checkpoint de investigacion de un transformer "de juguete" (toy transformer) entrenado para resolver suma modular con modulo 97, concretamente la tarea `mod_add_power` con un 30% de los pares como conjunto de entrenamiento. Lo publica el autor Libor "Burny" Burian (Hypercurious Lab) como parte del proyecto **Faster Grokking of Modular Addition in Toy Transformers**, orientado a estudiar el fenomeno del *grokking* (generalizacion tardia tras sobreajuste) y la interpretabilidad mecanistica.

El modelo no es un modelo de lenguaje de proposito general: es un artefacto experimental de 422.784 parametros con 2 capas, `d_model=128` y 4 cabezas de atencion, entrenado con perdida `log1p-CE`, optimizador con `lr=0.06` y `wd=0.10`, y una funcion auxiliar angular (`AngularMuown`, `PE5`, `aux=1e-3`). Su interes radica en la velocidad de generalizacion reportada: la precision de test sostenida al 95% se alcanza a los 520 pasos y al 99% a los 1.520 pasos, con un tiempo de reloj de 22,76 s y 67,53 s respectivamente a 44,584 ms por paso.

El checkpoint se publica el 31 de diciembre de 2026 con licencia MIT, sin descargas ni likes, y con el repositorio practicamente vacio (0,0 GB), por lo que debe tratarse como material reproducible de laboratorio mas que como un modelo desplegable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `power_2l` (2 capas, `d_model=128`, 4 cabezas de atencion) |
| Parametros totales | 422.784 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (tarea de suma modular con prompts cortos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje natural; opera sobre tokens numericos de suma modular mod 97) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repo figura con 0,0 GB; el codigo de entrenamiento es PyTorch) |

## Arquitectura y entrenamiento

Se trata de un transformer de 2 capas con dimension de modelo 128 y 4 cabezas de atencion, con un total de 422.784 parametros. La tarea es `mod_add_power` con `modulus=97`, `train_fraction=0.3` y `batch_size=512`, es decir, se entrena solo con el 30% de los pares posibles de suma modular (el split mas dificil de los estudiados en el proyecto, segun la nota de procedencia "Co-primary harder 30% split Locked Cand B AngularMuown").

El metodo del run `S4-01B2_p97_30_bs512_candB_angmuown_pe5_lr0.06_wd0.10_s101` (Stage `stage4`, Track `1A`) combina `Power2L 30% BS=512: CandB AngularMuown` con `PE5`, `lr=0.06`, `wd=0.10`, una funcion auxiliar de peso `aux=1e-3` y perdida `log1p-CE`, con semilla 101. Los hitos de generalizacion reportados son: `T_train99=150`, `T_first95=520`, `T_first99=750`, `T_sustained95=520` y `T_sustained99=1.520`. El tiempo de reloj hasta precision sostenida del 95% y del 99% es de 22,76 s y 67,53 s respectivamente (44,584 ms por paso). No se registran colapsos posteriores al cruce (0 colapsos por debajo del 95%; precision minima de test posterior al cruce del 98,06%) y la precision final es 100,00% en train y 100,00% en test.

## Capacidades

- Suma modular con modulo 97 sobre el conjunto de test retenido (30% de entrenamiento), con precision reportada del 100%.
- Generalizacion fuera del conjunto de entrenamiento (*grokking*) con precision sostenida superior al 99% a partir del paso 1.520.
- Analisis de mecanismos internos: el checkpoint esta etiquetado para interpretabilidad mecanistica (`mechanistic-interpretability`).
- Generacion de texto en lenguaje natural: no disponible.
- Razonamiento general, codigo, matematicas mas alla de la suma modular: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Estudio del fenomeno del grokking: el checkpoint sirve como referencia reproducible de un cruce de generalizacion rapido (del 95% al 99% sostenido en 1.520 pasos, 67,53 s de reloj) para comparar tecnicas de regularizacion y funciones auxiliares frente a baselines.
- Interpretabilidad mecanistica de circuitos: con 422.784 parametros y solo 2 capas, es viable extraer matrices de atencion y proyecciones para buscar el algoritmo de suma modular aprendido (por ejemplo, representaciones trigonometricas o de Fourier sobre el grupo Z/97Z).
- Validacion de metodologias de entrenamiento: el run concreto (`lr=0.06`, `wd=0.10`, `aux=1e-3`, perdida `log1p-CE`) sirve como control para medir el efecto de cada hiperparametro sobre los hitos `T_first95`, `T_sustained95` y `T_sustained99`.
- Pruebas de estabilidad post-cruce: el registro de 0 colapsos y una precision minima posterior al cruce del 98,06% lo hacen util como caso de exito para evaluar tecnicas de retencion de generalizacion.
- Reproduccion en entornos de investigacion con recursos limitados: al tratarse de un modelo diminuto entrenable en segundos, permite ejecutar barridos de hiperparametros en CPU o en una unica GPU de consumo.
- Docencia de mecanica de transformers: sirve para ilustrar sobreajuste, regularizacion y transiciones de fase en el aprendizaje con un problema cuyo resultado es verificable de forma exacta.
- Generacion de texto, atencion al cliente, generacion de codigo en produccion, agentes o despliegues multilingues: no aplicable, porque el modelo no es un modelo de lenguaje general.

## Benchmarks y rendimiento

Metricas de entrenamiento y generalizacion reportadas por el autor para la tarea `mod_add_power` (mod 97, 30% de entrenamiento):

| Metrica | Valor |
|---|---|
| Precision final de entrenamiento | 100,00% |
| Precision final de test | 100,00% |
| `T_train99` | 150 pasos |
| `T_first95` | 520 pasos |
| `T_first99` | 750 pasos |
| `T_sustained95` | 520 pasos |
| `T_sustained99` | 1.520 pasos |
| Tiempo hasta 95% sostenido | 22,76 s (44,584 ms/paso) |
| Tiempo hasta 99% sostenido | 67,53 s (44,584 ms/paso) |
| Colapsos post-cruce (<95%) | 0 (minimo 98,06%) |

Ejemplos de salidas retenidas frente a la verdad de referencia (todos con probabilidad top-1 de 1,0000): `49 + 45 (mod 97) = 94`, `57 + 22 (mod 97) = 79`, `7 + 28 (mod 97) = 35`, `81 + 33 (mod 97) = 17`, `82 + 41 (mod 97) = 26`, `69 + 72 (mod 97) = 44`, `14 + 61 (mod 97) = 75` y `36 + 16 (mod 97) = 52`.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparativa numerica con otros checkpoints del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 422.784 parametros (aproximadamente 1,7 MB en fp32), por lo que cabe comodamente en cualquier GPU y en CPU; no se publican cifras de VRAM del autor.
- GPU recomendadas: cualquier GPU NVIDIA o AMD moderna sirve; no hay una GPU recomendada en la informacion disponible. El entrenamiento completo se reporta en segundos, lo que sugiere hardware muy modesto.
- GPU de consumo: cabe en cualquier GPU de consumo presente en el mercado e incluso en CPU.
- Opciones de despliegue: el codigo esta en PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y no hay formato GGUF ni safetensors publicado.
- Latencia y throughput estimados: el unico dato es el coste de entrenamiento, 44,584 ms por paso con `batch_size=512`; no se reporta latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `BurnyCoder/fastgrok-s4-candB-angmuown-pe5-power2l-p97-30pct` | 422.784 (2 capas, d_model=128, 4 cabezas) | no disponible | 100% en test mod 97 (30% de entrenamiento); `T_sustained99=1.520` pasos | MIT | Repositorio en Hugging Face, 0,0 GB, 0 descargas |
| Otros checkpoints del proyecto "Faster Grokking of Modular Addition in Toy Transformers" | no disponible | no disponible | no disponible | no disponible | Codigo en GitHub del autor; no se detallan otros checkpoints |
| Toy transformers clasicos de grokking (Nanda et al., Power et al.) | del orden de decenas de miles a cientos de miles de parametros | no disponible | 100% en suma modular tras grokking, con tiempos de generacion mayores | no disponible | Codigo y notas reproducibles en literatura publica |
| Modelos de lenguaje general de 0,5B-1B | ~500M-1B | miles de tokens | benchmarks estandar de LM | variable | Amplia |

No se dispone de cifras verificadas de los baselines en la informacion proporcionada; la comparativa anterior debe tomarse como referencia cualitativa.

## Limitaciones y advertencias

- Proposito puramente experimental: no es un modelo de lenguaje general ni un asistente; no genera texto libre ni responde consultas arbitrarias.
- Dominio cerrado: el modelo esta entrenado para una unica tarea, la suma modular con modulo 97 y un 30% de los pares; no se documenta comportamiento fuera de ese dominio.
- Riesgo de sobreajuste al conjunto de test: aunque reporta 100% de precision, proviene de una tarea sintetica con espacio finito (97 x 97 pares), por lo que su generalizacion no es extrapolable a otros problemas.
- Sin peso o formato de pesos publicado: el repositorio figura con 0,0 GB, lo que impide la inferencia directa sin reentrenar a partir del codigo del proyecto.
- Riesgo de alucinacion: no aplica en el sentido habitual de modelos de lenguaje, pero si existe riesgo de que el modelo produzca salidas incorrectas en pares no cubiertos si se modifica el modulo, el rango o el esquema de tokens.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial; aun asi, la naturaleza sintetica de la tarea limita su valor productivo.
- Ausencia de idiomas, contexto y cuantizaciones documentados: no se debe asumir soporte multiturno, multilingue ni despliegue con cuantizacion.
- Cero traccion en el repositorio (0 descargas, 0 likes) y actualizacion el mismo dia de creacion (31 de diciembre de 2026): sin evidencia de validacion independiente por terceros.
- No se documentan sesgos demograficos o sociales, ya que el modelo no procesa datos humanos; el sesgo relevante es el sesgo muestral del 30% de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/fastgrok-s4-candB-angmuown-pe5-power2l-p97-30pct
- Repositorio de codigo: https://github.com/BurnyCoder/faster-grokking-of-modular-addition-in-toy-transformer
- Paper, blog o demo: no disponible en la informacion proporcionada.
