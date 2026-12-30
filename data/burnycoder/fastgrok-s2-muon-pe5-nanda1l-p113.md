# BurnyCoder/fastgrok-s2-muon-pe5-nanda1l-p113

## Resumen

`fastgrok-s2-muon-pe5-nanda1l-p113` es un checkpoint de investigacion publicado por BurnyCoder (Libor "Burny" Burian, Hypercurious Lab) dentro del proyecto *Faster Grokking of Modular Addition in Toy Transformers*. No es un modelo de proposito general: es un transformer de juguete de una sola capa y 226.048 parametros entrenado para resolver sumas modulares con modulo 113 bajo un regimen de entrenamiento parcial (solo el 30 % de las combinaciones vistas durante el entrenamiento), disenado para estudiar el fenomeno del grokking y sus mecanismos internos.

Su interes es experimental, no aplicado. El checkpoint documenta una evolucion concreta del optimizador Muon (variante PolarExp-5, `lr=0.04`, `wd=0.2`, `aux=4e-3`) combinado con una perdida `log1p-CE`, que alcanza una precision de test sostenida del 95 % en 2.100 pasos (56,88 s de reloj) y del 99 % en 2.200 pasos (59,59 s), con cero colapsos posteriores al cruce y una precision final de train/test del 100 % / 100 %.

La relevancia radica en que sirve como referencia reproducible de interpretabilidad mecanistica: permite analizar la formacion de circuitos de Fourier en transformers pequenos, comparar optimizadores de forma controlada y validar tecnicas de aceleracion del grokking con un coste computacional minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 1 capa (`nanda_1l`), `d_model=128`, 4 cabezas de atencion |
| Parametros totales | 226.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo simbolico; tarea de aritmetica modular, no lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (según tags del repositorio; no se detalla el fichero concreto) |

## Arquitectura y entrenamiento

Se trata de un transformer de una unica capa con dimension de modelo 128 y 4 cabezas de atencion (32 dimensiones por cabeza), con 226.048 parametros en total. La tarea es `mod_add_nanda`: suma de dos enteros modulo 113, con `train_fraction=0.3` y `batch_size=None`. El objetivo de entrenamiento es `log1p_ce`, una variante de entropia cruzada con transformacion logaritmica.

El run identificado como `S2-02_muon_pe5_lr0.04_wd0.2_alr4e-3_s101` (etapa `stage2`, track `1A`, semilla 101) emplea el optimizador Muon con la variante PolarExp-5, tasa de aprendizaje 0.04, decaimiento de peso 0.2 y `aux=4e-3`. Segun la model card, se trata de un baseline Muon con rejilla expandida simetrica (Rev. 3). No se documenta en la informacion disponible el numero total de tokens de entrenamiento ni la composicion del dataset mas alla del modulo y la fraccion de entrenamiento.

Las metricas registradas son: `T_train99` = 50 pasos, `T_first95` = 2.100, `T_first99` = 2.200, `T_sustained95` = 2.100 y `T_sustained99` = 2.200; tiempo hasta precision sostenida del 95 % / 99 % de 56,88 s / 59,59 s a 26,259 ms por paso; y ningun colapso posterior al cruce (precision de test minima post-cruce del 99,02 %).

## Capacidades

- Aritmetica modular exacta: calcula `a + b (mod 113)` para el rango completo de operandos, con un 100 % de precision de test reportada en el conjunto retenido.
- Generalizacion fuera de la distribucion de entrenamiento: entrena con el 30 % de las combinaciones y generaliza al 70 % restante tras el cruce de grokking.
- Salida con distribucion de probabilidad verificable: la model card reporta probabilidad top-1 de 1,0000 en los ocho ejemplos retenidos mostrados.
- Utilidad para interpretabilidad mecanistica: el checkpoint es analizable en terminos de circuitos de Fourier y representaciones internas, al ser un modelo de una sola capa.
- No dispone de generacion de lenguaje natural, codigo, vision, tool calling, capacidad de agentes, modo de razonamiento ni soporte multilingue: es un modelo simbolico de un unico dominio.

## Casos de uso

