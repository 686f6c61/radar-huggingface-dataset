# evolocal/inferyard-tiny-gemma4-vl-hd256

## Resumen

`evolocal/inferyard-tiny-gemma4-vl-hd256` es un modelo derivado multimodal de 44,63 millones de parametros, publicado por EvoLocal bajo licencia Apache-2.0. Se trata de un ajuste de la familia Gemma 4 con arquitectura `Gemma4ForConditionalGeneration`, pensado como modelo de pruebas extremo a extremo (end-to-end test model) para los motores de inferencia InferYard, especificamente las rutas `vllm` sobre NVIDIA Turing (`sm_75`, 64 KiB de memoria compartida) y `vllm-metal`.

La variante `hd256` se diferencia de su modelo base `EvoLocal/inferyard-tiny-gemma4-vl` en el uso de `global_head_dim=256`, con la capa de atencion de la capa 3 reinicializada para acomodar ese tamano de cabeza. El modelo combina un tronco de texto tipo transformer con atencion deslizante y atencion completa mas mezcla de expertos (MoE de 4 expertos, top-2) y un codificador de vision de una capa. Su vocabulario nativo es de 24.576 tokens SentencePiece-BPE de Gemma 4.

Su relevancia actual es acotada pero tecnica: no es un modelo de proposito general, sino un artefacto de validacion que permite probar flujos de vision-lenguaje, tool calling y modo de razonamiento con etiquetas think en hardware y engines concretos sin depender de modelos de gran escala. El repositorio ocupa 0,1 GB en BF16 safetensors y tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4ForConditionalGeneration`: `gemma4_text` (4 capas: 3 sliding_attention + 1 full_attention, hidden_size=512, 8Q/4KV/1GKV, head_dim=256, global_head_dim=256, MoE 4 expertos top-2) + `gemma4_vision` (1 capa, hidden_size=1152, 16x72, patch_size=16, pooling_kernel_size=3, position_embedding_size=256) |
| Parametros totales | 44.631.460 |
| Parametros activos | No disponible (MoE con 4 expertos y enrutado top-2; el autor no indica el numero exacto de parametros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; distribucion en BF16 safetensors (vllm / vllm-metal / transformers) |
| Idiomas soportados | No disponible (vocabulario nativo Gemma 4 de 24.576 tokens: 24 tokens nativos de control/vision/tool/thinking, 256 de fallback de bytes y 24.296 de CJK/ASCII) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 HF) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Gemma4ForConditionalGeneration`. El tronco de texto consta de 4 capas con `hidden_size=512`, distribuidas en 3 capas de atencion deslizante y 1 capa de atencion completa, con configuracion de cabezas 8Q/4KV/1GKV, `head_dim=256` y `global_head_dim=256`. Ademas incorpora una capa MoE con 4 expertos y enrutado top-2. El codificador de vision tiene 1 capa con `hidden_size=1152`, resolucion de 16x72, `patch_size=16`, `pooling_kernel_size=3` y `position_embedding_size=256`.

El entrenamiento parte del modelo `EvoLocal/inferyard-tiny-gemma4-vl` v2, migrando el 95,01 % de los parametros y reinicializando la capa de atencion de la capa 3 para el nuevo `global_head_dim=256`. A partir de ese punto se realizaron 4.500 pasos de SFT en una GPU Colab L4 en BF16. Los datos de entrenamiento son sintetizados de forma procedural, tanto texto de protocolo como imagenes renderizadas con Pillow; el autor declara contaminacion cero respecto a los conjuntos `zh-vision`, `zh-core`, `zh-smoke` y `zh-os-ops`. No se indica si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en modalidad conversacional.
- Procesamiento de imagenes y texto combinados (pipeline `image-text-to-text`), con codificador de vision de una capa.
- Soporte nativo de tool calling a traves de tokens de control de la familia Gemma 4.
- Soporte de modo de pensamiento mediante etiquetas think incluidas en el vocabulario nativo.
- Entrenamiento supervisado (SFT) para tareas de protocolo de texto y vision.
- Soporte de fallback de bytes para tokens fuera del vocabulario.
- Multilingueidad real no verificada: el vocabulario cubre CJK y ASCII, pero no hay datos de idiomas en metadatos.

