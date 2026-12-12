# Animateus/gemma-3-1b-pt-cs-GGUF

## Resumen

Animateus/gemma-3-1b-pt-cs-GGUF es una cuantizacion GGUF del checkpoint base google/gemma-3-1b-pt de Google, publicada por el usuario Animateus y optimizada especificamente para el idioma checo. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion a formato llama.cpp con una modificacion estructural relevante: el vocabulario original de 262.144 tokens se ha recortado a 48.715, conservando unicamente los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construir esos, y todos los tokens de control, byte y ASCII imprimible. El resultado es un fichero de 0,75 GB frente a los 1,01 GB de la version sin recortar.

El modelo esta pensado para el motor de sugerencias de texto en dispositivo de TypeSeer (typeseer.com), de ahi que la optimizacion priorice el rendimiento en CPU y el consumo de memoria sobre la cobertura multilingue. La arquitectura subyacente es la de Gemma 3 1B en su variante preentrenada (pt), es decir, un checkpoint base sin ajuste por instrucciones, con 754.015.744 parametros reales segun los safetensors del modelo original. La licencia es la Gemma Terms of Use, no una licencia open source permisiva, lo que condiciona su uso comercial.

La relevancia de esta ficha es doble: por un lado documenta una tecnica poco habitual de poda de vocabulario aplicada a un modelo pequeno, con mediciones concretas de impacto por idioma; por otro, sirve como ejemplo de especializacion extrema para un caso de uso en produccion (autocompletado en dispositivo) donde el tamano del fichero y el coste de CPU importan mas que la versatilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 1B), checkpoint base preentrenado |
| Parametros totales | 754.015.744 (modelo base); el GGUF recortado reduce la tabla de embeddings al pasar de 262.144 a 48.715 tokens |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix); un unico fichero publicado |
| Idiomas soportados | Entrenado y optimizado para checo; el texto en otros idiomas sigue funcionando pero con peor prediccion |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | GGUF (llama.cpp), generado con convert_hf_to_gguf.py build b11115 |
| Tamano del fichero | 0,75 GB (Q6_K) |
| SHA-256 | eea4753f4dba19d0144e1836eda850d60190a89a71a31a9536c0735ead231b3f |

## Arquitectura y entrenamiento

El modelo hereda integramente la arquitectura de google/gemma-3-1b-pt: un transformer decoder-only de aproximadamente 1.000 millones de parametros nominales (754 millones reales contando solo los pesos del checkpoint), con las mismas capas y los mismos pesos que el original. No hay reentrenamiento ni ajuste fino: el proceso descrito es conversion a bf16 con convert_hf_to_gguf.py, recorte del vocabulario y cuantizacion a Q6_K usando la misma importance matrix que Animateus/gemma-3-1b-pt-GGUF. Los detalles de entrenamiento original (numero de tokens, composicion del dataset, fases de RLHF o DPO) corresponden a la model card de Google y no se reproducen en la informacion disponible.

La innovacion tecnica destacable es la poda de vocabulario. Se conservan los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma, los tokens que el tokenizador necesita para construir esos, y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas correspondientes de token_embd y las entradas y merges del tokenizador, con renumeracion de ids y remapeo de los ids de tokens especiales. El recorte se hizo con scripts propios de TypeSeer. El efecto medido: en checo se mantiene el 100,0 % de segmentacion identica y el 87,9 % de sugerencias identicas, mientras que en ingles solo se conserva el 22,9 % de segmentacion identica y el 52,3 % de sugerencias identicas.

## Capacidades

- Generacion de texto por continuacion de prompt en texto plano (modelo base, no instruido).
- Prediccion de siguiente token orientada a autocompletado y sugerencias de escritura en checo.
- Manejo de texto en otros idiomas de forma degradada: las palabras ausentes del vocabulario se deletrean con tokens mas cortos o bytes, con peor prediccion.
- Soporte de tokens de control, byte y ASCII imprimible, lo que permite procesar texto arbitrario sin fallos de tokenizacion.
- No dispone de tool calling ni function calling: es un checkpoint base sin ajuste por instrucciones.
- No dispone de modo de razonamiento, vision ni audio: la variante 1B de Gemma 3 en este repositorio es solo texto.
- No se documentan capacidades de agente ni de razonamiento multi-paso.

## Casos de uso

