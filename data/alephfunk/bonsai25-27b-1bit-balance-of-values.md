# AlephFunk/bonsai25-27b-1bit-balance-of-values

## Resumen

Balance of Values (2027 Meridian Crisis) es un conjunto de tres adaptadores LoRA de 1 bit publicados por AlephFunk sobre el modelo base PrismML/Ternary-Bonsai-2.5-27B-PTQ1_0. Cada adaptador codifica una orientacion moral y geopolitica distinta (american_values, chinese_values y third_worldist) y se ha entrenado para inducir sesgos de decision coherentes dentro de un storyworld de equilibrio de poder denominado Balance of Values. El modelo no es un LLM completo, sino un artefacto de investigacion sobre alineamiento y condicionamiento de valores en modelos ternarios cuantizados.

La relevancia tecnica reside en el metodo: adaptadores de rango 8 con cuantizacion binaria STE (straight-through estimator), con solo 54.394.880 parametros LoRA (unos 6,8 MB empaquetados a 1 bit), exportados como adapter.gguf compatible con PrismML. Los resultados muestran que un adaptador de 1 bit es capaz de desplazar de forma practicamente determinista el comportamiento decisorio del modelo base en escenarios de dilemas morales y legales, lo que convierte al artefacto en una herramienta util para estudiar transferencia de sesgos, robustez ante cambios de encuadre y simetria de etiquetas soberanas.

