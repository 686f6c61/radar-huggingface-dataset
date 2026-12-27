# mukti-sys/duck-mini

## Resumen

duck-mini es un modelo de lenguaje de 100,69 millones de parametros entrenado desde cero por el autor mukti-sys para generacion y autocompletado de codigo Python y Rust. Se trata de un experimento de modelo compacto pensado para entrenarse en un portatil con una RTX 5060 de 8 GB, sin pesos preentrenados ni ajuste fino posterior sobre modelos existentes, lo que lo convierte en una referencia interesante para quienes investigan el entrenamiento de modelos pequenos de codigo con recursos muy limitados.

Arquitectura transformer decoder-only de 14 capas, dimension 768, atencion con 12 cabezas de consulta y 4 de clave-valor (GQA), SwiGLU de 2048, RoPE, QK-norm y embeddings atados, con un vocabulario personalizado de 16.384 tokens orientado a codigo que incluye tokens de FIM (fill-in-the-middle). La longitud de contexto es de 2.048 tokens y el entrenamiento cubre 23.600 pasos, equivalentes a 3.090 millones de tokens de Python y Rust. Su relevancia radica en documentar con detalle un entrenamiento completo de un modelo de codigo a escala mini, incluidos datos de validacion, decontaminacion y limitaciones conocidas.

Se distribuye unicamente como pesos base (no es un modelo de chat o instrucciones) en formato safetensors bf16 bajo licencia MIT, con una arquitectura propia que no carga directamente con AutoModelForCausalLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (14 capas, dim 768, 12 cabezas Q y 4 KV, GQA, SwiGLU 2048, RoPE, QK-norm, embeddings atados) |
| Parametros totales | 100.687.360 (100,69 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors; no se indican versiones cuantizadas) |
| Idiomas soportados | ingles (prompts en lenguaje natural); enfocado a codigo Python y Rust |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16, lm_head atado omitido en el archivo) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 14 capas y dimension 768, atencion multi-cabeza con group query attention (12 cabezas de consulta y 4 de clave-valor), normalizacion de QK, activacion SwiGLU con dimension intermedia 2048, codificacion rotacional de posiciones (RoPE) y embeddings atados entre entrada y salida. El tokenizador es propio, con un vocabulario de 16.384 tokens optimizado para codigo e incluye tokens de FIM (fill-in-the-middle), ademas de preservar la indentacion de 4 espacios como token.

El entrenamiento se realizo desde cero durante 23.600 pasos, equivalentes a 3.090 millones de tokens, sobre una mezcla de codigo real Python y Rust combinada con datos sinteticos de algoritmos en Python en la fase final. Las fuentes citadas son codeparrot-clean, the-stack-rust-clean, stack-edu (score >= 4) y opc-annealing-corpus. Se aplico decontaminacion con n-gramas (10-gram) frente a HumanEval, MBPP, HumanEval-RS y MBPP-RS. El autor advierte que un fragmento de Rust de unos 63 millones de tokens se duplico por error (en torno al 2 % de los datos).

Una particularidad tecnica es que los pesos de RMSNorm quedaron fijados en 1,0 en bf16 durante la mayor parte del entrenamiento, ya que la tasa de aprendizaje aplicada era inferior al redondeo representable en bf16; el autor indica que lo corregira en una ejecucion posterior de 200 millones. No se aplico RLHF ni DPO: es un modelo base entrenado unicamente con objetivo de modelado de lenguaje.

## Capacidades

- Generacion de codigo Python y Rust a nivel sintactico y de construcciones simples.
- Relleno de codigo en medio de secuencias (FIM) gracias a los tokens especificos del tokenizador.
- Autocompletado de linea y sugerencia de tokens respetando indentacion de 4 espacios.
- Modelado de lenguaje en ingles sobre prompts relacionados con codigo.
- Generacion de fragmentos algorítmicos simples en Python (segun el autor, mas debil en logica compleja).
- No es un modelo de chat ni de instrucciones; no se ha ajustado con RLHF/DPO ni formatos conversacionales.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).
- No se documenta capacidad multilingue en lenguaje natural mas alla del ingles.

## Casos de uso

