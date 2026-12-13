# BlackwellBoy/Qwen4-35B-A3B-Optimus-Crime

## Resumen

Optimus Crime es una distribución lista para ejecutar de Qwen4-35B-A3B, un modelo MoE de la familia Qwen4, publicada por el usuario BlackwellBoy. No se trata de un entrenamiento desde cero ni de un fine-tune convencional: es un ensamblaje de pesos que combina la cuantización NVFP4 de los expertos enrutados, un post-entrenamiento de atención (Swift) para reducir el razonamiento extenso, una edición de "uncensoring" mediante task vector (Spellbreaker) y el cabezal MTP de Qwen como drafter de decodificación especulativa. El objetivo declarado es servir el modelo en una única RTX 5090 de 32 GB con un contexto anunciado de 524K tokens y velocidades de 753 tok/s en código y 505 tok/s en prosa.

El modelo base, Qwen4-35B-A3B, es un transformer con mezcla de expertos de 35B parámetros totales y 3B activos, bajo licencia Apache-2.0. Sobre esa base, esta build aplica cuantización de 8 bits en formato NVFP4 (W4A4) solo a los expertos enrutados, manteniendo el resto de tensores en BF16, y sustituye los pesos de atención por los de Swift más la edición de Spellbreaker. El motor de inferencia es qwengine, un runtime específico para GPUs Blackwell que no es compatible con vLLM ni llama.cpp.

