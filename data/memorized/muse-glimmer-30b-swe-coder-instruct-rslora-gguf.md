# memorized/Muse-Glimmer-30B-SWE-Coder-Instruct-RSLoRA-GGUF

## Resumen
Muse-Glimmer-30B-SWE-Coder-Instruct-RSLoRA-GGUF es un adaptador LoRA de rango 16 publicado por el usuario memorized sobre el modelo base meta-models/Muse-Glimmer-30B. Su objetivo es especializar el modelo en ingeniería de software concisa, Python de sistemas y llamadas a herramientas con protocolo ATEM. El adaptador se distribuye tanto en formato PEFT safetensors como en GGUF FP16 para su uso con llama.cpp, lo que permite cargarlo como LoRA sobre una cuantización Q8_0 del modelo base.

El alcance del ajuste es amplio: se aplica a todas las 416 proyecciones del language model (52 capas con q, k, v, gate, o en self-attention y gate, up, down en MLP), dejando intacta la torre de visión, lo que confirma que el modelo base es multimodal. El adaptador contiene 104,8 millones de parámetros entrenables, un 0,35 % del total del modelo base de 30B, lo que reduce drásticamente el coste de almacenamiento y distribución (0,6 GB de repositorio) frente a un ajuste completo.

Es relevante ahora porque ejemplifica el patrón de especialización ligera sobre modelos de razonamiento y agentes: en lugar de reentrenar un 30B, se aplica un LoRA de alto rango efectivo (RSLoRA) entrenado con QLoRA en 4 bits (MLX y CUDA NF4) para mejorar tareas muy concretas de SWE y tool calling, manteniendo la licencia Apache 2.0 y un formato compatible con despliegues locales.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (RSLoRA, rank 16) sobre transformer multimodal (base Muse-Glimmer-30B; vision tower intacta) |
| Parametros totales | 104,8M entrenables en el adaptador (0,35 %); base de 30B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF FP16 para el adaptador; el modelo base puede ejecutarse en Q8_0 (usado en benchmarks) y 4 bits (NF4/MLX en entrenamiento) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors PEFT FP32 (adapter_model.safetensors, 419,4 MB) y GGUF v3 FP16 (832 tensores, 209,6 MB) |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 16 con `lora_alpha=32.0` y `use_rslora=true`, lo que da una escala efectiva de 8,0; en la conversión GGUF el campo `adapter.lora.alpha` se fija en 128,0. Los módulos objetivo son las 416 proyecciones del language model: por capa, `self_attn.{q,k,v,gate,o}_proj` y `mlp.{gate,up,down}_proj`, en un total de 52 capas. El hecho de que exista `q,k,v,gate,o` sugiere atención con compuertas y un MLP con compuerta tipo SwiGLU. La torre de visión no se modifica.

El entrenamiento se realizó con QLoRA en 4 bits, con una programación continua que combina MLX 4-bit y CUDA NF4, durante 140 pasos de optimizador con acumulación de gradiente de 8 y 946k tokens enmascarados en el turno del asistente. El learning rate siguió la secuencia 5e-5, 2.5e-5, 2e-5. No se detalla en la información disponible la composición del dataset de entrenamiento, el número total de tokens consumidos ni si hubo fases de RLHF o DPO.

## Capacidades
- Generación de texto y de código orientado a ingeniería de software, con preferencia por salidas concisas (mediana de salida 144 tokens frente a 152 del base).
- Razonamiento de sistemas y resolución de tareas de Python con pruebas unitarias.
- Llamada a herramientas y function calling mediante protocolo ATEM con extracción de parámetros en XML.
- Flujos agenticos de varios pasos implícitos en tareas de SWE (la model card lo etiqueta como `agentic`).
- Capacidad multimodal heredada del modelo base (torre de visión intacta, aunque el ajuste no la modifica).
- No se declaran capacidades específicas de audio, thinking mode ni idiomas adicionales fuera de los del modelo base.

## Casos de uso
- Automatización de tareas de ingeniería de software en pipelines: puede resolver tareas de Python con tests unitarios (12/12 en la evaluación interna del adaptador) lo que lo hace adecuado para agentes que corrigen y refactorizan código con verificación automática.
- Agentes de herramienta en producción: el ajuste mejora la extracción de parámetros XML del protocolo ATEM (de 80 % a 90 % en la evaluación interna), lo que reduce errores de parseo en llamadas estructuradas.
- Asistente de desarrollo integrado en IDE: la reducción de la longitud mediana de salida (144 frente a 152 tokens) disminuye el coste y la latencia en ciclos de autocompletado o generación de parches.
- Despliegue local en Apple Silicon: con el GGUF del adaptador y el base en Q8_0 se obtienen 36,19 tok/s de decodificación en un M5 Ultra con Metal 4, suficiente para uso interactivo en portátil o estación de trabajo.
- Evaluación y comparación de adaptadores: como ejemplo reproducible de RSLoRA r=16 sobre un 30B multimodal, útil para investigadores que estudian el impacto de LoRA de alto rango en tareas de código.
- Servicio de soporte técnico sobre código propietario: el modelo base de 30B permite contexto amplio (valor no publicado) para conversaciones multi-turno de depuración, y el adaptador concentra el estilo en respuestas técnicas breves y verificables.

