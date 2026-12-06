# ECS/Qwen4-35B-A3B-Multilingual-Enhanced

## Resumen

Qwen4-35B-A3B-Multilingual-Enhanced es un ajuste fino del modelo Qwen/Qwen4-35B-A3B publicado por el usuario ECS en Hugging Face. No se trata de un lanzamiento oficial de Qwen: es una modificacion de pesos con licencia Apache-2.0 que busca resolver un problema concreto de deriva linguistica, es decir, que el modelo base tiende a cambiar a chino simplificado o a ingles cuando se le pide responder en japones u otros idiomas. La intervencion no emplea entrenamiento por gradientes, SFT ni RL, sino ediciones en forma cerrada sobre los pesos originales.

El modelo conserva la arquitectura del base: un transformer con mezcla de expertos (MoE) de 35B parametros con aproximadamente 3B activos por token, e incorpora capas de atencion lineal del tipo Gated DeltaNet. Segun los safetensors del repositorio, el total de parametros asciende a 56.376.690.560, un dato que conviene contrastar con la denominacion comercial del modelo. El repositorio distribuye seis variantes en BF16, NVFP4 y GGUF, e incluye una version "Looped" que repite las capas 24 a 27 en el pase forward.

La relevancia de esta ficha radica en que documenta una tecnica de edicion de modelos orientada a un fallo muy comun en modelos multilingues: la confusion de idioma en conversaciones largas. El autor reporta que las ediciones afectan a 46.203.264 parametros, un 0,132% del total, y que estan disenadas para no degradar las capacidades de codigo, CLI o medicas del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal Gated DeltaNet; variante Looped con repeticion de capas 24-27 |
| Parametros totales | 56.376.690.560 (segun safetensors); el autor lo denomina 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (segun denominacion A3B) |
| Longitud de contexto | No disponible (el ejemplo de llama.cpp usa `-c 32768`) |
| Tipos de cuantizacion | BF16, NVFP4 (FP4 E2M1, bloque 16, escalas FP8 E4M3), GGUF Q4_K_M |
| Idiomas soportados | ja, en, zh, ko, ar, de, es, fr, hi, id, ru, th, vi |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 y NVFP4), GGUF Q4_K_M con `mmproj-BF16.gguf` |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE con atencion lineal Gated DeltaNet y torre de vision, dado que la pipeline es image-text-to-text. No hubo entrenamiento: todas las modificaciones son ediciones cerradas sobre los pesos del modelo base, que afectan a 46.203.264 parametros (0,132% del total). Las tecnicas aplicadas son tres. Primero, proyecciones de rango 1 con signo sobre `lm_head` que reducen la probabilidad de tokens exclusivos del chino simplificado y de tokens ingleses fuera de lugar, ortogonalizadas contra texto chino legitimo, texto ingles de codigo, CLI y medicina, y kanji japoneses que comparten caracteres con el chino. Segundo, una calibracion de `A_log` en las capas de atencion lineal que ajusta los parametros de decaimiento para mantener el idioma de la conversacion en chats largos, sin tocar el enrutado del MoE. Tercero, un vector de fluidez extraido de pares contrastivos del dataset Aya en 12 idiomas, ortogonalizado contra las direcciones de codigo, CLI y medicina, y anadido en la salida de los expertos compartidos de las capas 20, 24, 28, 32 y 36.

La variante Looped no modifica ningun tensor (los shards de safetensors son identicos byte a byte) y solo cambia el pase forward: las capas 24 a 27 se ejecutan una segunda vez y se mezclan con `h_next = h_prev + 0,20 · (h_loop − h_prev)` preservando la norma RMS. En la version GGUF, el bucle se despliega en un modelo plano de 44 capas duplicando las capas 24 a 27 y plegando la mezcla en los pesos, lo que permite ejecutarlo en llama.cpp y LM Studio estandar. La cuantizacion NVFP4 deja en BF16 el `lm_head`, los embeddings, `A_log`, los routers, la torre de vision y la tabla de embeddings de n-gramas.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con los ajustes de muestreo recomendados por Qwen (temperatura 1,0, top_p 0,95, top_k 20).
- Comprension de imagenes y texto combinados (pipeline image-text-to-text), con torre de vision incluida en todas las variantes.
- Generacion de codigo y uso en entornos de linea de comandos, protegido explicitamente durante la edicion de pesos.
- Capacidades medicas preservadas por el diseno de las ortogonalizaciones.
- Soporte multilingue en 13 idiomas: japones, ingles, chino, coreano, arabe, aleman, espanol, frances, hindi, indonesio, ruso, tailandes y vietnamita.
- Mitigacion de la confusion de idioma en conversaciones largas gracias a la calibracion de `A_log`.
- Soporte de tool calling y function calling heredado del modelo base.
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base.

