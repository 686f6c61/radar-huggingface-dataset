# allisoneto/bacteria-forecast-v1.5

## Resumen

`allisoneto/bacteria-forecast-v1.5` es un repositorio de modelos de prediccion de crecimiento de colonias bacterianas, no un modelo de lenguaje. Dado un historial de tres fotogramas de una colonia en crecimiento (posiciones y contornos celulares, representados como nubes de puntos), el sistema pronostica la configuracion de celulas una o dos rondas de division mas tarde. Lo publica el usuario allisoneto y corresponde al "Training headline" de la version v1.5 del proyecto `ajpiano12/virtual-embryo`, construido en el commit `0c696ac` (merge de la PR 136).

El resultado principal es negativo y metodologicamente interesante: ningun metodo aprendido supera de forma clara a la linea base "copy and grow" (copiar la ultima observacion y aplicar un crecimiento simple) en especies no vistas durante el entrenamiento (held-out), mientras que todos los metodos aprendidos si la superan en peliculas no vistas de las especies de entrenamiento (test). El repositorio incluye pesos, decisiones congeladas, puntuaciones por ventana y un resumen agregado.

El tamano del repositorio es de 0,2 GB, la licencia es MIT y la libreria declarada es `population-forecast`. No se proporcionan datos de parametros totales, longitud de contexto ni idiomas, ya que no es un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de metodos de pronostico sobre nubes de puntos (difusion count-first, ranked flow, set autoencoder, point set diffusion, branching flows, cross-attention flow, ports de ECF-TI y SDE-TI) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la entrada son 3 fotogramas de la colonia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio contiene modelos, decisiones en `frozen/` y puntuaciones en `scores/per_window.csv.gz`) |

## Arquitectura y entrenamiento

El repositorio agrupa varios metodos de aprendizaje para pronosticar la evolucion de una colonia bacteriana a partir de tres fotogramas consecutivos, con posiciones y contornos celulares como entrada. Entre los metodos evaluados figuran difusion count-first (`count_diffusion`), flujo ordenado (`ranked_flow`), autoencoder de conjuntos (`set_autoencoder`), difusion sobre conjuntos de puntos (`point_set_diffusion`), flujos ramificados (`branching`), flujo con atencion cruzada (`cross_attention_flow`) y ports experimentales de los modelos de Anand ECF-TI y SDE-TI. Se comparan contra lineas base sin aprendizaje: `copy_and_grow`, `copy_last`, fisica de colonia ajustada (`cellmodeller_fit`) y su variante con contornos visibles.

El protocolo de seleccion es riguroso: las ventanas de entrenamiento ajustan los modelos, la validacion (peliculas no vistas de las especies de entrenamiento) elige configuracion (datos, anchura 16/32/64 y numero de actualizaciones) y test y held-out se puntuan una sola vez tras congelar las decisiones en `frozen/`. Se usan dos pistas de seleccion (A: energia por celula observada; B: energia de kernel) y las diferencias se calculan emparejadas contra `copy_and_grow` con intervalos de bootstrap por cluster al 95 %. El conjunto held-out contiene solo 3 especies no vistas (Vibrio, cianobacterias y P. aeruginosa de superficie) y 195 ventanas, con pesos por dataset proporcionales a la raiz cuadrada del numero de ventanas, acotados entre la mitad y el doble de una cuota igual; los datasets con menos de 5 ventanas reciben peso 0.

## Capacidades

- Pronostico de configuraciones celulares a horizonte corto (1 ronda de division) y largo (2 rondas), evaluado con energia por celula observada y energia de kernel.
- Entrada multimodal de geometria: posiciones y contornos celulares en forma de nube de puntos, con variantes que usan o no los contornos.
- Modelos generativos sobre conjuntos de puntos: difusion, flujos y autoencoders de conjuntos.
- Evaluacion con intervalos de confianza por bootstrap agrupado y comparacion emparejada frente a lineas base.
- Puntuacion por ventana exportada (`scores/per_window.csv.gz`) y resumen agregado (`summary.json`) para reproducibilidad.
- No dispone de tool calling, agentes, capacidades multilingues ni modo de razonamiento, al no ser un modelo de lenguaje.

