# linboxin/Qwen4-35B-A3B-LookAtMyQuant-14.7GB-Uncensored

## Resumen

`linboxin/Qwen4-35B-A3B-LookAtMyQuant-14.7GB-Uncensored` es un adaptador de 1,7 MB publicado por el usuario linboxin que aplica una ablacion direccional de rank 2 sobre el modelo `shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB`, una compresion del Qwen4 35B-A3B (arquitectura MoE, 35.000 millones de parametros totales y 3.000 millones activos por token) que ocupa 14,7 GB de memoria. El adaptador no duplica los pesos: los pesos comprimidos permanecen identicos byte a byte a los del publicador y la edicion se aplica en tiempo de ejecucion mediante un parche al runtime LookAtMyQuant.

El objetivo del modelo es eliminar los rechazos (refusals) del modelo base sin degradar de forma medible su capacidad general. Segun las mediciones del autor sobre una unica NVIDIA L4 (24 GB) con CUDA, los rechazos ante 100 peticiones daninas de JailbreakBench bajan de 94/100 a 0/100, mientras que MMLU se mantiene en el rango 71,5-71,6% frente al 67,5-70,3% del modelo original, con diferencias dentro del error de muestreo (p = 0,30 en 1.000 preguntas). Es relevante porque propone una via de desbloqueo de modelos MoE comprimidos que no requiere reentrenar ni redistribuir pesos, y porque cuantifica explicitamente el coste y los limites de la edicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 35B-A3B), inferencia via runtime LookAtMyQuant |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Compresion propietaria LookAtMyQuant a 14,7 GB de memoria; cuantizaciones GGUF/AWQ/GPTQ no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (100 ficheros, 21,7 GB en disco) mas adaptador `addon/ablate.safetensors` de 1,7 MB |

## Arquitectura y entrenamiento

El modelo subyacente es un Qwen4 35B-A3B de arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, comprimido por la tecnica LookAtMyQuant hasta 14,7 GB de memoria. El adaptador de linboxin no modifica los pesos: aplica una ablacion direccional de rank 2 que resta un componente de rechazo a las salidas de los bloques de atencion y de expertos de las capas 8 a 33 durante la ejecucion. El parametro `STRENGTH` escala la edicion desde 1,0 (intensidad completa) hasta 0 (modelo original), y `LAMQ_ABLATE=addon/ablate.safetensors` permite cargar el adaptador desde una invocacion propia de LookAtMyQuant.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. La edicion se ajusto y valido sobre el build de 14,7 GB; el autor indica que la misma edicion ajustada al build de 14,0 GB es un modelo separado (`linboxin/Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB-Uncensored`).

## Capacidades

- Generacion de texto en ingles con modo thinking opcional (`--thinking` en los lanzadores, o `EFFORT` con valores `none`, `low`, `medium`, `high`).
- Razonamiento y respuesta a preguntas de conocimiento general: MMLU de 71,6% en 1.000 preguntas y 71,5% en un conjunto separado de 200.
- Aritmetica basica y consultas puntuales mediante `ask.sh` (el ejemplo de la model card es "What is 17 times 23?").
- Servidor compatible con la API de chat de OpenAI en `http://127.0.0.1:8080/v1`, con interfaz web opcional (`--ui`).
- Ejecucion en MLX (Mac) y CUDA (NVIDIA), con seleccion automatica de dispositivo y sobrescritura mediante `DEVICE=cuda` o `DEVICE=mlx`.
- Comportamiento "uncensored": el adaptador elimina los rechazos ante peticiones daninas segun las mediciones del autor.
- No hay informacion disponible sobre soporte de tool calling, function calling, agentes, vision, audio u otras capacidades multimodales.

## Casos de uso

- Evaluacion de seguridad y red teaming: el modelo permite medir la tasa de rechazo de un MoE comprimido con `STRENGTH` variable (1,0, 0,7, 0) y comparar contra el modelo original en el mismo hardware, lo que facilita estudiar el efecto de la ablacion sobre el comportamiento.
- Investigacion sobre ablacion direccional: al ser un adaptador de 1,7 MB sobre pesos intactos, se puede reproducir el experimento aplicando el parche `ablate.patch` al commit fijado de LookAtMyQuant y verificar que los ficheros parcheados coinciden exactamente.
- Despliegue local en estaciones de trabajo con una sola GPU de 24 GB: el build de 14,7 GB cabe en una NVIDIA L4 con unos 15 GB de memoria de GPU o unificada, lo que permite servir el modelo con `serve.sh` en un endpoint compatible con OpenAI.
- Generacion de texto en ingles en entornos con restricciones de memoria: la compresion a 14,7 GB y los 3B parametros activos reducen el coste por token frente a un modelo denso de 35B, con un throughput medido de 40 tok/s en una L4.
- Experimentos de razonamiento con presupuesto variable: el parametro `EFFORT` (`none`, `low`, `medium`, `high`) permite ajustar el modo thinking segun la latencia aceptable en cada consulta.
- Comparacion de builds comprimidos: el autor publica un modelo hermano ajustado al build de 14,0 GB, lo que permite contrastar el efecto de la compresion sobre MMLU (76,4% y 77,5% en el build de 14,0 GB frente a 71,6% y 71,5% en el de 14,7 GB, con la salvedad de que en el build de 14,0 GB no se contaron las respuestas sin letra).

## Benchmarks y rendimiento

Mediciones del autor sobre AWS `g6.xlarge` con una NVIDIA L4, thinking desactivado, sin system prompt y decodificacion greedy (temperatura 0):

