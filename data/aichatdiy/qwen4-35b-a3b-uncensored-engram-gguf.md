# aichatdiy/Qwen4-35B-A3B-uncensored-engram-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-engram-GGUF es una cuantizacion GGUF publicada por el usuario aichatdiy sobre su propio modelo base Qwen4-35B-A3B-uncensored, que a su vez deriva de la familia Qwen4. El modelo es una variante "uncensored" (sin los filtros de rechazo habituales del modelo original) de una arquitectura Mixture-of-Experts (MoE) con 35B parametros nominales y aproximadamente 3B parametros activos por token, segun indica el sufijo A3B. El repositorio contiene unicamente pesos en formato GGUF listos para llama.cpp, no el modelo original en safetensors.

La particularidad tecnica de esta ficha es la familia "engram_Q8": el modelo incorpora una tabla de embeddings ngram PLE (probabilistic lookup embedding) de aproximadamente 20.5B parametros por la que pasa cada token de entrada. En las cuantizaciones estandar esta tabla cae a precision de 5 bits (unos 5.5 bpw) porque su layout de 128 columnas no encaja en los superbloques de K-quant. Estas variantes mantienen la tabla a q8_0 completa, lo que equivale a subir la "resolucion de entrada" del modelo sin coste de velocidad en tiempo de ejecucion, ya que la tabla es de solo lectura.

