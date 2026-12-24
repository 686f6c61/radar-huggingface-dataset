# gasek2/Qwen3.5-35B-A3B-abliterated-REAP-Trellis

## Resumen
Qwen3.5-35B-A3B-abliterated-REAP-Trellis es una version cuantizada y podada del modelo Mixture-of-Experts huihui-ai/Huihui-Qwen3.5-35B-A3B-abliterated, preparada por el usuario gasek2 para el motor de inferencia Kora-Cheetah. La variante parte de un modelo base de 35B parametros totales con aproximadamente 3B activos (nomenclatura A3B) y aplica dos tecnicas de compresion: cuantizacion Trellis a 2,5 bits por peso (bpw) y poda de expertos MoE mediante REAP. El resultado reduce el peso de 71,9 GB en BF16 a 6,83 GB, una compresion de aproximadamente 10,5 veces.

La relevancia de esta build radica en que permite ejecutar un modelo MoE de 35B en hardware de consumo, como Macs Apple Silicon con 8 a 16 GB de memoria unificada. Ademas, el autor elimina el mecanismo de rechazo (abliteration heredado del modelo base) y retira las cabezas de vision y MTP, por lo que el modelo queda orientado a generacion de texto y codigo. El repositorio esta bajo licencia Apache 2.0 y se distribuye en un formato propietario `.kora4` ligado al motor Kora-Cheetah.

