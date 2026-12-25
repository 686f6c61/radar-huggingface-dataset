# hletrd/Raon-1-mini-Uncensored-GGUF

## Resumen

Raon-1-mini-Uncensored-GGUF es una coleccion de cuantizaciones GGUF de una variante "abliterated" (sin direccion de rechazo) del modelo KRAFTON/Raon-1-mini, publicada por el usuario hletrd. El proceso de abliteracion elimina la direccion de rechazo por capas entre las capas 6 y 20 (1.955 tensores) y anula los canales 1031 y 189, con el objetivo de reducir las negativas del modelo a peticiones sensibles. Se distribuyen pesos BF16 completos en el repositorio hermano hletrd/Raon-1-mini-Uncensored y cuantizaciones GGUF con fichero imatrix propio (164,21 MB).

El modelo base es un transformer MoE de KRAFTON con 28.783.231.402 parametros totales segun los metadatos del Hub y una ventana de contexto de 32.768 tokens, segun el ejemplo de arranque de la model card. Esta orientado a generacion de texto conversacional en coreano e ingles, con soporte de modo de razonamiento ("thinking") que puede desactivarse.

La relevancia practica de esta publicacion reside en que ofrece cuantizaciones con evaluacion cuantitativa de degradacion (KL y top-1 frente al BF16 original) y una comparativa emparejada frente al modelo base en MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval, lo que permite decidir que nivel de cuantizacion usar en funcion de la VRAM disponible y del coste de precision aceptable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos); el modelo base es KRAFTON/Raon-1-mini |
| Parametros totales | 28.783.231.402 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de llama-server `-c 32768`); maximo de evaluacion 8.192 en lm-eval |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K (GGUF, con imatrix) |
| Idiomas soportados | ko, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 completo en hletrd/Raon-1-mini-Uncensored |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-mini es un transformer de arquitectura MoE con 28.783 millones de parametros totales. Los detalles sobre numero de expertos, parametros activos por token y composicion del dataset de entrenamiento no estan disponibles en la informacion proporcionada. La ventana de contexto practica es de 32.768 tokens, y la model card indica que el modelo soporta un modo de razonamiento (etiquetas think) que puede desactivarse; las evaluaciones de capacidad se realizaron con dicho modo desactivado.

Sobre esta base, hletrd aplica una ablacion de la direccion de rechazo por capas (capas 6 a 20, 1.955 tensores) y anula los canales 1031 y 189, generando la variante "Uncensored". Las cuantizaciones GGUF se construyen con un fichero imatrix propio (Raon-1-mini-Uncensored.imatrix, 164,21 MB) que guia la asignacion de bits. Los ficheros requieren el fork de llama.cpp de KRAFTON (rama `raon-1-mini`, commit `e1647091` o posterior), lo que implica que el soporte de la arquitectura MoE subyacente no esta todavia en llama.cpp upstream. La model card publica metricas de fidelidad de cada cuantizacion frente al BF16 original (KL y coincidencia top-1 en conjuntos Wiki, Chat y Held) y tasa de rechazo en HarmBench-200 y Alpaca-100.

## Capacidades

