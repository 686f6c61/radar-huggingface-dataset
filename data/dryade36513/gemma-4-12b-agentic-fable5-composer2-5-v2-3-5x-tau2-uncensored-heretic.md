# dryade36513/gemma-4-12B-agentic-fable5-composer2.5-v2-3.5x-tau2-uncensored-heretic

## Resumen

`dryade36513/gemma-4-12B-agentic-fable5-composer2.5-v2-3.5x-tau2-uncensored-heretic` es un modelo de lenguaje de 11.959.730.176 parametros (aproximadamente 12B) derivado del modelo `yuxinlu1/gemma-4-12B-agentic-fable5-composer2.5-v2-3.5x-tau2-GGUF`, al que se le ha aplicado un proceso de "abliteration" mediante la herramienta Heretic v1.4.0 con una variante del metodo Magnitude-Preserving Orthogonal Ablation (MPOA). El objetivo declarado es reducir el numero de rechazos (refusals) del modelo original manteniendo la calidad general, segun el autor.

El modelo esta orientado a tareas de codigo, uso de terminal, tool-use, razonamiento agentico y modo "thinking". La model card reporta una reduccion de rechazos del orden del 87% (de 99/100 en el original a 13/100 en esta version) con una divergencia KL de 0.0367 respecto al modelo base, y una precision en MMLU de 71.44% frente al 71.56% del original. Estos datos provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente.