## Benchmarks y rendimiento
Evaluación con decodificación greedía (temp=0,0, max_tokens=384) sobre Muse-Glimmer-30B-Q8_0.gguf.

| Benchmark | Conjunto / ajuste | Base Q8_0 | Con adaptador | Diferencia |
|---|---|---:|---:|---:|
| Sistemas y SWE Python | n=12 tareas con tests | 10/12 (83,3 %) | 12/12 (100,0 %) | +16,7 pp |
| Llamada a herramientas ATEM | n=10 XML y extracción de parámetros | 8/10 (80,0 %) | 9/10 (90,0 %) | +10,0 pp |
| OpenAI HumanEval | n=50 subconjunto (test[0:50]) | 48/50 (96,0 %) | 46/50 (92,0 %) | -4,0 pp |
| Transcripciones SWE en held-out | n=64 (35 842 tokens de asistente) | 2,570 (PPL 13,065) | 2,099 (PPL 8,158) | -0,471 (-37,6 % PPL) |
| Longitud mediana de salida de código | n=62 prompts de código | 152 tokens | 144 tokens | -5,3 % |

Rendimiento en Apple Silicon (M5 Ultra, Q8_0, Metal 4):

| Configuración | Prefill (PP=2048) | Decode (TG=64) |
|---|---:|---:|
| Base Q8_0 | 1 792,1 tok/s (91,1 % pico) | 37,81 tok/s (1 064,9 GB/s, 93,7 % pico) |
| Q8_0 + adaptador | 1 774,9 tok/s (90,2 % pico) | 36,19 tok/s (1 019,2 GB/s, 89,6 % pico) |

## Requisitos de hardware
- El adaptador ocupa 209,6 MB en GGUF FP16 y 419,4 MB en safetensors FP32, por lo que la VRAM adicional es despreciable frente al modelo base.
- La memoria requerida para ejecutar el modelo base de 30B en Q8_0 ronda los 30-32 GB según el propio formato Q8_0, lo que exige una GPU profesional (A100 40 GB, H100) o memoria unificada de Apple Silicon de 32 GB o más.
- En cuantizaciones de 4 bits del base (QLoRA/NF4) cabría en GPUs de 24 GB, aunque el autor solo publica mediciones en Q8_0 sobre M5 Ultra; no se han publicado requisitos de VRAM oficiales.
- Opciones de despliegue: llama.cpp con la bandera `--lora` para el GGUF del adaptador y PEFT/Transformers para el safetensors con el base en bfloat16.
- Throughput informado: 37,81 tok/s de decodificación sin adaptador y 36,19 tok/s con adaptador en un M5 Ultra; el sobrecoste de inferencia del adaptador es cercano al 4 % en decodificación.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B base (Q8_0) | 30B (multimodal) | No disponible | HumanEval 96,0 % (n=50), PPL SWE 13,065 | No disponible | meta-models/Muse-Glimmer-30B |
| Muse-Glimmer-30B-SWE-Coder-Instruct-RSLoRA-GGUF | 30B + 104,8M adaptador | No disponible | HumanEval 92,0 %, SWE 100 %, PPL 8,158 | Apache 2.0 | Este repositorio |
| Alternativas de código abierto de ~30B | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- El ajuste degrada ligeramente HumanEval (de 96 % a 92 %), por lo que no debe asumirse mejora general en generación de código aislado.
- Las métricas propias (12 y 10 tareas, 64 transcripciones) tienen tamaños de muestra pequeños, lo que reduce la fiabilidad estadística de las mejoras reportadas.
- No se informa de la composición del dataset de entrenamiento ni de sesgos, ni del idioma de los datos; pueden existir sesgos no documentados en tareas en lenguas distintas del inglés.
- Riesgo de alucinación inherente a modelos de 30B sin verificación; el adaptador no incorpora un mecanismo de control de veracidad.
- La model card usa un identificador alternativo (ian139/...) en el ejemplo de uso, distinto del autor del repositorio (memorized), lo que puede generar confusión al cargar el adaptador.
- La licencia del modelo base no se detalla en la información proporcionada; aunque el adaptador declara Apache 2.0, su uso comercial hereda las restricciones del base.
- No se ha verificado el rendimiento fuera de Apple Silicon (CUDA/ROCm) ni en cuantizaciones que no sean Q8_0.

## Enlaces
- Repositorio del adaptador: https://huggingface.co/memorized/Muse-Glimmer-30B-SWE-Coder-Instruct-RSLoRA-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- No se han encontrado enlaces adicionales (papers, blogs, demos o repositorios) en la información disponible.
