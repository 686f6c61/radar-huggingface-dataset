# Atlas3D/JEV-27B-VL-GGUF

## Resumen

JEV-27B-VL-GGUF es la distribucion en formato GGUF del modelo multimodal autotrust/JEV-27B-VL (actualmente redirigido en Hugging Face Hub a autotrust/AutoTrust-Decider-Pro-Vision-27B), preparada por Atlas3D para su uso con llama.cpp. Se trata de un modelo de decision orientado a tareas de clasificacion estructurada: respuestas si/no, puntuaciones de 0 a 5 y eleccion entre opciones, con entrada de imagen y texto. El repositorio incluye pesos en tres cuantizaciones, proyectores multimodales y un parche (`llama.cpp-jev.patch`) que anade el endpoint `/v1/systemone` a llama-server.

El modelo base cuenta con 26.895.998.464 parametros (aproximadamente 26,9 mil millones) y declara una longitud de contexto de 262.144 tokens en los metadatos GGUF, aunque el autor solo ha validado mediciones hasta 4096 tokens. La arquitectura registrada en los metadatos GGUF es `qwen35`, lo que sugiere una base derivada de la familia Qwen3.5, y el pipeline declarado es image-text-to-text.

La relevancia de esta ficha radica en su enfoque inusual: no es un modelo generativo de proposito general, sino un modelo de decision con una cabeza de salida especifica (sesgo de cabeza de decision y temperaturas calibradas) pensado para producir probabilidades normalizadas sobre un conjunto cerrado de respuestas. El autor documenta explicitamente que no ha medido paridad en GPU V100 fisica, ni en entradas multimodales, ni en generacion de texto libre, lo que acota estrictamente su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con arquitectura GGUF declarada `qwen35`; cabeza de decision JEV |
| Parametros totales | 26.895.998.464 (aprox. 26,9 mil millones) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 262.144 tokens declarados en metadatos GGUF; validado experimentalmente solo hasta 4096 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (pesos); proyectores multimodal en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyectores `mmproj-BF16.gguf` y `mmproj-Q8_0.gguf` |

## Arquitectura y entrenamiento

La informacion disponible no detalla el proceso de entrenamiento del modelo base. Los metadatos GGUF declaran la arquitectura `qwen35`, y el autor menciona como ascendente a Qwen/Qwen3.8-27B en la seccion de atribucion de licencia, lo que apunta a una base de la familia Qwen3.5/Qwen3.8 adaptada. El modelo incorpora una cabeza de decision propia de JEV con sesgo y temperaturas calibradas, disenada para emitir salidas normalizadas: `false`/`true` para preguntas de si/no, digitos de 0 a 5 para puntuaciones y letras para eleccion entre opciones.

El repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineacion. La innovacion tecnica destacable es el parche `llama.cpp-jev.patch`, que anade a llama-server el endpoint `/v1/systemone` para exponer la lectura de decision de JEV directamente desde llama.cpp, sin depender de vLLM. El parche esta fijado al commit `bed0a85` de llama.cpp y su compatibilidad con commits posteriores o backends no CUDA no esta verificada.

## Capacidades

- Decision binaria si/no (`noul`): emite `false` o `true` con probabilidad normalizada.
- Puntuacion ordinal (`score`): devuelve digitos de 0 a 5.
- Eleccion entre opciones (`choice`): selecciona una letra entre las alternativas proporcionadas.
- Entrada multimodal imagen-texto: incluye proyectores `mmproj-BF16.gguf` y `mmproj-Q8_0.gguf` para procesar imagenes junto a texto.
- Servicio via llama.cpp con el endpoint `/v1/systemone` habilitado por el parche incluido.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- Generacion de texto libre: no medida por el autor; la model card la lista como regimen no medido.
- Tool calling: listado explicitamente como no medido.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Clasificacion binaria automatizada en pipelines de moderacion: el modelo puede recibir texto o imagen y emitir una decision `true`/`false` con probabilidad normalizada, adecuado porque su cabeza de decision esta calibrada para este tipo de salida cerrada.
- Puntuacion de calidad de contenido: con la salida `score` de 0 a 5, se puede integrar en sistemas de evaluacion de respuestas, resenas o imagenes generadas, usando la probabilidad como medida de confianza.
- Enrutamiento de decisiones con opciones discretas: la salida `choice` permite seleccionar entre alternativas predefinidas (categorias, departamentos, niveles de riesgo) en un solo paso de inferencia.
- Verificacion visual en entornos con GPU de gama antigua: el autor empaqueta los pesos pensando en GPUs como V100 que no pueden ejecutar FP8/FP4, lo que lo hace candidato para despliegues en infraestructura legacy con llama.cpp.
- Servicio de decision autoalojado: mediante el parche y el endpoint `/v1/systemone`, se puede levantar un servidor compatible con la API de OpenAI que exponga decisiones estructuradas sin necesidad de vLLM.
- Prototipado de agentes con paso de decision explicito: el modelo puede actuar como componente de decision dentro de un agente multi-paso, donde cada paso requiere una respuesta acotada y probabilistica en lugar de texto libre.
- Evaluacion de pares imagen-texto: con los proyectores multimodales, puede usarse para tareas de si/no sobre si una imagen coincide con una descripcion, siempre que se acepte que la paridad multimodal no ha sido medida por el autor.

