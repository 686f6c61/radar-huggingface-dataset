# master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF es la distribucion cuantizada en formato GGUF del modelo Jumping-Omni-Qwen4-35B-A3B-Uncensored, un ajuste fino del Qwen4-35B-A3B de Qwen. El autor, identificado en Hugging Face como master-is-six, lo presenta como un modelo MoE de 35B parametros totales con aproximadamente 3B activos por token, orientado a uso "sin censura" (abliterated) y con capacidades multimodales de imagen-texto. Se distribuye bajo licencia Apache 2.0.

El modelo parte del checkpoint base Qwen/Qwen4-35B-A3B y aplica un post-entrenamiento propio que, segun la model card, mejora la media oficial de 3.196 items en +1,93 puntos porcentuales respecto al modelo original (90,85 % de media agregada). El repositorio GGUF incluye una matriz de cuantizaciones pensada para ejecutarse desde portatiles con 8 GB de VRAM hasta estaciones de trabajo con 64 GB o mas, con pesos calibrados mediante imatrix y verificados con SHA256.

La relevancia actual del modelo radica en su enfoque practico: ofrece un MoE multimodal con decodificacion especulativa nativa (MTP, multi-token prediction con 31 tensores), soporte para llama.cpp, LM Studio y Ollama, y una declaracion explicita de cero rechazos en un test de 12 prompts. Todo ello lo posiciona como una opcion para despliegues locales que requieren capacidades de razonamiento, codigo y vision sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal imagen-texto |
| Parametros totales | 55.518.065.792 (segun safetensors; la nomenclatura comercial indica 35B-A3B) |
| Parametros activos | Aproximadamente 3B por token (denominacion A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Multiples niveles GGUF (matriz de 8 GB a 64 GB+), calibrados con imatrix |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj-F16 para vision y borradores MTP nativos) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura Mixture of Experts con 35B parametros totales y aproximadamente 3B activos por token, lo que permite un coste de inferencia por token relativamente bajo pese al tamano total. Incorpora capacidades multimodales de imagen-texto (pipeline image-text-to-text) y un modulo de prediccion multi-token (MTP) con 31 tensores nativos, que habilita decodificacion especulativa para acelerar la generacion.

El post-entrenamiento aplicado por master-is-six parte del checkpoint Qwen/Qwen4-35B-A3B e incluye una variante "abliterated" orientada a eliminar rechazos. La model card declara una mejora de +1,93 pp en la media oficial de 3.196 items respecto al modelo upstream, con resultados completos trazables (4.272 trazas crudas verificadas por SHA256). No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Las cuantizaciones GGUF se generaron directamente desde BF16 con llama.cpp, calibradas con un imatrix multidisciplinar disjunto y evaluadas con WikiText-2 PPL y OOD Logit-KL frente a Q8_0.

## Capacidades

- Generacion de texto y razonamiento general, con resultados declarados de 96,33 % en ARC-Challenge.
- Razonamiento matematico: 93,1 % en GSM8K y 88,40 % en MATH-500 (segun la model card).
- Generacion de codigo: 95,73 % Pass@1 base y 90,24 % Pass@1 plus en HumanEval+.
- Cumplimiento de instrucciones: 83,73 % de precision estricta a nivel de prompt en IFEval.
- Capacidades multimodales de imagen-texto (pipeline image-text-to-text, con mmproj-F16).
- Decodificacion especulativa nativa mediante MTP (31 tensores), para acelerar la inferencia.
- Modo "uncensored" / abliterated: la model card declara 0 de 12 rechazos en su test de refusal.
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con tool calling y flujos de agente segun las etiquetas del repositorio (agent, endpoints_compatible).

## Casos de uso

