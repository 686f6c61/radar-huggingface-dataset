# Animateus/gemma-3-1b-pt-zh-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-zh-GGUF` es una redistribucion no oficial del checkpoint base `google/gemma-3-1b-pt` de Google, convertido a formato GGUF para su uso con llama.cpp y con el vocabulario recortado especificamente para chino. Lo publica el usuario Animateus y esta pensado para las sugerencias de texto en dispositivo de TypeSeer. No es un modelo nuevo: mantiene las mismas capas y los mismos pesos que el checkpoint original, pero reduce la tabla de embeddings y el tokenizador a 52.882 tokens (frente a los 262.144 del original), lo que rebaja el fichero de 1,01 GB a 0,75 GB.

La relevancia de esta ficha no esta en el modelo en si, sino en el efecto del recorte de vocabulario sobre el rendimiento. El autor publica mediciones comparativas frente a la version GGUF sin recortar: en chino mejora ligeramente (0,23 a 0,24 caracteres ahorrados por posicion, 26,3% a 28,3% de acierto en la primera palabra), mientras que en ingles se degrada de forma apreciable (2,26 a 2,00 caracteres ahorrados, 55,3% a 51,3%). Es, por tanto, un artefacto muy especializado para autocompletado en chino en CPU, no un modelo de proposito general.

El modelo base es un transformer denso de 758.816.128 parametros reales segun los safetensors del checkpoint original, con licencia Gemma y formato GGUF Q6_K ponderado por importancia (imatrix). No hay datos publicados sobre longitud de contexto, idiomas oficiales ni benchmarks estandar en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3, checkpoint base) |
| Parametros totales | 758.816.128 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con importance matrix (unico fichero publicado) |
| Idiomas soportados | chino (optimizado); otros idiomas funcionan con peor rendimiento; lista oficial no disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (llama.cpp); origen safetensors/bf16 |
| Tamano del fichero | 0,75 GB |
| Vocabulario | 52.882 tokens (recortado desde 262.144) |
| SHA-256 | `eeb05889c03c43dabaf9526b189720959d9a26c4e55e08c3f569f26d0f96598b` |
| Version de llama.cpp usada | build b11115 |

## Arquitectura y entrenamiento

El modelo es el checkpoint base `google/gemma-3-1b-pt` sin ajuste por instrucciones. La arquitectura y el entrenamiento son los del modelo original de Google: no se ha reentrenado ni afinado nada, solo se ha modificado el vocabulario. El proceso seguido fue convertir a bf16 con `convert_hf_to_gguf.py` (build b11115), recortar la tabla `token_embd` y el tokenizador, y cuantizar a Q6_K con la misma importance matrix que `Animateus/gemma-3-1b-pt-GGUF`.

El recorte del vocabulario conserva todo token que aparece al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para construir esos tokens, y todos los tokens de control, byte y ASCII imprimible. Se eliminan el resto de filas de `token_embd` y las entradas correspondientes del tokenizador y de las merges. Los identificadores de token se renumeran y los ids de tokens especiales se remapean. El resto de capas y pesos queda intacto. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, porque se trata del checkpoint base de Google y no se detalla en la model card.

## Capacidades

