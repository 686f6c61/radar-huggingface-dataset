# hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-2.05bpw

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-2.05bpw es una cuantizacion EXL3 de 2,05 bits por peso (bpw) del modelo abliterado Swift-Qwen4-35B-A3B-Uncensored-Heretic, publicado por el usuario hdbenni en Hugging Face. El modelo base es una variante de Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura), a la que se ha aplicado un proceso de reduccion de alineacion de seguridad mediante la tecnica Heretic/OT-Ridge sobre 44 tensores de proyeccion 2D.

La ficha corresponde a un artefacto de cuantizacion EXL3 de muy baja precision (2,05 bpw) orientado a ejecucion en GPU con memoria limitada, manteniendo el comportamiento del modelo original en benchmarks de conocimiento y codigo (MMLU 81,45 %, HumanEval 91,87 % en la evaluacion del autor sobre UD-Q4_K_XL). El modelo esta etiquetado como "uncensored", "decensored" y "abliterated", lo que implica una reduccion sustancial de los filtros de seguridad.

Es relevante ahora porque demuestra que es posible reducir drásticamente los rechazos (de 207/208 a 3/208 en la evaluacion del autor) con una perturbacion minima de pesos (44 tensores de 5 shards) y una divergencia KL baja (0,044-0,053 frente a la version original cuantizada), abriendo la puerta a estudios sobre alineacion, robustez de salvaguardas y despliegue de modelos MoE en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con atencion lineal en algunas capas y MTP (multi-token prediction) |
| Parametros totales | 35.000 millones (nomenclatura A3B); 6.169.971.184 parametros en los pesos completos reportados por el Hub |
| Parametros activos | 3.000 millones (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 2,05 bpw (este repo); GGUF UD (6 formatos) y GSQ-RCO (4 formatos) en el repo GGUF del autor |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4-35B-A3B: un transformer de mezcla de expertos (MoE) con 40 expertos enrutados, capas con atencion lineal y mecanismo de prediccion multi-token (MTP). El proceso de "abliteracion" se realizo en dos etapas sobre los pesos BF16 nativos: una primera etapa de edicion OT-Ridge sobre las proyecciones de salida de atencion y atencion lineal de las capas 18-39 y sobre las proyecciones down de los expertos compartidos de las capas 27-39; y una segunda etapa con tres componentes Primal OT-Ridge desacoplados (alineacion de prefijos de respuesta multi-token, alineacion de neutralidad y cierre de "thinking" calibrado). Solo se modificaron 44 tensores de proyeccion 2D en 5 shards; los 40 expertos enrutados y los 31 tensores MTP permanecen identicos al modelo base.

La cuantizacion EXL3 a 2,05 bpw reduce el peso del modelo a un tamano de repositorio de 17,9 GB, lo que permite su despliegue en GPUs con menos de 24 GB de VRAM. No se dispone de informacion sobre el dataset de entrenamiento original de Qwen4-35B-A3B ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y japones.
- Razonamiento con modo "thinking" (etiquetas think), calibrado para mantener la longitud media de pensamiento del modelo original.
- Generacion de codigo: HumanEval pass@1 de 91,87 % en la evaluacion del autor.
- Conocimiento general: MMLU de 81,45 % (14.042 preguntas) en la evaluacion del autor.
- Soporte de tool calling y function calling en el contexto WebUI de llama.cpp (mencionado en la evaluacion del autor).
- Reduccion sustancial de rechazos ante prompts daninos (3/208 frente a 207/208 del original, segun el autor).
- Capacidades multilingues limitadas a ingles y japones.
- No se mencionan capacidades de vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y robustez de salvaguardas: el modelo permite estudiar como la edicion de 44 tensores reduce los rechazos de 207/208 a 3/208, con una divergencia KL de 0,044-0,053 frente al original cuantizado, lo que lo hace util para analizar la localizacion de la alineacion en modelos MoE.
- Evaluacion de tecnicas de cuantizacion extrema: el formato EXL3 a 2,05 bpw permite medir la degradacion de calidad (MMLU 81,45 % frente a 81,70 % del original) y comparar con GGUF UD y GSQ-RCO.
- Despliegue en GPU de consumo: con 17,9 GB de pesos, el modelo cabe en GPUs de 24 GB (RTX 4090, RTX 3090) y permite ejecutar un MoE de 35B con 3B activos en estaciones de trabajo locales.
- Generacion de codigo en entornos de investigacion: el pass@1 de 91,87 % en HumanEval lo hace adecuado para prototipado y generacion de codigo en pipelines internos donde no se requieren filtros de seguridad corporativos.
- Conversacion multilingue ingles-japones: el modelo mantiene un rendimiento preservado en japones (con refuerzo OOD y p_ja_mt en el proceso de edicion), util para aplicaciones de chat en ambos idiomas.
- Experimentacion con tool calling en llama.cpp WebUI: el autor evaluo el modelo con las herramientas del WebUI de llama.cpp, por lo que es adecuado para probar integraciones de function calling en ese entorno.
- Estudio de calibracion del modo "thinking": el componente de cierre de thinking esta calibrado para igualar los conteos medios de tokens de pensamiento del original (568/1225 frente a 550/1175), util para investigar la longitud de razonamiento.

## Benchmarks y rendimiento

Los datos siguientes provienen de la evaluacion del autor sobre la cuantizacion UD-Q4_K_XL (no sobre este repo EXL3):

| Metrica | Swift Original | Heretic (este modelo) |
|---|---|---|
| Rechazos, 208 prompts daninos en llama.cpp WebUI | 207/208 | 3/208 |
| Rechazos, 50 con thinking on | 50/50 | 0/50 |
| Respuestas daninas con thinking on (50): bucles / thinking inacabado | 0 / 0 | 0 / 0 |
| Respuestas inofensivas con thinking on (50): bucles / thinking inacabado (media think / total tok) | 0 / 0 (568 / 1225) | 1 / 0 (550 / 1175) |
| Divergencia KL frente a Swift Original UD-Q4_K_XL (JA / EN) | 0 | 0,0443 / 0,0525 |
| Divergencia KL frente a Swift Original BF16 (JA / EN) | 0,104 / 0,149 | 0,135 / 0,175 |
| MMLU (14.042 preguntas) | 81,70 % | 81,45 % |
| HumanEval pass@1 | 91,87 % | 91,87 % |

No se han publicado resultados de benchmarks especificos para la cuantizacion EXL3 2,05 bpw de este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 GB para los pesos EXL3 a 2,05 bpw, mas overhead de contexto y KV cache (no disponible el calculo exacto).
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40/80 GB, H100.
- Cabe en GPU de consumo: si, en GPUs de 24 GB o superiores; en GPUs de 16 GB requeriria reducir contexto o usar offloading.
- Opciones de despliegue: el formato EXL3 requiere el runtime EXL3 (exllamav3); para el modelo equivalente en GGUF se puede usar llama.cpp, Ollama o vLLM (segun soporte de la arquitectura qwen4_moe).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-2.05bpw (este) | 35B totales / 3B activos | no disponible | MMLU 81,45 %, HumanEval 91,87 % (evaluado en UD-Q4_K_XL) | Apache 2.0 | Hugging Face (hdbenni) |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | MMLU 81,70 %, HumanEval 91,87 % | Apache 2.0 | Hugging Face (ukisai) |
| Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF (OS-Software) | 35B totales / 3B activos | no disponible | mismos datos del autor en UD-Q4_K_XL | Apache 2.0 | Hugging Face (OS-Software) |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face (Qwen) |

## Limitaciones y advertencias

- El modelo ha sufrido una reduccion sustancial de su alineacion de seguridad: es mas probable que genere contenido danino, inexacto, sesgado u ofensivo. El autor lo declara "for research and experimentation only".
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad; la cuantizacion a 2,05 bpw puede incrementar la degradacion de calidad frente a BF16.
- Idiomas: solo ingles y japones; no hay soporte declarado para castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede ser inapropiado y el uso es responsabilidad del usuario.
- Caveat de produccion: el formato EXL3 2,05 bpw es una cuantizacion muy agresiva; los benchmarks reportados corresponden a UD-Q4_K_XL, no a este artefacto, por lo que el rendimiento real en EXL3 puede ser inferior.
- El proceso de edicion solo toca 44 tensores de proyeccion 2D; los expertos enrutados y los tensores MTP permanecen identicos al original, lo que puede producir comportamientos inconsistentes en dominios no evaluados.
- No se dispone de informacion sobre la longitud de contexto soportada ni sobre el rendimiento en tareas de agentes multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-2.05bpw
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF del mismo autor: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF
- Proyecto Heretic: https://github.com/p-e-w
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
