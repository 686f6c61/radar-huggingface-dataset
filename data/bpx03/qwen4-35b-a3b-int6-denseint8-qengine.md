# bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine

## Resumen

Qwen4-35B-A3B-INT6-DenseINT8-QEngine es una cuantizacion del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario bpx03 para su propio motor de inferencia, QEngine. Se trata de un checkpoint de precision mixta: los expertos enrutados del bloque MoE se almacenan en INT6 con escalas fp16 por grupo de 128 y redondeo GPTQ, mientras que el experto compartido, las claves y valores por capa y las capas densas (atencion y proyecciones Gated DeltaNet) se mantienen en INT8. El resultado es un checkpoint que reduce aproximadamente a la mitad el error de cuantizacion respecto al checkpoint INT4 del mismo autor, a cambio de un coste de velocidad moderado.

El modelo base es un transformer de mezcla de expertos (MoE) con 25.051.048.339 parametros totales segun los pesos safetensors del repositorio, aunque el nombre comercial indica 35B; la discrepancia entre ambos valores no esta explicada en la informacion disponible. El checkpoint esta disenado para ejecutarse en dos tarjetas de 24 GB (por ejemplo, dos RTX 3090) y solo funciona en QEngine 1.7.3 o superior, ya que su formato de pesos es propietario y no carga en llama.cpp, vLLM ni otros motores.

La relevancia de esta ficha radica en que documenta un caso de cuantizacion de alta calidad orientada a hardware de consumo: el autor reporta una KL de siguiente token frente al modelo BF16 de 0,041 (frente a 0,088 del checkpoint INT4), una concordancia top-1 del 92 % y una NLL inferior en 32 de 35 documentos de validacion. Es, por tanto, un checkpoint pensado para quien prioriza fidelidad al modelo original sobre velocidad pura y dispone de dos GPU de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas densas de atencion y proyecciones Gated DeltaNet; incluye MTP head y torre de vision |
| Parametros totales | 25.051.048.339 (segun safetensors); el nombre indica 35B, discrepancia no explicada |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M tokens con `--max-ctx 1M` en dos tarjetas; pool KV de aproximadamente 900K tokens por tarjeta |
| Tipos de cuantizacion | Expertos enrutados INT6 (escala fp16 por grupo de 128, GPTQ); experto compartido, claves/valores por capa y capas densas en INT8 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors con formato propietario de QEngine (no compatible con llama.cpp, vLLM ni otros motores) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base Qwen/Qwen4-35B-A3B, no un modelo entrenado desde cero. La arquitectura subyacente combina un bloque de mezcla de expertos (MoE) con capas densas que incluyen atencion y proyecciones Gated DeltaNet, ademas de una MTP head (multi-token prediction) que el autor conserva tal como la publica el modelo original, junto con los ficheros que el motor usa para borradores y prompt lookup. Tambien se incluye la torre de vision, que solo se activa con el flag `--vision 1`.

