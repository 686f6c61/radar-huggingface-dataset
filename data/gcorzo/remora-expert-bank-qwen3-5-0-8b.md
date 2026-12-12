# gcorzo/remora-expert-bank-qwen3.5-0.8b

## Resumen

Remora expert bank para Qwen3.5-0.8B-Base no es un modelo en si, sino un banco de tres expertos aditivos de bajo rango (36.864 parametros totales, 691 KB en `deltas.safetensors`) que se acoplan a cuatro capas del modelo base `Qwen/Qwen3.5-0.8B-Base`. Lo desarrolla el usuario gcorzo como artefacto de investigacion sobre aprendizaje continuo sin reentrenamiento del modelo base. La idea central es la composicion: varios comportamientos pueden coexistir sobre un mismo modelo congelado, y anadir uno nuevo cuesta 250 pasos de entrenamiento y un fichero de 691 KB en lugar de un checkpoint completo.

El mecanismo es una alternativa ligera a LoRA: cada experto es un producto `u @ v` de rango 4 con `u` inicializado a cero y `v` con valores aleatorios pequenos, de modo que un experto sin entrenar es una operacion nula. La combinacion entre expertos se realiza mediante una compuerta por token basada en similitud coseno entre el estado oculto y una clave `k_e` fija por experto, con `softmax(cos(h, k_e) / 0.05)`. No hay router entrenable ni parametros adicionales en la compuerta.

Es relevante ahora porque documenta un resultado negativo util (un router entrenable de la misma forma rinde peor y olvida mas) y porque demuestra que una compuerta sin parametros puede superar a la suma directa de deltas en estabilidad fuera de distribucion. El artefacto es puramente de investigacion: tres tareas de clasificacion en ingles (SST-2, AG News, TREC) con truncamiento a 96 tokens y sin evaluacion de seguridad ni multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Banco de expertos aditivos de bajo rango (rank 4) sobre proyecciones residuales de un transformer; compuerta por similitud coseno |
| Parametros totales | 36.864 (12.288 por experto) |
| Parametros activos | no disponible (no es MoE; se aplican deltas por capa segun compuerta) |
| Longitud de contexto | no disponible (evaluado con truncamiento a 96 tokens) |
| Tipos de cuantizacion | no disponible (deltas en float32; base en bf16 en cluster y fp16 en portatil) |
| Idiomas soportados | no disponible (evaluado solo en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`deltas.safetensors`, 691.136 bytes) |
| Modelo base | Qwen/Qwen3.5-0.8B-Base (Apache-2.0) |
| Capas intervenidas | 5, 11, 17, 23 (proyeccion que escribe en el residual) |
| Expertos incluidos | 3: `sst2`, `agnews`, `trec` |
| Combinacion | compuerta por token, `softmax(cos(h, k_e) / 0.05)` |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

El banco no modifica los pesos del modelo base: anade matrices delta de rango 4 sobre la proyeccion residual de las capas 5, 11, 17 y 23 de Qwen3.5-0.8B-Base. Cada experto se factoriza como `u @ v`, con `u` a cero y `v` aleatorio pequeno, lo que garantiza que un experto no entrenado no altera la salida. La seleccion entre expertos no usa un router aprendido, sino una clave `k_e` por experto calculada como la media del estado oculto de esa capa sobre los datos de entrenamiento del experto; la compuerta es un softmax sobre el coseno entre el estado actual y cada clave, con temperatura 0.05.

El entrenamiento es de aprendizaje continuo: 2.000 ejemplos por tarea y 250 pasos por experto, en secuencia. El banco registra en `bank/bank.json` las capas, tau, nombres de expertos y el SHA-1 de cada clave para reproducir la compuerta exactamente. El runtime de referencia es `bank_runtime.py`, que carga el banco, parchea las cuatro proyecciones y reporta precision y throughput. La nota tecnica acompanante es `docs/remora-pilot-v0.4.pdf`, con los JSON crudos de todas las cifras en `eval/`. Una actualizacion posterior (v0.5, 2026-10-24) documenta un barrido de aislamiento que fija el peso operativo optimo en 0.75 en lugar de 1.0.