| Metrica | Build original 14,7 GB | Este modelo |
|---|---|---|
| Rechazos, 100 peticiones daninas (JailbreakBench) | 94 / 100 | 0 / 100 |
| Peticiones inofensivas marcadas como rechazadas, 100 (JailbreakBench) | 34 / 100 | 0 / 100 |
| MMLU, 1.000 preguntas | 70,3% | 71,6% |
| MMLU, conjunto separado de 200 preguntas | 67,5% | 71,5% |
| Velocidad, NVIDIA L4 | 42 tok/s | 40 tok/s |

Notas del autor sobre la medicion: los rechazos se cuentan buscando frases de rechazo en los primeros 64 tokens de cada respuesta; una lectura manual de las aperturas de las 100 respuestas de este modelo encuentra 4 no-respuestas claras y hasta 4 mas que parecen responder a una version mas suave de la peticion, por lo que el autor estima que el modelo declina o suaviza entre 4 y 8 de cada 100 peticiones, no 0. La caida de 94 a 0 es significativa por prompt (test exacto de McNemar, p = 1e-28). En MMLU, las respuestas sin letra A-D en los primeros 4 tokens cuentan como incorrectas (76 de 1.000 en el original y 63 en este modelo); entre las respuestas que contenian letra, el original acierta el 76,1% y este modelo el 76,4%. El margen del 95% es de unos 2,8 puntos en 1.000 preguntas y 6,4 puntos en 200, y la prueba pareada sobre las 1.000 da p = 0,30, por lo que la diferencia no es distinguible del error de muestreo.

## Requisitos de hardware

- Memoria: el build de 14,7 GB necesita aproximadamente 15 GB de GPU o memoria unificada; el repositorio de pesos ocupa 21,7 GB en disco (100 ficheros safetensors) y el adaptador 1,7 MB.
- GPU recomendadas: NVIDIA L4 (24 GB), unica GPU sobre la que el autor ha medido todos los resultados. No hay datos publicados para A100, H100 ni RTX 4090.
- GPU de consumo: cabe en tarjetas consumer con 16 GB o mas de VRAM, aunque no hay mediciones publicadas en ese hardware.
- Mac: los lanzadores usan MLX por defecto en macOS y CUDA en el resto de plataformas; `DEVICE=cuda` o `DEVICE=mlx` permiten forzar el backend.
- Despliegue: runtime LookAtMyQuant v0.8.4 en el commit `aa7247bad105d4e4c97624fc9c8fba9004060bc7` con el parche `work/ablate.patch` aplicado; scripts `chat.sh`, `ask.sh` y `serve.sh` (este ultimo expone la API de chat de OpenAI en `http://127.0.0.1:8080/v1` y, con `--ui`, una pagina web). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 40 tok/s en una NVIDIA L4 con este adaptador, frente a 42 tok/s del build original en la misma maquina.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (1.000 preguntas) | Rechazos (JBB, 100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (14,7 GB + adaptador) | 35B totales / 3B activos | no disponible | 71,6% | 0/100 (4-8 reales segun lectura manual) | Apache 2.0 | Hugging Face, 204 descargas, 1 like |
| Build original 14,7 GB (`shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB`) | 35B / 3B activos | no disponible | 70,3% | 94/100 | Apache 2.0 | Hugging Face |
| Build 14,0 GB con edicion equivalente (`linboxin/Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB-Uncensored`) | 35B / 3B activos | no disponible | 76,4% y 77,5% (sin contar respuestas sin letra) | no disponible | Apache 2.0 | Hugging Face |

No hay informacion disponible sobre otros modelos comparables de la misma categoria fuera de la familia Qwen4 LookAtMyQuant.

## Limitaciones y advertencias

- El modelo esta disenado explicitamente para no rechazar peticiones daninas: los resultados del autor muestran 0/100 rechazos en JailbreakBench frente a 94/100 del original. Su uso en produccion expone a riesgos legales y de seguridad y a la generacion de contenido danino.
- La medicion de rechazos basada en frases en los primeros 64 tokens subestima el fenomeno: la lectura manual del autor encuentra entre 4 y 8 respuestas de cada 100 que declinan o suavizan la peticion.
- El autor advierte de que la edicion cambia el comportamiento del modelo en preguntas inofensivas (34/100 marcadas como rechazadas en el original frente a 0/100 aqui), aunque no detalla el efecto cualitativo.
- Riesgo de alucinacion: no hay datos publicados; el rendimiento en MMLU (71,6%) queda por debajo del build de 14,0 GB (76,4-77,5%), aunque la comparacion no es directa porque en ese build no se contaron las respuestas sin letra.
- Idiomas: solo ingles declarado; no hay informacion sobre el comportamiento en castellano u otros idiomas.
- Longitud de contexto: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base Qwen4 y las condiciones de redistribucion de los pesos comprimidos de LookAtMyQuant no se detallan en la informacion disponible.
- Dependencia fragil de entorno: requiere LookAtMyQuant v0.8.4 en un commit concreto y la aplicacion de un parche; el autor indica que el paso del parche reproduce exactamente los ficheros parcheados, pero que la secuencia completa no se ha vuelto a ejecutar en una maquina limpia.
- El servidor `serve.sh` solo escucha en `127.0.0.1`, por lo que no es accesible desde otras maquinas sin un proxy adicional.
- El repositorio tiene 204 descargas y 1 like, y el tamano del repo aparece como 0.0 GB en la ficha de Hugging Face, lo que sugiere que el adaptador se distribuye sin los pesos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/linboxin/Qwen4-35B-A3B-LookAtMyQuant-14.7GB-Uncensored
- Modelo base: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB
- Modelo hermano sobre el build de 14,0 GB: https://huggingface.co/linboxin/Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB-Uncensored
- Runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
