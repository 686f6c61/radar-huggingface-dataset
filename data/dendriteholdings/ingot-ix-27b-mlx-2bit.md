# dendriteholdings/Ingot-IX-27B-MLX-2bit

## Resumen

Ingot-IX-27B-MLX-2bit es un modelo de lenguaje de 27.359.638.768 parametros (27,36 mil millones) publicado por dendriteholdings como espejo publico de una submission ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que mas se le aproxima. El modelo es un fine-tune del checkpoint prism-ml/Ternary-Bonsai-2-27B-mlx-2bit, que a su vez deriva de Qwen3.8-27B segun la model card, y conserva los mismos codigos ternarios reajustando las escalas por bloque y los pesos de normalizacion para acercarse al profesor.

La relevancia del modelo no esta en una arquitectura nueva sino en el proceso: es un experimento de cuantizacion competitiva a 2 bits (2,25 bits por peso, con codigos ternarios y escala y sesgo fp16 cada 128 pesos) empaquetado en formato MLX affine 2-bit para Apple Silicon. El repo ocupa 8,60 GB y el unico peso disponible es un `model.safetensors` que decodifica exactamente los mismos valores que el kernel gguf equivalente, de modo que la perdida de calidad respecto al profesor se mide con KL y distancia de estados ocultos, no con benchmarks convencionales.

El modelo esta pensado para inferencia local en hardware Apple Silicon con la herramienta MTPLX, que es la unica que carga el layout `prism_hadamard_qwen35`. Incluye una torre de vision heredada de Prism, aunque la model card no detalla su uso. La licencia no esta declarada en la informacion disponible, lo que es un caveat importante para cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (herencia Qwen3.8-27B segun la model card), pesos ternarios con escalas por bloque; layout `prism_hadamard_qwen35` |
| Parametros totales | 27.359.638.768 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit ternario (2,25 bits por peso: codigos de 2 bits, escala fp16 y sesgo -d por cada 128 pesos); empaquetado MLX affine 2-bit |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), 8,60 GB en un unico `model.safetensors` |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27,36 mil millones de parametros cuyos pesos se almacenan en codigos ternarios de 2 bits agrupados en bloques de 128 pesos, cada uno con su escala fp16 y su sesgo igual a menos la escala. Esta representacion se corresponde con la del checkpoint base Ternary-Bonsai-2-27B de Prism ML, del que se heredan tambien la torre de vision, la configuracion, el tokenizer y los vectores de signo de Hadamard. El fine-tune del minero no cambia los codigos ternarios: reajusta las escalas por bloque y los pesos de normalizacion para reducir la divergencia respecto al profesor Qwen3.8-27B en BF16.

El entrenamiento no se describe en terminos de tokens, composicion de dataset ni fases de RLHF o DPO; la model card solo documenta el proceso de seleccion del subnet Ingot y las metricas de fidelidad al profesor. La metrica principal es la divergencia KL entre las distribuciones del siguiente token del profesor y del modelo, junto con la distancia relativa de estados ocultos promediada cada 8 capas. El modelo ganador obtiene KL 0,10294 y distancia 0,3201, frente a 0,10452 y 0,3264 del rey al que desplazo en la misma evaluacion. No se menciona decodificacion especulativa nativa en el repo; el drafter DFlash 2 se distribuye aparte.

## Capacidades

- Generacion de texto y conversacion multi-turno en el pipeline `text-generation`.
- Razonamiento y codigo: la model card menciona que las respuestas de codigo alcanzan mayor velocidad de decodificacion con el drafter especulativo, lo que sugiere uso en tareas de programacion.
- Torre de vision heredada de Prism ML (la model card no detalla tareas ni resoluciones soportadas).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible; no se mencionan etiquetas think en la model card.
- Servido como API compatible con OpenAI mediante MTPLX.

## Casos de uso

- Inferencia local en Mac con memoria unificada grande: el modelo ocupa 8,60 GB y decodifica a 55,3 tok/s en un Mac Studio M3 Ultra con GPU de 80 nucleos y 512 GB, lo que permite ejecutarlo en estaciones de trabajo Apple Silicon sin GPU dedicada.
- Prototipado de asistentes conversacionales en local: al servirse con `mtplx serve` como API compatible con OpenAI, se puede conectar a clientes existentes y validar flujos de chat sin coste de API.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia para comparar la fidelidad al profesor (KL 0,10294) frente a otras copias cuantizadas del mismo modelo base dentro del subnet Ingot.
- Generacion de codigo asistida en local: con el drafter DFlash 2 las respuestas de codigo alcanzan unos 90 tok/s en el M3 Ultra, adecuado para autocompletado interactivo en el editor.
- Investigacion sobre decodificacion especulativa: el par modelo mas drafter DFlash 2 permite medir la ganancia de 59 a unos 73 tok/s en decodificacion greedy de un solo stream.
- Despliegue en hardware Blackwell para alto throughput: el gemelo gguf de estos pesos decodifica a 137 tok/s en una RTX PRO 6000 con el fork de llama.cpp de Dendrite, util para servir a varios usuarios.
- Reproduccion de experimentos de Bittensor: el modelo documenta hotkey, uid y submission, lo que facilita auditar el proceso de seleccion del subnet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas de fidelidad al profesor y velocidad de decodificacion.

