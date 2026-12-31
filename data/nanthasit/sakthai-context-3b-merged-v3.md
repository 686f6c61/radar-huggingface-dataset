# Nanthasit/sakthai-context-3b-merged-v3

## Resumen

SakThai Context 3B — Merged v3 es un modelo de generacion de texto de 3.000 millones de parametros especializado en tool calling y function calling, desarrollado por Nanthasit (House of Sak). Se obtiene por fusion de pesos completos (merged) del adaptador QLoRA `sakthai-context-3b-tools-sft-v3` sobre el modelo base Qwen2.5-3B-Instruct, con rango LoRA 16 y 3 epocas de entrenamiento.

El objetivo del modelo es resolver la seleccion y generacion de llamadas a herramientas en entornos conversacionales y de agentes, un caso de uso critico para pipelines de automatizacion. Su relevancia actual es limitada: el propio autor lo marca como deprecado y superado por `sakthai-context-3b-merged-v8.1`, y ademas corrige en la model card que el modelo no supera a su base en BFCL v3 cuando Qwen2.5-3B-Instruct se evalua con su plantilla de chat nativa (84,1 % AST frente a 74,3 %).

La arquitectura es la de Qwen2.5 (transformer denso de 3B), con ventana de contexto de 32.768 tokens en el modelo base, entrenamiento exclusivamente en ingles y licencia Qwen Research de uso no comercial. La model card no documenta configuraciones de decodificacion especulativa ni atencion lineal propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2, `qwen2` en transformers) |
| Parametros totales | 3B (según nombre y modelo base Qwen2.5-3B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el base Qwen2.5-3B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | GGUF (proporcionado `Q4_K_M` en el repo hermano `sakthai-context-3b-merged-v3-GGUF`); pesos completos en fp16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Qwen Research License (uso no comercial) |
| Formato de pesos | safetensors (pesos completos fusionados) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer denso de 3B parametros con atencion por grupos (GQA) y RoPE. Sobre el se aplico un ajuste fino con QLoRA de rango 16 durante 3 epocas sobre el dataset `Nanthasit/sakthai-cycle-suite-v1` v1.4.0, en version solo en ingles y con verificacion de fugas (leak-checked). Posteriormente los adaptadores se fusionaron en pesos completos en fp16 sobre CPU de Colab.

El entrenamiento se ejecuto en una Kaggle T4 durante 3 epocas. La model card no documenta tecnicas adicionales como RLHF, DPO, decodificacion especulativa ni variantes de atencion lineal; las innovaciones declaradas se limitan al propio proceso de fusion y a una plantilla (prompt) especifica de SakThai que, segun el autor, provoca una caida de unos 16 puntos en el rendimiento de Qwen base en BFCL v3. El modelo se distribuye tambien en GGUF (incluido `sakthai-3b-v3-Q4_K_M.gguf`) para Ollama y llama.cpp.

## Capacidades

- Generacion de texto conversacional en ingles con soporte multi-turno.
- Tool calling y function calling: seleccion de herramienta y generacion de argumentos.
- Llamadas paralelas a herramientas (formato BFCL v3).
- Capacidad para responder sin invocar herramientas (preguntas "no-call").
- Integracion con plantilla de chat de Qwen2.5 via `transformers`.
- Uso como modelo de agente en flujos multi-paso.
- Disponible en formato GGUF para inferencia local (Ollama, llama.cpp).
- No se documentan capacidades de vision, audio ni modos de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Seleccion de herramienta en agentes: en un orquestador de agentes, el modelo recibe la descripcion de las funciones disponibles y el historial y devuelve la funcion a invocar; su 94,44 % de seleccion macro en BFCL v3 non-live lo hace util para esta tarea concreta.
- Generacion de argumentos JSON para APIs: el 74,31 % AST en BFCL v3 indica que produce estructuras sintacticamente validas en la mayoria de casos, util en pipelines de llamadas a APIs REST.
- Automatizacion de flujos en entornos controlados (no comerciales): por la licencia Qwen Research, puede emplearse en investigacion academica, prototipos personales o entornos internos no lucrativos.
- Experimentos de investigacion sobre tool calling en modelos de 3B: el modelo sirve como punto de comparacion frente a Qwen2.5-3B-Instruct con su plantilla nativa.
- Despliegue en entornos con VRAM limitada: la variante GGUF `Q4_K_M` permite ejecutarlo en GPUs de consumo con pocos GB de VRAM.
- Generacion de codigo y scripts sencillos para invocar funciones: el modelo hereda capacidades de codigo del base Qwen2.5, aunque no estan evaluadas especificamente.

## Benchmarks y rendimiento

Datos declarados por el autor (sin verificar, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (n=500) | Overall Selection | 88,6 % |
| SakThai Bench v2 (n=500) | Overall Strict | 34,7 % |
| SakThai Bench v2 (n=500) | Partial | 50,0 % |
| SakThai Bench v2 (n=500) | Held-Out Tools (n=41) | 78,0 % |
| BFCL v3 Non-Live (n=1240) | Selection macro | 94,44 % |
| BFCL v3 Non-Live (n=1240) | AST macro | 74,31 % |
| BFCL v3 (n=1240) | Overall AST micro | 73,39 % |

Correccion declarada por el autor (25 de diciembre de 2026): con su plantilla de chat nativa, Qwen2.5-3B-Instruct alcanza 84,1 % AST en BFCL v3 frente a 74,3 % de este modelo, por lo que el fine-tune no supera al base cuando ambos se evaluan con su propia plantilla. Tambien se reporta 1 caso degenerado en bench-v2.

## Requisitos de hardware

- VRAM para inferencia en fp16: aproximadamente 6-7 GB para el modelo y pequenos margenes para tokenizer y contexto; se recomienda GPU con al menos 8 GB en fp16.
- VRAM para GGUF `Q4_K_M`: aproximadamente 2,5-3 GB, con lo que cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090 con margen amplio.
- GPU recomendadas en fp16: A100 40/80 GB, H100, L4, A10G o RTX 4090. En entornos academicos, T4 16 GB (el autor realizo evaluacion en Kaggle T4) es suficiente para inferencia.
- Cabe en GPU de consumo: si, tanto en fp16 como en GGUF Q4_K_M.
- Opciones de despliegue: `transformers` (safetensors), llama.cpp, Ollama (`ollama run hf.co/Nanthasit/sakthai-context-3b-merged-v3-GGUF`), text-generation-inference (tag `text-generation-inference` en el repo). El repo cuenta con `endpoints_compatible` para despliegue gestionado de HF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 AST non-live | Licencia | Estado |
|---|---|---|---|---|---|
| sakthai-context-3b-merged-v3 (objeto de la ficha) | 3B | no especificado (base 32K) | 74,31 % | Qwen Research (no comercial) | Deprecado, sustituido por v8.1 |
| sakthai-context-3b-merged-v8.1 | 3B | no especificado | 86,5 % | Qwen Research | Modelo de referencia de la familia, recomendacion activa |
| Qwen2.5-3B-Instruct (modelo base) | 3B | 32.768 tokens | 84,1 % (plantilla nativa) | Qwen Research | Base, disponible oficialmente |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | no especificado | 65,6 % | Qwen Research | Adapter LoRA, tamano menor |

## Limitaciones y advertencias

- El autor declara explicitamente el modelo como deprecado y superado por `sakthai-context-3b-merged-v8.1`; no se recomienda su uso en nuevos proyectos.
- El modelo no supera a Qwen2.5-3B-Instruct en BFCL v3 cuando se evalua con la plantilla nativa del base (84,1 % frente a 74,3 %); la mejora aparente del fine-tune depende de una plantilla especifica que perjudica al base.
- Licencia Qwen Research: uso no comercial unicamente. La model card indica que versiones previas declararon Apache 2.0 por error; esa declaracion queda rectificada.
- Entrenado solo en ingles; rendimiento en espanol u otros idiomas no esta documentado y es probable que sea degradado.
- Riesgo de alucinacion de nombre de herramienta o argumentos: el 34,7 % Strict en bench-v2 indica una tasa alta de respuestas exactas imperfectas (argumentos ausentes o extraneos), aunque la seleccion de herramienta sea correcta el 88,6 % de las veces.
- Se reporta 1 caso degenerado en bench-v2, lo que sugiere que la generacion puede fallar puntualmente en algunas plantillas de salida.
- Los resultados de benchmarks estan marcados como no verificados (`verified: false`); los propios metricos son del dataset interno del autor (SakThai Bench v2).
- El contexto efectivo de la variante fine-tuneada no esta verificado; el modelo base soporta 32K pero no se ha documentado el impacto del ajuste sobre esa ventana.
- No se documenta soporte de tool calling en el esquema OpenAI; la integracion debe hacerse con la plantilla de chat de Qwen2.5.

## Enlaces

- Modelo: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v3
- SHA del modelo equivalente en GGUF: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v3-GGUF
- Adaptador lineage: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Dataset de benchmarks interno: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Resultados de calibracion BFCL: https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Reemplazo recomendado: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Perfil del autor: https://huggingface.co/Nanthasit
