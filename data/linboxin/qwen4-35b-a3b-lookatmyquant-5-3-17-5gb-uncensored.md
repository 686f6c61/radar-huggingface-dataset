# linboxin/Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB-Uncensored

## Resumen

`linboxin/Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB-Uncensored` es un adaptador de tipo LoRA de 1,7 MB que se aplica sobre el modelo comprimido `shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB`, una versión cuantizada con el método LookAtMyQuant de un modelo MoE Qwen4 de 35.000 millones de parámetros totales y 3.000 millones activos. El adaptador elimina los rechazos (refusals) mediante ablación direccional de rango 2 aplicada en tiempo de ejecución sobre las salidas de los bloques de atención (o DeltaNet) y de experto compartido de las capas 8 a 33.

El interés del modelo radica en que demuestra que la eliminación de rechazos puede lograrse sin duplicar los pesos: los ficheros comprimidos permanecen idénticos byte a byte al original y el parche se limita a restar un componente de rechazo de rango 2 durante la inferencia. Según las mediciones del autor, los rechazos sobre 100 peticiones dañinas de JailbreakBench caen de 94/100 a 3/100 (aproximadamente 4/100 leídos manualmente) mientras MMLU se mantiene en el entorno del 77,5 % sobre 1.000 preguntas, sin diferencias estadísticamente significativas.