- Razonamiento matematico asistido: con 93,1 % en GSM8K y 88,40 % en MATH-500, el modelo es adecuado para tutoria de problemas, verificacion de soluciones y generacion de explicaciones paso a paso en entornos educativos o de analisis.
- Generacion de codigo en produccion: su Pass@1 de 95,73 % en HumanEval base permite integrarlo en pipelines de CI/CD para autocompletado, generacion de tests y revision de parches, apoyandose en tool calling para interactuar con repositorios.
- Asistentes de atencion al cliente multilingues: al soportar ingles y chino, puede gestionar conversaciones multi-turno en mercados de habla inglesa y china, con un perfil sin rechazos que evita respuestas evasivas en consultas sensibles.
- Procesamiento de documentos con imagenes: gracias a su pipeline image-text-to-text y al modulo mmproj-F16, puede extraer informacion de capturas, formularios escaneados o diagramas y combinarla con razonamiento textual.
- Despliegue local en estaciones de trabajo: la matriz GGUF de 8 GB a 64 GB+ permite ejecutarlo en portatiles y equipos de sobremesa con llama.cpp, LM Studio u Ollama, util para prototipado sin conexion y entornos con requisitos de privacidad.
- Agentes autonomos de multiple paso: las etiquetas agent y endpoints_compatible, junto con la decodificacion especulativa MTP, lo hacen apto para orquestar tareas encadenadas con latencia reducida en servidores propios.
- Investigacion sobre alineacion y seguridad: su naturaleza abliterated y la publicacion de trazas crudas lo convierten en una referencia para estudiar el comportamiento de modelos sin censura y comparar con el checkpoint original.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| IFEval (N=541) | Prompt-Level Strict Accuracy | 83,73 % |
| GSM8K (N=1.319) | Exact Match (strict) | 93,10 % |
| ARC-Challenge (N=1.172) | Accuracy | 96,33 % |
| EvalPlus HumanEval+ (N=164) | Pass@1 (Plus) | 90,24 % |
| EvalPlus HumanEval+ (N=164) | Pass@1 (Base) | 95,73 % |
| GPQA-Diamond (segun model card) | Accuracy | 76,26 % |
| MATH-500 (segun model card) | Accuracy | 88,40 % |
| Media oficial 3.196 items (segun model card) | Agregado | 90,85 % (+1,93 pp vs Qwen4-35B-A3B) |

## Requisitos de hardware

- VRAM estimada: la matriz GGUF cubre desde 8 GB (cuantizaciones bajas en portatiles) hasta 64 GB o mas (cuantizaciones altas en estaciones de trabajo).
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por el rango de VRAM, cabria esperar desde GPUs consumer de 8 GB hasta A100/H100 para los niveles superiores.
- Cabe en GPU consumer: si, segun la model card, desde portatiles de 8 GB hasta equipos de 64 GB+.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama, y scripts propios (orca_launch.py) incluidos en el repositorio; compatible con endpoints.
- Latencia y throughput: no disponibles de forma cuantificada; la model card menciona aceleracion mediante MTP (decodificacion especulativa) sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF | 35B-A3B (55,5B en safetensors) | No disponible | Media 90,85 % (3.196 items) | Apache 2.0 | GGUF en HF |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | No disponible | Referencia upstream (el ajuste declara +1,93 pp) | Apache 2.0 | BF16 en HF |
| Jumping-Omni-Qwen4-35B-A3B-Uncensored (BF16) | 35B-A3B | No disponible | Misma familia, checkpoint completo | Apache 2.0 | BF16 en HF |

No se dispone de datos de otros modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: la eliminacion de rechazos implica que puede generar contenido que otros modelos bloquearian; requiere filtros y supervision en produccion.
- Riesgo de alucinacion: como todo modelo generativo, puede producir afirmaciones incorrectas, especialmente en dominios especializados no cubiertos por sus benchmarks.
- Idiomas limitados: solo se declaran ingles y chino; el rendimiento en castellano no esta evaluado ni garantizado.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificacion previa.
- Benchmarks no verificados: los resultados proceden de la model card del autor y no han sido validados de forma independiente.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated en entornos regulados.
- Dependencia de la cadena de cuantizacion: el rendimiento puede degradarse en las cuantizaciones mas bajas (8 GB), por lo que conviene validar la variante elegida con las metricas PPL y KL publicadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Checkpoint BF16: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Suite de post-entrenamiento en GitHub: https://github.com/h1neolzr7f/Qwen4-35B-A3B-PostTrain-Suite
- Perfil de GitHub del autor: https://github.com/h1neolzr7f
- Galeria web en vivo: https://huggingface.co/spaces/master-is-six/Web-Qwen4-Live-Gallery
- Coleccion 35B-A3B MoE Flagship: https://huggingface.co/collections/master-is-six/35b-a3b-moe-flagship-series-qwen4-35b-a3b-6b15a8d88661322c185ab9df
- Coleccion 9B Multimodal & Agent: https://huggingface.co/collections/master-is-six/9b-multimodal-and-agent-series-qwen35-9b-6b15a8d6a6e51ed5b8d52ff3
- Coleccion 35B Big Cup Specialists: https://huggingface.co/collections/master-is-six/qwen4-35b-a3b-uncensored-suite-bf16-day-0-gguf-6b136ce5ed01aac5897ff9f2
- Archivo Legacy: https://huggingface.co/collections/master-is-six/legacy-and-early-iterations-archive-6b15a8db251a3378e05eb214