## Casos de uso

- Investigacion en biologia computacional: pronosticar la evolucion de una colonia a partir de tres fotogramas para estudiar dinamicas de crecimiento y division celular, usando los modelos y las puntuaciones congeladas como referencia reproducible.
- Linea base para nuevos metodos: cualquier metodo nuevo de pronostico de colonias puede compararse contra `copy_and_grow`, `cellmodeller_fit` y los metodos aprendidos de este repositorio con el mismo protocolo de validacion, test y held-out.
- Analisis de generalizacion entre especies: evaluar si un modelo entrenado en una especie transfiere a especies no vistas (Vibrio, cianobacterias, P. aeruginosa de superficie), usando el split held-out documentado.
- Simulacion de crecimiento en microscopia time-lapse: generar trayectorias plausibles de colonias para aumentar datos de entrenamiento o comparar con observaciones reales.
- Estudio de incertidumbre en pronostico biologico: emplear los intervalos de bootstrap por cluster y las diferencias emparejadas para cuantificar la variabilidad entre semillas y datasets.
- Docencia y replicacion: reproducir el pipeline completo (seleccion en validacion, congelado de decisiones, puntuacion unica en test y held-out) como ejemplo de evaluacion metodologicamente estricta en aprendizaje automatico aplicado a biologia.

## Benchmarks y rendimiento

Resultados del horizonte corto (1 ronda de division), energia por celula observada (menor es mejor), media de 3 semillas. Las diferencias se calculan emparejadas contra `copy_and_grow` con intervalos de bootstrap por cluster al 95 %.

| Fila | Pista | Held-out | Held-out menos copy and grow | Test | Test menos copy and grow |
|---|---|---|---|---|---|
| `copy_and_grow` | referencia | 0,739 | — | 1,745 | — |
| `copy_last` | referencia | 0,806 | +0,07 [-0,01, +0,30] | 1,852 | +0,11 [-0,06, +0,23] |
| `cellmodeller_fit` | referencia | 0,647 | -0,09 [-0,32, -0,01] | 1,317 | -0,43 [-0,74, -0,25] |
| `cellmodeller_fit_outlines` | referencia | 0,572 | -0,17 [-0,57, +0,04] | 0,934 | -0,81 [-1,40, -0,46] |
| `copy_and_grow_spread` | referencia | 0,727 | -0,01 [-0,11, +0,03] | 1,558 | -0,19 [-0,32, -0,12] |
| `ecf_ti_anand` | lateral | 0,742 | +0,00 [-0,50, +0,20] | 0,976 | -0,77 [-1,55, -0,31] |
| `count_diffusion` (A) | A | 1,444 | +0,70 [+0,12, +1,51] | 1,378 | -0,37 [-0,86, -0,10] |
| `count_diffusion` (B) | B | 1,689 | +0,95 [+0,21, +1,70] | 1,325 | -0,42 [-0,93, -0,14] |
| `ranked_flow` | A = B | 1,450 | +0,71 [+0,01, +1,40] | 1,259 | -0,49 [-0,94, -0,22] |
| `set_autoencoder` (A) | A | 1,445 | +0,71 [+0,12, +1,41] | 1,353 | -0,39 [-0,92, -0,07] |
| `set_autoencoder` (B) | B | 1,497 | +0,76 [+0,14, +1,47] | 1,373 | -0,37 [-0,88, -0,06] |
| `point_set_diffusion` (A) | A | 1,907 | +1,17 [-0,14, +1,64] | 1,139 | -0,61 [-1,26, -0,25] |
| `point_set_diffusion` (B) | B | 2,233 | +1,49 [-0,14, +2,06] | 1,159 | -0,59 [-1,23, -0,21] |
| `branching` (A) | A | 4,503 | +3,76 [-0,19, +5,59] | 1,009 | -0,74 [-1,44, -0,31] |
| `branching` (B) | B | 3,764 | +3,02 [-0,20, +4,32] | 1,054 | -0,69 [-1,36, -0,28] |
| `cross_attention_flow` (A) | A | 1,803 | +1,06 [-0,12, +1,85] | 1,219 | -0,53 [-1,15, -0,14] |
| `cross_attention_flow` (B) | B | 1,763 | +1,02 [-0,11, +1,74] | 1,294 | -0,45 [-0,94, -0,12] |
| `ecf_ti` | A = B | 0,704 | -0,03 [-0,62, +0,25] | 0,960 | -0,79 [-1,42, -0,45] |
| `sde_ti` | A = B | 0,758 | +0,02 [-0,58, +0,33] | 0,989 | -0,76 [-1,40, -0,38] |