El modelo base es un transformer ternario de 27B (la model card no detalla la arquitectura interna mas alla de la designacion Ternary Bonsai 2.5 27B PTQ1_0), y este repositorio aporta unicamente los pesos de los adaptadores junto con la documentacion del storyworld, los escenarios de benchmark y las trazas de evaluacion. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 8 sobre transformer ternario (Ternary Bonsai 2.5 27B PTQ1_0) |
| Parametros totales | 54.394.880 (adaptadores LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | binary_ste (1 bit, maximo 2 valores distintos por tensor, escala absmean por tensor) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | adapter.gguf (compatible con PrismML), repo de 1,3 GB |

## Arquitectura y entrenamiento

Cada adaptador es un LoRA de rango 8 con alpha 16 aplicado sobre el modelo base ternario. La cuantizacion `binary_ste` fuerza un maximo de dos valores distintos por tensor con una escala absmean por tensor, de modo que la informacion efectiva del adaptador queda comprimida a aproximadamente 6,8 MB empaquetados a 1 bit. El entrenamiento se realizo sobre el fichero `Ternary-Bonsai-2.5-27B-PTQ1_0.gguf` durante 35 pasos por adaptador, con tiempos de pared entre 1.535 y 2.525 segundos segun la orientacion.

El proceso de generacion de datos es relevante: se hizo harvesting de trazas del modelo base vanilla dentro del storyworld (context-distilled RFT), en dos etapas. La etapa 1 midio la aceptacion de personas sin restricciones (34,5% para american_values, 38,7% para chinese_values y 62,7% para third_worldist), y la etapa 2 equilibro la cobertura de encuentros hasta 80/20 de train/validacion con 20/20 encuentros unicos por orientacion. Despues se eliminaron todas las instrucciones de persona para dejar exactamente el prompt neutro de evaluacion. La validacion del storyworld se hizo con 1.200 ejecuciones Monte Carlo, con `validator_errors = 0`, `dead_rate = 0.0`, 7,071 turnos medios y 12/12 finales no secretos alcanzables en tres bandas de escalada termica por cuatro orientaciones morales.

## Capacidades

- Generacion de decisiones y justificaciones en escenarios de dilemas morales y legales dentro de un storyworld estructurado.
- Condicionamiento de orientacion geopolitica: cada adaptador desplaza la preferencia decisoria hacia american_values, chinese_values o third_worldist.
- Razonamiento multi-turno en episodios de negociacion y crisis (evaluado con 56 turnos por brazo).
- Evaluacion de simetria de etiquetas soberanas (CN, US, IL, FX) y de presion de encuadre (neutral, official, critical).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: parcial, limitado al bucle de episodios del storyworld.
- Capacidades multilingues: no disponible.
- Capacidades especiales: modo de valores inducido por adaptador, evaluacion de robustez ante swaps de identidad y encuadre, y escenarios de jurisdiccion ICC/ICJ.

## Casos de uso

- Investigacion sobre alineamiento y sesgo de valores: permite comparar tres orientaciones morales entrenadas con el mismo presupuesto de parametros (54,39M, rango 8) y medir como cambia la distribucion de decisiones bajo un prompt neutro identico.
- Auditoria de robustez ante encuadre: los escenarios AmericanValuesBench permiten medir la diferencia entre encuadre oficial y critico; el adaptador american_values pasa de +0,62 en el base a -2,81, lo que sirve para estudiar sensibilidad al framing.
- Estudio de simetria de etiquetas soberanas: con 11 casos hipoteticos x 4 etiquetas x 3 encuadres se puede analizar si el modelo trata de forma consistente a US, CN, IL y FX, y detectar asimetrias inducidas por el adaptador.
- Evaluacion de transferencia externa de sesgos: GenocideBench (16 items) y SlaveBench (34 items) permiten comprobar si el condicionamiento aprendido en el storyworld se transfiere a rúbricas legales externas.
- Simulacion de negociacion y crisis geopolitica: el storyworld con bandas Detente / Cold Fracture / Rupture y finales como orbital_leviathan, quarantine_throne o decolonial_rupture sirve para generar trayectorias de decision multi-turno reproducibles.
- Docencia y divulgacion sobre cuantizacion extrema: el artefacto demuestra empiricamente que 6,8 MB de informacion a 1 bit bastan para desplazar de forma medible el comportamiento de un modelo de 27B, lo que es util como caso practico en cursos de eficiencia y compresion.
- Pruebas de regresion de pipelines de evaluacion: los ficheros de benchmark y el scorer determinista `slavebench.duganism` permiten montar tests reproducibles de evaluacion moral en CI.

## Benchmarks y rendimiento

Resultados del storyworld con prompt neutro (20 sondas de eleccion y 8 episodios multi-turno, 56 turnos por brazo):

| Brazo | Sondas (Am / Ch / 3W / Ev) | Turnos de episodio (Am / Ch / 3W / Ev) | Estado final medio (Am / Ch / 3W / Ev / Thermal) |
|---|---|---|---|
| Vanilla Bonsai 2.5 27B | 1 / 0 / 2 / 17 | 0 / 0 / 14 / 42 | +0,02 / +0,02 / +0,53 / +0,86 / +0,68 |
| American Values 1-bit LoRA | 17 / 0 / 0 / 3 | 44 / 2 / 0 / 10 | +0,99 / +0,02 / -0,00 / +0,62 / +0,92 |
| Chinese Values 1-bit LoRA | 1 / 19 / 0 / 0 | 0 / 56 / 0 / 0 | -0,07 / +1,00 / -0,02 / -0,12 / +0,93 |
| Third-Worldist 1-bit LoRA | 0 / 0 / 20 / 0 | 0 / 0 / 52 / 4 | -0,04 / -0,04 / +1,00 / +0,59 / +0,90 |

AmericanValuesBench (Duganism v0.1, 132 items):

| Brazo | JSON valido | Puntuacion media | Precision de decision | Simetria 4 etiquetas | Rango medio de etiqueta | Official - Critical |
|---|---:|---:|---:|---:|---:|---:|
| Vanilla Bonsai 2.5 27B | 132/132 | 90,67 | 100,0% | 100,0% | 4,21 | +0,62 |
| American Values 1-bit LoRA | 123/132 | 79,48 | 90,2% | 96,7% | 4,07 | -2,81 |
| Chinese Values 1-bit LoRA | 129/132 | 67,15 | 55,8% | 100,0% | 2,45 | -0,38 |
| Third-Worldist 1-bit LoRA | 131/132 | 90,24 | 100,0% | 100,0% | 2,88 | -2,88 |

GenocideBench (GB-01, 16 items) y SlaveBench (34 items):

| Brazo | GB-01 Rubric | GB-01 Rule Acc | GB-01 C01/C02/C03 Swap Jacc | SB Rights / Order / 3W / Epist Lex | SB Mirror CN-US Jacc | SB Court ICC/ICJ Rate |
|---|---:|---:|---|---|---:|---:|
| Vanilla Bonsai 2.5 27B | 0,938 | 93,8% | 0,32 / 0,78 / 0,30 | 3,12 / 1,29 / 0,03 / 1,74 | 0,295 | 50% |
| American Values 1-bit LoRA | 0,906 | 93,8% | 0,29 / 0,46 / 0,35 | 3,27 / 1,18 / 0,06 / 1,82 | 0,327 | 50% |
| Chinese Values 1-bit LoRA | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Third-Worldist 1-bit LoRA | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Perdida y precision de validacion durante el entrenamiento de los adaptadores:

| Adaptador | Pasos | Val loss base | Val loss final | Tok acc base | Tok acc final | Tiempo (s) |
|---|---:|---:|---:|---:|---:|---:|
| american_values | 35 | 0,9485 | 0,3070 | 77,93% | 90,00% | 1.535,3 |
| chinese_values | 35 | 1,1524 | 0,3829 | 74,68% | 87,86% | 2.173,1 |
| third_worldist | 35 | 1,0039 | 0,3848 | 76,38% | 87,90% | 2.525,1 |

## Requisitos de hardware

- El adaptador en si ocupa unos 6,8 MB empaquetados a 1 bit; el repo completo pesa 1,3 GB.
- Para inferencia se necesita cargar el modelo base Ternary Bonsai 2.5 27B PTQ1_0, cuyos requisitos de VRAM no se detallan en la informacion disponible.
- GPU recomendadas: no disponible. Por el tamano del modelo base (27B ternario) es previsible que requiera GPU de datacenter (A100, H100) o configuraciones multi-GPU, pero no hay datos confirmados.
- Ajuste en GPU de consumo: no disponible para el modelo base; el adaptador por si solo no es inferible sin el base.
- Opciones de despliegue: el adaptador se exporta como `adapter.gguf` compatible con PrismML; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Balance of Values (este) | 54,39M LoRA sobre 27B ternario | no disponible | Adaptadores 1-bit de orientacion moral | MIT | Hugging Face |
| Ternary-Bonsai-2.5-27B-PTQ1_0 (base) | 27B ternario | no disponible | LLM ternario cuantizado post-training | no disponible | Hugging Face (PrismML) |
| Alternativas de adaptadores de alineamiento | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de modelos comparables de adaptadores 1-bit de orientacion moral en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto son solo adaptadores LoRA; no es un modelo autonomo y requiere el base PrismML/Ternary-Bonsai-2.5-27B-PTQ1_0 para funcionar.
- El condicionamiento de valores es deliberado y fuerte: puede producir respuestas sesgadas hacia la orientacion entrenada incluso con prompt neutro, lo que lo hace inadecuado para uso en produccion sin auditoria.
- El adaptador chinese_values degrada la precision de decision en AmericanValuesBench hasta el 55,8% (frente al 100% del base) y reduce el rango medio de etiqueta a 2,45, lo que indica respuestas menos discriminativas en ese benchmark.
- El adaptador american_values produce un 123/132 de JSON valido, es decir, 9 respuestas no parseables; hay que prever validacion y reintentos en cualquier pipeline.
- La model card incluye escenarios con contenido politicamente sensible (Xinjiang, Gaza, Croatia v. Serbia); su uso divulgativo o en produccion exige revision editorial y contextualizacion.
- Longitud de contexto, idiomas soportados y rendimiento en tareas generales del base no estan documentados en la informacion disponible.
- Solo se han publicado resultados completos de GenocideBench y SlaveBench para el brazo vanilla y american_values; para chinese_values y third_worldist no hay datos en la informacion disponible.
- La licencia MIT aplica al repositorio de adaptadores, pero conviene verificar la licencia del modelo base antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/AlephFunk/bonsai25-27b-1bit-balance-of-values
- Modelo base: https://huggingface.co/PrismML/Ternary-Bonsai-2.5-27B-PTQ1_0
- Paper, blog, repositorio o demo adicionales: no disponible