## Casos de uso

- Pruebas de integracion de motores: use el modelo para validar rutas de `vllm` y `vllm-metal` en hardware Turing (`sm_75`) antes de desplegar modelos mayores, porque su tamano de 44,63 M permite ciclos de prueba rapidos.
- Validacion de servidores de inferencia de vision-lenguaje: compruebe que la carga de pesos safetensors BF16, el procesamiento de imagenes con `patch_size=16` y la generacion multimodal funcionan farm-to-fin.
- Verificacion de tool calling: testee la codificacion y decodificacion de tokens de herramienta y de etiquetas think en el tokenizer nativo de 24.576 tokens.
- Pruebas de cuantizacion y perfilado de memoria: ejecute el modelo en BF16 para establecer una linea base de uso de VRAM y comparar con experimentos posteriores.
- CI/CD de modelos: integre el modelo como caso de humo determinista en pipelines de integracion continua para detectar regresiones del engine de inferencia.
- Evaluacion de compatibilidad de `transformers`: use el modelo para comprobar que una version dada de `transformers` carga correctamente `Gemma4ForConditionalGeneration` con configuracion MoE y vision.
- Validacion de calidad de datos sinteticos: sirve como referencia frente a los conjuntos `zh-vision`, `zh-core`, `zh-smoke` y `zh-os-ops` sin contaminacion cruzada.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto de evaluacion reservado de 12 categorias, disjunto del entrenamiento:

| Metrica | Resultado |
|---|---|
| Overall | 70 / 120 (58,33 %) |
| eos_rate | 100,0 % |
| Texto | 66,67 % |
| Vision | 50,00 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 44,63 M de parametros en BF16, el peso ocupa unos 89,3 MB; la VRAM adicional por activaciones y KV cache no esta cuantificada en la informacion disponible.
- GPU objetivo: el autor lo disena para NVIDIA Turing (`sm_75`, 64 KiB de memoria compartida), por lo que es compatible con GPU consumer de esa generacion en adelante (GTX 16xx, RTX 20xx) y con cualquier GPU posterior.
- Cabe en GPU consumer con holgura; el modelo es de tamano de juguete dentro de la categoria.
- Despliegue: `vllm`, `vllm-metal` y `transformers`; el repo no distribuye pesos GGUF, por lo que `llama.cpp` u `Ollama` no estan confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `evolocal/inferyard-tiny-gemma4-vl-hd256` | 44,63 M | No disponible | Apache-2.0 | safetensors BF16 | Variante con `global_head_dim=256` |
| `EvoLocal/inferyard-tiny-gemma4-vl` | No disponible en la ficha | No disponible | Apache-2.0 | safetensors BF16 | Modelo base v2 del que deriva (95,01 % de parametros migrados) |
| Otros modelos de 44 M con vision y tool calling | No disponible | No disponible | No disponible | No disponible | No se han identificado comparables en la informacion disponible |

## Limitaciones y advertencias

- Es un modelo de pruebas end-to-end, no un modelo de produccion: la calidad de sus respuestas es muy limitada (58,33 % en el conjunto reservado propio y 50,00 % en vision).
- Alta probabilidad de alucinacion fuera de sus tareas de entrenamiento sintetico.
- Entrenado exclusivamente con datos sinteticos procedurales de texto y vision; puede presentar sesgos artefactuales derivados de esa generacion.
- No se han publicado datos de contexto, idiomas ni de evaluacion en benchmarks estandar, lo que impide compararlo con la comunidad.
- Licencia Apache-2.0 permite uso comercial, pero no hay indicacion del autor sobre idoneidad para produccion.
- La dependencia en tokens de control nativos (tool, vision, thinking) puede causar comportamientos inesperados si el tokenizer no se carga correctamente.
- El modelo no distribuye pesos cuantizados, por lo que su despliegue en entornos que solo admiten GGUF no esta soportado de forma documentada.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/evolocal/inferyard-tiny-gemma4-vl-hd256
- Modelo base: https://huggingface.co/evolocal/inferyard-tiny-gemma4-vl
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
