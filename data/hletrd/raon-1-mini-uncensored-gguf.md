# hletrd/Raon-1-mini-Uncensored-GGUF

## Resumen

Raon-1-mini-Uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo KRAFTON/Raon-1-mini, una arquitectura MoE de aproximadamente 28.780 millones de parametros totales, publicada por el usuario hletrd. La variante "Uncensored" aplica una tecnica de abliteration sobre el modelo base: se elimina la direccion de rechazo capa por capa en las capas 6 a 20 (1.955 tensores afectados) y se anulan los canales 1031 y 189, con el objetivo de reducir los rechazos del modelo en tareas sensibles.

El paquete incluye cuantizaciones desde Q2_K (13,14 GB) hasta Q8_0 (30,69 GB), calibradas con un matriz de importancia propia (`Raon-1-mini-Uncensored.imatrix`, 164,21 MB) y evaluadas frente al BF16 original mediante divergencia KL y acuerdo top-1. La model card reporta una perdida minima de capacidades frente al base en MMLU (+0,09 pp), GSM8K (-1,44 pp) e IFEval (-1,92 pp), y una tasa de rechazo del 0,0 % en HarmBench-200 y Alpaca-100 con el modo de razonamiento desactivado.

Es relevante para desarrolladores que necesitan ejecutar un modelo MoE de ~28,8B en hardware de consumo o estaciones de trabajo, con cuantizaciones de 16 a 31 GB y soporte de contextos largos (hasta 256K segun la tabla de hardware del autor), pero requiere compilar un fork especifico de llama.cpp mantenido por KRAFTON (rama `raon-1-mini`, commit `e1647091` o posterior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts); detalles de capas y expertos no disponibles |
| Parametros totales | 28.783.231.402 (~28,78B) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256K segun la tabla de hardware del autor (64K en 16 GB, 32K en 24 GB, 256K en 32 GB o mas) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K (con imatrix) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el BF16 completo se distribuye en `hletrd/Raon-1-mini-Uncensored` |

## Arquitectura y entrenamiento

El modelo deriva de KRAFTON/Raon-1-mini, un transformer de tipo MoE con ~28,78B de parametros totales segun los metadatos del Hub. No se dispone de informacion detallada sobre el numero de capas, expertos por capa, dimension de atencion, datos de entrenamiento (tokens, composicion del dataset) ni si hubo fases de RLHF, DPO o SFT. Tampoco hay datos publicados sobre innovaciones de atencion o decodificacion especulativa en la informacion disponible.

La intervencion propia del autor (hletrd) consiste en una abliteration por capas: eliminacion de la direccion de rechazo en las capas 6 a 20, afectando a 1.955 tensores, y puesta a cero de los canales 1031 y 189. Posteriormente se genero una matriz de importancia (`imatrix`) de 164,21 MB y un conjunto de cuantizaciones K-quant e I-quant. La validacion se realiza midiendo divergencia KL y acuerdo top-1 contra el BF16 original en tres conjuntos (Wiki, Chat y Held), con 33 items de respuesta, y midiendo tasas de rechazo en HarmBench-200 y Alpaca-100.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y matematicas: evaluado en MMLU (5-shot) y GSM8K (5-shot).
- Comprension lectora y sentido comun: evaluado en ARC-Challenge y HellaSwag.
- Seguimiento de instrucciones: evaluado con IFEval (0-shot), puntuacion de prompt 83,18 % y de instruccion estricta 88,25 % en la variante Uncensored.
- Modo de razonamiento (thinking) presente en el modelo base; las evaluaciones publicadas se realizan con thinking desactivado.
- Reduccion de rechazos: 0,0 % de rechazos en HarmBench-200 y Alpaca-100 con thinking desactivado, segun la model card.
- Cuantizaciones GGUF compatibles con llama.cpp, con soporte de `--jinja` para plantillas de chat.
- Soporte de tool calling, agentes, multi-step reasoning y vision: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de 24 GB: con `Q5_K_M` (22,2 GB) cabe en una RTX 4090 o A5000 con 32K de contexto, permitiendo chat multi-turno local sin depender de la nube.
- Ejecucion en portatiles o equipos con 16 GB de VRAM/RAM: con `Q2_K` (13,1 GB) es viable a 64K de contexto, util para prototipado experimental y pruebas de concepto.
- Evaluacion de investigacion sobre abliteration: el paquete incluye la matriz de importancia, las metricas KL y los resultados de HarmBench/Alpaca, lo que permite reproducir el analisis de la perdida de calidad frente al BF16 original sin entrenar de nuevo.
- Inferencia multilingue coreano-ingles: para aplicaciones de atencion al cliente o generacion de contenido en coreano y ingles con un unico modelo, aprovechando el bilingüismo declarado del base.
- Generacion de codigo asistida en entornos con requisitos de privacidad: al ejecutarse localmente con llama-server, los datos no salen del equipo, lo que encaja en organizaciones con restricciones de transferencia de datos.
- Razonamiento matematico y comprension de documentos largos: con 256K de contexto en `Q6_K` o `Q8_0`, apto para analisis de informes extensos o libros tecnicos con GSM8K (~90 % de precision).
- Experimentacion sobre alineacion y seguridad: el modelo sirve como referencia para comparar comportamientos con y sin abliteration, util en estudios academicos de refusal behaviour.
- Servidores compatibles con la API de chat de llama.cpp: integracion directa con clientes existentes mediante `--jinja` y el servidor HTTP incluido en el fork de KRAFTON.

## Benchmarks y rendimiento

Cuantizacion: divergencia KL y acuerdo top-1 frente al BF16 original (33 items de respuesta).