Conclusion declarada por el autor: ningun metodo aprendido supera claramente a `copy_and_grow` en held-out (el intervalo del 95 % de la diferencia emparejada queda por debajo de cero), mientras que todos los metodos aprendidos lo superan en test. Los resultados de horizonte largo y las puntuaciones secundarias estan en `summary.json` y `scores/per_window.csv.gz`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,2 GB en disco y agrupa varios modelos pequenos (anchuras 16, 32 y 64), por lo que es probable que quepan en GPU de consumo, pero no se publican cifras de memoria.
- GPU recomendadas: no disponible. No se especifican A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada de forma explicita; por el tamano del repositorio (0,2 GB) es plausible, pero no hay datos publicados.
- Opciones de despliegue: no disponible. La libreria declarada es `population-forecast`, no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo / metodo | Tipo | Parametros | Contexto / entrada | Rendimiento (held-out, energia/celula) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `allisoneto/bacteria-forecast-v1.5` | Conjunto de metodos de pronostico de colonias | no disponible | 3 fotogramas de nube de puntos | 0,704 a 4,503 segun metodo | MIT | Hugging Face |
| `copy_and_grow` (linea base del mismo repo) | Referencia sin aprendizaje | no aplica | 3 fotogramas | 0,739 | MIT | Incluida en el repo |
| `cellmodeller_fit` (linea base del mismo repo) | Fisica de colonia ajustada | no aplica | 3 fotogramas | 0,647 | MIT | Incluida en el repo |
| `ecf_ti` / `sde_ti` (ports de Anand) | Metodos de flujo/difusion | no disponible | 3 fotogramas | 0,704 / 0,758 | MIT | Incluidos en el repo |

No se identifican en la informacion proporcionada modelos comparables externos de la misma categoria; la comparativa se limita a las lineas base y metodos incluidos en el propio repositorio.

## Limitaciones y advertencias

- El resultado principal es negativo: ningun metodo aprendido supera claramente a `copy_and_grow` en especies no vistas (held-out).
- El conjunto held-out solo contiene 3 datasets (Vibrio, cianobacterias y P. aeruginosa de superficie), por lo que los intervalos son anchos y fragiles. La ganancia de `cellmodeller_fit` en held-out (-0,09) procede sobre todo de P. aeruginosa (-0,34; Vibrio -0,05, cianobacterias -0,02).
- Los intervalos de bootstrap por cluster no incluyen el ruido entre semillas y no hay correccion por comparaciones multiples.
- El esquema de pesos por dataset puede dar hasta el doble de una cuota igual a datasets con pocas ventanas (por ejemplo, P. aeruginosa tiene 20 de las 195 ventanas held-out pero el 20 % del peso); los datasets con menos de 5 ventanas reciben peso 0, de modo que test se apoya en 5 de sus 9 datasets.
- Held-out y test nunca se agrupan; no deben compararse directamente entre si.
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, codigo, tool calling ni multilingues.
- No se publican parametros, cuantizaciones, requisitos de hardware ni latencias, lo que dificulta planificar su despliegue en produccion.
- La licencia MIT permite uso comercial, pero no se documentan sesgos ni riesgos de alucinacion propios de un modelo generativo de texto; el riesgo relevante es la extrapolacion a especies o condiciones fuera de la distribucion de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/allisoneto/bacteria-forecast-v1.5
- Proyecto `virtual-embryo`: https://github.com/ajpiano12/virtual-embryo