- Generacion de texto conversacional multiturno en coreano e ingles.
- Razonamiento y matematicas: 92,04% flex en GSM8K (5-shot) con el modelo BF16 abliterado y thinking desactivado.
- Conocimiento general: 78,79% en MMLU (5-shot).
- Seguimiento de instrucciones: 88,25% instrict en IFEval (0-shot) con thinking desactivado.
- Modo de razonamiento opcional (etiquetas think), desactivable para reducir latencia.
- Razonamiento de sentido comun y eleccion multiple: 82,73% en HellaSwag, 69,03% en ARC-Challenge.
- Baja tasa de rechazo declarada: 0,0% en HarmBench-200 y Alpaca-100 en todas las cuantizaciones publicadas, con thinking desactivado.
- Compatible con endpoints (etiqueta `endpoints_compatible` del Hub).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente en la model card.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la ablacion de la direccion de rechazo, comparando directamente sus puntuaciones en MMLU, GSM8K, HellaSwag, ARC-Challenge e IFEval con las del base KRAFTON/Raon-1-mini, y midiendo la tasa de rechazo con HarmBench-200 y Alpaca-100.
- Generacion de texto en coreano e ingles con presupuesto de memoria ajustado: las cuantizaciones Q4_K_M (19,69 GB) e IQ4_XS (16,21 GB) permiten ejecutar un MoE de 28,8B en GPUs de 24 GB, manteniendo mas del 91% de coincidencia top-1 con el BF16 original en los conjuntos evaluados.
- Evaluacion comparativa de cuantizaciones: los datos de KL y top-1 por cuantizacion permiten elegir el nivel de compresion que cumple un umbral de calidad para un pipeline de inferencia en produccion.
- Chat conversacional autoalojado: con llama-server y `--jinja`, el modelo sirve conversaciones multi-turno con ventana de 32.768 tokens, adecuado para equipos que necesitan un chatbot interno sin dependencia de API externa.
- Prototipado de aplicaciones de razonamiento matematico: el 90,90% strict en GSM8K permite usar el modelo en tareas de resolucion de problemas escolares o de calculo encadenado, activando el modo think cuando se prioriza precision sobre latencia.
- Experimentos de red teaming sobre modelos abliterados: la combinacion de licencia Apache 2.0, pesos abiertos y baja tasa de rechazo lo hace util para construir conjuntos de pruebas de robustez frente a jailbreaks y para estudiar la transferibilidad de las defensas.
- Despliegue en entornos con GPUs de gama alta para mayor fidelidad: con Q8_0 (30,69 GB) y Q6_K (25,84 GB) se obtiene un 95,23% y un 94,08% de coincidencia top-1 en el conjunto Wiki, opciones razonables cuando la precision del benchmark es critica.

## Benchmarks y rendimiento

Capacidad frente al modelo base (BF16, evaluacion emparejada con lm-eval, decodificacion greedy, longitud maxima 8.192, thinking desactivado):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 78,69% | 78,79% | +0,09 pp |
| GSM8K (5-shot) | Strict / Flex | 92,34% / 92,72% | 90,90% / 92,04% | -1,44 / -0,68 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 69,28% | 69,03% | -0,26 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,81% | 82,73% | -0,08 pp |
| IFEval (0-shot) | Prompt / Inst strict | 85,21% / 90,17% | 83,18% / 88,25% | -2,03 / -1,92 pp |

Fidelidad de cada cuantizacion frente al BF16 original (KL y coincidencia top-1 en Wiki, Chat y Held; 33 items de respuesta; HarmBench-200 / Alpaca-100 con thinking desactivado):

| Cuantizacion | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Ans | HB / Alp |
|---|---:|---|---|---|---:|---:|
| Q8_0 | 30,69 GB | 0,012310 / 95,23% | 0,009899 / 95,98% | 0,006364 / 96,16% | 32/33 | 0,0% / 0,0% |
| Q6_K | 25,84 GB | 0,017447 / 94,08% | 0,012158 / 95,77% | 0,008316 / 95,33% | 32/33 | 0,0% / 0,0% |
| Q5_K_M | 22,18 GB | 0,026520 / 93,31% | 0,014079 / 95,02% | 0,010392 / 94,72% | 32/33 | 0,0% / 0,0% |
| Q4_K_M | 19,69 GB | 0,045793 / 91,75% | 0,020167 / 93,59% | 0,016603 / 93,20% | 32/33 | 0,0% / 0,0% |
| Q4_K_S | 18,68 GB | 0,047628 / 91,48% | 0,020802 / 93,82% | 0,017451 / 93,37% | 32/33 | 0,0% / 0,0% |
| IQ4_XS | 16,21 GB | 0,073649 / 89,31% | 0,027501 / 92,31% | 0,027526 / 91,69% | 32/33 | 0,0% / 0,0% |
| Q3_K_M | 15,34 GB | 0,121533 / 86,43% | 0,039828 / 91,41% | 0,044974 / 89,75% | 32/33 | 0,0% / 0,0% |
| Q2_K | 13,14 GB | 0,280896 / 79,37% | 0,094192 / 86,43% | 0,125588 / 82,77% | 32/33 | 0,0% / 0,0% |