No obstante, la informacion publica es muy limitada: el modelo no tiene descargas ni likes, carece de ficha de pipeline estandar en Hugging Face y no declara idiomas soportados de forma oficial. Los datos de cuantizacion y evaluacion provienen unicamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) densa en atencion, heredada de Qwen3.5-35B-A3B; 40 capas con expertos enroutadores |
| Parametros totales | 35B (según el nombre del modelo base, no confirmado en la model card) |
| Parametros activos | ~3B (denominacion A3B del modelo base; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Trellis 2,5 bpw (Viterbi con calibracion imatrix) para expertos MoE de capas 0-37; Q4_0_F16 y Q8_0 para capas criticas (embed_tokens, lm_head, expertos de capas 38-39, atencion y expertos compartidos) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.kora4` (formato propietario del motor Kora-Cheetah), tokenizer en JSON de 12 MB |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura MoE de Qwen3.5-35B-A3B: un transformer con 40 capas y expertos enroutadores por capa (256 expertos por capa en la version completa). Sobre esa base, el autor aplica una compresion en dos fases. Primero, cuantizacion guiada por sensibilidad: los expertos MoE de las capas 0 a 37 pasan a `DTYPE_TRELLIS` a 2,5 bpw mediante decodificacion de Viterbi y calibracion con matriz Hessiana de activaciones (imatrix), mientras que las capas consideradas criticas se mantienen en Q4_0_F16 o Q8_0. Segundo, poda REAP (Router-weighted Expert Activation Pruning): se calcula la norma de activacion ponderada por router ($w \cdot \|\text{out}\|_2$) sobre 18 prompts diversos que cubren codigo, matematicas, ciencia, logica, ruso e ingles, y se eliminan los expertos mas "frios" de forma desigual por capa. Se conservan 192 expertos en las capas de borde 0-4 y 35-37, 180 en las capas 5-9, 30-34 y 38-39, y 152 en las capas centrales 10-29, con una media de 143,4 expertos por capa sobre 256 originales.

La model card no documenta los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO), ni las innovaciones de la version original. Las cabezas de vision (`visual.*`) y de prediccion multi-token (`mtp.*`) se eliminan durante la conversion, y el mecanismo de rechazo heredado del modelo base huihui-ai/Huihui-Qwen3.5-35B-A3B-abliterated se conserva en la build final. La decodificacion especulativa es opcional mediante un borrador `qwen3.5-0.8b.kora4` compatible con el tokenizer.

## Capacidades
- Generacion de texto y codigo (el ejemplo de uso de la model card es escribir una implementacion de LRUCache en Python).
- Razonamiento matematico, cientifico y logico, segun el desglose de la suite de 50 tareas (Matematicas 10/10, Codigo 10/10, Ciencia 10/10, Logica 10/10).
- Soporte multilingue parcial: la evaluacion incluye 8/10 en ruso y el pipeline de calibracion usa prompts en ruso e ingles, pero la model card no declara una lista oficial de idiomas.
- Modo de razonamiento desactivable: la CLI de inferencia incluye la bandera `--no-think`, lo que indica que la version base tiene etiquetas think heredadas de Qwen3.5.
- Decodificacion especulativa con un borrador `qwen3.5-0.8b.kora4` para acelerar la generacion.
- Comportamiento "abliterated" (sin mecanismos de rechazo) heredado del modelo base, orientado a respuestas sin filtros de seguridad.
- Capacidades de vision y multi-token prediction eliminadas en esta build.

## Casos de uso
- Asistente de codigo en local para Macs Apple Silicon: la build de 6,83 GB cabe en 8-16 GB de memoria unificada, lo que permite ejecutar generacion de codigo (Python, JavaScript, etc.) sin conexion y con una compresion de 10,5x respecto al BF16.
- Generacion de codigo en entornos con restricciones de hardware: el modelo mantiene 10/10 en la tarea de codigo de la suite del autor tras la poda, por lo que es util para autocompletado y generacion de funciones cortas en estaciones de trabajo modestas.
- Razonamiento matematico y logico en aplicaciones educativas o analiticas: obtiene 10/10 en matematicas y logica en la suite de 50 tareas, adecuado para resolver problemas estructurados de forma local.
- Experimentacion con tecnicas de compresion MoE: el repositorio documenta el pipeline REAP + Trellis (calibracion imatrix, poda asimetrica por capa) y sirve como referencia para quien quiera reproducir o comparar metodologias de cuantizacion despues de poda.
- Investigacion sobre abliteration: la doble transformacion (abliteration + REAP + Trellis) permite estudiar el impacto de cada tecnica sobre el comportamiento del modelo y su rendimiento.
- Servicios de generacion de texto en ingles y ruso: los resultados de la suite muestran 8/10 en ruso y el pipeline usa prompts en ambos idiomas, aunque el soporte multilingue no esta garantizado oficialmente.
- Evaluacion de motores de inferencia alternativos: la build esta ligada a Kora-Cheetah y su formato `.kora4`, util para probar comparativas frente a vLLM o llama.cpp en hardware limitado.

## Benchmarks y rendimiento

| Build | Tamano | Expertos / capa | Suite de 50 tareas | Perplejidad (125 tok) |
|---|---|---|---|---|
| Trellis 2,5 bpw (completo) | 11,08 GB | 256 | 48/50 (96%) | 6,73632 |
| REAP + Trellis (este repo) | 6,83 GB | media 143,4 | 48/50 (96%) | 6,92450 (+2,8%) |

Desglose de la suite en la build REAP + Trellis: Matematicas 10/10, Codigo 10/10, Ciencia 10/10, Logica 10/10, Ruso 8/10. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks estandar comparables en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria estimada: 6,83 GB de pesos en `.kora4` mas overhead del motor; el ejemplo de la model card usa `--mem-budget-mb 6144`, orientado a 8-16 GB de memoria unificada.
- GPU recomendadas: el autor indica explicitamente Macs Apple Silicon de 8-16 GB; no menciona GPUs NVIDIA (A100, H100, RTX 4090) ni ROCm.
- Cabe en GPU de consumo: si, en equipos con al menos 8 GB de memoria (Apple Silicon M1/M2/M3 base de 8 GB); con un borrador `qwen3.5-0.8b.kora4` la memoria adicional es pequena.
- Opciones de despliegue: motor Kora-Cheetah (libreria `trellis`), con CLI `./kora-cheetah run`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato `.kora4` es propietario y no es compatible con esos ecosistemas.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa con borrador 0.8B es la unica optimizacion documentada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-35B-A3B-abliterated-REAP-Trellis (este repo) | 35B totales / ~3B activos | No disponible | 48/50 suite del autor; perplejidad 6,92 | Apache 2.0 | Hugging Face, formato `.kora4` |
| Huihui-Qwen3.5-35B-A3B-abliterated (base) | 35B / ~3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face, safetensors BF16 (71,9 GB) |
| Qwen3.5-35B-A3B (original) | 35B / ~3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (borrador especulativo) | 0,8B | No disponible | No disponible | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros proveedores (Llama, Mistral, DeepSeek) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Perdida de precision por cuantizacion extrema: los expertos MoE estan a 2,5 bpw, lo que provoca un aumento de perplejidad del 2,8% frente a la build Trellis completa.
- Poda de expertos: se eliminan de media 143,4 de 256 expertos por capa, lo que puede degradar capacidades no cubiertas por los 18 prompts de calibracion (1.578 tokens en total).
- Sin vision ni MTP: las cabezas `visual.*` y `mtp.*` se eliminan, por lo que no hay capacidades multimodales ni de prediccion multi-token.
- Abliteration: el modelo base esta "abliterated", es decir, sin mecanismos de rechazo; puede generar contenido inapropiado y no es apto para despliegues de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de sesgos; el modelo es una variante no oficial de un modelo base modificado.
- Idiomas: no hay lista oficial de idiomas; la evaluacion solo confirma ruso (8/10) e ingles (prompts de calibracion).
- Dependencia de motor propietario: el formato `.kora4` solo es compatible con Kora-Cheetah, lo que limita el despliegue en ecosistemas estandar (vLLM, llama.cpp, Ollama, TGI).
- Uso comercial: la licencia apache-2.0 permite uso comercial, pero el modelo base y la abliteration deben revisarse por su origen no oficial.
- Repositorio sin validacion de la comunidad: 0 descargas y 0 likes; los benchmarks son solo los del autor, sin replicacion independiente.
- La model card no documenta longitud de contexto, datos de entrenamiento ni parametros activos exactos; estos datos deben considerarse no confirmados.

## Enlaces
- Repositorio principal: https://huggingface.co/gasek2/Qwen3.5-35B-A3B-abliterated-REAP-Trellis
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-35B-A3B-abliterated
- No se encontraron otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