- Autocompletado en dispositivo: es el caso disenado. El modelo se integra en el motor de TypeSeer para sugerir continuaciones de texto mientras el usuario escribe, con 0,3 s de CPU y 240 MB de pico para 120 pulsaciones, lo que lo hace viable en portatiles y equipos sin GPU.
- Correctores y predictores de texto en checo: al conservar el 100 % de la segmentacion en checo y el 87,9 % de sugerencias identicas respecto al modelo completo, sirve para prediccion de palabras y frases en aplicaciones de escritura en ese idioma.
- Procesamiento de texto embebido en aplicaciones de escritorio: el fichero de 0,75 GB y el bajo consumo de CPU permiten distribuirlo dentro de una aplicacion sin depender de servicios en la nube.
- Prototipado de pipelines llama.cpp: al ser un GGUF compatible con llama-cli y llama.cpp, sirve para probar integraciones de generacion de texto en local con un coste de descarga minimo.
- Filtrado y clasificacion de texto en checo: la continuacion de texto permite construir clasificadores simples por perplejidad o por probabilidad de continuacion en tareas de idioma checo.
- Investigacion sobre poda de vocabulario: el repositorio documenta el metodo y las mediciones por idioma, por lo que es util como referencia para experimentos de reduccion de vocabulario en modelos pequenos.
- Generacion de texto en ingles de baja exigencia: funciona, pero con calidad notablemente inferior (55,3 % → 53,3 % de primera palabra correcta y 2,26 → 2,11 caracteres ahorrados por posicion), por lo que solo es adecuado si la precision no es critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye mediciones propias de calidad de continuacion y de coste de inferencia, que se recogen a continuacion.

| Metrica | Checo (objetivo) | Ingles (no objetivo) |
|---|---|---|
| Mismos tokens (segmentacion identica) | 100,0 % | 22,9 % |
| Misma sugerencia | 87,9 % | 52,3 % |
| Caracteres ahorrados por posicion, completo → recortado | 1,01 → 1,01 | 2,26 → 2,11 |
| Primera palabra correcta, completo → recortado | 32,9 % → 33,2 % | 55,3 % → 53,3 % |

| Medicion de inferencia (120 pulsaciones) | Modelo completo | Modelo recortado |
|---|---|---|
| Tiempo total | 2,1 s | 2,1 s |
| Tiempo de CPU | 0,6 s | 0,3 s |
| Pico de memoria | 335 MB | 240 MB |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo cabe en memoria RAM. Con Q6_K el fichero es de 0,75 GB y el pico medido en CPU es de 240 MB durante la prueba de 120 pulsaciones.
- GPU recomendadas: no aplica para el caso de uso previsto; cualquier GPU consumer con suficiente VRAM puede cargarlo, pero el diseno apunta a CPU.
- Cabe en GPU consumer: si, en cualquier GPU con 1 GB o mas de VRAM libre, aunque el objetivo es ejecucion en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por extension cualquier frontend compatible con GGUF como Ollama o LM Studio, aunque no se confirman en la informacion disponible.
- Latencia y throughput: 2,1 s totales y 0,3 s de CPU para 120 pulsaciones en el test de TypeSeer; no se proporcionan tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-cs-GGUF | 754 M (vocabulario recortado a 48.715) | No disponible | GGUF Q6_K | Gemma Terms of Use | Optimizado para checo, 0,75 GB |
| Animateus/gemma-3-1b-pt-GGUF | 754 M (vocabulario completo, 262.144) | No disponible | GGUF | Gemma Terms of Use | Version sin recortar, 1,01 GB, mejor en otros idiomas |
| google/gemma-3-1b-pt | 754 M | No disponible | safetensors | Gemma Terms of Use | Checkpoint base original de Google |

La comparacion con modelos de otros fabricantes del mismo tamano no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base, no instruido: no responde a instrucciones en formato chat; hay que alimentarlo con texto plano para continuar.
- El recorte de vocabulario degrada gravemente el rendimiento en idiomas distintos del checo: en ingles solo el 22,9 % de las lineas se segmentan igual y el 52,3 % de las sugerencias coinciden con el modelo completo.
- Riesgo de alucinacion y de continuaciones incoherentes propio de un modelo base de 1B parametros sin ajuste por instrucciones.
- Licencia Gemma Terms of Use: el uso comercial esta sujeto a las restricciones de la seccion 3.2 y a la Gemma Prohibited Use Policy; no es una licencia open source permisiva.
- No es una publicacion oficial de Google; "Gemma" es marca de Google LLC y el repositorio no esta afiliado ni patrocinado por Google.
- Los ids de tokens estan renumerados y los ids especiales remapeados: cualquier herramienta que asuma el vocabulario original de Gemma 3 fallara o producira resultados incorrectos.
- La longitud de contexto no se documenta en la informacion disponible; no debe asumirse la del modelo original sin verificacion.
- Solo se publica una cuantizacion (Q6_K); no hay variantes mas ligeras para equipos con menos memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-cs-GGUF
- Version sin recortar: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