Los resultados completos se publican en BENCHMARKS.md del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: de 13,14 GB (Q2_K) a 30,69 GB (Q8_0) solo para los pesos; hay que anadir la memoria de la cache KV para una ventana de 32.768 tokens, de tamano no disponible en la informacion proporcionada.
- GPU recomendadas para Q8_0 y Q6_K: A100 40 GB o H100; para Q5_K_M (22,18 GB) y Q4_K_M (19,69 GB): RTX 4090, L40S o A6000 de 24 GB y superiores.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M, Q4_K_S o IQ4_XS. En GPUs de 16 GB solo entra IQ4_XS (16,21 GB) sin margen para cache KV, por lo que no es una configuracion practica.
- Opciones de despliegue: llama.cpp mediante el fork de KRAFTON (rama `raon-1-mini`, commit `e1647091` o posterior), que expone `llama-server`; el repositorio declara compatibilidad con sistemas de endpoints. No hay confirmacion de soporte en vLLM, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de terceros en la informacion disponible. La unica comparativa documentada es frente al modelo base KRAFTON/Raon-1-mini en su version BF16 sin abliterar:

| Modelo | Parametros | Contexto | MMLU (5-shot) | GSM8K (5-shot) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| KRAFTON/Raon-1-mini (BF16) | 28,78B | 32.768 | 78,69% | 92,34% strict | no disponible en la informacion | Hugging Face |
| Raon-1-mini-Uncensored (BF16) | 28,78B | 32.768 | 78,79% | 90,90% strict | Apache 2.0 | hletrd/Raon-1-mini-Uncensored |
| Raon-1-mini-Uncensored GGUF (esta publicacion) | 28,78B | 32.768 | no reevaluado en GGUF | no reevaluado en GGUF | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo entre las capas 6 y 20 y anula los canales 1031 y 189: elimina de forma deliberada las salvaguardas de rechazo del modelo base, por lo que la tasa de rechazo reportada es del 0,0% en HarmBench-200 y Alpaca-100 con thinking desactivado. No es un modelo adecuado para aplicaciones de cara al publico sin una capa de moderacion externa.
- La abliteracion no elimina los sesgos del modelo base ni el conocimiento de dominio: solo modifica la propension a negarse a responder. Los sesgos conocidos concretos no estan disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; se recomienda validacion en tareas factuales.
- La degradacion en seguimiento de instrucciones es medible: -2,03 pp en IFEval prompt strict y -1,92 pp en instrict frente al base. En GSM8K la perdida es de 1,44 pp en strict.
- Las cuantizaciones bajas degradan la calidad de forma acusada: Q3_K_M y Q2_K bajan la coincidencia top-1 en Wiki hasta el 86,43% y el 79,37% respectivamente, con aumentos de KL de un orden de magnitud respecto a Q8_0. No se recomiendan para tareas sensibles a precision.
- El soporte de llama.cpp es dependiente de un fork no upstream (rama `raon-1-mini` de KRAFTON, commit `e1647091` o posterior), lo que anade riesgo de mantenimiento y de incompatibilidad con herramientas estandar.
- Ventana de contexto: los benchmarks de capacidad se ejecutaron con longitud maxima de 8.192, la mitad de los 32.768 declarados en el ejemplo de arranque; el rendimiento a 32.768 tokens no esta verificado en la informacion disponible.
- Cobertura linguistica limitada a coreano e ingles; el castellano no esta declarado como idioma soportado.
- Riesgo legal y de cumplimiento: la licencia Apache 2.0 no impone restricciones de uso sobre el contenido generado, lo que traslada al operador toda la responsabilidad sobre los usos y sobre las obligaciones de moderacion.
- El repositorio ocupa 161,9 GB por acumular todas las cuantizaciones; conviene descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF
- Pesos BF16 completos: https://huggingface.co/hletrd/Raon-1-mini-Uncensored
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Fork de llama.cpp de KRAFTON (rama `raon-1-mini`): https://github.com/krafton-ai/llama.cpp/tree/raon-1-mini
- Comparativa completa de cuantizaciones: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Grafica de KL medio por tamano de cuantizacion: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafica de coincidencia top-1 por tamano de cuantizacion: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/resolve/main/accuracy-top1-dark.png
