# EduardGM/mega-fusion-ns5-minigolfo-s101

## Resumen

Mega-Fusion NS5 (`mega-fusion-ns5-s101`, también referido en la model card como `mega-fusion-ns5-s101` y bajo el proyecto Parámetro Minigolfo) es un modelo de lenguaje causal de tipo mixture-of-experts (MoE) publicado por EduardGM en Hugging Face bajo licencia Apache-2.0. Se distribuye como cinco checkpoints completos (`ck_010`, `ck_025`, `ck_050`, `ck_075` y `ck_100`) que representan distintos cortes de entrenamiento, con un tamaño de repositorio de 34,5 GB y pesos en formato safetensors.

El modelo está orientado a las cuatro lenguas cooficiales del Estado espanol: castellano (es), catalan (ca), gallego (gl) y euskera (eu). Segun la model card, se encuadra en el marco "Parámetro Minigolfo", con un presupuesto declarado de hasta 500.000 filas distintas y un techo conservador de 299.940.902.142.674.370 FLOPs (aproximadamente 3×10¹⁷ FLOPs), ventana de 1.000 tokens y tokenizador oficial de 16k con semilla 101.

Su relevancia radica en combinar un tronco MoE congelado con mecanismos de compuerta causal entrenada, atención a memoria de frases e interpolación de checkpoints. La model card reporta metricas de bits por byte (BPB) sobre un conjunto de evaluacion retenido de 600 documentos, lo que permite comparar los cinco cortes de entrenamiento en las cuatro lenguas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo mixture-of-experts (MoE), tronco W7 `moe128g-ns5` congelado, con compuerta causal entrenada y modulos MoME, DPCNet y Stable LatentMoE++ |
| Parametros totales | No disponible (la model card no declara el total de parametros del tronco; el repositorio ocupa 34,5 GB en safetensors). La compuerta causal tiene 664.653 parametros |
| Parametros activos | No disponible |
| Longitud de contexto | 1.000 tokens (ventana declarada en la model card) |
| Tipos de cuantizacion | No disponible (no se publican versiones cuantizadas; solo pesos safetensors) |
| Idiomas soportados | Castellano (es), catalan (ca), gallego (gl) y euskera (eu) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de un tronco W7 `moe128g-ns5` congelado, al que se anaden tablas exactas de conteos de 3 a 7-gramas y indices de memoria de frases que se aplican unicamente en inferencia. Sobre esa base se entrena una compuerta causal de 664.653 parametros que integra tres componentes: MoME (attention multi-escala, segun la nomenclatura del autor), DPCNet y Stable LatentMoE++. Adicionalmente se aplica un posterior bayesiano causal calculado en FP64, y el corte final combina `ck_100` y `ck_075` mediante una interpolacion 80/20. La model card atribuye estas piezas a varios autores dentro del proyecto (Iznardo, Neorichi, pablosanchezcontento-afk, fj-blanco y EduardGilM).

Los cinco checkpoints (`ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`) corresponden a distintos puntos del entrenamiento. El tokenizador oficial es de 16k tokens y la semilla es 101. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta de los datos, ni si se aplico RLHF o DPO. La evaluacion declarada usa `prefix_token_id=1`, pesos en FP32 y lote 1 sobre 600 documentos retenidos.

## Capacidades

- Generacion de texto causal en castellano, catalan, gallego y euskera.
- Modelado de lenguaje con prediccion a nivel de byte (evaluada en BPB), util para tareas de continuacion y scoring.
- Soporte de contexto reducido (1.000 tokens), adecuado para documentos cortos o ventanas acotadas.
- Integracion en inferencia de indices de memoria de frases y tablas de n-gramas 3..7 que la model card describe como aplicables solo durante la inferencia.
- No se declara soporte de tool calling, function calling, modo agente ni razonamiento multi-paso.
- No se declara soporte de vision, audio u otras modalidades.
- No se declara un modo de "thinking" ni etiquetas think.

## Casos de uso

- Evaluacion comparativa de checkpoints: los cinco cortes permiten estudiar curvas de convergencia en BPB sobre las cuatro lenguas, útil para decisiones de investigacion sobre escalado y presupuesto de entrenamiento.
- Modelado de lenguaje para lenguas minoritarias: el modelo cubre euskera, gallego y catalan junto con castellano, por lo que puede emplearse en tareas de scoring y continuacion de texto para recursos lenguisticos de estas lenguas.
- Deteccion de cadenas repetidas o atribucion de n-gramas: las tablas exactas de 3..7-gramas y el indice de memoria de frases permiten implementar scoring y resaltado de coincidencias en corpus cortos.
- Prototipado de investigacion en MoE: la combinacion de tronco congelado y compuerta entrenada facilita experimentos reproducibles sobre rutado y mezcla de expertos.
- Baseline de referencia en entornos academicos: con 600 documentos retenidos y metricas BPB por lengua, sirve como linea base para comparar nuevos modelos o tecnicas de cuantizacion.
- Clasificacion y ranking de textos cortos: la ventana de 1.000 tokens y el scoring por BPB permiten ordenar candidatos en tareas de reescritura o generacion asistida con limites acotados.
- Fine-tuning ligero experimental: al ser pesos safetensors con licencia Apache-2.0, se puede partir de `ck_100` para adaptaciones en investigacion, aunque el contexto de 1.000 tokens limita las tareas largas.