| Metrica | Este modelo | Rey anterior |
|---|---|---|
| KL(profesor ‖ modelo) | 0,10294 | 0,10452 |
| Distancia de estados ocultos | 0,3201 | 0,3264 |

| Motor | Modo | Decodificacion (tok/s) |
|---|---|---|
| MTPLX 2.12 (mlx 0.32) servidor, M3 Ultra | plain | 55,3 |
| mlx-lm 0.31 con kernels ternarios de MTPLX, en proceso | plain | 59,9 |
| llama.cpp fork de Dendrite, M3 Ultra (gemelo gguf) | plain | 56,4 |
| llama.cpp fork de Dendrite, RTX PRO 6000 (gemelo gguf) | plain | 137 |
| MTPLX con drafter DFlash 2, M3 Ultra | especulativa greedy | ~73 (hasta ~90 en codigo) |

## Requisitos de hardware

- VRAM o memoria unificada: 8,60 GB de pesos en 2,25 bits; con overhead de runtime conviene reservar al menos 12-16 GB.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (el dato de referencia es un Mac Studio M3 Ultra con GPU de 80 nucleos y 512 GB); para el gemelo gguf, RTX PRO 6000 alcanza 137 tok/s.
- Cabe en GPU de consumo: si, en Mac con al menos 16 GB de memoria unificada; en GPU NVIDIA de consumo no hay dato publicado para este empaquetado MLX.
- Opciones de despliegue: MTPLX (`pip install mtplx`, `mtplx serve`), mlx-lm 0.31 con los kernels ternarios de MTPLX en proceso, y el fork de llama.cpp de Dendrite para el gemelo gguf.
- Latencia y throughput: 55,3 tok/s en servidor MTPLX y 59,9 tok/s en proceso sobre M3 Ultra; con DFlash 2, unos 73 tok/s en greedy y hasta unos 90 en codigo.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Ingot-IX-27B-MLX-2bit | 27,36 B | 2,25 bits ternario | no disponible | no disponible | safetensors MLX |
| Ingot-IX-27B-Q2 (gemelo gguf) | 27,36 B | 2 bits ternario | no disponible | no disponible | gguf |
| prism-ml/Ternary-Bonsai-2-27B-mlx-2bit (base) | 27,36 B | 2 bits ternario | no disponible | no disponible | safetensors MLX |
| Qwen3.8-27B (profesor, BF16) | ~27 B | 16 bits | no disponible | no disponible | no disponible |

La comparativa se limita a la familia del propio modelo porque la informacion disponible no incluye alternativas externas con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor antes de desplegarlo en produccion.
- Idiomas soportados no documentados: no hay garantia de calidad fuera del idioma o idiomas del entrenamiento original.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificacion empirica.
- Cuantizacion agresiva a 2 bits: la divergencia respecto al profesor (KL 0,10294) implica degradacion medible en la distribucion de siguiente token, con mayor riesgo de alucinacion y de errores en tareas de precision.
- Dependencia de herramienta: mlx-lm no carga el layout `prism_hadamard_qwen35`; es necesario MTPLX o el fork de llama.cpp de Dendrite, lo que limita la portabilidad.
- Sin cabeza MTP en este repo: la decodificacion es de un token por paso salvo que se anada el drafter DFlash 2 por separado.
- Procedencia competitiva: el modelo es el resultado de un proceso de mineria en Bittensor; no se documentan sesgos, filtrado de datos ni evaluaciones de seguridad.
- Torre de vision heredada sin documentacion de uso ni de resoluciones soportadas.
- El modelo base es un fine-tune de otro fine-tune; los datos de entrenamiento intermedios no estan disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-IX-27B-MLX-2bit
- Gemelo gguf: https://huggingface.co/dendriteholdings/Ingot-IX-27B-Q2
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-mlx-2bit
- Modelo base gguf: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Drafter especulativo DFlash 2: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2-MLX
- MTPLX: https://github.com/youssofal/mtplx
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
