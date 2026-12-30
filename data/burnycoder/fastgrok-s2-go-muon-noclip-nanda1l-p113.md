# BurnyCoder/fastgrok-s2-go-muon-noclip-nanda1l-p113

## Resumen

BurnyCoder/fastgrok-s2-go-muon-noclip-nanda1l-p113 es un checkpoint de investigacion de un transformer "de juguete" (toy transformer) entrenado para la tarea de suma modular con modulo 113, dentro del proyecto *Faster Grokking of Modular Addition in Toy Transformers* de Libor "Burny" Burian (Hypercurious Lab). El modelo no es un modelo de lenguaje de proposito general, sino una sonda experimental para estudiar el fenomeno del grokking y la interpretabilidad mecanica en redes transformer pequenas.

El checkpoint corresponde a la ejecucion `S2-02_go_muon_pe5_noclip_lr0.08_wd0.25_s101`, que compara un optimizador Go-MUON (PolarExp-5, K=4, sin clipping de gradiente) frente a un control emparejado. Arquitectura `nanda_1l` con 1 capa, `d_model=128`, 4 cabezas de atencion y 226.048 parametros totales. Entrena con perdida `log1p_ce` sobre un `train_fraction=0.3` del espacio de pares (a, b) con modulo 113.

Es relevante ahora porque documenta metricas de convergencia muy concretas (T_train99=40 pasos, T_sustained95=560, 29,22 s hasta 95 % sostenido en test) y sirve como referencia reproducible para quien investiga tecnicas de aceleracion del grokking, regularizacion implicita del optimizador y formacion de circuitos de suma modular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 1 capa (`nanda_1l`), `d_model=128`, 4 cabezas de atencion |
| Parametros totales | 226.048 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (tarea de suma modular simbolica; secuencia corta) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo simbolico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch` en tags); artefactos concretos no disponibles en la informacion |

Datos adicionales de configuracion: `modulus=113`, `train_fraction=0.3`, `batch_size=None`, `seed=101`, metodo `Go-MUON (PolarExp-5, K=4, no-clip) + log1p-CE`, run ID `S2-02_go_muon_pe5_noclip_lr0.08_wd0.25_s101` (stage `stage2`, track `1A`).

## Arquitectura y entrenamiento

Transformer de una sola capa con dimension de modelo 128 y 4 cabezas, disenado especificamente para la tarea `mod_add_nanda` (suma modular con modulo primo 113). El entrenamiento se realiza sobre un 30 % de los pares de entrada, de modo que el modelo debe generalizar el algoritmo de suma modular al 70 % restante, lo que permite observar la transicion brusca de memorizacion a generalizacion caracteristica del grokking.

El metodo de optimizacion combina Go-MUON con variante PolarExp-5 y parametro K=4, sin gradient clipping, con tasa de aprendizaje 0,08 y weight decay 0,25, usando la funcion de perdida `log1p_ce`. La ejecucion esta disenada como control emparejado sin clipping frente a la ejecucion `S1-01` con coeficiente `c=4.0`. No se especifican en la informacion el numero total de tokens procesados ni la composicion detallada del dataset (solo el regimen de muestreo descrito).

## Capacidades

- Suma modular en modulo 113: dada una pareja (a, b) predice (a + b) mod 113.
- Generalizacion fuera del conjunto de entrenamiento (held-out) con precision final en test del 98,81 %.
- No dispone de generacion de texto, razonamiento general, codigo, matematicas fuera de la tarea definida, vision ni audio.
- No soporta tool calling ni function calling.
- No es un modelo para agentes ni multi-step reasoning.
- No tiene capacidades multilingues; trabaja sobre representaciones simbolicas de enteros y modulo.
- Capacidad especial: es una sonda de interpretabilidad mecanica, util para extraer circuitos y analizar el proceso de grokking.

## Casos de uso

- Estudio de grokking: replicar el experimento y comparar curvas de aprendizaje entre el control `S1-01` (con clipping, c=4.0) y esta ejecucion sin clipping, midiendo T_sustained95 y T_sustained99.
- Interpretabilidad mecanica: extraer activaciones de la unica capa y analizar los circuitos de Fourier que el transformer forma para implementar la suma modular inversa en modulo 113.
- Investigacion de optimizadores: evaluar el impacto de Go-MUON PolarExp-5 sin clipping sobre la velocidad de generalizacion, con datos concretos (40 pasos hasta el 99 % en train, 560 pasos hasta el 95 % sostenido en test).
- Validacion de metodologias de medida del grokking: usar los criterios T_first95/T_first99 y T_sustained95 frente a colapsos post-cruce (0 colapsos en esta ejecucion).
- Reproducibilidad de experimentos: el checkpoint pertenece a una ejecucion concreta (`S2-02`, seed 101) y sirve como referencia numerica para comparativas de variantes.
- Ensenanza de transformers: ejemplo minimo con 226.048 parametros y 1 capa para explicar atencion, embeddings posicionales y learnability de operaciones algebraicas.

## Benchmarks y rendimiento

Metricas reportadas por el autor en la model card:

| Metrica | Valor |
|---|---|
| Final train accuracy | 100,00 % |
| Final test accuracy | 98,81 % |
| T_train99 | 40 pasos |
| T_first95 / T_first99 | 560 / 630 |
| T_sustained95 / T_sustained99 | 560 / DNF |
| Wall-clock a 95 % sostenido / 99 % sostenido | 29,22 s / DNF |
| ms/step | 50,175 |
| Colapsos post-cruce (<95 %) | 0 (min post-crossover test acc 97,04 %) |

Ejemplos de salida en held-out vs ground truth (todos coinciden):

| Prompt | Prediccion | Ground truth | Top-1 prob. |
|---|---|---|---|
| `41 + 81 (mod 113) = 9` | 9 | 9 | 1,0000 |
| `16 + 33 (mod 113) = 49` | 49 | 49 | 1,0000 |
| `94 + 13 (mod 113) = 107` | 107 | 107 | 0,9999 |
| `39 + 21 (mod 113) = 60` | 60 | 60 | 1,0000 |
| `45 + 18 (mod 113) = 63` | 63 | 63 | 1,0000 |
| `29 + 41 (mod 113) = 70` | 70 | 70 | 0,9834 |
| `37 + 53 (mod 113) = 90` | 90 | 90 | 1,0000 |
| `109 + 26 (mod 113) = 22` | 22 | 22 | 1,0000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 226.048 parametros, por lo que ocupa del orden de megas en precision completa; no se han publicado mediciones.
- GPU recomendadas: cualquier GPU consumer actual resulta suficiente; el autor reporta 50,175 ms por paso en su entorno, sin especificar hardware.
- Cabe en cualquier GPU consumer (Incluidas integradas) y en CPU.
- Opciones de despliegue: no hay instrucciones oficiales de despliegue en la informacion; al ser un checkpoint PyTorch, cabria cargarlo con PyTorch directo. No se confirma soporte en vLLM, llama.cpp, Ollama ni TGI (son inferidores orientados a modelos de lenguaje, no aplicables a este caso).
- Latencia y throughput: tiempo de reloj hasta el 95 % sostenido reportado como 29,22 s, a 50,175 ms por paso, en el entorno del autor (no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BurnyCoder/fastgrok-s2-go-muon-noclip-nanda1l-p113 | 226.048 | Suma modular mod 113 | No aplica | Test acc 98,81 %, T_sustained95=560 | MIT | Hugging Face (0 descargas) |
| BurnyCoder, control `S1-01` (c=4.0, con clipping) | Misma arquitectura (`nanda_1l`) | Suma modular mod 113 | No aplica | No disponible en la informacion | MIT | Referenciado en el README |
| Transformers "nanda" de grokking de Nanda et al. | Arquitecturas equivalentes de 1 capa | Suma modular | No aplica | No disponible en la informacion | No disponible | Proyecto original (no enlazado en los datos) |

No disponemos de resultados de benchmarks del control `S1-01` ni de tercios modelos comparables en la informacion proporcionada, por lo que la comparativa queda limitada a la identidad de arquitectura y metodo.

## Limitaciones y advertencias

- El modelo resuelve una unica tarea: suma modular con modulo 113. No es utilizable fuera de ella.
- No es un modelo de lenguaje: no procesa texto libre, no soporta instrucciones ni dialogos.
- Riesgo de alucinacion en el sentido de predicciones erroneas fuera del dominio o de pares no vistos, pero sin aplicacion practica en produccion.
- Sesgos: no se han publicado evaluaciones de sesgos; el dominio es numerico y cerrado.
- Contexto: no aplica; las entradas son pares de enteros.
- Licencia MIT: permite uso comercial, modificacion y redistribucion sin restricciones salvo la preservacion del aviso de copyright.
- En inspeccion de la informacion, el repo aparece con tamano 0.0 GB y 0 descargas; el checkpoint es un artefacto de investigacion recien publicado y sin uso comunitario documentado.
- No hay garantia de reproducibilidad fuera del entorno del autor: solo se detallan seed, hiperparametros y ms/step, no hardware ni la totalidad del procedimiento.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/fastgrok-s2-go-muon-noclip-nanda1l-p113
- Repositorio de codigo: https://github.com/BurnyCoder/faster-grokking-of-modular-addition-in-toy-transformer
- Paper o blog: no disponible
- Demo: no disponible