- Reproduccion de experimentos de grokking: permite verificar en minutos (menos de 60 s de reloj hasta precision sostenida del 99 %) los resultados del trabajo *Faster Grokking of Modular Addition in Toy Transformers* sin reentrenar.
- Estudio de interpretabilidad mecanistica: su tamano de 226.048 parametros y una sola capa facilitan el analisis de pesos por cabezas y la identificacion de representaciones trigonometricas (circuitos de Fourier) responsables de la suma modular.
- Comparacion de optimizadores: sirve como linea base Muon (PolarExp-5) frente a AdamW y otras variantes en la misma tarea, rejilla y semilla, aislando el efecto del optimizador.
- Investigacion sobre perdidas alternativas: la perdida `log1p-CE` puede contrastarse con entropia cruzada estandar manteniendo arquitectura, datos y presupuesto de pasos.
- Validacion de tecnicas de aceleracion del entrenamiento: la metrica `T_sustained95` (2.100 pasos) y el tiempo por paso (26,259 ms) permiten medir mejoras de implementacion o de hiperparametros de forma objetiva.
- Docencia y formacion: ejemplo minimo y reproducible de un transformer completo, con codigo publico, para explicar atencion, entrenamiento y generalizacion tardia en un entorno de coste practicamente nulo.

## Benchmarks y rendimiento

Los unicos datos disponibles son los registrados por el autor en la model card; no se han publicado comparativas con otros modelos en la informacion proporcionada.

| Metrica | Valor |
|---|---|
| Precision final de train | 100,00 % |
| Precision final de test | 100,00 % |
| T_train99 (pasos) | 50 |
| T_first95 / T_first99 (pasos) | 2.100 / 2.200 |
| T_sustained95 / T_sustained99 (pasos) | 2.100 / 2.200 |
| Tiempo hasta precision sostenida 95 % / 99 % | 56,88 s / 59,59 s |
| Tiempo por paso | 26,259 ms |
| Colapsos post-cruce (precisión < 95 %) | 0 |
| Precision de test minima post-cruce | 99,02 % |

Ejemplos retenidos reportados (todos con probabilidad top-1 de 1,0000): `41 + 81 (mod 113) = 9`, `16 + 33 = 49`, `94 + 13 = 107`, `39 + 21 = 60`, `45 + 18 = 63`, `29 + 41 = 70`, `37 + 53 = 90`, `109 + 26 = 22`.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 226.048 parametros en precision completa ocupan menos de 1 MB; con buffers y activaciones asociadas, el consumo practico es inferior a 100 MB incluso en CPU.
- GPU recomendadas: cualquier GPU consumer, incluida una RTX 4090, o incluso GPU de gama baja y portatiles; el entrenamiento reportado a 26,259 ms por paso es compatible con hardware modesto. No se especifica la GPU empleada en el run documentado.
- Cabe holgadamente en cualquier GPU consumer, y tambien en CPU (entrenamiento de menos de un minuto hasta precision sostenida del 99 % segun la model card).
- Opciones de despliegue: PyTorch es el entorno natural (el codigo de referencia esta en el repositorio de GitHub del autor). No se documentan soportes de vLLM, llama.cpp, Ollama o TGI, que carecen de sentido para un modelo simbolico de este tamano.
- Latencia y throughput: el unico dato registrado es 26,259 ms por paso de entrenamiento; no se reportan mediciones de latencia ni throughput de inferencia.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos de la misma tarea. Honestamente, no hay cifras para construir una tabla: ni el repositorio ni la model card incluyen resultados de alternativas (AdamW, otros transformers de juguete de Nanda et al. o variantes de Muon) medidos en esta misma configuracion.

| Modelo | Parametros | Contexto | Rendimiento en `mod_add_nanda` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastgrok-s2-muon-pe5-nanda1l-p113` (BurnyCoder) | 226.048 | no disponible | 100 % test; T_sustained99 = 2.200 pasos | MIT | Hugging Face + GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio unico y restringido: solo resuelve sumas modulares con modulo 113; cualquier otra tarea (lenguaje natural, codigo, matematicas fuera de este modulo) queda fuera de su ambito.
- No es un modelo de proposito general: no dispone de tokenizador de lenguaje natural, ni de capacidades conversacionales, de vision o de uso de herramientas.
- Riesgo de interpretar su precision del 100 % como una medida de capacidad linguistica: es una precision sobre una tarea simbolica de juguete con 113 clases de salida.
- Estado de investigacion: checkpoint de "toy transformer" con fines de estudio; no hay documentacion sobre sesgos, robustez o comportamiento fuera de la rejilla entrenada.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; al ser codigo de investigacion, no existe soporte ni garantia alguna.
- Verosimilitud del dato: las cifras (100 % en train y test, 0 colapsos) provienen exclusivamente de la model card del autor, sin evaluacion independiente publicada; conviene replicarlas antes de citarlas.
- Tamano del repo reportado como 0.0 GB, por lo que los pesos concretos y su formato exacto no se detallan en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/fastgrok-s2-muon-pe5-nanda1l-p113
- Repositorio de codigo: https://github.com/BurnyCoder/faster-grokking-of-modular-addition-in-toy-transformer
- No se han encontrado otros enlaces (paper, blog o demo) en la informacion disponible.