## Benchmarks y rendimiento

La model card reporta la metrica `evals/bpb_heldout` v1.2 (600 documentos, `prefix_token_id=1`, FP32, lote 1). Se reproduce a continuacion:

| Corte | ES (40 %) | CA (20 %) | GL (20 %) | EU (20 %) | BPB ponderado |
|---|---:|---:|---:|---:|---:|
| `ck_010` | 1.055567 | 1.179683 | 1.232383 | 1.342620 | 1.173164 |
| `ck_025` | 0.946468 | 1.045266 | 1.100984 | 1.196541 | 1.047145 |
| `ck_050` | 0.897340 | 0.983968 | 1.040445 | 1.123913 | 0.988601 |
| `ck_075` | 0.874051 | 0.952235 | 1.008085 | 1.086067 | 0.958898 |
| `ck_100` | 0.860213 | 0.932602 | 0.989092 | 1.063695 | 0.941163 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 34,5 GB en safetensors y la model card no indica parametros totales ni activos, por lo que no se puede derivar una cifra fiable sin medir el checkpoint.
- GPU recomendadas: no disponible. Con un repositorio de ese tamano, es previsible que requiera GPUs de centro de datos (A100, H100) o varias GPU para cargar los pesos completos, pero la informacion proporcionada no lo confirma.
- Cabe en consumer GPU: no disponible. Sin datos de parametros y activos no se puede garantizar el ajuste en RTX 4090, 24 GB o inferiores; el tamano de safetensors de 34,5 GB sugiere que no cabria en una GPU de consumo de 24 GB en FP16 ni en precision completa.
- Opciones de despliegue: no se indica en la model card. El formato safetensors permite carga con bibliotecas de Python (transformers, safetensors); no se publican versiones GGUF ni recetas para llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponible. La evaluacion declarada se realiza en FP32 con lote 1, lo que sirve para reproducir numeros de BPB pero no para estimar throughput de produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Mega-Fusion NS5 (este modelo) | No disponible (repo 34,5 GB) | 1.000 | es, ca, gl, eu | Apache-2.0 | Hugging Face | BPB ponderado 0,941163 en `ck_100` |
| Alternativas comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables del mismo proyecto ni de terceros con metricas equivalentes para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. La model card no documenta sesgos demograficos, culturales ni de dominio.
- Riesgo de alucinacion: no evaluado. No hay evaluaciones de generacion libre ni de factualidad; las unicas metricas publicadas son de BPB sobre documentos retenidos.
- Limitacion de contexto: la ventana declarada es de 1.000 tokens, insuficiente para tareas de razonamiento largo, documentos extensos o conversaciones multi-turno amplias.
- Cobertura idiomatica desigual: las metricas muestran un BPB peor en euskera (1,063695 en `ck_100`) que en castellano (0,860213), lo que sugiere un rendimiento inferior en euskera dentro del mismo presupuesto de entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion, pero debe conservarse la attribucion y los archivos `NOTICE`, `NOTICE-ns5`, `NOTICE-moe128-memoria` y `NOTICE-baciyelmo-v2` incluidos en cada checkpoint.
- Caveat de produccion: el modelo no declara soporte de tool calling, agentes ni despliegue en vLLM/llama.cpp, y el repositorio con cinco checkpoints ocupa 34,5 GB, lo que complica el servicio en produccion.
- Repositorio recien creado (2026-12-31) con 0 descargas y 0 likes: no hay evidencia de uso comunitario, validacion independiente ni issues que confirmen estabilidad.
- La model card incluye referencias a mecanismos internos del proyecto (MoME, DPCNet, Stable LatentMoE++) sin definiciones detalladas; su interpretacion exacta requiere revisar los documentos `NOTICE` y repositorios asociados.

## Enlaces

- Hugging Face: https://huggingface.co/EduardGM/mega-fusion-ns5-minigolfo-s101
- Repositorio del proyecto: no disponible en la informacion proporcionada
- Paper: no disponible
- Blog o demo: no disponible
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
