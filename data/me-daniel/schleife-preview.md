# Me-Daniel/Schleife-Preview

## Resumen

Schleife-Preview es un modelo de lenguaje de 8,65 millones de parametros desarrollado por Me-Daniel, entrenado desde cero sobre el conjunto de datos TinyStories. Su particularidad reside en que almacena solo 4 bloques transformer y los ejecuta en bucle un numero variable de veces (de 1 a 8 pasadas) en tiempo de inferencia, lo que permite intercambiar latencia por calidad sin cambiar los pesos.

El modelo se ha entrenado con un numero de pasadas aleatorio entre 1 y 5 por micro-lote, e incorpora un adaptador que renormaliza el estado del hidden state entre pasadas. Esta estrategia contrasta con los modelos en bucle entrenados a profundidad fija, que se degradan severamente cuando se ejecutan con un numero de pasadas distinto al de entrenamiento (la perdida de test sube de 1,54 a 2,16 nats al pasar de 3 a 8 pasadas).

Es relevante como pieza de investigacion sobre computo adaptativo a pequena escala: demuestra que un modelo en bucle puede mantener una perdida de test estable (dentro de 0,01 nats de su mejor valor entre 3 y 8 pasadas) y que tolera mejor la cuantizacion a 4 bits. No obstante, su vocabulario y dominio se limitan a cuentos infantiles simples en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en bucle (looped transformer): 4 bloques almacenados ejecutados de 1 a 8 veces |
| Parametros totales | 8.654.592 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | 4 bits (round-to-nearest, todas las capas lineales); sin datos de otras cuantizaciones en la informacion disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer en bucle con 4 bloques almacenados que se aplican secuencialmente en un ciclo (ABCD ABCD ABCD...). La anchura es de 384 dimensiones, con 6 cabezas de atencion y una capa FFN SwiGLU de dimension 960. Entre cada pasada se aplica una transformacion al estado: `rms(h) * g + W [rms(h); rms(e)]`, que renormaliza el hidden state con una ganancia aprendida y vuelve a mezclar el embedding del token. La matriz `W` se inicializa a cero y recibe weight decay.

El entrenamiento se realizo desde cero sobre TinyStories (dataset `roneneldan/TinyStories`, revision `f54c09f`), descartando las historias de entrenamiento que repetian historias de desarrollo o test. Fueron 12.288 actualizaciones, aproximadamente 100 millones de tokens, con AdamW en bf16. El numero de pasadas se muestreo por micro-lote con media exactamente 3. El tokenizador es un byte-level BPE de 4.096 tokens ajustado sobre TinyStories. No se aplico RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles dentro del dominio de cuentos infantiles simples (vocabulario y tramas de TinyStories).
- Computo adaptativo en inferencia: el mismo modelo puede ejecutarse con 1 y hasta 8 pasadas, ajustando el tiempo de decodificacion.
- Razonamiento secuencial limitado: en tareas que requieren pasos encadenados (seguimiento de cadenas de punteros), cada pasada corresponde a un paso, aunque el modelo no generaliza mas alla de la profundidad vista en entrenamiento.
- Tolerancia a cuantizacion a 4 bits (deriva KL de 0,016 por token a 3 pasadas frente a 0,017 del modelo de bucle fijo).
- Multilingue: no, solo ingles.
- Tool calling, function calling y modo agente: no disponibles.
- Vision, audio, modo thinking: no disponibles.
- Instrucciones: no esta ajustado a instrucciones.

## Casos de uso

- Investigacion sobre computo adaptativo: el modelo permite medir el compromiso exacto entre latencia y calidad (por ejemplo, 1 pasada decodifica 3 veces mas rapido que 3 pasadas con 0,12 nats mas de perdida) en un entorno reproducible y de bajo coste.
- Prototipado y ensenanza de arquitecturas en bucle: sirve como referencia minima para estudiar renormalizacion de estado entre pasadas y adaptadores de profundidad.
- Generacion de cuentos infantiles cortos en ingles: con un prompt tipo "Once upon a time" produce historias simples coherentes dentro de la ventana de 256 tokens.
- Experimentos de cuantizacion de precisión baja: al tolerar 4 bits con deriva reducida, se puede usar para evaluar tecnicas de compresion post-entrenamiento a escala pequena.
- Ajuste fino desde cero en hardware modesto: 8,65 millones de parametros permiten ejecutar y reentrenar el modelo en una GPU de consumo o incluso en Apple Silicon (MPS).
- Pruebas de tuberias de inferencia (vLLM, llama.cpp, Ollama) a escala reducida: su tamano lo hace util para validar flujos antes de escalar a modelos mayores.
- Evaluacion de comparativas de profundidad fija vs variable: el propio repo presenta el modelo como "arm H" de Stage 4, sirviendo para comparaciones controladas con semillas conocidas.

## Benchmarks y rendimiento

Perdida de test en nats por token sobre las 21.990 historias de la validacion oficial de TinyStories (menor es mejor), semilla 17:

| Pasadas | 1 | 2 | 3 | 4 | 5 | 6 | 8 |
|---|---|---|---|---|---|---|---|
| Este modelo, semilla 17 | 1,689 | 1,584 | 1,570 | 1,569 | 1,571 | 1,573 | 1,576 |
| Este modelo, semillas 29 / 43 | 1,665 / 1,671 | 1,573 / 1,579 | 1,561 / 1,566 | 1,560 / 1,565 | 1,561 / 1,567 | 1,562 / 1,568 | 1,563 / 1,570 |
| Bucle fijo 3 pasadas, semilla 17 | 2,806 | 1,699 | 1,543 | 1,591 | 1,703 | 1,845 | 2,164 |
| ms por token (seed 17, batch 1, MPS M5 Pro) | 0,69 | 1,43 | 2,12 | 2,91 | 3,79 | 4,51 | 6,07 |

Referencias comparativas citadas: un modelo plano de 12 bloques con 22,8 millones de parametros (2,6 veces mas) alcanza 1,481-1,485 nats. La cuantizacion a 4 bits produce una deriva KL de 0,016 por token a 3 pasadas y 0,019 a 8 (el bucle fijo: de 0,017 a 0,034). Los tiempos son medianas de 5 repeticiones, seed 17, batch 1, tras un prefill de 128 tokens, en Apple M5 Pro (MPS).

## Requisitos de hardware

- VRAM estimada: inferior a 0,1 GB en precision completa (8,65 millones de parametros en bf16); en 4 bits, aproximadamente decenas de MB. El repo del Hub ocupa 0,0 GB.
- GPU: cabe en cualquier GPU de consumo actual; no requiere A100 ni H100.
- Compatibilidad con GPU de consumo: si, incluidas RTX 3060 o inferiores; tambien se ha medido en Apple M5 Pro (MPS).
- Despliegue: el autor proporciona un paquete Python (`pip install git+https://github.com/me-daniel/Schleife`) con `schleife.sample`. No se han publicado guias para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia/throughput: con batch 1 en M5 Pro (MPS), 0,69 ms/token a 1 pasada, 2,12 ms/token a 3 pasadas y 6,07 ms/token a 8 pasadas.
- Memoria y consumo: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perdida de test (nats) | Licencia | Notas |
|---|---|---|---|---|---|
| Schleife-Preview (este) | 8,65M | 256 | 1,569-1,576 (3-8 pasadas) | MIT | 4 bloques en bucle, pasadas ajustables |
| Bucle fijo 3 pasadas (mismo repo) | 8,65M | 256 | 1,543 en 3 pasadas; 2,164 en 8 | MIT | Se degrada fuera de su profundidad |
| Modelo plano 12 bloques (referencia) | 22,8M | no disponible | 1,481-1,485 | no disponible | 2,6 veces mas parametros |
| Otros modelos de TinyStories | no disponible | no disponible | no disponible | no disponible | Solo se citan los anteriores |

No hay datos publicados que permitan comparar con modelos de codigo abierto de distinta familia dentro del mismo dominio en la informacion proporcionada.

## Limitaciones y advertencias

- Solo conoce el vocabulario y las tramas de TinyStories: genera cuentos infantiles simples en ingles y no otra cosa.
- Contexto maximo de 256 tokens.
- No esta ajustado a instrucciones; no sigue prompts fuera de continuacion de texto.
- Las pasadas por encima de 3 no mejoran la calidad en cuentos: el estado converge a un punto fijo y la pasada 8 produce practicamente la misma historia que la 3.
- En tareas secuenciales, el modelo avanza un paso por pasada pero no generaliza a profundidades mayores que las vistas en entrenamiento.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; dado el tamano y el dominio restringido, la generacion es coherente solo dentro de los patrones aprendidos de TinyStories.
- Sesgos: no se han documentado; el entrenamiento con TinyStories puede heredar sesgos del corpus.
- Restricciones de licencia: MIT, permisiva para uso comercial sin atribucion obligatoria mas alla de la propia licencia; no obstante, el autor lo describe como modelo de investigacion.
- Todas las cifras provienen de una unica maquina (Mac M5 Pro) y de tres semillas; no hay evaluaciones en GPU dedicada.
- La matriz `W` del adaptador se inicializa a cero y recibe weight decay: el comportamiento depende del esquema de renormalizacion, sensible a cambios si se modifica.
- El tamano del repo en el Hub es 0,0 GB y no se han reportado descargas ni likes, lo que indica un proyecto muy reciente y de alcance experimental.

## Enlaces

- Hugging Face: https://huggingface.co/Me-Daniel/Schleife-Preview
- Repositorio de codigo: https://github.com/me-daniel/Schleife
- Dataset: https://huggingface.co/datasets/roneneldan/TinyStories (revision `f54c09f`)
- Documentacion de scripts en el repo: `scripts/stage4.sh` (arm H, seed 17), `scripts/fig_passes.py`, `scripts/export_hf.py`
- Hash sha256 de `model.safetensors`: `aba8674a0961c819bef37a75b6e4be9e97a4f40855022babc01ca8c21e784bd1`