La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en el esquema de cuantizacion mixta: los expertos enrutados, que constituyen la mayor parte de los parametros, se comprimen a INT6 con escalas fp16 por grupo de 128 y redondeo GPTQ, mientras que los componentes mas sensibles a la precision (experto compartido, claves y valores por capa, capas densas) se mantienen en INT8. El autor reporta que este reparto reduce a la mitad el error de cuantizacion respecto a su checkpoint INT4 (KL de 0,041 frente a 0,088) y eleva la concordancia top-1 al 92 % (frente al 88,9 % del INT4). No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en modo narrativo y generacion de codigo, con velocidades de 368 y 563 tok/s respectivamente en configuracion de dos tarjetas.
- Razonamiento de siguiente token de alta fidelidad al modelo BF16 (KL de 0,041, concordancia top-1 del 92 %).
- Decodificacion especulativa mediante MTP head y ficheros de borradores del motor, con soporte opcional de borradores Dflash2 para acelerar.
- Prompt lookup para reutilizacion de contexto en prompts largos.
- Capacidades de vision a traves de la torre de vision incluida, activable con `--vision 1`.
- Procesamiento de contextos muy largos, hasta 1M tokens con `--max-ctx 1M` en dos tarjetas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en local con dos GPU de 24 GB: el checkpoint alcanza 563 tok/s en flujo unico sobre codigo, lo que permite integrarlo en un IDE o en un pipeline de CI/CD para revision y generacion de parches con baja latencia.
- Generacion narrativa y redaccion larga: los 368 tok/s en flujo unico y el pool KV de aproximadamente 900K tokens por tarjeta permiten mantener conversaciones o documentos extensos sin truncar el contexto.
- Analisis de repositorios completos: con `--max-ctx 1M` y un tiempo hasta el primer token de 6,3 s para un prompt de 90K tokens, el modelo puede procesar codebases medianas en una sola pasada.
- Atencion al cliente multi-turno: el contexto largo y el pool KV amplio permiten conservar historiales extensos de conversacion; el rendimiento de 643 tok/s con cuatro conversaciones simultaneas lo hace viable para un servidor pequeno.
- Procesamiento de documentos con imagenes: la torre de vision incluida, activada con `--vision 1`, permite extraer y razonar sobre contenido visual en flujos de digitalizacion.
- Evaluacion de fidelidad de cuantizaciones: al ser el checkpoint de mayor calidad del autor (KL de 0,041), sirve como referencia para comparar el impacto de otras cuantizaciones INT4 o de 4 bits en tareas sensibles.
- Despliegue en estaciones de trabajo con Windows: el instalador de un clic de QEngine permite montar el modelo en dos RTX 3000, 4000 o 5000 sin infraestructura Linux.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL de siguiente token frente a BF16 | 0,041 (checkpoint INT4 de referencia: 0,088) |
| Concordancia top-1 | 92 % (INT4: 88,9 %) |
| NLL de tokens verdaderos en texto de validacion | 0,026 inferior al checkpoint INT4; mejor en 32 de 35 documentos (71,6K tokens) |
| Velocidad flujo unico, narrativo / codigo (2 x RTX 3090) | 368 / 563 tok/s |
| Velocidad con 4 conversaciones | 643 tok/s |
| Tiempo hasta el primer token, prompt de 10K / 90K | 0,76 s / 6,3 s |
| Coste de velocidad frente al checkpoint INT4 | aproximadamente -8 a -10 % con una conversacion; aproximadamente -25 % con cuatro simultaneas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: disenado para dos tarjetas de 24 GB (por ejemplo, 2 x RTX 3090). En una sola tarjeta funciona, pero parte de los expertos se descarga a RAM del host y el rendimiento cae aproximadamente un 40 %; el autor recomienda el checkpoint A-KF para ese caso.
- GPU recomendadas: GeForce RTX 3000, 4000 y 5000 series en configuracion de dos tarjetas; no se mencionan A100 ni H100 en la informacion disponible.
- Cabe en GPU de consumo: si, en dos GPU de 24 GB; en una sola es posible pero con penalizacion de velocidad.
- Opciones de despliegue: exclusivamente QEngine 1.7.3 o superior (Linux con Docker o Windows con instalador de un clic). No es compatible con llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: 368 tok/s narrativo y 563 tok/s en codigo en flujo unico; 643 tok/s con cuatro conversaciones; 0,76 s y 6,3 s hasta el primer token para prompts de 10K y 90K respectivamente.
- Memoria de contexto: pool KV de aproximadamente 900K tokens por tarjeta; el prefill de prompts largos usa tensor parallelism simple porque los expertos de mayor tamano no dejan espacio para la prefiltracion paralela D3 de dos tarjetas.

## Comparativa con modelos similares

| Checkpoint | Expertos | KL vs BF16 | Velocidad vs A | Tarjetas |
|---|---|---:|---|---|
| A-KF | 4 bits, rejilla kf | 0,072 | aproximadamente igual | 1 o 2 |
| A-INT6 (este) | 6 bits | 0,041 | -8 a -10 % (1 conversacion); -25 % (4 simultaneas) | 2 |
| A | INT4 | 0,088 | referencia | 1 o 2 |
| B | INT4, densas INT4 | 0,131 | mas rapido que A | 1 o 2 |

La comparativa con modelos de otros autores o familias no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Formato de pesos propietario: solo carga en QEngine 1.7.3 o superior; las versiones anteriores lo rechazan al cargar y no es compatible con llama.cpp, vLLM ni otros motores.
- Requiere dos GPU de 24 GB para rendimiento optimo; en una sola tarjeta parte de los expertos va a RAM del host y el rendimiento cae aproximadamente un 40 %.
- El prefill de prompts largos no usa la prefiltracion paralela D3 de dos tarjetas, por lo que la latencia en prompts nuevos extensos es mayor que en otras configuraciones del motor.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse en el modelo base Qwen/Qwen4-35B-A3B antes de cualquier despliegue en produccion.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos de los evaluados por el autor.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; al ser una cuantizacion, hereda los del modelo base, no evaluados aqui.
- La discrepancia entre el nombre comercial (35B) y los parametros reales de los safetensors (25,05B) no esta explicada; conviene verificar la configuracion del modelo antes de dimensionar el hardware.
- No se han publicado resultados en benchmarks estandar, por lo que la evaluacion de calidad se limita a metricas de fidelidad frente al BF16 (KL, top-1, NLL).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor QEngine: https://github.com/bpx03/QEngine
- Instalador de Windows: https://github.com/bpx03/QEngine/blob/main/docs/windows.md
- Pagina de detalles del modelo en QEngine: https://github.com/bpx03/QEngine/blob/main/docs/models/qwen4-35b-a3b.md
- Checkpoint A-KF: https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Checkpoint A (INT4): https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT8-QEngine
- Checkpoint B (INT4 denso): https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT4-QEngine
- Borradores Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