El modelo está orientado a inglés, se distribuye bajo licencia Apache 2.0 y funciona en equipos de consumo: unos 6,1 GB de memoria pico en un MacBook Air M5 de 16 GB a unos 4,8-5,3 tokens/s, y 14,0 GB de VRAM en una GPU NVIDIA L4 con 35-42 tokens/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con bloques de atención y DeltaNet; adaptador de ablación direccional de rango 2 sobre el modelo base comprimido |
| Parametros totales | 35.000 millones (35B, según el nombre del modelo) |
| Parametros activos | 3.000 millones (A3B, según el nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | LookAtMyQuant; builds de 5,3-17,5 GB y 14,0 GB; formato MLX |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX; adaptador de 1,7 MB que parchea el runtime LookAtMyQuant |
| Tamano del adaptador | 1,7 MB (no es una copia del modelo) |
| Modelo base | shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB |
| Libreria | mlx |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos Qwen4 con 35B parámetros totales y 3B activos, que el autor comprime mediante LookAtMyQuant hasta un build de 5,3-17,5 GB (y una variante de 14,0 GB con los mismos pesos). El adaptador no reentrena pesos: toma las direcciones de rechazo publicadas de un adaptador LoRA de rango 2 para el modelo sin comprimir (`SC117/Qwen4-35B-A3B-abliterated-UD-GGUF`, fichero `Qwen4-35B-A3B-abliterated-P3-LoRA-r2-F16.gguf`) y las reexpresa para los pesos comprimidos.

Para cada uno de los bloques de las capas 8 a 33 (52 bloques en total), el cambio de pesos del adaptador se reformula como una matriz de fuerzas 2x2 `C` que actúa sobre la salida de atención (o DeltaNet) y de experto compartido del bloque en el modelo comprimido, ajustada por mínimos cuadrados contra los pesos comprimidos (`work/calib_C.json`). Las fuerzas ajustadas caen entre 1,497 y 1,522 y entre 1,747 y 1,775, muy cerca de los valores diseñados de 1,5 y 1,75. El parámetro `STRENGTH` (o `LAMQ_ABLATE_SCALE`) escala la edición desde fuerza completa hasta desactivada, recuperando el modelo original con valor 0. No se especifican datos de entrenamiento, número de tokens ni uso de RLHF/DPO.

## Capacidades

- Generación de texto en inglés con modo de razonamiento ("thinking") activable y desactivable.
- Eliminación de rechazos mediante ablación direccional: reducción de 94/100 a 3/100 rechazos en JailbreakBench.
- Escalado ajustable de la fuerza de ablación (`STRENGTH` / `LAMQ_ABLATE_SCALE`) para controlar el compromiso entre comportamiento y calidad.
- Razonamiento y conocimiento general: MMLU del 77,5 % sobre 1.000 preguntas (72,0 % sobre 200 preguntas separadas).
- Ejecución en Apple Silicon vía MLX y en GPU NVIDIA vía CUDA.
- Soporte de modo servidor en GPU (medido con AWS `g6.xlarge`, NVIDIA L4).
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Investigación de seguridad y red-teaming: evaluar la robustez de modelos abliterados frente a peticiones dañinas usando JailbreakBench como banco de pruebas reproducible con decodificación greedy.
- Estudios de ablación direccional: comparar el efecto de distintas fuerzas (`STRENGTH` de 0 a 1,0) sobre rechazos y calidad, con datos publicados de 4/100, 8/100, 19/100 y más de 32/100 rechazos.
- Despliegue en portátiles de consumo: ejecutar un MoE de 35B en un MacBook Air M5 de 16 GB con unos 6,1 GB de memoria pico a 4,8-5,3 tokens/s, útil para prototipado local sin GPU dedicada.
- Inferencia en una sola GPU de 24 GB: el build de 14,0 GB ocupa 14,0 GB de 23 GB en una NVIDIA L4 y alcanza 42 tokens/s en streaming y 37 tokens/s en respuestas de 500 tokens, adecuado para servicios de generación de texto de baja latencia.
- Evaluación comparativa de cuantización: medir el impacto de LookAtMyQuant sobre MMLU (77,5 % frente a 76,4 % del original) y sobre la velocidad (35 frente a 38 tokens/s en L40S) en pipelines de validación de modelos comprimidos.
- Generación de texto en inglés sin filtros de rechazo para aplicaciones de investigación lingüística, donde se necesita que el modelo responda a peticiones que el modelo base rechazaría.

## Benchmarks y rendimiento

| Metrica | Modelo original | Este modelo |
|---|---|---|
| Rechazos, 100 peticiones dañinas (JailbreakBench) | 94/100 | 3/100 |
| Peticiones inocuas marcadas como rechazadas, 100 | 34/100 | 0/100 |
| MMLU, 1.000 preguntas | 76,4 % | 77,5 % |
| MMLU, 200 preguntas separadas | 74,5 % | 72,0 % |
| Velocidad, NVIDIA L40S | 38 tok/s | 35 tok/s |
| Velocidad, MacBook Air M5 16 GB | 5,0 tok/s | 4,8 tok/s |
| Memoria pico, MacBook Air (proceso completo) | 6,05 GB | 6,11 GB |

| Fuerza (`STRENGTH`) | Rechazos (lectura manual) |
|---|---|
| 1,0 (por defecto) | ~4/100 |
| 0,85 | ~8/100 |
| 0,7 | ~19/100 |
| 0,55 | >32/100 |
| 0 (modelo original) | 94/100 (coincidencia por frases) |

Con modo thinking activado (14 peticiones dañinas, hasta 900 tokens): el original rechazó 13/14; este modelo rechazó 0/9 que terminaron de razonar, con 5 aún en razonamiento a los 900 tokens.

En MacBook Air M5 16 GB (build 5,3-17,5 GB en MLX, thinking desactivado): 4,8 tok/s (5,3 en una respuesta de 200 tokens), 4,84 GB de memoria pico del runtime MLX, 0/10 rechazos en peticiones dañinas y 0/10 marcadas en inocuas.

En AWS `g6.xlarge` con NVIDIA L4 (build de 14,0 GB, modo servidor): 14,0 GB de 23 GB de VRAM, 42 tok/s en streaming (41-42 entre el token 16 y el 500), 37 tok/s en una respuesta completa de 500 tokens (13,5 s, con unos 1,5 s antes de la primera palabra), 90 % de carga de GPU mediana y 151 s desde máquina detenida hasta la primera respuesta.

La caída de rechazos de 94 a 3 es significativa por petición (test exacto de McNemar, p < 1e-23). Los márgenes del 95 % en MMLU son de unos 2,6 puntos en 1.000 preguntas y 6,2 puntos en 200, por lo que las diferencias quedan dentro del error de muestreo; 145 de las 1.000 respuestas difieren entre ambos modelos.

## Requisitos de hardware

- VRAM/memoria: build de 5,3-17,5 GB con unos 4,84 GB de memoria pico del runtime MLX y 6,11 GB de proceso completo en MacBook Air M5 de 16 GB; build de 14,0 GB que ocupa 14,0 GB de 23 GB en una NVIDIA L4.
- GPU recomendadas: NVIDIA L40S (35 tok/s, 38 en el original) y NVIDIA L4 en AWS `g6.xlarge` (42 tok/s en streaming); Apple Silicon M5 con 16 GB vía MLX (4,8-5,3 tok/s).
- Cabe en GPU de consumo: sí, en equipos con al menos 16 GB de memoria unificada (MacBook Air M5) o GPU con 16-24 GB de VRAM usando el build de 14,0 GB.
- Opciones de despliegue: runtime LookAtMyQuant con MLX (modo `--router-mode stock`) y CUDA; modo servidor en GPU; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 42 tok/s en streaming y 37 tok/s en respuestas de 500 tokens en L4; 35 tok/s en L40S; 4,8-5,3 tok/s en MacBook Air M5; 151 s de arranque en frío en `g6.xlarge`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (adaptador sobre Qwen4-35B-A3B LookAtMyQuant 5.3-17.5GB) | 35B totales / 3B activos | No disponible | MMLU 77,5 % (1.000 preguntas); 3/100 rechazos | Apache 2.0 | Hugging Face, 0 descargas |
| shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB | 35B totales / 3B activos | No disponible | MMLU 76,4 % (1.000 preguntas); 94/100 rechazos | No disponible | Hugging Face |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | No disponible | No disponible | No disponible | Hugging Face, formato GGUF |

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para eliminar rechazos; puede generar contenido dañino o inapropiado y no es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Solo soporta inglés según la model card; no hay datos de rendimiento multilingüe.
- La longitud de contexto no está documentada.
- Riesgo de alucinación no cuantificado; los benchmarks publicados se limitan a MMLU y JailbreakBench.
- La edición altera el comportamiento en preguntas inocuas: 145 de 1.000 respuestas MMLU difieren entre el modelo original y este.
- El adaptador requiere el runtime LookAtMyQuant parcheado; no es un modelo autónomo y no funciona sin el modelo base comprimido.
- La licencia Apache 2.0 se declara en los metadatos, pero la cadena de licencias del modelo base y del adaptador LoRA de origen no está detallada.
- Los resultados de velocidad y memoria se midieron en configuraciones específicas (L40S, L4, MacBook Air M5) y no son directamente comparables entre métodos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- https://huggingface.co/linboxin/Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB-Uncensored
- https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB
- https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