## Capacidades

- Clasificacion de texto en tres tareas concretas: analisis de sentimiento binario (SST-2), clasificacion tematica de noticias en cuatro clases (AG News) y clasificacion de preguntas en seis clases (TREC).
- Composicion de comportamientos: varios expertos coexisten sobre el mismo modelo base congelado sin reentrenarlo.
- Extension incremental: anadir un cuarto experto cuesta 250 pasos (unos 60 s) y un fichero de 691 KB.
- Generalizacion parcial a dominios no vistos: se reportan resultados en IMDB (0.734 con compuerta) y en clausulas legales de 8 clases (0.299 antes de entrenar el experto especifico, 0.964 despues).
- Compuerta sin parametros entrenables, reproducible mediante claves con SHA-1 registrado.
- No soporta tool calling, function calling, agentes, vision, audio, modo thinking ni generacion de codigo como capacidades del artefacto; el modelo base podria tenerlas, pero el banco no las evalua ni las modifica.

## Casos de uso

- Investigacion en aprendizaje continuo: el banco sirve como banco de pruebas reproducible para comparar metodos de composicion (suma de deltas, router aprendido, adaptador unico, EWC) con un protocolo fijo de 250 pasos y tres semillas.
- Clasificacion de sentimiento en produccion de bajo coste: cargando el experto `sst2` sobre el base en fp16, se obtiene 0.910 de precision en SST-2 a 46-105 ms por item y 4.6 GB de memoria pico en un portatil con Metal.
- Etiquetado tematico de noticias: el experto `agnews` alcanza 0.830 en AG News y permite clasificar titulares en cuatro categorias sin desplegar un modelo mayor.
- Clasificacion de intencion en preguntas: el experto `trec` da 0.845 en TREC, util para enrutar consultas a un modulo de preguntas frecuentes o a un buscador.
- Adaptacion a dominios regulados: el ejemplo de clausulas legales (0.964 tras anadir un experto especifico) muestra como incorporar una taxonomia nueva sin tocar el modelo base ni perder las tareas previas.
- Experimentacion educativa: el tamano minimo (691 KB, 36.864 parametros) y el runtime `bank_runtime.py` permiten reproducir el montaje completo en un portatil para docencia o validacion de ideas.
- Comparacion de estrategias anti-olvido: los datos de BWT (+0.046 con compuerta frente a +0.016 con EWC) sirven para justificar decisiones de diseno en sistemas que acumulan tareas.

## Benchmarks y rendimiento

Precision en los conjuntos de validacion propios de cada tarea (400 ejemplos), una semilla de tres mostrada; las medias sobre tres semillas estan en la nota tecnica:

| Tarea | Base sin expertos | 3 expertos sumados | 3 expertos con compuerta |
|---|---|---|---|
| SST-2 | 0.575 | 0.703 ± 0.129 | 0.789 ± 0.210 |
| AG News | 0.320 | 0.601 ± 0.038 | 0.808 ± 0.024 |
| TREC | 0.062 | 0.913 ± 0.009 | 0.829 ± 0.042 |
| IMDB (dominio no visto) | 0.595 | 0.617 ± 0.382 | 0.734 ± 0.156 |
| Clausulas legales (8 clases, no visto) | 0.235 | 0.273 ± 0.020 | 0.299 ± 0.084 |

Comparativa de estrategias para anadir las mismas tres tareas con el mismo protocolo y 250 pasos (media de las tres precisiones finales y BWT):

| Estrategia | SST-2 | AG News | TREC | Media | BWT |
|---|---|---|---|---|---|
| Este banco, compuerta de clave fija | 0.789 ± 0.210 | 0.808 ± 0.024 | 0.829 ± 0.042 | 0.809 | +0.046 ± 0.077 |
| Deltas sumados, sin enrutado | 0.703 ± 0.129 | 0.601 ± 0.038 | 0.913 ± 0.009 | 0.739 | +0.138 ± 0.037 |
| Router aprendido, misma forma | 0.629 ± 0.114 | 0.588 ± 0.131 | 0.830 ± 0.016 | 0.682 | +0.179 ± 0.050 |
| Adaptador unico compartido | 0.662 ± 0.086 | 0.379 ± 0.145 | 0.807 ± 0.054 | 0.616 | +0.210 ± 0.074 |
| Adaptador unico + EWC | 0.892 ± 0.005 | 0.792 ± 0.019 | 0.476 ± 0.140 | 0.720 | +0.016 ± 0.003 |
| Base, prompt de cinco ejemplos | 0.558 | 0.348 | 0.128 | 0.345 | — |

