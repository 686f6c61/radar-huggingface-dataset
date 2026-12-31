# BurnyCoder/fastgrok-s3-candB-angmuown-pe5-nanda1l-p113

## Resumen
`BurnyCoder/fastgrok-s3-candB-angmuown-pe5-nanda1l-p113` es un checkpoint experimental de un transformer de un solo layer entrenado para resolver la tarea de suma modular (`mod_add_nanda`, modulus 113) y estudiar el fenomeno de grokking: la mejora tardia de la generalizacion cuando la precision en entrenamiento ya es del 100%. El modelo ha sido desarrollado por Libor "Burny" Burian (Hypercurious Lab) como parte del trabajo "Faster Grokking of Modular Addition in Toy Transformers".

Con 226.048 parametros y una arquitectura minima (`layers=1`, `d_model=128`, `heads=4`), el checkpoint corresponde al run `S3-01_candB_angmuown_pe5_lr0.06_wd0.25_noclip_s101` del track 1A, entrenado con el metodo `CandB-Pool: AngularMuown` y una perdida `log1p_ce`. El modelo alcanza un 100% de precision tanto en entrenamiento como en test sobre el conjunto retenido, con 0 colapsos posteriores al cruce de generalizacion.

Su relevancia es acotada pero concreta: es una pieza de investigacion en interpretabilidad mecanica util para reproducir y comparar curvas de grokking, no un modelo de proposito general. No esta destinado a generacion de texto, codigo ni conversacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 1 layer (`nanda_1l`), `d_model=128`, `heads=4` |
| Parametros totales | 226.048 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precision de entrenamiento) |
| Idiomas soportados | no disponibles (modelo numerico, sin uso linguistico) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch (segun tags del repo) |

## Arquitectura y entrenamiento
El modelo sigue la configuracion `nanda_1l` habitual en los estudios de grokking sobre suma modular: un transformer de una sola capa con dimension de modelo 128 y 4 cabezas de atencion, con 226.048 parametros en total. La tarea es `mod_add_nanda` con modulus 113 y una fraccion de entrenamiento de 0,3 (es decir, aproximadamente el 30% de las 113 x 113 posibles parejas de entrada).

El entrenamiento emplea el metodo `CandB-Pool: AngularMuown` con `pe5`, `lr=0.06`, `wd=0.25`, `c_ang=2e-3`, sin clipping de gradiente y con semilla 101. La funcion de perdida es `log1p_ce` (cross-entropy con transformacion log1p). Segun la model card, AngularMuown combina un paso agresivo temprano con una decaimiento angular suave; el run reporta `T_train99` de 150 y `T_first95`/`T_first99` de 1170/1200, con `T_sustained95`/`T_sustained99` identicos de 1170/1200. El tiempo de reloj hasta el 95% y 99% sostenido es de 36,47 s y 37,43 s respectivamente, a 31,196 ms por paso. El modelo no registra colapsos posteriores al cruce de generalizacion, con una precision minima post-cruce del 99,27%.

