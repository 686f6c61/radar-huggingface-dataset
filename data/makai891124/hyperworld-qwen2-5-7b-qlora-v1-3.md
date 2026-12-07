# makai891124/HyperWorld-Qwen2.5-7B-QLoRA-v1.3

## Resumen

HyperWorld-Qwen2.5-7B-QLoRA-v1.3 es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base Qwen/Qwen2.5-7B-Instruct, publicado por el usuario makai891124. El adaptador esta orientado a tareas de verificacion formal en Lean 4, razonamiento multi-agente y generacion de codigo en Rust y CUDA, segun las etiquetas y la model card del autor. El repositorio contiene unicamente los pesos del adaptador (0,1 GB), no el modelo completo, por lo que requiere descargar y cargar el modelo base Qwen2.5-7B-Instruct para su uso.

El adaptador se entrena sobre 28 capas del transformer con un rango LoRA de 16 y alpha de 32, abarcando 196 proyecciones y 40.370.176 parametros entrenables. La model card reporta un entrenamiento supervisado sobre 212 pares verificados y una validacion retenida de 24 pares, con una reduccion de la perdida de validacion del 79,1 % (de 3,6993 a 0,7737) tras dos epocas con parada temprana.

El modelo resulta relevante para investigadores interesados en aplicar tecnicas de ajuste eficiente (QLoRA) a dominios especializados como la verificacion formal y la orquestacion multi-agente, con un consumo de VRAM reportado de 7,88 GB durante el entrenamiento, lo que lo hace viable en GPUs de consumo. La licencia Apache 2.0 facilita su reutilizacion comercial, aunque el volumen de datos de entrenamiento es muy reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptador LoRA de rango 16 sobre 28 capas |
| Parametros totales | 7,6 mil millones (modelo base) + 40.370.176 parametros entrenables del adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | QLoRA (cuantizacion del modelo base durante el entrenamiento); pesos del adaptador en bfloat16; no se detallan otros formatos |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, 392 tensores bfloat16; fast_adapters/hyperworld_fast_architect.safetensors) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7,6 mil millones de parametros. El ajuste se realiza mediante QLoRA con rango 16, alpha 32, sobre 196 proyecciones repartidas en las 28 capas del modelo, lo que suma 40.370.176 parametros entrenables. El entrenamiento se ejecuto con CUDA en bfloat16 y consumio 7,88 GB de VRAM. El conjunto de datos consta de 212 pares verificados que cubren 11 modulos de Lean, matematicas y anclas de conocimiento general, con 24 pares reservados para validacion. Se aplico parada temprana y se restauro el mejor checkpoint de la epoca 2.

La model card menciona ademas artefactos complementarios: un consejo multi-agente local de 3 x 7B (HyperWorld-MultiSage-Council-v1.2) y un proceso de destilacion desde Gemini como oraculo externo, con verificacion de dos teoremas parametricos en Lean 4.36 en 12,3 s sin `sorry` ni advertencias. Tambien se incluye un adaptador "fast-weight" en Rust con normalizacion acotada (norm <= 10,0). No se detalla la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; la informacion disponible solo confirma entrenamiento supervisado.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen2.5-7B-Instruct.
- Verificacion formal y generacion de pruebas en Lean 4, con enfasis en teoremas parametricos y ausencia de `sorry`.
- Razonamiento multi-agente y orquestacion de un consejo de modelos (segun la model card, tres instancias de 7B).
- Generacion de codigo en Rust y CUDA, segun las etiquetas del repositorio.
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible (el modelo base lo soporta, pero el adaptador no lo documenta).
- Modo de razonamiento extendido o thinking mode: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Asistencia en demostracion formal de teoremas: el adaptador puede generar borradores de pruebas en Lean 4 que el usuario verifica con el compilador, aprovechando el ajuste sobre 11 modulos de Lean y la reduccion de perdida reportada en validacion retenida.
- Generacion de codigo Rust para sistemas de bajo nivel: las etiquetas del repositorio indican especializacion en Rust, adecuada para tareas de sistemas, concurrencia y FFI.
- Generacion de kernels CUDA: el adaptador se entreno con soporte CUDA y puede emplearse para redactar kernels y utilidades de GPU, siempre con validacion manual.
- Orquestacion multi-agente: combinado con el consejo MultiSage, puede usarse como uno de los agentes en pipelines de razonamiento por consenso o debate.
- Investigacion en ajuste eficiente: sirve como caso de estudio reproducible de QLoRA con rango 16 sobre un modelo de 7B, con metricas de perdida antes y despues documentadas.
- Prototipado de asistentes tecnicos bilingues (ingles y chino) en dominios de matematica y logica, con contexto heredado del modelo base.
- Evaluacion de seguridad en AGI: la etiqueta agi-safety sugiere su uso en experimentos de alineamiento y verificacion de salidas, aunque sin garantias documentadas.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K). Solo reporta metricas de entrenamiento y validacion internas:

| Metrica | Antes del ajuste | Despues del QLoRA (epoca 2) |
|---|---:|---:|
| Perdida de entrenamiento (212 pares) | 3,0441 | 0,1602 |
| Perdida de validacion retenida (24 pares) | 3,6993 | 0,7737 (-79,1 %) |
| Aritmetica y conocimiento general (17+25 pares) | 42 / Paris | 42 / Paris (PASS) |
| Fluidez abierta (distinct_3gram / max_repeat) | 1,0000 / 1 | 1,0000 / 1 (PASS) |
| Recuerdo exacto de teorema (council_r1_a0_ex3) | false | true (PASS) |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el adaptador ocupa 77,05 MB en bfloat16; el modelo base Qwen2.5-7B-Instruct requiere aproximadamente 15-16 GB en bfloat16, 8-9 GB en cuantizacion de 8 bits y 4-5 GB en 4 bits.
- Entrenamiento: la model card reporta 7,88 GB de VRAM con QLoRA, viable en GPUs de consumo como RTX 3090 o RTX 4090.
- GPU recomendadas: RTX 4090 (24 GB) para inferencia en bfloat16 o entrenamiento; A100 o H100 para despliegues concurrentes de mayor throughput.
- Cabe en GPU de consumo: si, con cuantizacion de 4 u 8 bits en tarjetas de 8 GB o mas; en bfloat16 requiere 16 GB o mas.
- Opciones de despliegue: carga mediante PEFT sobre transformers; el modelo base puede servirse con vLLM, TGI o llama.cpp (este ultimo solo tras fusionar y convertir el adaptador a GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperWorld-Qwen2.5-7B-QLoRA-v1.3 | 7,6B + adaptador 40M | no disponible | Verificacion formal Lean 4, multi-agente, Rust/CUDA | Apache 2.0 | Hugging Face (58 descargas) |
| Qwen2.5-7B-Instruct (base) | 7,6B | 32.768 tokens (segun documentacion del modelo base) | Instruccion general | Apache 2.0 | Hugging Face |
| DeepSeek-Prover-V1.5 | 7B | no disponible | Demostracion formal en Lean 4 | Licencia propia | Hugging Face |
| CodeLlama-7B-Instruct | 6,7B | 16.384 tokens | Codigo general | Llama 2 | Hugging Face |

El adaptador se distingue por su enfoque especifico en Lean 4 y orquestacion multi-agente, pero carece de benchmarks publicos que permitan comparar su rendimiento con DeepSeek-Prover u otros modelos de demostracion formal.

## Limitaciones y advertencias

- El adaptador se entrena con solo 212 pares; el riesgo de sobreajuste y de generalizacion limitada es alto pese a la mejora en validacion.
- No hay benchmarks estandar publicados; las metricas de la model card son internas y no comparables con otros modelos.
- La model card mezcla referencias a versiones (v1.3 en el ID, v1.5.0 en el titulo), lo que genera ambiguedad sobre el contenido exacto del repositorio.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion en pruebas Lean: las pruebas generadas deben verificarse siempre con el compilador, ya que el modelo puede producir terminos sintacticamente validos pero logicamente incorrectos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-7B-Instruct tiene su propia licencia que debe respetarse.
- El proceso de destilacion desde Gemini como oraculo externo plantea dudas sobre los terminos de uso de dicho servicio y la trazabilidad de los datos.
- No se documentan sesgos especificos; al heredar el modelo base, pueden persistir sesgos de genero, culturales y de idioma.
- El uso en produccion requiere fusionar el adaptador con el modelo base y validar el comportamiento fuera del dominio de Lean, Rust y CUDA.

## Enlaces

- Hugging Face: https://huggingface.co/makai891124/HyperWorld-Qwen2.5-7B-QLoRA-v1.3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Consejo multi-agente complementario: https://huggingface.co/makai891124/HyperWorld-MultiSage-Council-v1.2
- Repositorio GitHub: https://github.com/makai891124-prog/DAS-AGI/tree/feature/quantum-macro-system (tag v1.5.0-gemini-hybrid-council)