## Benchmarks y rendimiento

El autor reporta unicamente pruebas de paridad frente a la implementacion de referencia BF16 `serve_decide.py`, sobre 309 peticiones de tipo `choice` solo texto, en RTX PRO 6000 Blackwell, contexto de 4096 tokens, ejecucion secuencial y sin cache de prompt.

| Metrica | BF16 | Q8_0 | Q4_K_M |
|---|---|---|---|
| Acuerdo de primera opcion (309 peticiones) | 99,4% (307/309) | 99,0% (306/309) | 92,9% (287/309) |
| Cambio maximo de probabilidad | 0,017 | 0,023 | 0,102 |
| VRAM a 4k contexto | 56,6 GB | 33,6 GB | 22,7 GB |
| Latencia por decision | no medida | aprox. 80 ms | no medida |

El autor declara falsada la hipotesis de que Q4_K_M mantuviera al menos el 99% de acuerdo, al obtener 92,9%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada a 4096 tokens de contexto (medida en RTX PRO 6000 Blackwell): 56,6 GB en BF16, 33,6 GB en Q8_0 y 22,7 GB en Q4_K_M.
- El archivo Q8_0 (33,6 GB medidos) supera la memoria de una V100 de 32 GB, por lo que no cabe en una sola V100 a ese contexto.
- Q4_K_M (22,7 GB medidos) entra en tarjetas de clase 24 GB, aunque con una tasa de desacuerdo de aproximadamente 1 de cada 14 peticiones frente a BF16.
- GPU recomendadas: RTX PRO 6000 Blackwell (unica plataforma medida); V100 (`sm_70`) declarada como objetivo pero sin mediciones fisicas.
- Compatibilidad con CUDA 12.x y `sm_70`: no verificada; el autor indica que no existen mediciones en V100 fisica.
- Opciones de despliegue: llama.cpp con el parche `llama.cpp-jev.patch` sobre el commit `bed0a85`; el autor menciona vLLM como alternativa de servicio del modelo base, pero no se documenta en este repositorio.
- Throughput en lote, cache de prompt y contextos superiores a 4096 tokens: no medidos.
- Latencia: aproximadamente 80 ms por decision con Q8_0 en la plataforma medida; BF16 y Q4_K_M sin medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JEV-27B-VL-GGUF (este) | 26,9 mil millones | 262.144 declarados; 4096 validados | Decision estructurada multimodal | Apache-2.0 | GGUF en HF, parche llama.cpp |
| autotrust/JEV-27B-VL (base) | 26,9 mil millones | no disponible | Decision estructurada multimodal | Apache-2.0 | Pesos originales en HF |
| Qwen/Qwen3.8-27B (ascendente citado) | no disponible en la informacion | no disponible | Generacion de texto | no disponible en la informacion | HF |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada. La comparacion con alternativas de decision estructurada (clasificadores dedicados, modelos con cabezas de salida cerrada) no esta disponible.

## Limitaciones y advertencias

- El autor no certifica paridad en prompts no vistos, otro hardware ni commits mas recientes de llama.cpp.
- No existen mediciones fisicas en V100 (`sm_70`): la compatibilidad con esa GPU es un objetivo declarado, no un resultado verificado.
- No hay mediciones de paridad multimodal: las pruebas cubren solo peticiones de texto tipo `choice`, sin linea base de referencia para imagenes.
- No hay mediciones de paridad para `noul` (si/no) ni `score` (0-5) en GPU.
- El parche esta fijado al commit `bed0a85` de llama.cpp; su aplicacion en commits posteriores o backends no CUDA no esta verificada.
- Q4_K_M presenta un 92,9% de acuerdo con BF16, con un cambio maximo de probabilidad de 0,102; el autor lo ofrece para tarjetas de 24 GB pese a esa tasa de desacuerdo.
- No se han medido latencia en BF16 y Q4_K_M, throughput en lote, cache de prompt, contextos superiores a 4096 tokens, generacion de texto libre, tool calling ni precision en tareas downstream.
- El modelo base `autotrust/JEV-27B-VL` redirige en Hugging Face Hub a `autotrust/AutoTrust-Decider-Pro-Vision-27B`, y el commit exacto convertido no esta fijado en el repositorio.
- Las trazas de referencia (309 peticiones) y las salidas de comparacion no se almacenan en el repositorio, por lo que la tabla de paridad no es reproducible solo con este repositorio.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede garantizar el comportamiento fuera del idioma de entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero el parche modifica llama.cpp (MIT) y se debe conservar la atribucion a autotrust/JEV-27B-VL y Qwen/Qwen3.8-27B.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Atlas3D/JEV-27B-VL-GGUF
- Modelo base: https://huggingface.co/autotrust/JEV-27B-VL (redirige a https://huggingface.co/autotrust/AutoTrust-Decider-Pro-Vision-27B)
- Ascendente citado: https://huggingface.co/Qwen/Qwen3.8-27B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de referencia del parche: `bed0a85` (sin URL directa en la informacion disponible)
