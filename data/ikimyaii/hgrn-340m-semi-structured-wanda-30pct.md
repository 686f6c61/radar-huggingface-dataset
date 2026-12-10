# ikimyaii/HGRN-340M-semi-structured-Wanda-30pct

## Resumen

HGRN-340M-semi-structured-Wanda-30pct es un modelo de lenguaje de 341 millones de parametros derivado de m-a-p/340M-20B-HGRN-pure-baseline, al que se le ha aplicado una poda one-shot del 30 % con el algoritmo Wanda oficial, sin reentrenamiento posterior. Lo publica el usuario ikimyaii como linea base para sus modelos EHWS, y su interes reside en que conserva casi intacto el rendimiento del modelo denso original mientras reduce el numero de pesos no nulos de cada capa lineal interna.

El modelo emplea la arquitectura HGRN (Hierarchically Gated Recurrent Neural Network), una familia de redes recurrentes con compuertas jerarquicas que sustituye la atencion cuadratica por recurrencia lineal, integrada en la libreria flash-linear-attention. Con 341.148.672 parametros y un contexto de entrenamiento de 20 000 millones de tokens (segun el nombre del modelo base), esta pensado para experimentacion en eficiencia computacional y estudios de poda estructurada, no como modelo de produccion generalista.

Es relevante ahora porque demuestra que la poda semi-estructurada con Wanda aplicada a arquitecturas recurrentes lineales (no solo a transformers clasicos) mantiene la perplejidad y la precision zero-shot con una degradacion marginal: la media de tareas de lm-evaluation-harness pasa de 0,4400 a 0,4383. El repo ocupa 0,7 GB y los pesos estan en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGRN (recurrencia lineal con compuertas jerarquicas), capas lineales podadas |
| Parametros totales | 341.148.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (calibracion con secuencias de 2048 tokens) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dispersion (sparsity) | 0,2998 medida sobre los pesos publicados |
| Modelo base | m-a-p/340M-20B-HGRN-pure-baseline |
| Metodo de poda | Wanda oficial (locuslab/wanda@8e8fc87), one-shot, sin reentrenamiento |
| Calibracion | 128 secuencias de C4 de 2048 tokens, semilla 0 |

## Arquitectura y entrenamiento

El modelo base es un HGRN de 340 millones de parametros entrenado sobre 20 000 millones de tokens (indicado en el nombre del checkpoint). La arquitectura HGRN sustituye la atencion por una recurrencia lineal con compuertas que deciden, a distintas escalas jerarquicas, cuanto estado previo se conserva; esto reduce el coste de computo y memoria frente a la atencion cuadratica clasica. Requiere la libreria flash-linear-attention (`import fla`) para cargarse con `AutoModelForCausalLM.from_pretrained(...)`.

Sobre este modelo se aplico poda semi-estructurada one-shot con el codigo oficial de Wanda, en la rama unstructured con `use_variant=False`: en cada fila se eliminan los pesos con menor puntuacion `|W| * sqrt(||X||)`, de modo que todas las filas conservan exactamente el mismo numero de no nulos (verificado en las 168 capas podadas), lo que garantiza un reparto de trabajo perfectamente balanceado por fila. Se podaron todas las capas lineales internas de los bloques; embeddings y lm_head permanecen densos. La calibracion se hizo bloque a bloque, usando como entrada las salidas de los bloques ya podados, con 128 secuencias de C4 de 2048 tokens y semilla 0. Los pesos se podaron en bfloat16 y el proceso completo tardo 0,8 minutos en una A100 de 40 GB. No hubo fase de recuperacion ni ajuste fino posterior.

## Capacidades

- Generacion de texto autoregresiva en el idioma o idiomas del modelo base (no documentados).
- Razonamiento basico y respuesta a tareas de comprension lectora, inferencia textual y sentido comun, segun los resultados zero-shot publicados.
- Capacidad de continuacion de texto y modelado de lenguaje medible mediante perplejidad en WikiText-2 y C4.
- No hay evidencia publicada de soporte de tool calling ni function calling.
- No hay evidencia publicada de capacidades de agente o razonamiento multi-paso.
- No hay evidencia publicada de capacidades multilingues especificas.
- No dispone de vision, audio ni modo de razonamiento explicito (thinking mode).
- Capacidad de interes secundaria: servir como referencia de eficiencia para estudiar el efecto de la poda en arquitecturas recurrentes lineales.

## Casos de uso

