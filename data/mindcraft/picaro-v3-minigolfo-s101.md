# Mindcraft/picaro-v3-minigolfo-s101

## Resumen

Pícaro v3 (`picaro-v3-minigolfo-s101`) es un modelo de lenguaje publicado por Mindcraft bajo el paraguas experimental `parametro-golfo` / `minigolfo`. Se trata de un modelo orientado a lenguas iberorromances (castellano, catalan, gallego y euskera) evaluado mediante bits-per-byte (BPB) sobre un conjunto de examenes retenidos, no mediante benchmarks generativos clasicos.

El modelo combina una red neuronal de 615 millones de parametros totales (con 60,27 millones activos, lo que indica una topologia de tipo mezcla de expertos o mixtura dispersa) con una tabla de celdas de transicion discretas procedente de un corpus congelado (`corpus_mem_v2.safetensors`, 764,41 millones de celdas). El resultado reportado es un BPB ponderado de 0,9597 en el examen `evals/bpb_heldout` v1.2-2026-12-28, con un sesgo notable hacia el castellano (0,8764) frente al euskera (1,0847).

Su relevancia radica en que documenta de forma exhaustiva el presupuesto computacional (2,14e17 FLOPs medidos, limite de 3,0e17), el entrenamiento sobre 749,95 millones de tokens en 1,5 epocas y la verificacion de causalidad estricta, lo que lo hace interesante como referencia metodologica para entrenamientos de bajo coste (1,165 horas de GPU en una NVIDIA B200) en lenguas minoritarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible con detalle; red neuronal dispersa (615,03 M totales / 60,27 M activos) combinada con celdas de transicion discretas congeladas (`corpus_mem_v2.safetensors`, 764,41 M celdas) y 50 slots de lookup por token |
| Parametros totales | 615.029.465 neuronales (mas 764.411.904 celdas discretas congeladas) |
| Parametros activos | 60.270.617 |
| Longitud de contexto | No disponible como especificacion; las evaluaciones usan `max_length=1000` |
| Tipos de cuantizacion | No disponible (la evaluacion se realizo en `dtype=float32`) |
| Idiomas soportados | Castellano (ES), catalan (CA), gallego (GL), euskera (EU) segun etiquetas y evaluacion |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe con detalle el bloque backbone, pero si documenta que el sistema combina una red dispersa de 60,27 millones de parametros activos sobre 615,03 millones totales con una memoria de transiciones discretas congelada de 764,41 millones de celdas (`corpus_mem_v2.safetensors`), mas 50 slots de lookup por token. El presupuesto de calculo declarado es `6*N_act*D = 2,7120e17` FLOPs, con un limite de 3,0e17, y una medicion empirica de 2,1428e17 FLOPs mediante `FlopCounterMode`.

