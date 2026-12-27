# Alex-CT/Qwen3.6-35B-A3B-Pascal-GGUF

## Resumen
Alex-CT/Qwen3.6-35B-A3B-Pascal-GGUF es una cuantizacion en formato GGUF del modelo multimodal Qwen/Qwen3.6-35B-A3B, desarrollada por el usuario Alex-CT y orientada especificamente a tarjetas NVIDIA de arquitectura Pascal (Quadro P-series, GTX 10-series y Tesla P-series). El modelo base es un Mixture-of-Experts (MoE) de 35.639.469.184 parametros totales con 3B activos, disenado para tareas de imagen-texto a texto y conversacion.

La cuantizacion emplea IQ4_XS con GPTQ para los pesos de expertos (el 93 % del total), Q8_0 para tensores densos, router y embeddings, y Q5_K para la cabeza de salida. Incluye la cabeza de borrador (draft head) dentro del propio archivo del modelo, lo que habilita decodificacion especulativa tipo MTP, y un proyector aparte para el procesamiento de imagenes.

Su relevancia ahora radica en que permite ejecutar un modelo MoE de 35B con capacidades de vision sobre hardware Pascal antiguo que no dispone de unidades de precision reducida modernas, usando la unidad de enteros de 8 bits (DP4A). Requiere el fork llama.cpp-pascal, no siendo compatible ni probado con llama.cpp original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) |
| Parametros totales | 35.639.469.184 |
| Parametros activos | 3B |
| Longitud de contexto | No disponible en la informacion proporcionada (el autor usa contexto 8192 en sus pruebas de KLD) |
| Tipos de cuantizacion | IQ4_XS (expertos, GPTQ), Q8_0 (densos, router, embeddings y proyector), Q5_K (cabeza de salida) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE con 35B de parametros totales y 3B activos, especializado en el pipeline image-text-to-text. La cuantizacion de Alex-CT preserva la cabeza de borrador (draft head) dentro del archivo principal, lo que permite decodificacion especulativa mediante el mecanismo MTP (multi-token prediction) con la opcion `--spec-type draft-mtp` de llama.cpp-pascal. El proyector multimodal se distribuye como archivo GGUF independiente en cuantizacion Q8_0 (mmproj).

Los pesos fueron cuantizados con una matriz de importancia (importance matrix / imatrix) proporcionada por Unsloth, y los expertos MoE se cuantizaron con GPTQ. No se dispone en la informacion proporcionada de datos sobre volumen de tokens de entrenamiento del modelo base, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades
- Generacion de texto y conversacion multi-turno.
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text), mediante el proyector mmproj.
- Razonamiento y respuesta a traves de etiquetas think (modo de pensamiento del modelo base Qwen3.6).
- Uso en modo servidor conversacional compatible con endpoints (`endpoints_compatible`).
- Decodificacion especulativa con cabeza de borrador MTP integrada para acelerar la generacion.
- Splitting de capas entre dos GPU (`-sm tensor`) para reparto de carga.
- Batch paralelo de peticiones mediante `-np 4` segun la configuracion de ejemplo del autor.
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.

## Casos de uso
- Inferencia multimodal sobre hardware Pascal: el modelo permite ejecutar un MoE de 35B con vision en tarjetas GTX 10-series, Quadro P-series o Tesla P-series, que de otro modo quedarian excluidas de modelos modernos de gran tamano. Requiere el fork llama.cpp-pascal.
- Servicio de chat local con imagenes: usando el proyector mmproj-Q8_0 y llama-server, se pueden procesar conversaciones que combinen texto e imagenes en un entorno local sin depender de APIs externas.
- Asistente conversacional con ventana moderada: segun las pruebas del autor con prompts de ~7.650 tokens, el modelo gestiona contextos de 8.192 tokens con velocidad de lectura de ~2.400-2.840 tokens/s y escritura de ~134-139 tokens/s, adecuado para chat interactivo.
- Despliegue en dos GPU de 16 GB: con `-sm tensor` el modelo IQ4_XS (20,1 GB) se reparte entre dos tarjetas de 16 GB como Quadro P5000 o P6000, habilitando servidores de chat privados en entornos con hardware legacy.
- Aceleracion mediante decodificacion especulativa: la cabeza de borrador integrada permite reducir latencia de generacion en tareas de escritura larga (resumen, redaccion, generacion de codigo) con `--spec-type draft-mtp`.
- Evaluacion comparativa de cuantizaciones: el autor proporciona metricas de KLD frente a BF16, util para investigadores que quieran medir la perdida de calidad en distintas tareas (chat real, codigo, Wikipedia).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica, en cambio, mediciones de divergencia KL (KLD) frente al modelo original en BF16 y velocidades de inferencia:

| Texto | Tokens | Media archivo antiguo | Media este archivo | Cambio | Mediana este archivo | Misma primera eleccion |
|---|---|---|---|---|---|---|
| Chats reales | 20475 | 0.0142 | 0.0125 | -12 % | 0.0029 | 95.9 % |
| Codigo | 24570 | 0.0808 | 0.0665 | -18 % | 0.0013 | 95.9 % |
| Wikipedia | 8190 | 0.0159 | 0.0152 | -4 % | 0.0063 | 94.6 % |

Velocidades de inferencia (prompt ~7.650 tokens, 400 tokens generados, mediana de tres ejecuciones):

| Tarjetas | Lectura | Escritura |
|---|---|---|
| 2 x Quadro P6000 (24 GB, overclock) | 2.843 tokens/s | 138,5 tokens/s |
| 2 x Quadro P5000 (16 GB, overclock) | 2.390 tokens/s | 133,6 tokens/s |

## Requisitos de hardware
- Archivo principal IQ4_XS: 20,1 GB. Proyector mmproj-Q8_0: 0,5 GB. Tamano total del repositorio: 41,3 GB.
- El autor indica que el modelo cabe en dos tarjetas de 16 GB. Para una sola tarjeta se requiere omitir `-sm tensor`.
- GPU objetivo: NVIDIA Pascal (Quadro P-series, GTX 10-series, Tesla P-series). Probado en 2 x Quadro P6000 (24 GB) y 2 x Quadro P5000 (16 GB), ambas con overclock.
- No cabe en consumer GPU modernas sin verificar cuantizaciones adicionales; la informacion disponible solo reporta las pruebas mencionadas.
- Opciones de despliegue: llama-server del fork llama.cpp-pascal, con `-ngl 99 -sm tensor --fit on -c 0 -np 4 --spec-type draft-mtp`. No compatible ni probado con llama.cpp original. vLLM, Ollama y TGI no se mencionan como opciones disponibles.
- Latencia y throughput: ver tabla de rendimiento (lectura ~2.390-2.843 tokens/s; escritura ~133,6-138,5 tokens/s).

## Comparativa con modelos similares
No se han proporcionado datos suficientes sobre modelos equivalentes en cuantizacion especifica para Pascal como para establecer comparaciones numericas fiables. La informacion disponible solo compara este archivo con su propio predecesor (pas8r8, del 8 de diciembre) en KLD, donde el archivo actual mejora entre un 4 % y un 18 % segun el tipo de texto. El resto de comparaciones con modelos similares queda como "no disponible".

## Limitaciones y advertencias
- Requiere exclusivamente el fork llama.cpp-pascal; no funciona ni ha sido probado con llama.cpp original.
- Pensado y validado solo para tarjetas NVIDIA Pascal; su uso en otras arquitecturas no esta soportado ni validado.
- Riesgo de alucinacion: no hay evaluaciones de fidelidad factual reportadas; la cuantizacion IQ4_XS introduce divergencia respecto al BF16 (KLD 0.0665 en codigo, 0.0125 en chat).
- La cuantizacion reduce calidad frente al modelo original; el peor caso de KLD se da en codigo (0.0665 de media), lo que puede afectar tareas sensibles a precision.
- Idiomas soportados no especificados; la informacion no detalla cobertura linguistica.
- Longitud de contexto no confirmada formalmente; las pruebas del autor usan contexto 8192 con cache K y V en IQ4_NL.
- Licencia Apache-2.0 heredada del modelo base Qwen/Qwen3.6-35B-A3B, lo que permite uso comercial, aunque se recomienda revisar las condiciones del modelo base.
- Sesgos no evaluados en la informacion disponible.
- El rendimiento de escritura depende del texto y de la decodificacion especulativa con draft head; sin esta opcion, la velocidad puede ser menor.

## Enlaces
- Hugging Face: https://huggingface.co/Alex-CT/Qwen3.6-35B-A3B-Pascal-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Fork llama.cpp-pascal: https://github.com/AlexSkellington/llama.cpp-pascal
