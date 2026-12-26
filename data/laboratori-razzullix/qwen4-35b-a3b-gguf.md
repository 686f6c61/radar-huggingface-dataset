# LABORATORI-RAZZULLIX/Qwen4-35B-A3B-GGUF

## Resumen
Qwen4-35B-A3B-GGUF es la conversion a formato GGUF y cuantizacion del modelo base Qwen/Qwen4-35B-A3B, publicada por LABORATORI-RAZZULLIX (Milano, Italia). Se trata de un artefacto derivado, no de un fine-tune ni de un reentrenamiento: el autor distribuye pesos cuantizados para su uso con llama.cpp y servidores compatibles con endpoints, manteniendo la licencia Apache-2.0 del modelo original.

El modelo base es un transformer de tipo mixture-of-experts (MoE) de la familia Qwen4, con 35B parametros totales y 3B parametros activos por token, segun la nomenclatura del identificador. La cuantizacion permite ejecutar el modelo en tarjetas graficas de consumo de 16 GB (por ejemplo, una RTX 5060 Ti) con cuantizaciones de 2 y 4 bits, reduciendo el peso de 105,77 GB en BF16 a 12,96 GB (IQ2_XXS) o 26,14 GB (IQ4_XS).

Resulta relevante porque el autor publica evaluaciones comparativas entre cuantizaciones y BF16 en tareas de razonamiento matematico y evaluacion de codigo, ademas de un sidecar MTP (multi-token prediction) para decodificacion especulativa que eleva el throughput de 98 a 120 tokens por segundo en una GPU de 16 GB. El repositorio acumula 4016 descargas desde su creacion el 22 de diciembre de 2026.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts); detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el identificador indica 35B y 3B activos |
| Parametros activos | 3B segun el nombre del modelo (no confirmado en la model card) |
| Longitud de contexto | No disponible en la informacion proporcionada; los ejemplos de uso emplean `-c 16384` |
| Tipos de cuantizacion | IQ2_XXS (12,96 GB), IQ4_XS (26,14 GB); el sidecar MTP usa Q4_K_M |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); sidecar MTP en GGUF Q4_K_M |

## Arquitectura y entrenamiento
El artefacto es una conversion y cuantizacion con perdida (lossy) de Qwen/Qwen4-35B-A3B, un modelo MoE de la familia Qwen4. El autor declara explicitamente que no se trata de un fine-tune, no hay reentrenamiento ni nuevos datos de entrenamiento, y que los metodos y el procedimiento de entrenamiento se mantienen como secreto comercial. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esa informacion corresponde al modelo base y no se reproduce aqui.

La innovacion practica del paquete es doble: por un lado, cuantizaciones con imatrix (tag `imatrix`) para IQ2_XXS e IQ4_XS; por otro, un sidecar de pesos draft MTP (`Qwen4-35B-A3B-RAZ-MTP-Q4_K_M.gguf`) que habilita decodificacion especulativa mediante `--spec-type draft-mtp --spec-draft-n-max 3`. Segun el autor, con una RTX 5060 Ti de 16 GB y decodificaciones de 256-512 tokens (mediana de 3 ejecuciones), el modelo alcanza 120 t/s con el sidecar frente a 98 t/s sin el. Repartir el mismo fichero entre tres tarjetas resulta mas lento (95-114 t/s) que usar una sola.

## Capacidades
- Generacion de texto conversacional (tag `conversational`).
- Razonamiento con modo thinking habilitado: la evaluacion usa `reasoning_effort=high` y etiquetas think, con presupuesto de generacion de hasta 8192 tokens.
- Resolucion de problemas matematicos (GSM8K, MATH-500).
- Evaluacion de codigo y ejecucion mental de programas (CRUXEval-O).
- Conocimiento general y razonamiento de dominio amplio (MMLU-Pro).
- Decodificacion especulativa mediante sidecar MTP para acelerar la inferencia.
- Compatibilidad con endpoints (`endpoints_compatible`) y con el motor de plantillas `--jinja` de llama.cpp.
- Soporte de tool calling y funcionamiento como agente: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso
- Inferencia local en GPU de consumo: con IQ2_XXS (12,96 GB) o IQ4_XS (26,14 GB) el modelo cabe en una RTX 5060 Ti de 16 GB o en una RTX 4090 de 24 GB respectivamente, con `-ngl 999` y Flash Attention activado.
- Servidor HTTP con llama.cpp: el ejemplo `llama-server -m ... -c 16384 -ngl 999 -fa on --jinja` permite exponer una API compatible con endpoints para integrarla en aplicaciones existentes sin reescribir el cliente.
- Razonamiento matematico asistido: el modelo obtiene entre 94,67 % y 97,33 % en GSM8K y MATH-500 segun cuantizacion, lo que lo hace adecuado para tutoria o verificacion de pasos intermedios con presupuesto de razonamiento alto.
- Evaluacion de codigo y revision de cambios: CRUXEval-O mide la capacidad de predecir la salida de fragmentos de codigo; el modelo mantiene 94,67 % en ambas cuantizaciones, por lo que sirve para revisiones automatizadas o generacion de tests.
- Despliegue con decodificacion especulativa: en entornos interactivos donde importa el tiempo hasta el primer token y el throughput, el sidecar MTP aporta un 22 % adicional de velocidad (120 t/s frente a 98 t/s) en una unica GPU de 16 GB.
- Experimentacion y benchmarking de cuantizaciones: el repositorio publica resultados por cuantizacion con el mismo harness, prompts y parser, lo que permite usar el paquete como referencia reproducible para estudiar el impacto de la cuantizacion en modelos MoE.
- Prototipado con recursos limitados: IQ2_XXS reduce el peso a 12,96 GB (un 87,7 % menos que BF16), util para pruebas en portatiles con GPU o en entornos donde el almacenamiento y la VRAM son escasos, siempre que se evalue la tarea concreta antes de llevarlo a produccion.

