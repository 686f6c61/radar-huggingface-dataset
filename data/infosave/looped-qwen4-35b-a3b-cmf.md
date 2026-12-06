# infosave/Looped-Qwen4-35B-A3B-cmf

## Resumen

Looped-Qwen4-35B-A3B-cmf es un adaptador de profundidad recurrente (recurrent-depth adapter) para el modelo Qwen4-35B-A3B, empaquetado como un fichero `.loop.cmf` de 54 MB para el motor de inferencia `cortiq`, escrito en Rust sin dependencias de Python ni de frameworks de machine learning. Lo desarrolla el usuario infosave sobre el adaptador original de sliderforthewin, y su funcion es hacer que las dieciseis capas centrales del modelo (capas 12 a 27 de 40) se ejecuten dos o tres veces por token, con un pequeno modulo entrenado que transporta el estado de una pasada a la siguiente. Los pesos originales del modelo base no se modifican.

El modelo subyacente es un transformer MoE de Qwen con 35B de parametros totales y 3B activos, y el adaptador anade un mecanismo de mezcla y correccion de estado mediante proyecciones de rango 128. Segun las mediciones del autor en una NVIDIA L4 (24 GB), una segunda pasada reduce la log-verosimilitud negativa por token un 5,9 % sobre trazas de razonamiento autogeneradas, a costa de bajar el throughput de decodificacion de 80-110 tok/s a 62-85 tok/s en CUDA.

Su relevancia actual es doble: por un lado, demuestra que es posible mejorar la calidad de razonamiento de un MoE sin reentrenar los pesos, solo con un adaptador pequeno y un bucle de capas; por otro, introduce un formato de despliegue (CMF sobre `cortiq`) que compite con llama.cpp u Ollama al ofrecer backend CUDA, Vulkan, DX12 y Metal sin Python. Es un artefacto muy experimental, con cero descargas y publicado en diciembre de 2026, orientado a investigadores que quieran reproducir el esquema de profundidad recurrente en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con adaptador de profundidad recurrente (looped-transformer); capas 12-27 se ejecutan 2 o 3 veces por token |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (MoE del modelo base) |
| Longitud de contexto | no disponible (el autor lee prompts de 5 288 tokens en sus pruebas) |
| Tipos de cuantizacion | q4tp, q8_2f, q2tp (formatos CMF propios de cortiq); el adaptador se guarda siempre en f32 |
| Idiomas soportados | en, ru, zh |
| Licencia | MIT |
| Formato de pesos | `.loop.cmf` (54 415 360 bytes), sidecar de un fichero `.cmf` del modelo base |
| Tamano del repositorio | 0,1 GB |
| Motor de inferencia | cortiq 0.9.31 o superior (Rust, sin Python) |
| Backends | CUDA, Vulkan, DX12, Metal |
| Modelo base | sliderforthewin/Looped-Qwen4-35B-A3B y Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El adaptador implementa un esquema de profundidad recurrente sobre el MoE Qwen4-35B-A3B. El calendario de ejecucion por token es: capas 0-11 una vez, capas 12-27 una vez por pasada (dos o tres pasadas), capas 28-39 una vez. Antes de la capa 12 de la segunda y tercera pasada, el estado que entro en la primera pasada se desplaza hacia la salida de la pasada anterior y se corrige mediante una proyeccion de rango 128 de ambos. Ademas, antes de las capas 15, 19, 23 y 27 de esas pasadas se suma al estado una proyeccion de rango 128 de la salida de la pasada previa. Las matrices de pesos del modelo no se tocan: los factores LoRA del checkpoint publicado son cero, por lo que las capas usan sus pesos originales en cada pasada.

El adaptador se entreno con el modelo base en bf16 y se convirtio con `cortiq convert --loop-sidecar` a partir de `ckpt_best.safetensors` (revision `7b08957d`) del repositorio de sliderforthewin. Cada pasada mantiene su propia cache de atencion y su estado DeltaNet, tal como se entreno (`--kv-cache per_loop`); existe una opcion `--kv-cache last_loop` que conserva un unico conjunto. El modelo incluye una cabeza de decodificacion especulativa (`.mtp.cmf`) que las pasadas con bucle verifican. La profundidad de entrenamiento es de tres pasadas; dos pasadas es la configuracion medida por el autor y la recomendada por su mejor relacion calidad/velocidad. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO para el adaptador.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (thinking) activado por defecto; el autor recomienda dejarlo activado porque la mejora del bucle se midio sobre razonamiento.
- Razonamiento matematico: evaluado sobre problemas GSM8K, donde la segunda pasada reduce la perdida un 16,6 %.
- Generacion y correccion de codigo: evaluado sobre HumanEvalFix, con una mejora del 4,5 % en la segunda pasada.
- Decodificacion especulativa mediante la cabeza MTP del modelo base, verificada por las pasadas con bucle.
- Multilinguee en ingles, ruso y chino (los tres idiomas declarados en la model card).
- Servidor con API compatible con OpenAI a traves de `cortiq serve`, con el numero de pasadas fijado al arrancar.
- No se documenta soporte de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas tipo GSM8K con trazas de razonamiento largas, y la segunda pasada mejora la coherencia de esas trazas un 16,6 % en log-verosimilitud, lo que se traduce en cadenas de calculo mas fiables.
- Correccion de codigo en pipelines de CI: con HumanEvalFix como referencia, el bucle de dos pasadas reduce la perplejidad sobre parches generados, util para un agente que propone correcciones y las valida contra tests.
- Investigacion sobre profundidad recurrente: sirve como banco de pruebas reproducible para estudiar el equilibrio entre pasadas, calidad y latencia sin reentrenar el modelo base.
- Despliegue en estaciones de trabajo sin Python: al ejecutarse con `cortiq` sobre CUDA, Vulkan, DX12 o Metal, encaja en entornos donde no se quiere instalar PyTorch ni CUDA toolkit completo.
- Servicio de inferencia local con API OpenAI: `cortiq serve` expone endpoints compatibles, adecuado para prototipos internos que necesiten un MoE de 35B en una sola GPU de 24 GB.
- Evaluacion comparativa de cuantizaciones: los ficheros q4tp, q8_2f y q2tp permiten medir el impacto de la cuantizacion en el bucle (el autor observa que en q2tp la segunda pasada solo mejora un 1,4 %).
- Generacion multilinguee en ingles, ruso y chino para tareas de razonamiento, aprovechando el contexto de 5 288 tokens medido en las pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K en porcentaje de acierto) en la informacion disponible; el autor remite a la pagina del adaptador original. Los datos medidos son de log-verosimilitud y velocidad:

| Metrica | 1 pasada | 2 pasadas | 3 pasadas |
|---|---:|---:|---:|
| NLL/token global (156 textos, 73 939 tokens) | 0,272 | 0,256 (−5,9 %) | no disponible |
| NLL/token GSM8K (59 textos, 12 393 tokens) | 0,186 | 0,155 (−16,6 %) | no disponible |
| NLL/token HumanEvalFix (97 tareas) | no disponible | −4,5 % | no disponible |
| PyTorch bf16, 1 a 2 pasadas | — | −5,7 % | — |
| Decodificacion CUDA (NVIDIA L4) | 80-110 tok/s | 62-85 tok/s | ~25 % menos que 2 pasadas |
| Lectura de prompt 5 288 tokens, CUDA | 2,6 s | 3,7 s | no disponible |
| Decodificacion Vulkan (NVIDIA L4) | 52-74 tok/s | 43-53 tok/s | no disponible |
| Lectura de prompt 5 288 tokens, Vulkan | 8,4 s | 12,0 s | no disponible |
| VRAM ocupada (L4, q4tp) | 21,3 GB | 21,3 GB | no disponible |

## Requisitos de hardware

- VRAM estimada: 21,3 GB con el fichero q4tp en una NVIDIA L4 (24 GB), tanto con una como con dos pasadas; el q8_2f no cabe en esa tarjeta segun el autor.
- GPU recomendadas: NVIDIA L4 (medida), A100, H100 para mayor throughput; tarjetas consumer de 24 GB como la RTX 4090 o la RTX 3090 quedan al limite por los 21,3 GB necesarios.
- Cabe en GPU consumer de 24 GB (RTX 4090, RTX 3090) con q4tp, pero sin margen amplio; no cabe en tarjetas de 16 GB o menos.
- Opciones de despliegue: `cortiq run` y `cortiq serve` (CLI en Rust, instalable con `cargo install cortiq-cli --features cuda`); backends CUDA, Vulkan, DX12 y Metal. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 62-85 tok/s en decodificacion y 3,7 s para 5 288 tokens de prompt con dos pasadas en CUDA sobre L4; en Vulkan, 43-53 tok/s y 12,0 s respectivamente.
- Requiere cortiq 0.9.31 o superior; el adaptador se localiza por nombre (`<model>.loop.cmf` junto a `<model>.cmf`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B-cmf | 35B totales / 3B activos | no disponible | MoE + bucle de profundidad recurrente | MIT | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | MoE transformer estandar | no disponible en la informacion | Hugging Face |
| Looped-Qwen4-35B-A3B (sliderforthewin) | 35B totales / 3B activos | no disponible | Adaptador en PyTorch con bucle | no disponible en la informacion | Hugging Face |

La comparativa con alternativas de otros fabricantes (por ejemplo, modelos MoE de 30-40B con 3B activos de otras familias) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo muy experimental: cero descargas y cero likes en el momento de la ficha, publicado en diciembre de 2026; no hay validacion independiente.
- El autor no publica resultados de benchmarks de tareas; solo log-verosimilitud y velocidad, por lo que no se puede afirmar una mejora en acierto.
- La mejora del bucle se midio sobre razonamiento y codigo; en textos fuera de ese dominio el efecto es incierto.
- En cuantizacion q2tp la segunda pasada solo mejora un 1,4 %, lo que sugiere que el bucle pierde eficacia con cuantizaciones agresivas.
- El adaptador exige un fichero `.cmf` del modelo base y el motor `cortiq`; no es portable a vLLM, llama.cpp u otros runtimes sin conversion.
- Consumo de VRAM elevado (21,3 GB en q4tp) que deja poco margen en GPU de 24 GB y descarta tarjetas de 16 GB.
- Idiomas limitados a ingles, ruso y chino; no se declara soporte de castellano.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- Sesgos conocidos del modelo base: no documentados en la informacion proporcionada.
- Licencia MIT permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener condiciones propias que no se detallan aqui.
- El numero de pasadas se fija al arrancar el servidor, lo que impide ajustarlo por peticion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/Looped-Qwen4-35B-A3B-cmf
- Adaptador original: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Revision del checkpoint: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B/tree/7b08957d6bf36562a825e3c248285c37f6c361b6
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fichero CMF del modelo base: https://huggingface.co/infosave/Qwen4-35B-A3B-cmf
- Documentacion del servidor del modelo base: https://huggingface.co/infosave/Qwen4-35B-A3B-cmf#server
- Grafica de NLL por numero de pasadas: https://huggingface.co/infosave/Looped-Qwen4-35B-A3B-cmf/resolve/main/assets/loop_nll_cuda_en.png