El entrenamiento utiliza el dataset `rubenfb23/parametro-golfo-train` (commit `afaac338583a34e7437504a26f2bfb12f7424285`), tomando estrictamente las primeras 500.000 filas distintas en orden secuencial durante 1,50 epocas, lo que da 749.952.000 tokens y 249.952 filas repetidas. Se aplicaron NorMuon V4, EMA y una validacion de causalidad estricta e independencia entre lotes (PR #149, con `max_future_diff <= 1.91e-5`, `max_batch_diff <= 1.91e-5` y `logsumexp_err = 4.77e-7`). El entrenamiento se ejecuto en una sola NVIDIA B200 durante 1,165 horas de GPU, a 178,8 mil tokens por segundo y 75,33 GiB de VRAM.

## Capacidades

- Modelado de lenguaje y prediccion de siguiente token medido en bits-per-byte sobre castellano, catalan, gallego y euskera.
- Capacidad multilingue restringida a las cuatro lenguas ibericas citadas; no hay evidencia de cobertura fuera de ese conjunto.
- Recuperacion memoristica de secuencias mediante las celdas de transicion discretas congeladas y los slots de lookup por token.
- No hay informacion sobre generacion de codigo, matematicas, vision, audio, razonamiento multi-paso, modo de reflexion o capacidades de agente.
- No hay informacion sobre soporte de tool calling o function calling.
- No hay informacion sobre etiquetas think ni modos de razonamiento explicito.

## Casos de uso

- Evaluacion comparativa de modelos en lenguas ibericas: sirve como linea base reproducible para comparar BPB en ES, CA, GL y EU bajo un protocolo fijo (`lm_eval==0.4.13`, FP32, `max_length=1000`).
- Investigacion sobre memorizacion de corpus: las 764,41 millones de celdas de transicion discretas permiten estudiar el equilibrio entre parametros neuronales y memoria discreta fija.
- Experimentos de presupuesto computacional acotado: documenta un entrenamiento completo en 2,14e17 FLOPs y 1,165 horas de B200, util como referencia para replicar metodologia a bajo coste.
- Verificacion de causalidad en modelos generativos: los tests de PR #149 (diferencia futura y diferencia entre lotes por debajo de 1,91e-5) sirven de plantilla para validar implementaciones propias.
- Analisis de brecha de rendimiento entre lenguas: la diferencia de 0,2083 BPB entre castellano (0,8764) y euskera (1,0847) permite cuantificar el coste de la escasez de datos en lenguas de menor recursos.
- Prototipado en entornos con recursos limitados: con 60,27 millones de parametros activos y pesos en safetensors, es posible inspeccionar el checkpoint en una estacion de trabajo con GPU unica para estudiar su comportamiento.

## Benchmarks y rendimiento

Resultados reportados sobre `evals/bpb_heldout` v1.2-2026-12-28 (Seed 101, FP32, `max_length=1000`, `prefix_token_id=1`, `lm_eval==0.4.13`):

| Checkpoint | ES | CA | GL | EU | BPB ponderado |
|---|---:|---:|---:|---:|---:|
| `ck_010` | 1,0630 | 1,1858 | 1,2394 | 1,3522 | 1,1807 |
| `ck_025` | 0,9616 | 1,0634 | 1,1191 | 1,2155 | 1,0642 |
| `ck_050` | 0,9170 | 1,0061 | 1,0627 | 1,1495 | 1,0105 |
| `ck_075` | 0,8918 | 0,9723 | 1,0297 | 1,1094 | 0,9790 |
| `ck_100` | 0,8764 | 0,9510 | 1,0100 | 1,0847 | 0,9597 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generativos en la informacion disponible.

## Requisitos de hardware

- VRAM en FP32 no disponible de forma explicita; el entrenamiento consumio 75,33 GiB en una NVIDIA B200.
- El tamano del repositorio es de 16,7 GB, lo que da una referencia del espacio en disco necesario para el checkpoint completo.
- GPU recomendadas: no disponible; el unico dato documentado es el uso de una NVIDIA B200 para el entrenamiento.
- No hay informacion sobre encaje en GPU de consumo (RTX 4090 y similares).
- Opciones de despliegue: no disponible; el checkpoint se distribuye en safetensors y requiere `trust_remote_code=True` segun la evaluacion reportada.
- Latencia y throughput: 178,8 mil tokens por segundo durante el entrenamiento en B200; no se documenta throughput de inferencia.
- Se recomienda verificar si los repositorios `vLLM`, `llama.cpp` u `Ollama` soportan esta arquitectura antes de asumir compatibilidad, dado que no hay informacion al respecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pícaro v3 (`Mindcraft/picaro-v3-minigolfo-s101`) | 615,03 M totales / 60,27 M activos | No disponible (evaluado a 1000 tokens) | BPB ponderado 0,9597 en `evals/bpb_heldout` v1.2 | apache-2.0 | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables de la misma serie o del mismo tamano y cobertura linguistica en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura linguistica limitada a castellano, catalan, gallego y euskera; no hay datos de rendimiento fuera de ese grupo.
- Brecha entre lenguas: el BPB del euskera (1,0847) es un 23,8 % mayor que el del castellano (0,8764), lo que indica peor calidad en la lengua menos representada.
- Solo se han publicado resultados de BPB en un unico examen (`evals/bpb_heldout` v1.2, Seed 101); no hay evidencia de generalizacion a otras tareas ni de capacidades conversacionales.
- Riesgo de memorizacion de corpus: la dependencia de celdas de transicion discretas derivadas del propio corpus (`corpus_mem_v2.safetensors`) puede sesgar las metricas hacia secuencias vistas en entrenamiento.
- Licencia apache-2.0: permite uso comercial, pero no existen clausulas especificas documentadas sobre atribucion adicional ni sobre datos de entrenamiento.
- Requiere `trust_remote_code=True` en la evaluacion declarada, lo que implica ejecutar codigo del repositorio; conviene auditar los scripts antes de desplegar en produccion.
- No hay documentacion sobre alineamiento (RLHF, DPO), seguridad, filtrado de contenido ni mitigacion de sesgos.
- No hay informacion sobre cuantizaciones, lo que complica el despliegue eficiente en entornos de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Mindcraft/picaro-v3-minigolfo-s101
- Repositorio del codigo (commit citado): https://github.com/ArthurOstapenko/parametro-golfo/commit/70594fd0bb936fefc2bdff36989a9a3136c8cdfd
- Dataset: `rubenfb23/parametro-golfo-train` (commit `afaac338583a34e7437504a26f2bfb12f7424285`)
