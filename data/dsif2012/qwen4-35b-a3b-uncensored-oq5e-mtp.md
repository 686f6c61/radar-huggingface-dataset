# dsif2012/Qwen4-35B-A3B-Uncensored-oQ5e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ5e-mtp es una cuantizacion de 5 bits en formato oMLX (oQ5e, cuantizacion mejorada) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una edicion con el comportamiento de rechazo (refusal) eliminado mediante ablacion del Qwen/Qwen4-35B-A3B original de Alibaba. Lo publica el usuario dsif2012 y esta pensado para ejecutarse en Apple Silicon mediante la libreria oMLX, no en GPUs NVIDIA.

Se trata de un modelo de arquitectura MoE (mixture of experts) con 56.823.261.843 parametros totales almacenados en safetensors, aunque el nombre comercial indica 35B y 3B activos por token. Mantiene la cabeza MTP (multi-token prediction) nativa, lo que permite decodificacion especulativa y acelera la generacion en hardware Apple. El pipeline declarado es image-text-to-text, por lo que incluye una torre de vision en BF16.

El interes de esta ficha es acotado: es una cuantizacion de conveniencia para Mac con memoria unificada de 64 GB o mas, con el filtro de seguridad del modelo original retirado. No aporta mejoras de investigacion, sino una receta de cuantizacion reproducible (oMLX v0.8.5, grupo 64, imatrix y refinamiento de error de salida) y datos de rendimiento medidos en un Mac Studio M5 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP y torre de vision |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | 3B (segun el nombre del modelo base; no verificado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits oQ5e (enhanced), grupo 64, ~5,89 bits/peso de media; tabla n-gram (PLE) a 4 bits o mas; torre de vision en BF16 |
| Idiomas soportados | no disponible (el set de calibracion se llama oqe_code_multilingual) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, libreria mlx (oMLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo MoE con 56,8B parametros almacenados y aproximadamente 3B activos por token, segun la nomenclatura A3B. Incluye una cabeza MTP nativa (76 tensores preservados en la cuantizacion) que actua como borrador para decodificacion especulativa, y una torre de vision que se mantiene en BF16. El codigo personalizado (`*_qwen4.py`, `qwen4_detector.py`, tokenizer y config) es byte-identico al del Qwen/Qwen4-35B-A3B original, comparado por hashes de blob git.

El proceso de cuantizacion se hizo con oMLX v0.8.5 mediante `quantize_oq_streaming` a nivel 5, grupo 64 y `trust_remote_code=True`. La calibracion combino una imatrix oQe de 1024 muestras x 512 tokens (set `oqe_code_multilingual`) y un refinamiento de error de salida sobre las 40 capas. El resultado ocupa 41,9 GB en disco. No hay informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), solo que la ablacion de refusal ya viene fusionada en los pesos de origen y que no se incluyen los ficheros `edit.safetensors` / `edit.pt`.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional, con soporte de modo thinking (desactivable).
- Generacion de codigo: los benchmarks internos del autor incluyen explicaciones de desensamblado y pseudocodigo (CRC32, entre otros).
- Procesamiento de imagen y texto (pipeline image-text-to-text, torre de vision en BF16).
- Decodificacion especulativa mediante la cabeza MTP nativa (Lightning MTP en oMLX).
- Multilingue: el set de calibracion incluye codigo multilingue y las pruebas del autor cubren chino e ingles; la lista completa de idiomas no esta disponible.
- Comportamiento de rechazo eliminado (ablacion): responde a peticiones que el modelo original declina.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el modelo cabe en un equipo de 64 GB o mas (footprint estimado de ~41 GB) y permite trabajar sin conexion con pesos cuantizados a 5 bits, adecuado para desarrolladores que quieren un MoE grande en escritorio.
- Generacion de codigo asistida en local: con 156 tok/s de mediana con MTP activo en un M5 Max, es viable para autocompletado y explicacion de codigo en un IDE, sin enviar el codigo a un servicio externo.
- Explicacion de codigo de bajo nivel: las pruebas del autor cubren desensamblado y pseudocodigo (CRC32 y similares), un escenario util para ingenieria inversa y analisis de binarios.
- Prototipado de pipelines multimodal: al aceptar image-text-to-text, sirve para experimentar con descripcion de imagenes y OCR en local antes de pasar a produccion.
- Investigacion sobre alineacion y seguridad: al ser una version abliterated, es util para estudiar el efecto de eliminar el refusal en las respuestas, comparandolo con el modelo original.
- Evaluacion de cuantizacion: sirve como referencia practica de como afecta oQ5e (frente a oQ3e y oQ4e del mismo autor) a la velocidad de decodificacion y a la aceptacion del borrador MTP.
- Despliegue de un asistente sin filtros para uso interno controlado: en entornos donde el operador asume la responsabilidad legal y aplica sus propias salvaguardas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo aporta mediciones de velocidad y una prueba interna de 9 casos (9/9 superados, 0 rechazos) en un Mac Studio M5 Max de 128 GB con oMLX v0.8.5, peticion unica, contexto corto y thinking desactivado.

| Metrica | MTP off | MTP on |
|---|---|---|
| Decodificacion, explicacion en chino | 102-129 tok/s | 120-174 tok/s |
| Decodificacion, codigo Python | 108-129 tok/s | 189-197 tok/s |
| Decodificacion, ensayo en chino | 129 tok/s | 130-139 tok/s |
| Mediana | 129,2 tok/s | 156,3 tok/s |

Comparativa de builds del mismo autor (misma maquina, misma metodologia):

| Build | Disco | Memoria en servicio | Decodificacion MTP off -> on |
|---|---:|---:|---|
| oQ3e-mtp | 30,9 GB | ~30 GB (est.) | 143 -> 160 tok/s |
| oQ4e-mtp | 35,2 GB | 34 GB (medido) | 139 -> 175 tok/s |
| oQ5e-mtp | 41,9 GB | ~41 GB (est.) | 129 -> 156 tok/s |
| Heretic-oQ4e-mtp | 35,2 GB | ~34 GB (est.) | 134 -> 174 tok/s |
| Heretic-oQ6e-mtp | 48,5 GB | 47 GB (medido) | 122 -> 151 tok/s |

## Requisitos de hardware

- Memoria: footprint estimado de ~41 GB en servicio con contexto corto; contextos largos requieren mas para la cache KV.
- Mac recomendado: 64 GB o mas de memoria unificada (macOS limita la GPU a ~75% de la RAM: 64 GB -> ~48 GB utiles). Con 96 GB hay mas margen.
- No esta pensado para GPU NVIDIA: la libreria es mlx/oMLX y el autor solo probo oMLX v0.8.5, no mlx-lm ni mlx-vlm.
- Aceleracion: requiere compilar los kernels nativos de oMLX (`make kernels`, con Metal Toolchain de Xcode) para la ruta Lightning MTP.
- Aviso de memoria: si el guard de memoria de oMLX queda por debajo de lo necesario, la tabla n-gram se mueve a SSD y la decodificacion se vuelve ~2,5x mas lenta.
- Latencia/throughput: 129 tok/s sin MTP y 156 tok/s con MTP de mediana en un M5 Max de 128 GB, peticion unica.
- Despliegue: oMLX (unico soportado por el autor); vLLM, llama.cpp, Ollama y TGI no estan soportados para este formato.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Disco | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ5e-mtp (este) | 56,8B totales | MLX oQ5e 5 bits | 41,9 GB | apache-2.0 | MTP nativo, abliterated |
| Qwen4-35B-A3B-Uncensored-oQ4e-mtp | 56,8B totales | MLX oQ4e 4 bits | 35,2 GB | apache-2.0 | Mas rapido con MTP (175 tok/s), menor precision |
| Qwen4-35B-A3B-Heretic-oQ6e-mtp | 56,8B totales | MLX oQ6e 6 bits | 48,5 GB | apache-2.0 | Ablacion Heretic, mayor precision, mas memoria |
| Qwen/Qwen4-35B-A3B (original) | 56,8B totales | BF16 | 113,6 GB | apache-2.0 | Con refusal intacto, no cabe en Mac de 64 GB |

## Limitaciones y advertencias

- El comportamiento de rechazo esta eliminado: responde a peticiones que el modelo original declina. El autor advierte de que no debe desplegarse para usuarios finales sin salvaguardas propias.
- Riesgo legal y de cumplimiento: el uso es responsabilidad del operador, que debe respetar la ley aplicable y la licencia de Qwen.
- Sesgos: no hay informacion sobre sesgos evaluados; al derivar de un modelo abliterated, los sesgos del original pueden quedar sin mitigar.
- Alucinacion: no se han publicado evaluaciones de fidelidad; un modelo abliterated puede ademas inventar con menos reparos.
- Contexto: la longitud de contexto no esta disponible en la informacion proporcionada.
- Idiomas: la lista de idiomas soportados no esta disponible; las pruebas del autor solo cubren chino e ingles.
- Compatibilidad: solo probado con oMLX v0.8.5; requiere Trust Remote Code y kernels nativos compilados.
- Precision: 5 bits con grupo 64 implica perdida de precision frente a BF16; no hay evaluacion de calidad publicada.
- Rendimiento: los datos de velocidad son de una sola maquina (M5 Max 128 GB) y contexto corto; no son extrapolables a otros equipos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Build oQ3e del mismo autor: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ3e-mtp
- Build oQ4e del mismo autor: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Build Heretic oQ4e: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Heretic-oQ4e-mtp
- Build Heretic oQ6e: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Heretic-oQ6e-mtp
