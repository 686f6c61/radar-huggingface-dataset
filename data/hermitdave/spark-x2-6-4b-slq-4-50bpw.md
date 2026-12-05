# hermitdave/Spark-X2.6-4B-SLQ-4.50bpw

## Resumen

Spark-X2.6-4B-SLQ-4.50bpw es una cuantizacion de 4 bits del modelo XHToken/Spark-X2.6-4B, publicada por el usuario hermitdave para su uso con la libreria mlx-lm en hardware Apple Silicon. El checkpoint aplica el algoritmo MACaQ (Huawei CSL) combinado con una rotacion Walsh-Hadamard de 32 bloques, almacenando los pesos en codigos MXFP4 nativos de MLX y rotando las activaciones en linea. El resultado es un modelo de aproximadamente 926 millones de parametros reales en safetensors que ocupa 5,7 GB en el repositorio y que segun la model card mantiene la calidad del BF16 original con una perdida estadisticamente no significativa en las cinco tareas zero-shot evaluadas.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion (MACaQ con rotacion Hadamard) que mejora de forma medible a las alternativas RTN y weight-only en el mismo rango de bits; por otro, advierte de una discrepancia importante entre el nombre comercial del checkpoint ("4B") y el numero real de parametros reportado por safetensors (926 millones), dato que cualquier evaluador debe verificar antes de desplegar.

El modelo base es un transformer de generacion de texto en ingles, con licencia Apache-2.0, y el checkpoint cuantizado hereda esa licencia. La model card no documenta la longitud de contexto del modelo base ni los idiomas soportados mas alla del ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Spark-X2.6-4B); cuantizacion MACaQ con rotacion Walsh-Hadamard de 32 bloques |
| Parametros totales | 926.670.336 (segun safetensors); el nombre del checkpoint indica "4B", discrepancia no aclarada en la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la validacion usa contexto 2048) |
| Tipos de cuantizacion | W4A16 con codigos MXFP4 E8M0; variantes comparadas en la model card: MACaQ Hadamard 4.25 bpw, MACaQ weight-only 4.25 bpw, RCO 4.5 nominal, MXFP4 RTN 4.25 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx-lm); requiere `trust_remote_code=True` por el shim `model_file` |

## Arquitectura y entrenamiento

El checkpoint no entrena un modelo nuevo: cuantiza el modelo base XHToken/Spark-X2.6-4B. Para cada capa lineal cuantizada se aplica una escala por canal `t`, se rota la matriz a una base Walsh-Hadamard de 32 bloques, se seleccionan exponentes bajo la Hessiana diagonal y se refina con Flip-Refinement bajo la Hessiana rotada completa. Los pesos se almacenan como codigos MXFP4 E8M0 nativos de MLX y las activaciones se rotan en linea mediante el modulo `macaq_model.py` incluido en el repositorio.

La calibracion uso 65.536 tokens de WikiText, secuencias de 512 tokens, ridge 1.0, alpha 1.0 y 256 barridos de flip, con el kernel de flip fusionado de `macaq_refine.py`. El algoritmo MACaQ procede de Huawei CSL (Apache-2.0) y el kernel fusionado se adapto de rgarcia-fx/macaq-mlx. La model card no detalla el dataset de preentrenamiento del modelo base, ni si hubo RLHF o DPO, ni el numero de tokens de entrenamiento original.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline text-generation, tag conversational).
- Razonamiento de sentido comun y respuesta a preguntas de opcion multiple, segun las tareas ARC, HellaSwag, WinoGrande y MMLU evaluadas en la model card.
- Inferencia optimizada para Apple Silicon mediante mlx-lm, con decodificacion a 96 tokens por segundo en un M3 Max de 64 GB.
- Compatibilidad con oMLX y con el cargador de mlx-lm usando `trust_remote_code=True`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles segun el campo `language: en`.

## Casos de uso

- Prototipado local en Mac: desarrolladores con un Apple Silicon de 32 GB o mas pueden cargar el checkpoint en mlx-lm y probar generacion de texto sin GPU dedicada, con un pico de memoria de 3,71 GB medido en M3 Max.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye tablas de perplejidad y estadistica pareada (McNemar) que sirven como referencia para comparar MACaQ Hadamard frente a RTN, RCO y weight-only en el mismo modelo base.
- Generacion de texto en ingles para tareas de baja latencia: con 96 tokens por segundo en decodificacion, es adecuado para demos interactivas y asistentes conversacionales ligeros en local.
- Clasificacion y respuesta a preguntas de opcion multiple: las tareas ARC y WinoGrande muestran que el modelo conserva capacidad de eleccion entre alternativas, util para pipelines de evaluacion automatizada.
- Investigacion sobre rotaciones Hadamard en cuantizacion: el codigo `macaq_model.py` y el kernel de flip permiten reproducir y extender el metodo en otros checkpoints.
- Despliegue en entornos con memoria limitada: al ocupar 3,71 GB de pico frente a 8,98 GB en BF16, encaja en equipos donde el modelo original no cabria.
- Fallback de mayor velocidad: la variante weight-only del mismo autor alcanza 122,2 tokens por segundo con 3,24 GB, util cuando la latencia prima sobre la calidad.

## Benchmarks y rendimiento

Perplejidad en WikiText-2 (199.902 tokens, contexto 2048):

| Modelo | PPL |
|---|---:|
| BF16 | 23,14 |
| MACaQ Hadamard 4.25 | 25,73 |
| MACaQ weight-only 4.25 | 25,78 |
| RCO 4.5 nominal | 27,71 |
| MXFP4 RTN 4.25 | 129,63 |