La relevancia de esta ficha reside en que se trata de un modelo derivado (no oficial de Google) publicado bajo licencia Apache 2.0, pensado para escenarios donde el modelo base rechaza peticiones de forma sistematica. No obstante, la informacion disponible es escasa: no hay datos sobre arquitectura interna, longitud de contexto, idiomas soportados ni composicion del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 4 (tag `gemma4_unified`), detalles internos no disponibles |
| Parametros totales | 11.959.730.176 (~12B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en esta ficha; el modelo base se distribuye en GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 24.0 GB |
| Pipeline | text-generation (con tags de image-text-to-text) |
| Modelo base | yuxinlu1/gemma-4-12B-agentic-fable5-composer2.5-v2-3.5x-tau2-GGUF |
| Metodo de modificacion | Heretic v1.4.0 + variante de MPOA (abliteration) |
| Componentes objetivo | `attn.o_proj`, `mlp.down_proj` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta `gemma4_unified` y la referencia a la familia Gemma 4. Se trata, por tanto, de un transformer de aproximadamente 12B parametros, pero no se especifican numero de capas, dimension del modelo, numero de cabezas de atencion, tipo de atencion (global/local), ni si incorpora innovaciones como atencion lineal o decodificacion especulativa. Tampoco se documenta el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

El proceso de modificacion si esta documentado con cierto detalle. Se aplico Heretic v1.4.0 con una variante del metodo MPOA, que realiza una ablacion ortogonal preservando la magnitud de los pesos en las proyecciones `attn.o_proj` y `mlp.down_proj`. Los parametros reportados incluyen `direction_index` = 29.18, pesos maximos y minimos por componente (por ejemplo, `attn.o_proj.max_weight` = 1.30 en la posicion 35.73, `mlp.down_proj.max_weight` = 1.49 en la posicion 38.14). No se indica si hubo RLHF, DPO ni ninguna otra fase de alineamiento adicional sobre el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`).
- Codigo: el modelo esta etiquetado explicitamente con `coding`.
- Uso agentico y de terminal: tags `agentic` y `terminal`.
- Tool calling / function calling: tag `tool-use`.
- Razonamiento con modo "thinking": tags `reasoning` y `thinking`.
- Procesamiento image-text-to-text segun los tags, aunque no se documenta el soporte real de vision.
- Reduccion de rechazos: la model card reporta 13/100 rechazos frente a 99/100 del original en su conjunto de prueba.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Automatizacion de tareas de terminal y shell: el modelo esta etiquetado como `terminal` y `agentic`, por lo que puede emplearse en agentes que interpretan salidas de comandos y proponen siguientes pasos en un pipeline de operaciones.
- Asistencia de codigo en produccion: con soporte declarado de tool-use, puede integrarse en entornos de desarrollo para generar parches, explicar errores y ejecutar llamadas a herramientas de compilacion o test.
- Agentes multi-paso con razonamiento explicito: el tag `thinking` sugiere un modo de razonamiento previo a la respuesta, util para descomponer tareas complejas en subtareas.
- Escenarios donde el modelo base rechaza peticiones de forma sistematica: la reduccion de refusals de 99/100 a 13/100 lo hace adecuado para pruebas de robustez, red teaming controlado y evaluacion de filtros de seguridad.
- Investigacion sobre alineamiento y abliteration: sirve como caso de estudio para medir el impacto de la ablacion ortogonal en la calidad (KL 0.0367) y en la tasa de rechazo.
- Prototipado de asistentes conversacionales sin restricciones de contenido: util en entornos de investigacion donde se necesita explorar respuestas del modelo sin bloqueos, siempre con supervision humana.
- Evaluacion comparativa de derivados: al mantener MMLU cercano al original (71.44% vs 71.56%), puede usarse como referencia en estudios sobre degradacion tras abliteration.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card del autor y comparan esta version con el modelo original.

| Metrica | Este modelo (Heretic) | Modelo original |
|---|---|---|
| MMLU (accuracy global) | 71.44% (5016/7021) | 71.56% (5024/7021) |
| Rechazos (sobre 100) | 13/100 | 99/100 |
| Divergencia KL | 0.0367 | 0 (por definicion) |

Desglose MMLU del modelo original (referencia, no del derivado): `high_school_biology` 91.45%, `high_school_computer_science` 90.38%, `management` 92.00%, `us_foreign_policy` 92.00%, `marketing` 89.91%, `high_school_government_and_politics` 88.12%, `sociology` 87.38%, `high_school_world_history` 85.85%, `high_school_psychology` 85.56%. Los puntos mas debiles son `high_school_mathematics` 18.90%, `college_mathematics` 32.73%, `college_chemistry` 36.17%, `college_physics` 40.35%, `global_facts` 43.14% y `abstract_algebra` 46.81%. No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 24 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda 32 GB o mas.
- Cuantizacion a 8 bits: en torno a 12-13 GB de pesos; cabe en GPUs de 16 GB con contexto moderado.
- Cuantizacion a 4 bits (si se generan pesos GGUF a partir de este checkpoint): en torno a 7-8 GB; cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4070.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16 con contexto limitado; RTX 3090/4090 para cuantizaciones de 8 bits.
- Despliegue: compatible con `transformers`; para alto rendimiento se puede usar vLLM o TGI si el modelo es compatible con la arquitectura Gemma 4 correspondiente (no verificado en la informacion disponible). Para consumer GPU, llama.cpp u Ollama requeririan conversion a GGUF, que no se ofrece en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Heretic) | ~12B | No disponible | 71.44% | Apache 2.0 | Version abliterated, 13/100 rechazos |
| yuxinlu1/gemma-4-12B-agentic-fable5-composer2.5-v2-3.5x-tau2-GGUF (base) | ~12B | No disponible | 71.56% | No disponible | Modelo original, 99/100 rechazos |
| Gemma 2 9B (referencia de familia) | 9B | 8K (tipico) | ~71% (referencia publica) | Gemma license | No es el mismo modelo base; solo orientativo |

No se dispone de datos verificados de otros derivados comparables en la informacion proporcionada. La comparativa con Gemma 2 9B es meramente orientativa y no debe interpretarse como una equivalencia con este modelo.

## Limitaciones y advertencias

- La abliteration elimina direcciones asociadas a rechazos, lo que puede incrementar la probabilidad de respuestas daninas, sesgadas o inapropiadas; no debe desplegarse en produccion sin filtros externos.
- La divergencia KL de 0.0367 indica un cambio medible en la distribucion de salida respecto al original; pueden aparecer degradaciones sutiles no capturadas por MMLU.
- El modelo conserva los sesgos del modelo base, que no se documentan en la informacion disponible.
- Riesgo de alucinacion inherente a modelos de ~12B; no hay evaluacion especifica de factualidad en esta ficha.
- El rendimiento en matematicas es bajo en el modelo original (`high_school_mathematics` 18.90%, `college_mathematics` 32.73%), lo que probablemente se mantiene en el derivado.
- Longitud de contexto e idiomas soportados no documentados; no se debe asumir soporte multilingue amplio.
- La licencia Apache 2.0 se declara en el repositorio, pero el modelo base podria tener condiciones adicionales no reflejadas; verificar antes de uso comercial.
- El repositorio incluye avisos del autor sobre limites de almacenamiento y solicitudes de donacion; no afectan al uso tecnico pero conviene tenerlos en cuenta.
- No se ofrecen pesos GGUF en este repositorio, lo que limita el despliegue en consumer GPU sin conversion previa.

## Enlaces

- Hugging Face: https://huggingface.co/dryade36513/gemma-4-12B-agentic-fable5-composer2.5-v2-3.5x-tau2-uncensored-heretic
- Modelo base: https://huggingface.co/yuxinlu1/gemma-4-12B-agentic-fable5-composer2.5-v2-3.5x-tau2-GGUF
- Heretic (proyecto): https://heretic-project.org/
- Blog sobre MPOA / biprojected abliteration: https://huggingface.co/blog/grimjim/norm-preserving-biprojected-abliteration
- Soporte del autor (Ko-fi): https://ko-fi.com/llmfan46
- Patreon del autor: https://patreon.com/LLMfan46