El modelo es relevante para quienes quieran ejecutar un MoE de gran tamano con calidad de representacion de entrada cercana a Q6 sobre un presupuesto de VRAM de Q4/Q5, aprovechando el offload de la tabla a RAM del sistema. La licencia declarada es Apache 2.0 y el repo acumula 14.788 descargas, aunque no tiene likes ni pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con tabla de embeddings ngram PLE |
| Parametros totales | 56.376.690.560 (56,4B, dato de safetensors del modelo base) |
| Parametros activos | aproximadamente 3B (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M (todas con tabla engram en q8_0) |
| Idiomas soportados | no disponible (la model card incluye texto en ingles y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas MoE: el modelo declara 35B parametros nominales y unos 3B activos por token, lo que reduce el coste computacional por token frente a un denso equivalente. El dato real de safetensors del modelo base indica 56,4B parametros totales, discrepancia que probablemente se explica porque la tabla de embeddings ngram PLE (20,5B parametros) se cuenta aparte del cuerpo MoE de 35B. Esa tabla PLE es una estructura de lookup de n-gramas por la que pasa cada token de entrada y que funciona como resolucion de entrada del modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La model card menciona un "draft head" para decodificacion especulativa (parametro `--spec-type draft-mtp --spec-draft-n-max 2`), lo que sugiere soporte de multi-token prediction, pero no se detalla el proceso de entrenamiento. La innovacion destacable de esta publicacion es puramente de cuantizacion: mantener la tabla PLE a q8_0 en lugar de q5_1, con offload a CPU mediante `-ot "ple*=CPU"` sin perdida de calidad ni velocidad.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el repo).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4, no documentadas de forma explicita en la model card.
- Variante "uncensored": reduce los rechazos del modelo original ante peticiones que el modelo base filtraria.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles; la model card esta en ingles y chino, lo que sugiere al menos esos idiomas, sin confirmacion oficial.
- Decodificacion especulativa mediante draft head MTP (mencionada en la model card).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de un MoE grande en una sola GPU de consumo: con Q4_K_M el camino caliente MoE ocupa unos 19,7 GB en VRAM y la tabla engram q8 (21,7 GB) se queda en RAM, de modo que una RTX 4090 de 24 GB puede ejecutar el modelo completo con llama.cpp.
- Investigacion sobre cuantizacion y fidelidad de embeddings: la familia engram_Q8 permite comparar el efecto de q5_1 frente a q8_0 en la tabla PLE manteniendo el resto de pesos identicos, un escenario controlado para estudiar el impacto de la precision de entrada.
- Generacion de contenido sin filtros de rechazo: para tareas creativas, roleplay o redaccion donde los rechazos del modelo alineado resultan un obstaculo, con la advertencia de que la responsabilidad de moderacion recae en el integrador.
- Servicio de chat multi-turno autoalojado: el tag conversational y el formato GGUF permiten montar un endpoint compatible con la API de OpenAI mediante llama-server, con contexto limitado por la VRAM disponible para KV cache (la model card sugiere cuantizar K y V a q8_0 con `-ctk q8_0 -ctv q8_0`).
- Prototipado de pipelines con decodificacion especulativa: el draft head MTP permite probar aceleracion de inferencia (hasta 1,3x segun el autor) en entornos con llama.cpp.
- Fine-tuning o destilacion sobre un modelo sin censura: util como base para experimentos de alineacion alternativa, siempre que se respete la licencia Apache 2.0 y se asuma la ausencia de garantias del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el camino caliente MoE ocupa aproximadamente 19,7 GB con Q4_K_M; la tabla engram q8 (21,7 GB) puede residir en RAM del sistema con `-ot "ple*=CPU"`.
- Tamano de los ficheros: IQ4_XS 41,4 GB, Q4_K_M 43,8 GB, Q5_K_M 47,4 GB.
- GPU recomendadas: RTX 4090 (24 GB) para el camino caliente en Q4_K_M; A100 40/80 GB o H100 para mantener mas capas en VRAM y contexto mas largo.
- Cabe en GPU de consumo: si, en RTX 4090 o similar con 24 GB, siempre que se haga offload de la tabla PLE a RAM.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de offload selectivo `-ot "ple*=CPU"`, KV cache cuantizada `-ctk q8_0 -ctv q8_0` y decodificacion especulativa `--spec-type draft-mtp --spec-draft-n-max 2`. Otros motores (vLLM, TGI, Ollama) no estan documentados para esta variante.
- Latencia y throughput: el autor afirma que q8_0 frente a q5_1 en la tabla no cambia la velocidad; la decodificacion especulativa aporta aproximadamente 1,3x. No hay cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-engram-GGUF (este) | 56,4B (35B MoE + 20,5B PLE) | aprox. 3B | no disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B-uncensored-GGUF (repo principal del mismo autor) | mismos pesos | aprox. 3B | no disponible | Apache 2.0 | GGUF (tabla en q5_1) |
| Qwen4-35B-A3B base (familia Qwen4) | 35B MoE | aprox. 3B | no disponible | no disponible | safetensors y GGUF |

La comparativa se limita a las variantes del mismo autor porque no se dispone de datos de benchmarks ni de especificaciones de contexto que permitan contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Modelo "uncensored": no incorpora los filtros de rechazo del modelo alineado original, por lo que puede generar contenido danino, ofensivo o ilegal si se le solicita. El integrador debe añadir su propia moderacion.
- Riesgo de alucinacion: no documentado, pero inherente a los modelos generativos; la ausencia de benchmarks impide cuantificarlo.
- Discrepancia de parametros: el repo declara 35B en el nombre pero safetensors indica 56,4B totales; conviene verificar el reparto real entre cuerpo MoE y tabla PLE antes de dimensionar el hardware.
- Idiomas no declarados oficialmente: solo se puede inferir ingles y chino por el contenido de la model card.
- Contexto no disponible: sin dato de ventana, no se puede garantizar el comportamiento en conversaciones largas.
- Requiere llama.cpp con soporte de offload selectivo `-ot`; otros motores no estan documentados.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte y el modelo no tiene likes ni pipeline declarado, lo que sugiere poca validacion comunitaria.
- El rendimiento de la decodificacion especulativa (1,3x) es una afirmacion del autor sin mediciones publicas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aichatdiy/Qwen4-35B-A3B-uncensored-engram-GGUF
- Modelo base: https://huggingface.co/aichatdiy/Qwen4-35B-A3B-uncensored
- Repo principal de cuantizaciones GGUF: https://huggingface.co/aichatdiy/Qwen4-35B-A3B-uncensored-GGUF