## Benchmarks y rendimiento
Resultados publicados por el autor: 75 preguntas x 4 muestras por tarea, thinking habilitado (`reasoning_effort=high`), temperatura 1.0, top_p 0.95, top_k 20. La fila IQ2_XXS uso un presupuesto de generacion de 8192 tokens; las otras dos, el valor por defecto del harness de 2048. MATH-500 corregido con `math_verify`.

| Fichero | Tamano | GSM8K | MATH-500 | CRUXEval-O | MMLU-Pro | Media |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-RAZ-IQ2_XXS.gguf | 12,96 GB | 94,67 % | 96,00 % | 94,67 % | 94,67 % | 95,00 % |
| Qwen4-35B-A3B-RAZ-IQ4_XS.gguf | 26,14 GB | 97,33 % | 97,33 % | 94,67 % | 97,33 % | 96,67 % |
| BF16 (referencia) | 105,77 GB | 95,00 % | 99,70 % | 95,30 % | 91,30 % | 95,33 % |

El autor advierte que las cifras son indicativas y que las comparaciones entre filas no son homogeneas debido a la diferencia en el presupuesto de generacion. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 12,96 GB para IQ2_XXS y 26,14 GB para IQ4_XS solo en pesos; hay que sumar el contexto (los ejemplos usan `-c 16384`) y el sidecar MTP en Q4_K_M si se usa decodificacion especulativa.
- GPU recomendadas: RTX 5060 Ti de 16 GB para IQ2_XXS (medido por el autor); para IQ4_XS hace falta al menos 32 GB de VRAM, por lo que encajan A100 40/80 GB, H100 o RTX 5090, aunque el autor no publica mediciones en esas tarjetas.
- Cabe en GPU de consumo: IQ2_XXS si, en tarjetas de 16 GB o mas; IQ4_XS no en tarjetas de 16 GB.
- Opciones de despliegue: llama.cpp (`llama-server`) con `-ngl 999 -fa on --jinja`; compatibilidad declarada con endpoints. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 120 t/s con sidecar MTP y 98 t/s sin el, en una RTX 5060 Ti de 16 GB, decodificaciones de 256-512 tokens, mediana de 3 ejecuciones. Repartir el fichero entre tres GPU da 95-114 t/s, peor que una sola tarjeta.
- Comando con sidecar: `llama-server -m Qwen4-35B-A3B-RAZ-IQ2_XXS.gguf -md Qwen4-35B-A3B-RAZ-MTP-Q4_K_M.gguf --spec-type draft-mtp --spec-draft-n-max 3 -c 16384 -ngl 999 -fa on --jinja -t 24`.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RAZ-IQ2_XXS | 56,38B (metadatos) / 3B activos | No disponible (ejemplos con 16384) | Media 95,00 % en GSM8K, MATH-500, CRUXEval-O y MMLU-Pro | Apache-2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B-RAZ-IQ4_XS | 56,38B (metadatos) / 3B activos | No disponible (ejemplos con 16384) | Media 96,67 % en las mismas pruebas | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 56,38B (metadatos) / 3B activos | No disponible | Media 95,33 % en las mismas pruebas | Apache-2.0 | Pesos originales en Hugging Face |

No se dispone de datos de modelos comparables de otros desarrolladores con la misma arquitectura o tamano en la informacion proporcionada.

## Limitaciones y advertencias
- Hereda todas las limitaciones y sesgos del modelo base Qwen/Qwen4-35B-A3B; no se enumeran en detalle.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de factualidad; las metricas publicadas son de matematicas, codigo y MMLU-Pro.
- IQ2_XXS es una cuantizacion con perdida de 2 bits y el propio autor la declara no apta para tareas criticas de calidad sin evaluacion previa de la tarea.
- Las cifras de la tabla no son comparables entre filas: la fila IQ2_XXS uso un presupuesto de generacion de 8192 tokens frente a 2048 en las demas, y el numero de muestras es pequeno (75 preguntas x 4).
- Idioma: la model card declara solo ingles (`en`); el comportamiento en castellano no esta evaluado.
- Restricciones de licencia: Apache-2.0, uso comercial permitido; obliga a conservar LICENSE y NOTICE y a declarar los cambios (Apache-2.0 §4(b)).
- El autor no esta afiliado ni respaldado por Alibaba Group ni por el Qwen Team; no es un fine-tune ni un reentrenamiento.
- Los metodos y el procedimiento de entrenamiento del artefacto se declaran secreto comercial, por lo que no son auditables.
- El sidecar MTP y el contexto largo consumen VRAM adicional; en tarjetas de 16 GB hay que vigilar el presupuesto total.
- No hay informacion sobre soporte de tool calling, agentes o multimodalidad; no asumir esas capacidades sin probarlas.

## Enlaces
- Repositorio GGUF: https://huggingface.co/LABORATORI-RAZZULLIX/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Politica de derechos de autor: ./COPYRIGHT_POLICY.md (en el repositorio)
- Resumen de contenido de entrenamiento: ./TRAINING_DATA_SUMMARY.md (en el repositorio)
- Licencia: ./LICENSE (en el repositorio)
- Avisos: ./NOTICE (en el repositorio)
