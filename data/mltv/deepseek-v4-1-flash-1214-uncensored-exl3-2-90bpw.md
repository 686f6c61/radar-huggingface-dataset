# mltv/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3-2.90bpw

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-EXL3-2.90bpw es una cuantizacion mixta en formato EXL3 creada por el usuario mltv sobre el modelo DeepSeek V4.1 Flash 1214, en su variante sin censura de OpenUncensored. El modelo base es un Mixture-of-Experts (MoE) de DeepSeek, y esta version aplica ediciones de pesos que eliminan las restricciones de rechazo tipicas del modelo original. La cuantizacion solo afecta a los expertos enrutados del modelo principal, manteniendo en formato original la atencion, los expertos compartidos, la vision y el modelo draft.

La relevancia de esta ficha radica en que permite ejecutar un MoE de gran escala en hardware con VRAM limitada, concretamente en 8 GPU Tesla V100-SXM2 de 32 GB, mediante decodificacion especulativa de flujo unico. El checkpoint ocupa 216,50 GB y requiere ademas 203,07 GB de tablas Engram externas del modelo original, por lo que el despliegue completo necesita unos 419,58 GB de almacenamiento. La cuantizacion alcanza un 96,502 % de acuerdo top-1 con la referencia MXFP4 en 229.815 posiciones evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer con atencion y expertos compartidos; incluye modelo draft para decodificacion especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (15.360 expertos enrutados en 40 capas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 `mul1` mixta de 2 a 5 bits en expertos enrutados; FP8 con escalas E8M0 en 62 matrices densas (atencion `wo_b` capas 0-31 y experto compartido `w2` capas 10-39) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (5 shards densos y 40 shards de expertos) |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts con 15.360 expertos enrutados distribuidos en 40 capas. La cuantizacion EXL3 se aplico unicamente a estos expertos enrutados, dejando la atencion, los expertos compartidos, la vision y el modelo draft en sus formatos originales. El reparto de bits por experto es: 3.918 expertos a 2 bits (25,51 %), 9.095 a 3 bits (59,21 %), 2.312 a 4 bits (15,05 %) y 35 a 5 bits (0,23 %). Incluyendo escalas, coeficientes y cabeceras, los shards de expertos ocupan 2,91036 bits por peso enrutado.

La calibracion siguio la receta P4 de sudoingX y utilizo 766 secuencias y 853.106 tokens. El asignador de bits otorgo mas precision a los expertos mas sensibles o frecuentemente seleccionados dentro del presupuesto de memoria, y cada capa se calibro sobre las salidas reconstruidas de la capa anterior. Los shards densos ya incorporan las ediciones FP8 de OpenUncensored, sin necesidad de superposicion adicional. El modelo base incluye un modelo draft para decodificacion especulativa de flujo unico.

## Capacidades

- Generacion de texto en dominios de codigo, matematicas, conocimiento, chat, escritura, agentico y multilingue, segun las categorias evaluadas en el informe de cuantizacion.
- Razonamiento multi-paso y soporte para agentes, con un 96,397 % de acuerdo top-1 en el dominio agentico frente a la referencia MXFP4.
- Capacidad de vision heredada del modelo base, mantenida en formato original.
- Decodificacion especulativa mediante modelo draft, que en la medicion alcanzo hasta un 95,25 % de tokens propuestos aceptados.
- Ejecucion en hardware V100 mediante el fork local OneCat V2.
- Modelo sin censura: las ediciones de pesos eliminan los rechazos tipicos del modelo original.

## Casos de uso

- Generacion de codigo en produccion: con un 96,983 % de acuerdo top-1 en el dominio de codigo (155.790 de 160.636 posiciones), el modelo es adecuado para tareas de autocompletado y generacion de codigo donde la fidelidad a la referencia MXFP4 es critica.
- Razonamiento matematico: el 96,281 % de acuerdo en el dominio de matematicas permite usar el modelo en resolucion de problemas numericos y simbolicos con una degradacion minima respecto al modelo sin cuantizar.
- Flujos agenticos multi-paso: el 96,397 % de acuerdo en el dominio agentico y la decodificacion especulativa lo hacen viable para pipelines de agentes que requieren multiples llamadas y baja latencia en hardware V100.
- Atencion al cliente automatizada: el dominio de chat mantiene un 93,603 % de acuerdo, suficiente para conversaciones multi-turno donde se prioriza el ahorro de memoria sobre la precision absoluta.
- Procesamiento de documentos largos: el dominio Long mantiene un 96,615 % de acuerdo, adecuado para tareas de resumen y extraccion sobre entradas extensas, aunque la evaluacion se limito a secuencias de 2.048 tokens.
- Despliegue en infraestructura V100 existente: el modelo esta disenado para ejecutarse en 8 GPU V100-SXM2 de 32 GB con el fork OneCat V2, lo que permite reutilizar hardware legacy sin adquirir GPU de ultima generacion.
- Generacion de contenido sin restricciones: la variante Uncensored permite casos de uso editorial o creativo donde el modelo original rechazaria solicitudes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos disponibles miden el acuerdo de cuantizacion frente a la referencia MXFP4:

| Dominio | Acuerdo top-1 | Coincidencias / posiciones | KL medio | KL p99 |
|---|---:|---:|---:|---:|
| Codigo | 96,983 % | 155.790 / 160.636 | 0,008736 | 0,094687 |
| Long | 96,615 % | 15.672 / 16.221 | 0,017618 | 0,279261 |
| Chat | 93,603 % | 12.525 / 13.381 | 0,038024 | 0,452226 |
| Conocimiento | 94,485 % | 11.050 / 11.695 | 0,030539 | 0,419831 |
| Matematicas | 96,281 % | 8.672 / 9.007 | 0,011595 | 0,114355 |
| Agentico | 96,397 % | 8.214 / 8.521 | 0,014605 | 0,144226 |
| Multilingue | 95,618 % | 7.462 / 7.804 | 0,042563 | 0,720433 |
| Escritura | 93,765 % | 2.391 / 2.550 | 0,047761 | 0,593953 |
| **Todas las posiciones** | **96,502 %** | **221.776 / 229.815** | **0,014089** | **0,196378** |

| Metrica de verosimilitud | MXFP4 | EXL3 | Cambio |
|---|---:|---:|---:|
| NLL medio (nats/token) | 0,520410 | 0,526004 | +0,005594 |
| Perplejidad | 1,682718 | 1,692157 | +0,009439 |

Medicion de inferencia (15 de diciembre de 2026, 8 x NVIDIA Tesla V100-SXM2-32GB, fork OneCat V2, decodificacion especulativa de flujo unico): 97,29 tokens/s en decodificacion agrupada en 29 peticiones; 90,51 tokens/s incluyendo tiempo hasta el primer token; rango de 81,26 a 184,46 tokens/s en 13 respuestas medidas individualmente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma desglosada. El checkpoint ocupa 216,50 GB y las tablas Engram externas 203,07 GB, para un total de 419,58 GB de almacenamiento antes de caches y repacking.
- GPU recomendadas: 8 x NVIDIA Tesla V100-SXM2-32GB, configuracion validada en la model card.
- No cabe en GPU de consumo: el tamano del checkpoint y las tablas externas lo excluyen de RTX 4090 u otras GPU consumer.
- Opciones de despliegue: fork local OneCat V2 con soporte de decodificacion especulativa de flujo unico. El cargador debe soportar expertos EXL3 de ancho mixto y tablas Engram externas; no es un checkpoint directo para Transformers estandar ni vLLM.
- Latencia y throughput: 97,29 tokens/s agrupados en decodificacion; 90,51 tokens/s incluyendo TTFT; rango individual de 81,26 a 184,46 tokens/s.
- Se requiere obtener por separado los shards 47 y 48 originales de Engram 1214 (203,07 GB) mediante `fetch_engram.py` y verificarlos con `ENGRAM.sha256`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-EXL3-2.90bpw | no disponible (15.360 expertos enrutados) | no disponible | 96,502 % acuerdo top-1 vs MXFP4; 97,29 tok/s en 8x V100 | MIT | Hugging Face (subida en curso, 45 shards) |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | referencia sin cuantizar | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1214-Uncensored (OpenUncensored) | no disponible | no disponible | referencia con ediciones sin censura, formato MXFP4 | no disponible | Hugging Face |

No se dispone de datos de parametros totales, contexto ni benchmarks estandar de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint esta incompleto: la model card indica "Upload in progress" y solicita esperar a que los 45 shards Safetensors esten disponibles y verificados antes de descargar.
- No es un checkpoint directo para Transformers estandar ni vLLM; requiere un cargador con soporte de expertos EXL3 de ancho mixto y tablas Engram externas.
- Las tablas Engram externas (203,07 GB) deben obtenerse por separado y mantenerse fuera de `model/`; el indice de pesos las excluye deliberadamente. No se deben sustituir por tablas 1017.
- La evaluacion de cuantizacion mide acuerdo con la referencia MXFP4, no precision de respuestas; un 96,502 % de acuerdo top-1 no equivale a un 96,502 % de acierto.
- Las secuencias evaluadas se limitaron a 2.048 tokens; el dominio "Long" es una categoria del dataset, no un benchmark de contexto largo.
- El dominio de chat y el de escritura son los que mas degradacion sufren (93,603 % y 93,765 % de acuerdo, con KL p99 de 0,452 y 0,594 respectivamente).
- La variante Uncensored elimina los rechazos del modelo original, lo que implica riesgo de generar contenido inapropiado o danoso sin filtros; debe evaluarse el uso en produccion.
- La licencia MIT del checkpoint no exime de las obligaciones de las licencias de los modelos base.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El rendimiento medido (97,29 tok/s) depende del workload y de un repack separado de los mismos pesos; no se incluyen runtime ni pesos repackeados.

## Enlaces

- Hugging Face: https://huggingface.co/mltv/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3-2.90bpw
- Modelo base DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/1589ebaad349c28fa53ee02584ff0b48c1728522
- Modelo base OpenUncensored: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored/tree/9b1a13fd6656c47aab4b6e0031e504b1db046ad6
- Receta de cuantizacion P4 (sudoingX): https://github.com/sudoingX/dgx-spark-deepseek-v41/tree/f8f20b370e41a3a220bc7d1ab96a61e4daa84964
- Paper de referencia (arxiv): https://arxiv.org/abs/2406.11235