## Capacidades
- Suma modular modulo 113 sobre pares de enteros del rango 0-112.
- Generalizacion fuera de la distribucion del conjunto de entrenamiento: 100% de precision en test sobre el 70% retenido, segun la model card.
- Inferencia con probabilidad top-1 de 1,0000 en los 8 ejemplos retenidos documentados (`41+81=9`, `16+33=49`, `94+13=107`, `39+21=60`, `45+18=63`, `29+41=70`, `37+53=90`, `109+26=22`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.
- No dispone de modo "thinking" ni etiquetas think.
- Utilidad de investigacion: analisis de mecanismos internos y de la dinamica de grokking.

## Casos de uso
- Reproduccion de grokking en suma modular: el checkpoint permite cargar los pesos y trazar la curva de precision en entrenamiento y test para validar el metodo AngularMuown frente a configuraciones base con la misma arquitectura.
- Analisis de interpretabilidad mecanica: con 1 capa y 4 cabezas sobre modulus 113, es un objeto manejable para extraer matrices de atencion, Fourier features y circuitos de suma modular.
- Estudio de la dinamica de decaimiento angular: el run aisla el efecto de `c_ang=2e-3` y `lr=0.06`/`wd=0.25` sin clipping, util como punto de comparacion en experimentos ablativos.
- Validacion de metricas de "sustained accuracy": los valores `T_sustained95`/`T_sustained99` = 1170/1200 y 0 colapsos post-cruce lo convierten en una referencia para definir criterios de convergencia estable.
- Evaluacion de funciones de perdida alternativas: el uso de `log1p_ce` frente a cross-entropy estandar sirve de caso controlado para medir su efecto en la velocidad de generalizacion.
- Docencia y formacion: ejemplo minimo (226.048 parametros, 37 s de entrenamiento en el hardware del autor, no especificado) para explicar grokking y generalizacion emergente en transformers pequenos.
- Pruebas de infraestructura de entrenamiento: el tiempo por paso (31,196 ms) y el tiempo total hasta convergencia (37,43 s) permiten comprobar pipelines de registro de metricas y reproducibilidad con semilla fija (101).

## Benchmarks y rendimiento
Los unicos resultados disponibles provienen de la model card del autor y son especificos de la tarea `mod_add_nanda` (modulus 113, `train_fraction=0.3`).

| Metrica | Valor |
|---|---|
| Precision final en entrenamiento | 100,00% |
| Precision final en test | 100,00% |
| T_train99 | 150 |
| T_first95 / T_first99 | 1170 / 1200 |
| T_sustained95 / T_sustained99 | 1170 / 1200 |
| Tiempo hasta 95% sostenido | 36,47 s |
| Tiempo hasta 99% sostenido | 37,43 s |
| Tiempo por paso | 31,196 ms |
| Colapsos post-cruce (<95%) | 0 |
| Precision minima post-cruce | 99,27% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, y no serian aplicables a un modelo de esta naturaleza.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en precision completa; 226.048 parametros en float32 ocupan aproximadamente 0,9 MB, por lo que el cuello de botella es el codigo de inferencia, no la memoria.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU; no se requiere A100 ni H100.
- Cabe holgadamente en GPU consumer; tambien se ejecuta en CPU sin problemas de memoria.
- Opciones de despliegue: el checkpoint es PyTorch y no se distribuye en GGUF ni safetensors segun la informacion disponible; para servir con vLLM, llama.cpp, Ollama o TGI seria necesario adaptar el checkpoint al formato esperado por esas herramientas, lo cual no esta documentado.
- Latencia y throughput: el autor reporta 31,196 ms por paso de entrenamiento, pero no hay mediciones de latencia de inferencia ni de throughput en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en suma modular | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `BurnyCoder/fastgrok-s3-candB-angmuown-pe5-nanda1l-p113` | 226.048 | no disponible | 100% en test, modulus 113, 30% de entrenamiento | MIT | Hugging Face y GitHub del autor |
| Transformers de grokking de 1 capa (configuracion `nanda_1l`) sin entrenar | 226.048 | no disponible | no entrenado | MIT | generable a partir del codigo del autor |
| `nanda_1l` entrenado con cross-entropy estandar | 226.048 | no disponible | no disponible en la informacion proporcionada | MIT | no disponible en la informacion proporcionada |
| Modelos de proposito general (no comparables) | millones a miles de millones | diverso | no aplica | diversa | no aplica |

No hay datos publicados en la informacion disponible para comparar el numero de pasos hasta generalizacion con otras configuraciones del mismo estudio ni con resultados de terceros.

## Limitaciones y advertencias
- Modelo de juguete: solo aprende suma modular modulo 113; no generaliza a otros moduli, otras operaciones aritmeticas ni a texto.
- No dispone de tokenizador ni de interfaz conversacional documentados; el prompt de ejemplo en la model card es una representacion de la entrada, no un formato de chat.
- Riesgo de alucinacion en el sentido habitual: no aplica, pero si existe riesgo de dar salidas incorrectas fuera del dominio de entrada (valores fuera de 0-112 o moduli distintos de 113).
- No hay informacion sobre sesgos, idiomas ni comportamiento fuera de distribucion mas alla del conjunto retenido.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso de copyright.
- Caveats para produccion: el checkpoint esta ligado a una configuracion y una semilla concretas (`s101`); la reproducibilidad depende de la version de PyTorch y del codigo del repositorio del autor. No se documentan pruebas de robustez ante entradas mal formadas.
- El repositorio ocupa 0,0 GB en la interfaz de Hugging Face, por lo que la descarga real de pesos debe verificarse antes de integrarlo en un pipeline.
- No se especifica el hardware empleado en los tiempos reportados, de modo que las cifras de 31,196 ms por paso no son directamente transferibles a otras maquinas.

## Enlaces
- [Hugging Face: BurnyCoder/fastgrok-s3-candB-angmuown-pe5-nanda1l-p113](https://huggingface.co/BurnyCoder/fastgrok-s3-candB-angmuown-pe5-nanda1l-p113)
- [GitHub: BurnyCoder/faster-grokking-of-modular-addition-in-toy-transformer](https://github.com/BurnyCoder/faster-grokking-of-modular-addition-in-toy-transformer)
- Paper: no disponible en la informacion proporcionada
- Blog o demo: no disponible en la informacion proporcionada
