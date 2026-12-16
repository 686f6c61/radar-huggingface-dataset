# kishor1123/docshred-vlm-judge

## Resumen

DocShred VLM judge es un conjunto de adaptadores LoRA publicados por el usuario kishor1123 que convierten a Qwen3.5-2B en un juez visual para la reconstruccion de documentos triturados. El modelo recibe dos fragmentos de papel mostrados uno al lado del otro y responde si el texto impreso continua a traves del corte, lo que permite reordenar las piezas de un documento destruido.

No funciona de forma autonoma: actua como re-ranker sobre los cinco vecinos mas probables sugeridos por un modelo de vision previo (un ranker DINOv3-B o ConvNeXtV2-T, segun el tipo de trituradora). Existe un adaptador distinto por cada tipo de trituradora (strip-cut, cross-cut y micro-cut), todos entrenados sobre el dataset DocShred.

Su relevancia radica en que demuestra un enfoque hibrido de bajo coste: en lugar de entrenar un VLM completo para reconstruccion documental, se adapta un modelo de 2B con LoRA (repo de 0,3 GB) y se combina su puntuacion con la del ranker mediante un blending ponderado por alpha, logrando mejoras medibles en el caso de tiras rectas (del 99,7 % al 100,0 % en top-1 en paginas planas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-2B |
| Parametros totales | No disponible (adaptadores LoRA; el modelo base Qwen3.5-2B tiene 2B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen3.5-2B, un modelo de lenguaje y vision de 2.000 millones de parametros. El adaptador se aplica al modelo base para especializarlo en una tarea binaria de juicio visual: dadas dos piezas de papel colocadas juntas, determinar si la impresion continua a traves del corte. La respuesta yes/no se transforma en una puntuacion numerica que se usa para reordenar los candidatos propuestos por un ranker visual.

El entrenamiento se realizo sobre el dataset DocShred (kishor1123/DocShred), compuesto por documentos triturados de forma simulada. Existe un adaptador independiente por tipo de trituradora (strip, cross y micro). No se dispone de informacion sobre el numero de tokens, la composicion exacta del dataset, ni sobre el uso de RLHF, DPO u otras tecnicas de alineacion. La innovacion tecnica principal es el esquema de blending: la puntuacion final combina la del juez con alpha veces la del ranker, con alpha ajustado sobre paginas de validacion.

## Capacidades

- Juicio visual binario sobre pares de fragmentos de documento: responde si el texto continua a traves del corte.
- Re-ranking de los cinco vecinos mas probables sugeridos por un modelo de vision (DINOv3-B o ConvNeXtV2-T).
- Soporte de tres tipos de trituradora mediante adaptadores separados: strip-cut, cross-cut y micro-cut.
- Integracion con un pipeline de reconstruccion documental que dibuja las dos piezas juntas y convierte la respuesta yes/no en una puntuacion.
- No se documentan capacidades de generacion de texto general, codigo, matematicas, tool calling, agentes ni multilingues; el adaptador esta especializado exclusivamente en la tarea de juicio.

## Casos de uso

- Reconstruccion forense de documentos triturados: el juez permite reordenar fragmentos de papel triturado en tiras (strip-cut) donde el ranker visual por si solo alcanza un 34,4 % de top-1 en paginas curvadas, elevandolo al 37,8 % mediante blending.
- Digitalizacion de archivos danados: en pipelines de recuperacion de documentos historicos o deteriorados, el modelo actua como segunda etapa de verificacion sobre los candidatos propuestos por un ranker de vision.
- Re-ranking en sistemas de recuperacion visual: el esquema de juez + ranker es reutilizable en cualquier tarea donde un modelo de vision proponga vecinos y se necesite una verificacion semantica fina del emparejamiento.
- Evaluacion comparativa de rankers: el adaptador permite medir la contribucion marginal de un juez VLM frente a un ranker puro, util para decidir si merece la pena el coste adicional de inferencia.
- Investigacion en reconstruccion documental: el dataset DocShred y los adaptadores sirven como linea base reproducible para experimentar con nuevos rankers o estrategias de blending.
- Prototipado de bajo coste: al ser un LoRA de 0,3 GB sobre un modelo de 2B, permite experimentar con juicios visuales especializados sin entrenar un VLM desde cero.

## Benchmarks y rendimiento

Resultados de top-1 en porcentaje sobre paginas de test. Los rankers son modelos entrenados durante 20.000 pasos: `dinov3_b` para strip-cut y cross-cut, y `convnextv2_t` para micro-cut. La columna Blend combina la puntuacion del juez con alpha veces la del ranker, con alpha elegido sobre paginas de validacion.

| Trituradora | Piezas | Lado | Paginas | Ranker solo | Juez solo | Blend | Alpha |
|---|---|---|---|---|---|---|---|
| strip | flat | right | 200 | 99,7 | 99,3 | 100,0 | 30 |
| strip | curled | right | 200 | 34,4 | 28,7 | 37,8 | 30 |
| cross | flat | right | 20 | 88,1 | 43,3 | 88,2 | 1000 |
| cross | flat | below | 20 | 98,1 | 93,1 | 98,7 | 100 |
| cross | curled | right | 20 | 45,0 | 23,6 | 44,9 | 100 |
| cross | curled | below | 20 | 53,6 | 41,0 | 53,8 | 300 |
| micro | flat | right | 20 | 92,2 | 43,2 | 92,2 | 1000 |
| micro | flat | below | 20 | 96,6 | 77,7 | 96,8 | 300 |
| micro | curled | right | 20 | 72,1 | 31,3 | 72,1 | 1000 |
| micro | curled | below | 20 | 67,9 | 42,0 | 68,0 | 300 |

El juez aporta mejoras claras en el caso de tiras (strip), mientras que en cross-cut y micro-cut el cambio es minimo y las filas solo cubren 20 paginas. No se ha probado sobre rankers entrenados durante mas pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un LoRA sobre un modelo de 2B, la huella es la del modelo base Qwen3.5-2B mas los adaptadores (repo de 0,3 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el autor proporciona un script `vlm_judge.py` con subcomando `rerank` y dependencias `torch`, `torchvision`, `timm`, `transformers`, `peft`, `safetensors`, `huggingface_hub`, `pyarrow`, `pillow` y `numpy`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (jueces visuales especializados en reconstruccion de documentos triturados). El unico punto de comparacion documentado es el ranker visual que el juez re-ordena (DINOv3-B y ConvNeXtV2-T), cuyos resultados aparecen en la tabla de benchmarks.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente sobre triturados simulados, no sobre papel triturado real.
- No funciona de forma autonoma: requiere un ranker visual previo que proponga los cinco vecinos candidatos.
- En cross-cut y micro-cut la mejora sobre el ranker es minima, y esas evaluaciones solo cubren 20 paginas.
- No se ha probado sobre rankers entrenados durante mas pasos (los rankers de referencia son de 20.000 pasos).
- Un adaptador distinto por tipo de trituradora, lo que obliga a seleccionar el correcto en funcion del escenario.
- Riesgo de alucinacion en el juicio yes/no no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache-2.0, igual que el modelo base Qwen/Qwen3.5-2B; permite uso comercial con las obligaciones de la licencia.
- Caveat para produccion: el repo tiene 0 descargas y 0 likes, y la model card no documenta validacion fuera del dataset DocShred.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kishor1123/docshred-vlm-judge
- Dataset DocShred: https://huggingface.co/datasets/kishor1123/DocShred
- Ranker DINOv3: https://huggingface.co/kishor1123/docshred-dinov3
- Ranker ConvNeXtV2: https://huggingface.co/kishor1123/docshred-convnextv2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