## Casos de uso

- Atencion al cliente en japones: el modelo mantiene el idioma de respuesta a lo largo de conversaciones multi-turno, evitando que derive a chino simplificado o ingles, que es precisamente el fallo que corrige esta version.
- Asistentes multilingues en produccion para 13 idiomas: util cuando se necesita un unico modelo que atienda a usuarios en arabe, hindi, tailandes o vietnamita sin cambiar de checkpoint por idioma.
- Generacion de codigo en pipelines de CI/CD: las direcciones de edicion se ortogonalizaron contra texto de codigo y CLI, por lo que el modelo conserva la capacidad de generar codigo y comandos mientras responde en el idioma del usuario.
- Documentacion tecnica y medica multilingue: la proteccion explicita de las direcciones medicas permite redactar informes o resumenes clinicos en varios idiomas sin degradar el vocabulario especializado.
- Procesamiento de imagenes con descripcion en idioma local: la torre de vision y el `mmproj` en BF16 permiten tareas de image-text-to-text con salida en el idioma del usuario.
- Despliegue en estaciones de trabajo con llama.cpp o LM Studio: la variante GGUF Q4_K_M de 37 GB permite ejecutar el modelo en hardware de consumo con VRAM y RAM combinadas.
- Investigacion sobre edicion de modelos: las seis variantes y la documentacion de las tecnicas (rank-1 en `lm_head`, calibracion de `A_log`, vector de fluidez de Aya) sirven como referencia reproducible para estudiar mitigacion de confusion de idioma sin reentrenar.

## Benchmarks y rendimiento

El autor indica que los benchmarks son mediciones propias a pequena escala y remite a la seccion Limitations de la model card. La informacion disponible no incluye la tabla de resultados completa, por lo que no se pueden presentar cifras concretas.

No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- BF16: 113,7 GB de pesos; requiere multiples GPU de 80 GB (A100, H100) o descarga en CPU con `device_map="auto"`.
- NVFP4: 63,6 GB; cabe en una H100 de 80 GB o en dos GPU de 48 GB.
- GGUF Q4_K_M: 37,0 GB de VRAM y RAM combinadas; el autor senala que funciona aunque no quepa entero, a costa de velocidad.
- Looped-GGUF: 39,0 GB, pero el autor advierte que rinde claramente peor que el resto de variantes.
- GPU de consumo: el Q4_K_M puede ejecutarse en una RTX 4090 de 24 GB solo si se reparte con RAM del sistema; no cabe integramente en VRAM.
- Despliegue: transformers con `trust_remote_code=True` para BF16, NVFP4 y Looped; llama.cpp y LM Studio para GGUF, con arquitectura `qwen4exp` y runtime reciente.
- Latencia y throughput: no disponibles. La variante Looped consume algo mas de computo por token al ejecutar cuatro capas adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ECS/Qwen4-35B-A3B-Multilingual-Enhanced | 56,4B totales, ~3B activos | No disponible | Apache-2.0 | Hugging Face, 6 variantes | Edicion de pesos para mitigar confusion de idioma |
| Qwen/Qwen4-35B-A3B | 35B (denominacion), ~3B activos | No disponible | Apache-2.0 | Hugging Face | Modelo base; presenta deriva a chino simplificado e ingles |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- No es un lanzamiento oficial de Qwen; es una modificacion de terceros y debe evaluarse como tal antes de usarla en produccion.
- Los benchmarks son mediciones propias del autor a pequena escala, sin validacion externa ni tabla completa de resultados en la informacion disponible.
- La variante Looped-GGUF rinde claramente peor que el resto; el autor recomienda usar la variante Looped a traves de Looped-BF16.
- La variante Looped en BF16 obtuvo mejores resultados en razonamiento pero no en las metricas multilingues.
- El repositorio ocupa aproximadamente 430 GB en total; hay que descargar una sola variante con `--include`.
- Riesgo de alucinacion inherente al modelo base; no se documenta una mitigacion especifica.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- La deriva de idioma se mitiga, no se elimina por completo; conviene validar en el dominio concreto de uso.
- El uso comercial esta permitido por Apache-2.0, pero la licencia no garantiza el comportamiento del modelo ni la calidad de las ediciones.
- La longitud de contexto no se especifica; el ejemplo de llama.cpp usa 32768 tokens como valor de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ECS/Qwen4-35B-A3B-Multilingual-Enhanced
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
