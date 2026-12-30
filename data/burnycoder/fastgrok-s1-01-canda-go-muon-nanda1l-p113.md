# BurnyCoder/fastgrok-s1-01-candA-go-muon-nanda1l-p113

## Resumen

`BurnyCoder/fastgrok-s1-01-candA-go-muon-nanda1l-p113` es un checkpoint experimental de un transformer de una sola capa entrenado para estudiar el fenomeno del *grokking* en la tarea de suma modular con modulo 113. Lo publica Libor "Burny" Burian (Hypercurious Lab) como parte del proyecto *Faster Grokking of Modular Addition in Toy Transformers*, cuyo codigo esta disponible en GitHub.

No es un modelo de proposito general: es un juguete de investigacion (226.048 parametros, `d_model=128`, 4 cabezas, 1 capa) disenado para medir cuanto tarda una red en generalizar tras memorizar, y para analizar los circuitos que aprende. Su interes radica en el metodo de entrenamiento: Go-MUON con PolarExp-5 y K=4, recorte de filas (RowClip, c=4,0) y una perdida `log1p-CE`, sobre la arquitectura de referencia de Nanda et al. con entrenamiento en batch completo al 30 % de los pares.

El checkpoint corresponde a un piloto de cribado de una sola semilla (seed 101), con precision final de entrenamiento del 100,00 % y de test del 99,47 %, y un tiempo hasta grokking sostenido al 95 % de 30,97 s (48,483 ms/paso). Es relevante ahora como evidencia reproducible de que tecnicas de optimizacion tipo MUON pueden acelerar la aparicion de grokking en modelos pequenos, un area activa de interpretabilidad mecanistica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo `nanda_1l` (1 capa, `d_model`=128, 4 cabezas) |
| Parametros totales | 226.048 |
| Parametros activos | No aplica (modelo denso de 1 capa) |
| Longitud de contexto | No disponible (tarea de suma modular sobre cadenas cortas) |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch de investigacion) |
| Idiomas soportados | No aplica (no es un modelo de lenguaje natural; entrada y salida son numeros y tokens de la tarea `mod_add_nanda`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (no se declara safetensors ni GGUF; tamano del repo: 0,0 GB reportado) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de referencia de Nanda et al. para suma modular: un transformer de una sola capa con `d_model=128` y 4 cabezas de atencion, con 226.048 parametros en total. La tarea es `mod_add_nanda` con `modulus=113` y `train_fraction=0,3`, y se entrena con batch completo (`batch_size=None`) y `init_norm=None`, segun la ficha del autor.

El entrenamiento usa el metodo etiquetado como *Candidate A: Go-MUON (PolarExp-5, K=4) + RowClip (c=4,0) + log1p-CE*. Los violines de optimizacion Go-MUON y RowClip se combinan con una funcion de perdida `log1p_ce`, y no se indica RLHF ni DPO (no procede en esta tarea). El run es `S1-01_candA_go_muon_pe5_rowclip_s101`, dentro de la etapa `stage1` y la pista `1A`, con semilla 101.

Las metricas del autor son: `T_train99`=40 (pasos hasta el 99 % de precision en entrenamiento), `T_first95`=610 y `T_first99`=1460 (primeros pasos en superar el 95 % y 99 % en test), `T_sustained95`=610 y `T_sustained99`=no alcanzado (DNF). El tiempo de pared hasta grokking sostenido al 95 % es de 30,97 s a 48,483 ms por paso, y no se alcanzo el 99 % sostenido. No hubo colapsos tras el cruce (0) y la precision minima de test posterior al cruce fue del 98,60 %, con 100,00 % en entrenamiento y 99,47 % en test al final. Ocho ejemplos held-out de la ficha muestran aciertos con probabilidad top-1 de 1,0000, por ejemplo `41 + 81 (mod 113) = 9`.

## Capacidades

- Suma modular exacta con modulo 113 sobre pares de enteros en el rango de entrada de la tarea.
- Generalizacion a pares held-out tras la fase de grokking (precision de test 99,47 %).
- Analisis de interpretabilidad mecanistica: el checkpoint permite inspeccionar los circuitos de representacion (tipo Fourier) que emergen al aproximar la suma modular.
- Ultil como banco de pruebas para comparar optimizadores y funciones de perdida en regimenes de grokking.
- No realiza generacion de lenguaje natural, codigo, matematicas generales, vision, audio ni tool calling: fuera del alcance de un toy model.
- No soporta agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Reproduccion de experiments sobre grokking: se carga el checkpoint y se evalua sobre pares held-out para verificar que reproducen la precision de test del 99,47 % reportada por el autor.
- Comparacion de optimizadores: usar este run (Go-MUON + RowClip + log1p-CE) como linea base frente a AdamW u otros candidatos en la misma tarea `mod_add_nanda` con modulo 113 y 30 % de datos.
- Investigacion de interpretabilidad mecanistica: inspeccionar activaciones y pesos de la capa unica para buscar circuitos de Fourier significativos y estudiar como cambian antes y despues del cruce.
- Validacion de tecnicas de aceleracion: medir `T_first95` y tiempo de pared hasta grokking sostenido al 95 % (30,97 s) en distintos entornos GPU para cuantificar el coste de los pasos (48,483 ms/paso).
- Estudio de estabilidad post-grokking: analizar la ausencia de colapsos (0) y el minimo de precision de test del 98,60 % para caracterizar la robustez del regimen adquirido.
- Docencia y formacion: ejemplo compacto (226.048 parametros) de un fenomeno de generalizacion abrupta para cursos de deep learning o seminarios de interpretabilidad.
- Deteccion de regresiones en frameworks: usar el checkpoint como caso de prueba determinista (seed 101) al cambiar versiones de PyTorch o compiladores en un pipeline de entrenamiento.

## Benchmarks y rendimiento

Los datos de la ficha del autor se refieren a la tarea especifica `mod_add_nanda` (modulo 113, 30 % de entrenamiento), no a benchmarks estandar de lenguaje.

| Metrica | Valor |
|---|---|
| Precision final en entrenamiento | 100,00 % |
| Precision final en test | 99,47 % |
| Minimt de precision de test post-cruce | 98,60 % |
| `T_train99` (pasos) | 40 |
| `T_first95` (pasos) | 610 |
| `T_first99` (pasos) | 1460 |
| `T_sustained95` (pasos) | 610 |
| `T_sustained99` (pasos) | DNF |
| Tiempo de pared hasta grokking sostenido 95 % | 30,97 s |
| Tiempo de pared hasta grokking sostenido 99 % | DNF |
| Coste por paso | 48,483 ms/paso |
| Colapsos post-cruce (<95 %) | 0 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) porque el modelo no cubre dichas tareas.