- Generacion de texto por continuacion: es un checkpoint base, por lo que debe usarse con texto plano, no con formato de chat ni instrucciones.
- Autocompletado y sugerencias de texto en dispositivo, que es el caso de uso declarado por el autor (TypeSeer).
- Manejo de chino con vocabulario optimizado: el 100% de las lineas de prueba en chino se tokenizan igual que con el modelo completo.
- Capacidad multilingue residual: el texto en otros idiomas sigue funcionando, pero las palabras ausentes del vocabulario se escriben con tokens mas cortos o bytes y el modelo las predice peor.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio en la informacion disponible.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Autocompletado de texto en chino en aplicaciones de escritorio o moviles: el modelo esta recortado para vocabulario chino y se ejecuta en CPU con 0,3 s de CPU y 243 MB de pico para 120 pulsaciones, lo que encaja en entornos sin GPU.
- Sugerencias de continuacion en teclados y editores: el ahorro de 0,24 caracteres por posicion en chino y el 28,3% de acierto en la primera palabra lo hacen util para prediccion de siguiente palabra en linea.
- Prototipado rapido en llama.cpp: al ser un unico fichero GGUF de 0,75 GB, permite probar el modelo base de Gemma 3 en maquinas modestas sin descargar el checkpoint completo.
- Investigacion sobre recorte de vocabulario: sirve como referencia empirica del coste de reducir el vocabulario en un modelo multilingue, con mediciones publicadas de tokens identicos y caracteres ahorrados.
- Generacion de texto en chino con restricciones de memoria: el pico de 243 MB y el tamano de 0,75 GB permiten desplegarlo en dispositivos con poca RAM.
- Base para experimentos de cuantizacion: al estar en Q6_K con imatrix, es util para comparar el efecto de la cuantizacion frente a la version completa en tareas de continuacion de texto.
- No es adecuado para atencion al cliente, generacion de codigo en produccion ni tareas de instrucciones, porque es un checkpoint base sin ajuste y con vocabulario limitado.

## Benchmarks y rendimiento

El autor publica mediciones propias de continuacion de texto en TypeSeer (longitud media, temperatura 0), comparando con `Animateus/gemma-3-1b-pt-GGUF` completo:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| zh | si | 100,0% | 92,5% | 0,23 → 0,24 | 26,3% → 28,3% |
| en | no | 2,4% | 47,9% | 2,26 → 2,00 | 55,3% → 51,3% |

Rendimiento en 120 pulsaciones: version completa 1,3 s, 0,6 s de CPU, 334 MB de pico; version recortada 1,1 s, 0,3 s de CPU, 243 MB de pico.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el fichero ocupa 0,75 GB y el pico medido en CPU es de 243 MB para 120 pulsaciones.
- GPU recomendadas: no aplica para el caso de uso declarado; puede ejecutarse en cualquier GPU compatible con llama.cpp si se desea.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 1 GB de memoria libre, aunque el diseno es para CPU.
- Opciones de despliegue: llama.cpp (unico soportado de forma nativa por el formato GGUF Q6_K); no se documenta compatibilidad con vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: 1,1 s para 120 pulsaciones, 0,3 s de CPU y 243 MB de pico en la prueba del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-zh-GGUF | 758.816.128 | no disponible | 52.882 | Gemma | GGUF Q6_K |
| Animateus/gemma-3-1b-pt-GGUF | 758.816.128 | no disponible | 262.144 | Gemma | GGUF |
| google/gemma-3-1b-pt | 758.816.128 | no disponible | 262.144 | Gemma | safetensors |

La diferencia frente a las otras dos versiones es exclusivamente el vocabulario y el formato: los pesos son identicos. El recorte mejora el rendimiento en chino y lo degrada en ingles, segun las mediciones del autor.

## Limitaciones y advertencias

- Es un checkpoint base, no ajustado por instrucciones: no debe usarse con formato de chat ni para seguir ordenes.
- El recorte de vocabulario degrada el rendimiento en idiomas distintos del chino; en ingles la primera palabra correcta cae del 55,3% al 51,3%.
- Solo se publica una cuantizacion (Q6_K); no hay versiones Q4, Q5 u otras.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto en la model card.
- Licencia Gemma Terms of Use: el uso comercial esta sujeto a las restricciones de la seccion 3.2 y a la Gemma Prohibited Use Policy.
- No es una release oficial de Google; "Gemma" es marca de Google LLC y el repositorio no esta afiliado ni patrocinado por Google.
- El autor declara 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-zh-GGUF
- Version sin recortar: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido: https://ai.google.dev/gemma/prohibited_use_policy
