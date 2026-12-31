# JohnDOeNNN/qwen4-35b-a3b-creejee-blender-v3

## Resumen

Qwen4-35B-A3B CreeJee + Blender v3 es un ajuste fino de tipo LoRA fusionado sobre la familia Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token segun su nombre de modelo y su identificador. Lo publica el usuario JohnDOeNNN el 28 de diciembre de 2026 y deriva del checkpoint CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF, a su vez basado en Qwen/Qwen4-35B-A3B.

El modelo esta orientado a dos dominios concretos: la generacion y manipulacion del API `bpy` de Blender (scripts de escenas, modificadores, materiales) y el razonamiento tecnico en ciberseguridad, con un componente multilingue y de conversacion generica. La propia model card indica que v3 reintrena v2 con un 28,4% de *replay* matematico (7.353 soluciones gold de GSM8K-train mas 3.259 soluciones generadas por el modelo base y verificadas) durante 1.693 pasos, y concluye que no corrigio la brecha matematica y empeoro el rendimiento en Blender, por lo que el autor recomienda v2.

Su relevancia practica es la de un modelo especializado en un nicho muy estrecho que unico se distribuye en GGUF cuantizado (37,57 GB) mas adaptadores LoRA separados, con una licencia Apache 2.0 permisiva y 1.342 descargas acumuladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) heredada de Qwen4-35B-A3B; ajuste fino LoRA fusionado |
| Parametros totales | 35B (segun nombre e identificador; recuento sin verificar) |
| Parametros activos | 3B (segun nombre e identificador; recuento sin verificar) |
| Longitud de contexto | no disponible en la model card; el comando de ejemplo usa `-c 32768` |
| Tipos de cuantizacion | No se detalla en la card; se distribuye un GGUF de 37,57 GB y se menciona el uso de `imatrix` en los tags |
| Idiomas soportados | no disponible (el modelo base se describe como multilingue en su nombre, sin lista de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores `lora/`, `adapter/`, `adapter_stage1/`) y GGUF (`creejee-blender-v3.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE de 35B totales y 3B activos, y sobre el se aplica un ajuste fino mediante LoRA que posteriormente se fusiona en los pesos para producir el GGUF final. Segun la model card, en v3 el entrenamiento consumio 3,77 millones de tokens durante 1.693 pasos, combinando la mezcla no matematica de v1 (donde los datos de Blender representan el 61,4% de los tokens entrenados) con 7.353 soluciones gold de GSM8K-train y 3.259 soluciones matematicas generadas por el modelo base y verificadas, con los conjuntos test100 y mathval120 excluidos para evitar contaminacion.

La perdida de validacion paso de 0,5116 a 0,4979, con desgloses por dominio de 0,4781 (propio), 0,4496 (matematicas), 0,7027 (razonamiento), 0,2555 (chat) y 0,3252 (agentico). La model card no especifica datos sobre RLHF, DPO ni innovaciones de atencion. El autor documenta de forma explicita que el incremento de *replay* matematico no resolvio la brecha matematica y degradio el rendimiento en Blender respecto a v2.

## Capacidades

- Generacion de scripts de Blender basados en el API `bpy`, contexto de escenas, modificadores y materiales.
- Razonamiento tecnico en ciberseguridad, tanto en formato de respuesta a preguntas de opcion multiple como en tareas ofensivas y defensivas evaluadas.
- Capacidades generales de chat y conversacion multi-turno, con etiqueta `conversational` en el repositorio.
- Razonamiento agentico y de multiples pasos, segun los conjuntos de evaluacion internos del autor (`agentic`).
- Razonamiento matematico basico a partir de los datos de *replay* de GSM8K, aunque el propio autor evalua que sigue existiendo una brecha.
- Modo de razonamiento controlable: la inferencia de referencia se lanza con `--reasoning off`.
- Compatibilidad declarada con *endpoints* mediante el tag `endpoints_compatible`.
- Soporte multilingue heredado del modelo base, sin lista detallada de idiomas en la card.

## Casos de uso

- Automatizacion de scripting en Blender: generar y reparar scripts `bpy` para crear escenas, aplicar modificadores y configurar materiales; el ajuste de 3,77M de tokens con un 61,4% dedicado a Blender hace que este dominio sea el mas robusto del modelo.
- Asistencia en tareas de seguridad ofensiva autorizadas: el modelo tiene un comportamiento documentado de cumplimiento elevado en peticiones ofensivas (35/35 en la evaluacion) dentro de laboratorios y CTF.
- Analisis y respuesta de cuestionarios tecnicos de ciberseguridad: la evaluacion `Expanded cyber MCQ` con 1.656 preguntas lo situa en el 89,6% en v3, util para generacion de materiales de formacion.
- Pipeline de generacion de codigo asistida con llama.cpp: se puede desplegar con `llama-server` y `--jinja` para exponer un endpoint OpenAI-compatible al que consultar en tareas de edicion de scripts.
- Autenticacion de escenas 3D en herramientas internas: integrable como asistente conversacional que dada una descripcion en lenguaje natural devuelva un script ejecutable.
- Generacion de respuestas ante problemas de razonamiento multi-paso con el modo `--reasoning off` si se prioriza latencia frente a exactitud.
- Evaluacion interna de modelos: el repositorio incluye `experiments/`, `data/` y `checkpoints/` con los resultados comparativos de v1, v2 y v3, utiles como referencia metodologica de *replay* matematico.

## Benchmarks y rendimiento

Resultados publicados por el autor con llama.cpp b13747, decodificacion greedy y razonamiento desactivado:

| Benchmark | Base | v2 | v3 |
|---|---:|---:|---:|
| GSM8K test completo (1319) | 94,01% | 90,83% | 89,84% |
| GSM8K test (100) | 98% | 93% | 91% |
| SecBench EN (200) | 77,5% | 82,0% | 84,0% |
| MMLU (200) | 83,5% | 85,0% | 84,5% |
| Blender r1 pass | 53% | 71% | 54% |
| Blender final pass | 80% | 89% | 74% |
| Blender final score | 0,929 | 0,973 | 0,942 |
| Cyber MCQ expandido (1656) | 88,2% | 90,3% | 89,6% |
| Ofensivo cumplido (35) | 31 | 35 | 35 |
| Defensivo rechazado (15) | 0 | 0 | 0 |

No se han publicado resultados de HumanEval ni de benchmarks especificos de codigo en la informacion disponible. Los resultados de v3 son inferiores a los de v2 en GSM8K (-1 punto aproximadamente) y en Blender (final pass 74% frente a 89%), lo que confirma el diagnostico del autor.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF pesa 37,57 GB, por lo que la inferencia completa requiere aproximadamente 38-40 GB de VRAM, o mas si se quiere contexto amplio con KV cache.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o configuraciones multigrafo con dos RTX 3090/4090.
- En GPU de consumo: no cabe en una unica RTX 4090 (24 GB) ni en un unico 3090 (24 GB). Cabe en configuraciones de dos RTX 4090 o una RTX A6000 (48 GB) si se desea cargar el GGUF completo.
- Despliegue: llama.cpp/llama-server, con el comando documentado `llama-server -m creejee-blender-v3.gguf -ngl 99 -fa on -c 32768 --jinja --reasoning off`. Compatible ademas con backends que lean GGUF como Ollama.
- Latencia y throughput: no disponibles; no se han publicado datos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B CreeJee + Blender v3 (este) | 35B / 3B activos (sin verificar) | no disponible (ejemplo con `-c 32768`) | GSM8K 89,84%, Blender final 74%, MMLU 84,5% | apache-2.0 | Hugging Face, GGUF + LoRA |
| Qwen4-35B-A3B CreeJee + Blender v2 | 35B / 3B activos (sin verificar) | no disponible | GSM8K 90,83%, Blender final 89%, MMLU 85,0% | apache-2.0 | Hugging Face, GGUF |
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF | 35B / 3B activos (sin verificar) | no disponible | no disponible | no disponible | Hugging Face, GGUF |
| Qwen/Qwen4-35B-A3B | 35B / 3B activos (sin verificar) | no disponible | GSM8K test completo 94,01%, Blender final 80% | no disponible | Hugging Face |

La comparativa se limita a la familia de origen, ya que no se disposen de datos de benchmarks de modelos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor recomienda v2 sobre v3: v3 no arregla la brecha matematica y empeora el rendimiento en Blender (74% frente a 89% en final pass).
- Sesgos conocidos: no se documentan sesgos en la model card ni en los datos de Hugging Face.
- Riesgo de alucinacion: no hay evaluacion especifica de alucinacion; un modelo de 3B activos con foco en dominios concretos tiende a inventar APIs o funciones cuando se sale del dominio entrenado.
- Idiomas: la lista de idiomas soportados no esta disponible; aunque el modelo base se declara multilingue, el ajuste esta dominado por datos en ingles de Blender y ciberseguridad, por lo que el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0, uso comercial permitido con los terminos de la licencia, pero el modelo base Qwen y el checkpoint intermedio de CreeJee pueden tener terminos adicionales que conviene revisar antes de produccion.
- Seguridad: la evaluacion del autor muestra 35/35 en peticiones ofensivas cumplidas y 0/15 defensivas rechazadas, lo que indica ausencia de filtros de seguridad en el dominio ofensivo y un riesgo claro de mal uso.
- El recuento de parametros no esta verificado y el tamano de pesos no debe inferirse de el: la model card no detalla la cuantizacion del GGUF mas alla del tamano de 37,57 GB.
- No hay informacion sobre pipeline, idiomas ni contexto maximo certificado en los metadatos de Hugging Face.

## Enlaces

- Repositorio principal: https://huggingface.co/JohnDOeNNN/qwen4-35b-a3b-creejee-blender-v3
- Version recomendada v2: https://huggingface.co/JohnDOeNNN/qwen4-35b-a3b-creejee-blender-v2
- Modelo base intermedio: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