Throughput en M3 Max (64 GB), prompt WikiText-2 de ~988 tokens, 256 tokens generados, `mlx_lm.generate`:

| Modelo | Prompt TPS | Decode TPS | Memoria pico |
|---|---:|---:|---:|
| BF16 | 1292,7 | 41,3 | 8,98 GB |
| MACaQ Hadamard 4.25 | 1171,3 | 96,0 | 3,71 GB |
| MACaQ weight-only 4.25 | 1274,0 | 122,2 | 3,24 GB |
| RCO 4.5 nominal | 1272,0 | 104,6 | 3,85 GB |

Zero-shot (400 items por tarea, intervalos de confianza Wilson al 95%):

| Tarea | BF16 | MACaQ Hadamard | Delta | p (McNemar) | Weight-only | RCO 4.5 |
|---|---:|---:|---:|---:|---:|---:|
| ARC-Challenge | 0,3475 | 0,3550 | +0,0075 | 0,7359 | 0,3025 | 0,3000 |
| ARC-Easy | 0,5775 | 0,5775 | 0,0000 | 1,0000 | 0,5175 | 0,5225 |
| HellaSwag | 0,4000 | 0,3800 | -0,0200 | 0,0386 | 0,4000 | 0,3800 |
| WinoGrande | 0,5350 | 0,5575 | +0,0225 | 0,3425 | 0,5200 | 0,5175 |
| MMLU | 0,3225 | 0,3050 | -0,0175 | 0,3240 | 0,2825 | 0,2700 |

El autor concluye perdida estadisticamente nula bajo correccion de Bonferroni (alpha = 0,01) en las cinco tareas. HellaSwag es nominalmente p = 0,0386 y no sobrevive a la correccion. Frente a weight-only, Hadamard gana en ARC-Challenge (p = 0,0046) y ARC-Easy (p = 0,0079); frente a RCO, gana en ARC-Challenge (p = 0,0038) y ARC-Easy (p = 0,0103, borderline tras correccion).

## Requisitos de hardware

- VRAM equivalente: 3,71 GB de pico medidos en M3 Max con la variante Hadamard; 3,24 GB con weight-only; 8,98 GB en BF16.
- Hardware de referencia: Apple Silicon con memoria unificada; el autor valido en un M3 Max de 64 GB.
- No se documentan pruebas en GPU NVIDIA (A100, H100, RTX 4090); mlx-lm esta orientado a Apple Silicon, por lo que el despliegue en CUDA requeriria convertir los pesos a otro formato.
- Cabe en equipos consumer Apple Silicon con 16 GB o mas de memoria unificada, segun el pico de 3,71 GB.
- Opciones de despliegue: mlx-lm y oMLX con `trust_remote_code=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 1171,3 TPS de prompt y 96,0 TPS de decodificacion (Hadamard); 1274,0 y 122,2 TPS respectivamente (weight-only).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-2 | Decode TPS (M3 Max) | Licencia |
|---|---|---:|---:|---:|---|
| Spark-X2.6-4B-SLQ-4.50bpw (Hadamard) | 926,7 M | no disponible | 25,73 | 96,0 | Apache-2.0 |
| Spark-X2.6-4B MACaQ weight-only 4.25 | no disponible | no disponible | 25,78 | 122,2 | Apache-2.0 |
| Spark-X2.6-4B RCO 4.5 | no disponible | no disponible | 27,71 | 104,6 | Apache-2.0 |
| Spark-X2.6-4B BF16 | no disponible | no disponible | 23,14 | 41,3 | Apache-2.0 |
| MXFP4 RTN 4.25 | no disponible | no disponible | 129,63 | no disponible | Apache-2.0 |

No se dispone de comparacion con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Discrepancia de tamano: el nombre del checkpoint indica "4B" pero safetensors reporta 926.670.336 parametros; conviene verificar el modelo base antes de asumir capacidades de un modelo de 4 mil millones de parametros.
- Rendimiento absoluto bajo: MMLU 0,3050 y HellaSwag 0,3800 en la variante cuantizada, muy por debajo de modelos de su categoria; no es adecuado para tareas que exijan razonamiento complejo.
- Solo ingles: el campo `language: en` y la ausencia de datos multilingues limitan su uso fuera de ese idioma.
- Longitud de contexto no documentada: la validacion usa contexto 2048, pero no se confirma cual es el maximo del modelo base.
- Requiere `trust_remote_code=True` por el shim `model_file`, lo que implica ejecutar codigo del repositorio; revisar `macaq_model.py` antes de desplegar en produccion.
- Dependencia de mlx-lm y Apple Silicon: no hay soporte documentado para CUDA, vLLM o llama.cpp, lo que restringe el despliegue en servidores tradicionales.
- Riesgo de alucinacion: no se documenta ninguna mitigacion especifica (RLHF, DPO ni filtros); el modelo base no detalla su proceso de alineamiento.
- HellaSwag muestra una degradacion nominal (p = 0,0386) que no sobrevive a la correccion de Bonferroni; bajo un criterio alpha = 0,05 sin corregir, la cuantizacion no seria estadisticamente sin perdida en esa tarea.
- La model card no documenta sesgos conocidos del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar la atribucion a Huawei CSL, rgarcia-fx y XHToken/SparkLLM.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/hermitdave/Spark-X2.6-4B-SLQ-4.50bpw
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Algoritmo MACaQ (Huawei CSL): https://github.com/huawei-csl/MACaQ
- Port macaq-mlx: https://github.com/rgarcia-fx/macaq-mlx
- Hermes Agent: https://hermes-agent.nousresearch.com/