La relevancia de esta ficha es acotada: se trata de un artefacto de autor individual, con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados más allá de cifras de velocidad declaradas en la model card, y con un instalador que ejecuta scripts remotos. Resulta útil como referencia de técnicas de empaquetado (task vectors, cuantización selectiva, decodificación especulativa con MTP), pero no como modelo recomendado para producción sin una evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); etiqueta `qwen4_moe` |
| Parametros totales | 58.119.350.931 (según safetensors del repo); la model card declara 35B para el modelo base |
| Parametros activos | 3B (según la model card, para el modelo base) |
| Longitud de contexto | 524K tokens anunciados en la model card; no verificado de forma independiente |
| Tipos de cuantizacion | NVFP4 (W4A4) en expertos enrutados; BF16 en atención y resto de tensores; tabla n-gram en FP8 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (con componente MIT de Spellbreaker) |
| Formato de pesos | safetensors (11 shards NVFP4, overlay de atención `swiftsb-attn.safetensors`, cabezal MTP `mtp-1207.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de la familia Qwen4, con expertos enrutados y un cabezal MTP (multi-token prediction) que Qwen incorporó en su actualización del 7 de diciembre de 2026. Esta build no entrena el modelo: recompone pesos. Los expertos enrutados se cuantizan a NVFP4 (W4A4) con NVIDIA Model Optimizer 0.48.0, usando Hessian local y un conjunto de calibración de 512 secuencias de 2.048 tokens; el resto de tensores conserva los bytes BF16 del modelo original. La atención se sustituye por la de `ukisai/Swift-Qwen4-35B-A3B`, un post-entrenamiento que afecta a 30 tensores GDN (`in_proj_qkv`, `in_proj_z`, `out_proj`) y 10 tensores por cada proyección `q/k/v/o`, orientado a acortar el razonamiento.

Sobre esa atención se aplica la edición de Spellbreaker (`benthecarman/Qwen4-35B-A3B-uncensored`) como task vector en fp32: Swift + (Spellbreaker − original), redondeado a BF16. El resultado se empaqueta en un overlay de 2,56 GB (`swiftsb-attn.safetensors`) al que apunta el índice de safetensors. La decodificación especulativa usa el cabezal MTP de Qwen del 7 de diciembre (31 tensores `mtp.*` en BF16). El motor, qwengine en el commit `8d8d559`, está compilado con CUDA 13.4.92 y es específico de GPUs Blackwell.

## Capacidades

- Generación de texto en inglés, con modo de razonamiento acortado respecto a la build anterior del mismo autor (aproximadamente un 16% menos de tokens de pensamiento, según la model card).
- Generación de código, con velocidades declaradas de 753 tok/s en cargas de código.
- Razonamiento de múltiples pasos y matemáticas, con puntuaciones descritas como similares a la build previa en GSM8K y MMLU (sin cifras publicadas).
- Decodificación especulativa mediante cabezal MTP, que acelera la generación al proponer varios tokens por paso.
- Comportamiento "uncensored" por la edición Spellbreaker: menor rechazo a peticiones que el modelo base rechazaría.
- Contexto largo anunciado de 524K tokens, adecuado para documentos extensos o conversaciones multi-turno largas.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Procesamiento de documentos largos en una sola GPU: con 524K tokens de contexto anunciados y 32 GB de VRAM, el modelo permitiría resumir o extraer información de contratos, informes o bases de código sin fragmentar, siempre que se valide el contexto real en producción.
- Asistencia de código en estación de trabajo local: la build está pensada para servir un endpoint compatible con OpenAI en `127.0.0.1:8004`, lo que permite conectarla a editores o agentes de código que consuman esa API.
- Generación de texto a alta velocidad en hardware de consumo: los 753 tok/s declarados en código y 505 tok/s en prosa la hacen apta para tareas interactivas donde la latencia percibida importa, como autocompletado o chat.
- Experimentación con decodificación especulativa: el uso del cabezal MTP como drafter sirve como caso de estudio reproducible para medir el impacto del speculative decoding en throughput.
- Investigación sobre edición de modelos: la combinación de task vector (Spellbreaker) y post-entrenamiento de atención (Swift) es un ejemplo práctico de composición de pesos para estudiar cómo interactúan ambos cambios.
- Escenarios con requisitos de contenido permisivo: la edición "uncensored" puede interesar en entornos de investigación o creación de ficción donde el modelo base rechaza contenido legítimo, asumiendo la responsabilidad de filtrado posterior.
- Despliegue en DGX Spark o configuraciones Blackwell equivalentes: el autor menciona builds hermanas con los mismos pesos para DGX Spark, lo que sugiere portabilidad entre GPUs Blackwell.

## Benchmarks y rendimiento

La model card solo publica métricas de velocidad y comparaciones relativas con la build anterior del mismo autor (BE, mismo motor y misma sesión de medida). No hay cifras absolutas de MMLU, GSM8K ni HumanEval.

| Metrica | Optimus Crime | Build previa (BE) |
|---|---|---|
| Velocidad en código | 753 tok/s | no disponible (aprox. 7% menos) |
| Velocidad en prosa | 505 tok/s | no disponible |
| Tokens de pensamiento | referencia | aprox. 16% más |
| GSM8K | similar a BE | referencia |
| MMLU | similar a BE | referencia |
| Contexto servido | 524K | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) con valores numéricos en la información disponible.

## Requisitos de hardware

- VRAM: 32 GB en una única RTX 5090 según la model card; el repo ocupa 51,2 GB, pero el conjunto runnable se describe como de unos 48 GB en disco.
- GPU recomendadas: RTX 5090 (32 GB) como objetivo declarado; arquitectura Blackwell en general (el motor qwengine está compilado para CUDA 13.4.92 y GPUs Blackwell).
- GPU de consumo: sí, en RTX 5090. No se documenta compatibilidad con RTX 4090, A100 ni H100, y el motor específico sugiere que no funcionará fuera de Blackwell.
- Despliegue: exclusivamente mediante qwengine (commit `8d8d559`) con el instalador del autor; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 753 tok/s en código y 505 tok/s en prosa declarados por el autor en WSL2 sobre Windows 11, con un solo usuario y prompts held-out; no verificados de forma independiente.
- Sistema operativo: Linux o Windows 11 con WSL2; el instalador de PowerShell ejecuta el script de Linux dentro de WSL.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Optimus Crime (esta ficha) | 58,1B en safetensors; 35B/3B activos declarados | 524K anunciados | Apache-2.0 + MIT | Hugging Face, 0 descargas | Solo qwengine, solo Blackwell |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | Apache-2.0 | Hugging Face oficial | Sin cuantizar, sin ediciones |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales, 3B activos | no disponible | Apache-2.0 | Hugging Face | Post-entrenamiento de atención para razonamiento más corto |
| benthecarman/Qwen4-35B-A3B-uncensored (Spellbreaker) | 35B totales, 3B activos | no disponible | MIT | Hugging Face | Edición de uncensoring |

No se dispone de datos de rendimiento comparables entre estas variantes más allá de las afirmaciones relativas del autor.

## Limitaciones y advertencias

- Procedencia y madurez: artefacto de autor individual, con cero descargas y cero likes en el momento de la consulta; sin revisión por pares ni evaluación independiente.
- Benchmarks ausentes: no hay cifras absolutas de MMLU, GSM8K ni HumanEval; las comparaciones son relativas a una build previa del mismo autor.
- Discrepancia de parámetros: el repo declara 58,1B parámetros en safetensors frente a los 35B de la model card; conviene verificar el conteo real antes de dimensionar hardware.
- Contexto no verificado: los 524K tokens son una afirmación de la model card sin validación independiente; el contexto efectivo puede ser menor.
- Idioma: solo inglés declarado; el rendimiento en castellano no está documentado.
- Contenido sin filtro: la edición Spellbreaker reduce los rechazos del modelo base, lo que exige filtrado y moderación propios en cualquier despliegue orientado a usuarios.
- Licencia: Apache-2.0 con componente MIT, en principio compatible con uso comercial, pero la combinación de pesos y la ausencia de auditoría hacen recomendable una revisión legal propia.
- Riesgo de instalación: el instalador descarga y ejecuta scripts remotos (`curl | bash`, `irm | iex`) y compila un motor desde un commit concreto; en entornos corporativos conviene auditar el script y fijar la revisión SHA antes de ejecutarlo.
- Portabilidad limitada: el motor qwengine y la cuantización NVFP4 atan el modelo a GPUs Blackwell; no hay ruta documentada a vLLM, llama.cpp u otros runtimes.
- Alucinación: no se documentan evaluaciones de factualidad; como todo modelo generativo, requiere verificación de salidas en usos sensibles.
- Sesgos: no se documenta ninguna evaluación de sesgos; el modelo base y las ediciones pueden heredar y amplificar sesgos del corpus original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-Optimus-Crime
- Repositorio del instalador: https://github.com/Blackwellboy/qwen4-optimus-crime
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Post-entrenamiento Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Edición Spellbreaker: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Motor qwengine: https://github.com/satellitedown/qwengine
- Build hermana en DGX Spark: https://github.com/Blackwellboy/qwen4-grand-theft-autoregressive
- Build hermana Spellbreaking Bad: https://github.com/Blackwellboy/qwen4-spellbreaking-bad
- Build hermana Basalt and Battery: https://github.com/Blackwellboy/qwen4-basalt-and-battery
- Build previa para 5090: https://github.com/Blackwellboy/qwen4-be-5090