## Requisitos de hardware

- VRAM estimada: irrelevante en la practica; con 226.048 parametros en float32 el checkpoint ocupa menos de 1 MB, por lo que la inferencia cabe comodamente en CPU o en cualquier GPU con 1 GB de VRAM.
- GPU recomendadas: ninguna en concreto; es un modelo de investigacion que se ejecuta en CPU o en GPU de consumo (RTX 3060, RTX 4090) sin optimizaciones especificas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama o TGI (no es un modelo de lenguaje en formato GGUF ni safetensors listo para esas herramientas). Se ejecuta como codigo PyTorch desde el repositorio del autor.
- Latencia y throughput estimados: la ficha reporta 48,483 ms/paso durante el entrenamiento, que es el dato operativo mas relevante. No hay medidas de latencia de inferencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastgrok-s1-01-candA-go-muon-nanda1l-p113` | 226.048 | Suma modular, modulo 113 | 99,47 % test; T_sustained95=610 pasos; 30,97 s hasta grokking 95 % | MIT | Hugging Face y GitHub del autor |
| Nanda et al., transformer 1 capa | Orden de 200 k en su configuracion de modulo 113 (no disponible el valor exacto en la informacion proporcionada) | Suma modular, modulo 113 | Grokking documentado en el paper, sin cifras de tiempo comparables aqui | MIT (repositorio de codigo, segun el autor) | GitHub del autor (`faster-grokking-of-modular-addition-in-toy-transformer`) |
| Otros candidatos del propio proyecto `fastgrok` (B, C, etc.) | No disponible | Suma modular, modulo 113 | No disponible en la informacion proporcionada | MIT | No disponible |

La comparativa con optimizadores alternativos (AdamW, variantes de MUON sin RowClip) no dispone de cifras en la informacion proporcionada, por lo que no se presentan numeros comparativos.

## Limitaciones y advertencias

- Ambito muy restringido: solo resuelve la tarea de suma modular con modulo 113 en el rango de entrada de la tarea; no es un modelo de lenguaje ni responde a prompts abiertos.
- Piloto de una sola semilla (seed 101): los tiempos `T_first95` y `T_sustained95` pueden variar entre ejecuciones; no hay estimaciones de varianza en la informacion disponible.
- `T_sustained99` y el tiempo de pared hasta el 99 % sostenido figuran como DNF: el modelo no alcanzo un grokking estable al 99 % en este run.
- Puede producir errores en pares fuera de la distribucion de entrenamiento; la precision final de test es del 99,47 %, no del 100 %, por lo que existe un pequeno porcentaje de fallos.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo no es apto para aplicaciones de produccion realistas por su alcance de juguete.
- No se declara version de PyTorch, dependencias exactas ni hardware de entrenamiento, lo que puede complicar la reproduccion fiel del run.
- Tamano del repo reportado como 0,0 GB: puede indicar que los pesos no estan subidos o que son muy pequenos; conviene verificar la disponibilidad real de los ficheros antes de intentar cargarlo.
- No hay informacion sobre idiomas, sesgos sociales ni riesgos de alucinacion en sentido linguistico porque el modelo no procesa lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/fastgrok-s1-01-candA-go-muon-nanda1l-p113
- Repositorio de codigo: https://github.com/BurnyCoder/faster-grokking-of-modular-addition-in-toy-transformer
- Paper de referencia (arquitectura `nanda_1l`): no disponible en la informacion proporcionada
- Blog o demo del autor: no disponible en la informacion proporcionada