- Autocompletado de codigo en editores y IDE: al estar entrenado especificamente para Python y Rust con tokens FIM y vocabulario de codigo de 16.384 entradas, puede usarse para sugerir continuaciones y rellenar huecos en archivos existentes con baja latencia en hardware modesto.
- Prototipado y ensenanza de modelos de lenguaje: el modelo sirve como caso de estudio reproducible de entrenamiento desde cero en una GPU de consumo de 8 GB, util para cursos, laboratorios y papers sobre escalado a baja escala.
- Pruebas de pipelines de tokenizacion y FIM: su tokenizador propio con tokens de indentacion y FIM es adecuado para validar codigo de servidores de inferencia que deben tratar formatos FIM.
- Aplicaciones de benchmark interno: util como baseline de modelos de codigo de ~100 M parametros para medir impacto de tecnicas de entrenamiento (lr, bf16, normalizaciones) en un entorno controlado.
- Filtrado y priorizacion de candidatos de codigo: en tareas donde se requiere scoring de perplejidad sobre fragmentos Python/Rust, el modelo puede ordenar candidatos antes de pasar a un modelo mayor, con buen BPB en los shards de validacion reportados.
- Experimentacion en seguridad y alineamiento: su naturaleza de modelo base sin ajuste permite estudiar comportamiento de generacion, tasas de alucinacion y sesgos en un modelo pequeno antes de aplicar tecnicas de ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o MBPP en pass@1 en la informacion disponible. El autor indica explicitamente que aun no ha ejecutado HumanEval, MBPP, HumanEval-RS ni MBPP-RS. Los unicos datos cuantitativos son metricas de validacion held-out (bits per byte y negative log-likelihood) sobre shards congelados de Python y Rust:

| Checkpoint | Longitud | Python BPB | Python NLL | Rust BPB | Rust NLL |
|---|---|---|---|---|---|
| Step 9440 | 512 | 0,6109 | 1,5067 | 0,5158 | 1,2774 |
| Step 20060 | 1024 | 0,5342 | 1,3175 | 0,4468 | 1,1064 |
| Step 23600 (final) | 2048 | 0,4872 | 1,2016 | 0,4067 | 1,0072 |

## Requisitos de hardware

- Inferencia en bf16: con 100,69 M parametros se estima en torno a 0,2 GB para los pesos; el consumo real de VRAM depende del runtime y del KV cache para 2.048 tokens, que es pequeno.
- Deberia caber holgadamente en cualquier GPU de consumo con al menos 2-4 GB, incluidas RTX 3060, RTX 4090 o incluso la RTX 5060 de 8 GB usada para el entrenamiento, aunque el autor no ha publicado mediciones de VRAM de inferencia.
- Opciones de despliegue: el autor indica que la arquitectura es propia y no carga directamente con AutoModelForCausalLM, por lo que sera necesario cargar pesos con un script propio y el formato safetensors; no consta soporte nativo en vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; al ser un modelo de 100 M y contexto 2.048 es esperable una latencia muy baja, pero no hay datos publicados.
- El entrenamiento completo se realizo en un portatil con RTX 5060 de 8 GB, lo que da una referencia del coste de entrenamiento (no de inferencia).

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. A modo orientativo podrian considerarse modelos de codigo de tamano similar o algo mayor (por ejemplo variantes de ~100-300 M entrenadas para Python), pero no se cuenta con datos de parametros, contexto, rendimiento o licencia verificados en esta ficha, por lo que la comparativa se deja como "no disponible".

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| duck-mini | 100,69 M | 2.048 | BPB/NLL en Python y Rust; sin HumanEval/MBPP | MIT | Hugging Face (safetensors bf16) |
| Alternativas de codigo de ~100 M | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo base, no ajustado para chat ni instrucciones; no responde a formatos conversacionales ni de sistema.
- Calidad limitada: el autor reconoce que la sintaxis y las construcciones simples de Python son aceptables para 100 M, pero la logica compleja y el sistema de propietarios de Rust (borrow checker) fallan con frecuencia.
- Arquitectura personalizada: no es compatible con AutoModelForCausalLM ni con cargadores automaticos estandar; requiere codigo especifico.
- Pesos de RMSNorm congelados en 1,0 en bf16 por una tasa de aprendizaje demasiado baja en relacion al redondeo bf16; afecta a la calidad del modelo.
- Duplicacion accidental de un shard de Rust de ~63 M tokens (~2 % del dataset) durante el entrenamiento.
- Contexto muy corto (2.048 tokens), lo que limita tareas de ventana larga en archivos grandes.
- Idioma: solo ingles; sin capacidad multilingue documentada.
- Riesgo de alucinacion y de generar codigo sintacticamente valido pero incorrecto; no se han publicado evaluaciones de seguridad ni de sesgos.
- Licencia: pesos bajo MIT, pero las fuentes de datos conservan sus propias licencias (the-stack-rust-clean es OpenRAIL, opc-annealing-corpus es ODC-By); conviene revisar implicaciones de uso comercial si se redistribuye junto con datos derivados.
- No se publican datos de entrenamiento completos ni codigo de entrenamiento, solo los pesos y archivos de configuracion/tokenizador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mukti-sys/duck-mini
- Archivos: model.safetensors, config.json, tokenizer.json, README.md (en el repositorio)
- Fuentes de datos citadas: codeparrot-clean, the-stack-rust-clean (OpenRAIL), stack-edu, opc-annealing-corpus (ODC-By)
- No se han proporcionado enlaces a papers, blogs, repositorios de entrenamiento ni demos adicionales en la informacion disponible.