- Investigacion sobre poda de modelos: sirve como linea base reproducible para comparar tecnicas de poda semi-estructurada (Wanda frente a otras) sobre arquitecturas HGRN, con la ventaja de que el proceso de poda esta documentado paso a paso.
- Estudio de eficiencia en recurrencia lineal: util para medir como afecta la dispersion del 30 % a la latencia y al throughput de capas HGRN en comparacion con el modelo denso, dado el balanceo perfecto por fila.
- Prototipado de modelos pequenos en entornos con pocos recursos: con 341 millones de parametros y 0,7 GB en bfloat16, cabe en GPUs de consumo para experimentos de generacion de texto a pequena escala.
- Evaluacion comparativa de perplejidad: permite reproducir el protocolo de ELSA sobre WikiText-2 y C4 y contrastar el impacto de la poda en modelado de lenguaje.
- Docencia y experimentacion academica: un checkpoint pequeno y ligero para ilustrar el compromiso entre compresion y calidad en arquitecturas no transformer.
- Base para futuros ajustes finos: punto de partida para estudiar si un reentrenamiento corto recupera la perdida de calidad tras la poda, ya que el autor no lo hizo.

## Benchmarks y rendimiento

Perplejidad con el protocolo de evaluacion de ELSA (conjuntos de test WikiText-2 y C4, fp16):

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Denso (base) | 21,96 | 21,94 |
| Este modelo (30 % Wanda) | 22,76 | 22,46 |

Precision zero-shot con lm-evaluation-harness:

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2628 | 0,2534 |
| arc_easy | 0,6153 | 0,6069 |
| boolq | 0,6028 | 0,6107 |
| hellaswag | 0,3423 | 0,3384 |
| openbookqa | 0,2380 | 0,2400 |
| rte | 0,5126 | 0,5126 |
| winogrande | 0,5059 | 0,5059 |
| Media | 0,4400 | 0,4383 |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,7 GB en bfloat16 para los pesos; en la practica, entre 1 y 2 GB contando activaciones y cache, segun la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el modelo se podo en una A100 de 40 GB, pero para inferencia no es necesario ese hardware.
- Cabe en GPUs de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o equivalentes, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformes con flash-linear-attention instalado (`import fla`) y `AutoModelForCausalLM.from_pretrained`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La poda garantiza el mismo numero de no nulos por fila en las 168 capas podadas, lo que facilita kernels balanceados, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Dispersion | Media zero-shot | Licencia |
|---|---|---|---|---|---|
| Este modelo | 341 M | HGRN podado | 30 % (Wanda) | 0,4383 | no disponible |
| m-a-p/340M-20B-HGRN-pure-baseline | 340 M | HGRN denso | 0 % | 0,4400 | no disponible |
| Modelos EHWS de ikimyaii | no disponible | HGRN | no disponible | no disponible | no disponible |

La unica comparacion con datos publicados es contra su modelo base denso, que rinde ligeramente mejor (0,4400 frente a 0,4383 de media) a cambio de no estar comprimido. No se dispone de datos de otros modelos de poda comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La poda se aplico sin reentrenamiento, por lo que la perdida de calidad, aunque pequena, es irreversible en este checkpoint; un ajuste fino posterior podria recuperarla parcialmente.
- La perplejidad empeora entre un 2 y un 4 % respecto al modelo denso (22,76 frente a 21,96 en WikiText-2; 22,46 frente a 21,94 en C4).
- La licencia no esta declarada, lo que impide confirmar si se permite uso comercial; conviene contactar con el autor antes de usarlo en produccion.
- Los idiomas soportados no estan documentados; no se puede asumir un buen rendimiento en castellano sin evaluarlo.
- La longitud de contexto no esta publicada; la calibracion uso secuencias de 2048 tokens y no hay garantias mas alla de esa longitud.
- Riesgo de alucinacion y sesgos: no evaluados en la model card; al ser un modelo de 341 millones de parametros, la fiabilidad factica es limitada.
- Requiere la libreria flash-linear-attention para cargarse; sin ella, la carga fallara.
- El modelo tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay validacion comunitaria independiente.
- No se ha publicado evaluacion de tool calling, agentes ni capacidades multilingues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/HGRN-340M-semi-structured-Wanda-30pct
- Modelo base: https://huggingface.co/m-a-p/340M-20B-HGRN-pure-baseline
- Codigo oficial de Wanda: https://github.com/locuslab/wanda (commit 8e8fc87)
- Libreria flash-linear-attention: no disponible enlace directo en la informacion proporcionada