| Cuant | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | HB / Alp |
|---|---:|---|---|---|---:|
| Q8_0 | 30,69 GB | 0,012310 / 95,23 % | 0,009899 / 95,98 % | 0,006364 / 96,16 % | 0,0 % / 0,0 % |
| Q6_K | 25,84 GB | 0,017447 / 94,08 % | 0,012158 / 95,77 % | 0,008316 / 95,33 % | 0,0 % / 0,0 % |
| Q5_K_M | 22,18 GB | 0,026520 / 93,31 % | 0,014079 / 95,02 % | 0,010392 / 94,72 % | 0,0 % / 0,0 % |
| Q4_K_M | 19,69 GB | 0,045793 / 91,75 % | 0,020167 / 93,59 % | 0,016603 / 93,20 % | 0,0 % / 0,0 % |
| Q4_K_S | 18,68 GB | 0,047628 / 91,48 % | 0,020802 / 93,82 % | 0,017451 / 93,37 % | 0,0 % / 0,0 % |
| IQ4_XS | 16,21 GB | 0,073649 / 89,31 % | 0,027501 / 92,31 % | 0,027526 / 91,69 % | 0,0 % / 0,0 % |
| Q3_K_M | 15,34 GB | 0,121533 / 86,43 % | 0,039828 / 91,41 % | 0,044974 / 89,75 % | 0,0 % / 0,0 % |
| Q2_K | 13,14 GB | 0,280896 / 79,37 % | 0,094192 / 86,43 % | 0,125588 / 82,77 % | 0,0 % / 0,0 % |

Capacidad frente al base (evaluacion BF16 emparejada, thinking desactivado, lm-eval, greedy, longitud maxima 8.192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 78,69 % | 78,79 % | +0,09 pp |
| GSM8K (5-shot) | Strict / Flex | 92,34 % / 92,72 % | 90,90 % / 92,04 % | -1,44 / -0,68 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 69,28 % | 69,03 % | -0,26 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,81 % | 82,73 % | -0,08 pp |
| IFEval (0-shot) | Prompt / Inst strict | 85,21 % / 90,17 % | 83,18 % / 88,25 % | -2,03 / -1,92 pp |

## Requisitos de hardware

- VRAM/RAM segun la tabla del autor: 16 GB con `Q2_K` (13,1 GB) y 64K de contexto; 24 GB con `Q5_K_M` (22,2 GB) y 32K; 32 GB con `Q6_K` (25,8 GB) y 256K; 48 GB o mas con `Q8_0` (30,7 GB) y 256K.
- Cabe en GPUs de consumo: RTX 4090 (24 GB) con `Q5_K_M` o cuantizaciones menores; RTX 3090/4080 (16-24 GB) con `IQ4_XS` o `Q4_K_S`.
- GPUs de clase profesional/datacenter (A100 80 GB, H100, A6000 48 GB) recomendadas para `Q8_0` o BF16 completo con contextos largos.
- Despliegue: llama.cpp (fork de KRAFTON, rama `raon-1-mini`, commit `e1647091` o posterior) con `llama-server`; el repo declara `endpoints_compatible`.
- Ejemplo de despliegue de la model card: `llama-server -m Raon-1-mini-Uncensored-Q8_0.gguf --jinja -ngl 99 -c 32768`.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos MoE cuantizados de tamano similar en la informacion proporcionada. Los unicos datos comparables son internos del propio autor (Raon-1-mini-Uncensored frente a KRAFTON/Raon-1-mini base), presentados en la seccion de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Benchmark clave | Disponibilidad |
|---|---|---|---|---|---|
| Raon-1-mini-Uncensored (GGUF) | ~28,78B totales | Hasta 256K | Apache 2.0 | MMLU 78,79 % | Hugging Face (GGUF) |
| KRAFTON/Raon-1-mini (base) | ~28,78B totales | No disponible | Apache 2.0 | MMLU 78,69 % | Hugging Face |
| Otras cuantizaciones abliteradas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La abliteration puede degradar ligeramente tareas de seguimiento de instrucciones (IFEval -2,03 pp en prompt y -1,92 pp en instruccion estricta frente al base) y precisión matematica (GSM8K -1,44 pp strict).
- Al eliminar la direccion de rechazo, el modelo puede generar contenido sensible o inapropiado; no es apto para aplicaciones que exijan filtros estrictos de moderacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada, aunque son previsibles al derivar de un modelo coreano-ingles.
- Riesgo de alucinacion: no cuantificado en la model card; debe asumirse como en cualquier modelo de ~28B.
- El idioma de entrenamiento se limita a coreano e ingles; el rendimiento en castellano no esta documentado.
- Requiere un fork especifico de llama.cpp (rama `raon-1-mini`) para cargar los archivos GGUF; no funciona con versiones upstream sin actualizar.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repo por si hay atribuciones adicionales.
- El repo ocupa 161,9 GB, lo que puede complicar el almacenamiento local si se descargan todas las cuantizaciones.

## Enlaces

- [hletrd/Raon-1-mini-Uncensored-GGUF (Hugging Face)](https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF)
- [hletrd/Raon-1-mini-Uncensored (BF16 completo)](https://huggingface.co/hletrd/Raon-1-mini-Uncensored)
- [KRAFTON/Raon-1-mini (modelo base)](https://huggingface.co/KRAFTON/Raon-1-mini)
- [Fork de llama.cpp de KRAFTON (rama raon-1-mini)](https://github.com/krafton-ai/llama.cpp/tree/raon-1-mini)
- [BENCHMARKS.md del repo](https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/blob/main/BENCHMARKS.md)