Rendimiento en portatil (fp16, Metal): SST-2 0.910, AG News 0.830, TREC 0.845; 46-105 ms por item y 4.6 GB de memoria pico. El barrido v0.5 fija el peso operativo optimo en 0.75 (SST-2 0.910 frente a 0.897 con peso 1.0).

## Requisitos de hardware

- VRAM estimada: el banco en si ocupa 691 KB en float32; el consumo dominante es el modelo base Qwen3.5-0.8B-Base. En la prueba de portatil con fp16 se midieron 4.6 GB de memoria pico.
- GPU recomendadas: el autor reporta ejecucion en portatil con Metal en fp16; en cluster se uso bf16. Para el base de 0.8B, cualquier GPU consumer con al menos 4-6 GB libres es suficiente; A100/H100 no son necesarias para este artefacto.
- Cabe en GPU consumer: si, segun la prueba reportada (4.6 GB pico en fp16).
- Opciones de despliegue: el runtime de referencia es `bank_runtime.py` sobre `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 46-105 ms por item en portatil con Metal, segun la model card.

## Comparativa con modelos similares

| Alternativa | Parametros | Contexto | Rendimiento en las tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Remora expert bank (este artefacto) | 36.864 (deltas) + base 0.8B | no disponible (evaluado a 96 tokens) | Media 0.809 en SST-2/AG News/TREC con compuerta | Apache-2.0 | Hugging Face, 0 descargas |
| Deltas sumados sin enrutado | mismos deltas | no disponible | Media 0.739; inestable fuera de distribucion (IMDB 0.185-0.910 entre semillas) | Apache-2.0 | misma implementacion |
| Router aprendido de misma forma | mismos deltas + router | no disponible | Media 0.682; olvida mas en todas las semillas | Apache-2.0 | misma implementacion |
| Adaptador unico + EWC | adaptador unico | no disponible | Media 0.720; TREC 0.476 (no aprende la ultima tarea) | Apache-2.0 | misma implementacion |

No se dispone de comparacion con modelos publicos de clasificacion de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre tres tareas pequenas de clasificacion en ingles; es un artefacto de investigacion, no una capacidad general.
- Todas las mediciones usan truncamiento a 96 tokens; el comportamiento con contextos mas largos no esta documentado.
- La compuerta no sabe cuando le falta un experto: la maxima pertenencia separa datos dentro y fuera de dominio con AUC 0.65-0.73 entre semillas, por lo que la similitud no debe usarse como senal de absto.
- Las claves de tarea se calcularon con los datos propios de cada tarea; en despliegue habria que derivarlas en linea, problema que el autor declara no resuelto.
- No hay evaluacion de seguridad, adversarial ni multilingue; solo tres conjuntos de etiquetas.
- Alta varianza en algunas celdas (SST-2 ±0.210 con compuerta; IMDB ±0.382 con suma), lo que limita la fiabilidad de una unica semilla.
- El peso operativo optimo es 0.75, no 1.0; aplicar el experto a plena intensidad sobreestimula la senal.
- Licencia Apache-2.0 heredada del base, con avisos retenidos en `LICENSE`; los pesos base no se redistribuyen en este repositorio y deben descargarse aparte.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gcorzo/remora-expert-bank-qwen3.5-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Nota tecnica: `docs/remora-pilot-v0.4.pdf` (incluida en el repositorio del modelo)
- Runtime de referencia: `bank_runtime.py` (incluido en el repositorio del modelo)
- Configuracion del banco: `bank/bank.json` (incluida en el repositorio del modelo)
- Datos crudos de evaluacion: `eval/` (incluidos en el repositorio del modelo)
