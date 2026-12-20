# MegaPanchamZ/Matilda-Quokka-1-40B-calibrated-mixed-GGUF

## Resumen

Matilda-Quokka-1-40B-calibrated-mixed-GGUF es una cuantizacion GGUF de precision mixta y calibrada del modelo base Maincode/Matilda-Quokka-1-40B, publicada por el usuario MegaPanchamZ. Se trata de un derivado comunitario no oficial que pesa 19,06 GB (unos 17,75 GiB) y contiene 39.098.816.256 parametros en formato denso. El autor advierte explicitamente de que no es una cuantizacion oficial Unsloth Dynamic y de que requiere un runtime parcheado propio, por lo que la compatibilidad con llama.cpp estandar, Ollama y LM Studio no esta establecida.

El modelo base emplea una arquitectura propia de Maincode denominada Quokka, que combina mecanismos de atencion lineal con tensores especiales llamados Relay. Esta cuantizacion conserva esos tensores Relay en F32 exacto y aplica una asignacion heterogenea de tipos por tensor: Q3_K en embeddings, Q5_K en la capa de salida, IQ3_S en muchas matrices feed-forward y mayor precision en los tensores de atencion lineal. La calibracion se realizo con 51.200 tokens fijos y 601 vectores de momentos de referencia del modelo original.

Su relevancia radica en que permite ejecutar un modelo de 39.100 millones de parametros en dos GPU de consumo (RTX 5060 Ti de 16 GB) con un pico de memoria medido de 23,76 GB, manteniendo una precision agregada equivalente al BF16 original en las pruebas publicadas (61 de 61 resultados coincidentes en la evaluacion final independiente). La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion lineal y tensores Relay (arquitectura Quokka de Maincode) |
| Parametros totales | 39.098.816.256 (39,1B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens cualificados, incluyendo salida; el modelo original declara 262.144 pero no esta cualificado en esta cuantizacion |
| Tipos de cuantizacion | Mezcla calibrada: Q3_K (embeddings), Q5_K (output), IQ3_S (matrices feed-forward), mayor precision en atencion lineal, F32 exacto en tensores Relay |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo unico `quokka-runtime-stable-calibrated.gguf`, 19.060.965.664 bytes) |

## Arquitectura y entrenamiento

El modelo base Maincode/Matilda-Quokka-1-40B es un transformer denso de 39,1B parametros con una arquitectura personalizada de Maincode llamada Quokka. Esta arquitectura incorpora atencion lineal (linear attention) junto con tensores Relay, que funcionan como componentes de paso de informacion entre capas y que en esta cuantizacion se conservan en F32 exacto para evitar degradacion numerica. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La cuantizacion se realizo con un proceso de calibracion sobre 51.200 tokens fijos y 601 vectores de momentos de referencia recogidos del modelo fuente. La asignacion de tipos por tensor se congelo antes de la evaluacion final. El autor incluye verificaciones de layout, tamano y de los tensores Relay en F32 en `evaluation/tensor-verification.json`. Es destacable que el runtime necesario incorpora un control opcional `QUOKKA_STRICT_F32` que fuerza el calculo en F32 de los intermedios del grafo BF16/F16, desactivado por defecto.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico: en la evaluacion independiente final resolvio 31 de 32 casos GSM8K, identico al BF16 original.
- Modo de razonamiento con etiquetas think (thinking mode), activado en todas las evaluaciones finales.
- Razonamiento de multiples pasos y comportamiento conversacional: 29 de 29 casos conductuales superados.
- Manejo de contexto largo: casos de busqueda, join y reconciliacion de datos distribuidos en 4K, 16K, 32K y 64K tokens de contexto total.
- Capacidad de prediccion de salidas de programas (evaluada en los casos conductuales, sin ejecucion de codigo generado).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es text-generation.
- Multilingue: solo ingles declarado.

## Casos de uso

- Razonamiento matematico asistido en entornos con GPU de consumo: el modelo mantiene precision BF16 en GSM8K (31/32) y puede desplegarse en dos RTX 5060 Ti de 16 GB, lo que lo hace adecuado para prototipado de tutores matematicos o validadores de ejercicios sin acceso a clusters.
- Analisis de documentos largos con reconciliacion de datos: los casos de lookup, join y reconciliacion evaluados hasta 64K tokens de contexto total demuestran capacidad para tareas de extraccion y cruce de informacion sobre corpus extensos, como auditoria de registros o comparacion de contratos.
- Asistentes conversacionales en ingles con razonamiento explicito: el modo thinking permite obtener trazas de razonamiento antes de la respuesta final, util en soporte tecnico donde se necesita justificar cada paso.
- Generacion de codigo con verificacion de trazas: aunque no se evaluo ejecucion de codigo generado, la prediccion de salidas de programas en los casos conductuales sugiere utilidad como asistente de depuracion que razona sobre el resultado esperado de un fragmento.
- Investigacion sobre cuantizacion calibrada: el repositorio incluye verificaciones de tensores, evaluaciones por caso (`results.jsonl`) y un informe completo, lo que lo convierte en un caso de estudio reproducible para quienes investigan asignacion heterogenea de bits por tensor.
- Despliegue en servidor local con llama-server: el autor documenta una configuracion exacta (`-c 65536 -ngl 999 -ts 0.45,0.55 -ctk q4_0 -ctv q4_0 -fa on`) con throughput medido de 19,17 tokens/s en matematicas y unos 14,5 tokens/s cerca de 64K, adecuada para uso interactivo de un solo usuario.
- Evaluacion comparativa de cuantizadores: las metricas de NLL, KL muestreada y acuerdo top-1 (95,14%) publicadas permiten a equipos de infraestructura comparar estrategias de cuantizacion sobre un modelo denso de 39B.

## Benchmarks y rendimiento

| Evaluacion | BF16 original | Esta cuantizacion GGUF |
|---|---:|---:|
| Desarrollo corto: 16 tareas x 3 semillas | 48/48 | 48/48 |
| Desarrollo largo: 4 tareas x 3 semillas | 12/12 | 12/12 |
| Final independiente: 32 casos matematicos GSM8K | 31/32 | 31/32 |
| Final independiente: 29 casos conductuales | 29/29 | 29/29 |

Ambos modelos fallaron el mismo caso (GSM8K test/340, esperado 4, respondido 6). Los 61 resultados correctos/incorrectos finales coincidieron. El autor advierte de que esta muestra fija y pequena no establece equivalencia general ni identidad numerica.

Metricas de desarrollo adicionales (modo sin thinking, teacher-forced): NLL 1,388126 en BF16 frente a 1,413266 en GGUF (+0,025140 nats/token; intervalo bootstrap del 95% [0,010409, 0,041155]); KL muestreada 0,062761; acuerdo top-1 del 95,14% (18 registros, 2.754 tokens objetivo, 144 posiciones muestreadas). En sondas cortas sin thinking, BF16 obtuvo 9/16 y GGUF 8/16, aunque el autor senala que cambiaron multiples ajustes de protocolo y runtime.

Rendimiento de decodificacion medido en la cuantizacion: 19,17 tokens/s en la evaluacion matematica final, 18,09 tokens/s en la conductual y aproximadamente 14,5 tokens/s cerca de 64K. El modelo original se ejecuto en H200 con Transformers BF16; la cuantizacion en dos RTX 5060 Ti de 16 GB con cache KV Q4. La cuantizacion genero 28.862 tokens matematicos frente a 16.650 del original, con razonamiento sustancialmente mas largo en el error compartido.

## Requisitos de hardware

- VRAM estimada: pico medido de 23.761.559.552 bytes (23,762 GB) para una peticion simultanea, desglosado en 1,78 GB de RSS de host, 9,36 GB en GPU0 y 12,61 GB en GPU1. El margen bajo 24 GB era de solo 238 MB.
- GPU recomendadas: el autor probo dos RTX 5060 Ti de 16 GB (arquitectura 120, compilacion nativa 120a) con CUDA 13.0. No hay datos de otros modelos de GPU.
- GPU de consumo: si cabe, pero requiere dos tarjetas de 16 GB como minimo en la configuracion probada; no se ha cualificado en una sola GPU de consumo.
- Opciones de despliegue: unicamente llama-server compilado con el parche de runtime incluido (`runtime/build.sh`, requiere CMake, compilador C++, git y CUDA). La compatibilidad con llama.cpp estandar, Ollama, LM Studio, vLLM o TGI no esta establecida.
- Configuracion de servidor medida: `QUOKKA_STRICT_F32=1 NVIDIA_TF32_OVERRIDE=0 ./llama-server -m quokka-runtime-stable-calibrated.gguf -c 65536 -np 1 -ngl 999 -ts 0.45,0.55 -ctk q4_0 -ctv q4_0 -fa on -b 256 -ub 256 -t 16 -tb 16 --load-mode none --no-warmup --cache-ram 0 --ctx-checkpoints 0 --no-cache-idle-slots --no-cache-prompt`.
- Latencia y throughput: 19,17 tokens/s en matematicas, 18,09 tokens/s en comportamiento y aproximadamente 14,5 tokens/s cerca de 64K, con un solo slot (`-np 1`). No se ha medido concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Matilda-Quokka-1-40B-calibrated-mixed-GGUF (este) | 39,1B denso | 65.536 cualificado (262.144 declarado en el original) | Apache-2.0 | GGUF mixto calibrado | Runtime parcheado propio |
| Maincode/Matilda-Quokka-1-40B (BF16 original) | 39,1B denso | 262.144 | Apache-2.0 | Safetensors BF16 | Transformers, H200 probado |
| Cuantizaciones GGUF estandar de modelos de ~40B | No disponible | No disponible | No disponible | GGUF | llama.cpp, Ollama, LM Studio |

No se dispone de datos de benchmark de terceros para establecer comparaciones con otros modelos de la misma categoria. El autor indica explicitamente que esta publicacion no establece superioridad sobre otros cuantizadores.

## Limitaciones y advertencias

- Requiere un runtime parcheado especifico: no funciona con llama.cpp estandar, Ollama ni LM Studio segun el autor. El parche es el delta completo contra llama.cpp `aa16847d7c49c1094d076dc8e1cdd2413b485a98` (b13085) e incluye el soporte de arquitectura Quokka de Maincode.
- La compilacion solo esta cualificada con CUDA 13.0 y RTX 5060 Ti (arquitectura 120a). Un intento previo con CUDA 13/12 mezclado fallo y otras configuraciones no estan cualificadas.
- Presupuesto de memoria muy ajustado: solo 238 MB de margen bajo 24 GB en el pico medido para una peticion. Otras versiones de driver, cargas de trabajo o concurrencia pueden exceder ese limite. El tamano del archivo de pesos no equivale a la memoria total de inferencia.
- Contexto cualificado limitado a 65.536 tokens incluyendo salida; el contexto de 262.144 del modelo original no esta cualificado en esta cuantizacion.
- Solo ingles declarado; no hay soporte multilingue verificado.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de tasas de alucinacion. La evaluacion conductual incluye predicciones de salidas de programas sin ejecucion real del codigo generado.
- Muestra de evaluacion pequena (61 resultados finales) que no demuestra equivalencia general ni identidad numerica con el BF16.
- La cuantizacion genera respuestas mas largas en matematicas (28.862 frente a 16.650 tokens), por lo que la misma precision no implica igual latencia ni longitud de razonamiento.
- Sin datos de tool calling, function calling, agentes ni multimodalidad; no asumir estas capacidades.
- El archivo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- Licencia Apache-2.0 en el derivado; el codigo subyacente de llama.cpp conserva su licencia MIT incluida, y el parche Quokka de Maincode y las modificaciones de esta publicacion quedan cubiertos por la licencia Apache-2.0 raiz.

## Enlaces

- Hugging Face: https://huggingface.co/MegaPanchamZ/Matilda-Quokka-1-40B-calibrated-mixed-GGUF
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Repositorio de soporte Quokka en llama.cpp de Maincode: https://github.com/MaincodeHQ/matilda-quokka/tree/2aad612ba1647d931defba179a1fabd1dca860e6/llamacpp
- Informe completo de evaluacion (en el repo): `evaluation/REPORT.md`
- Resultados por caso (en el repo): `evaluation/results.jsonl`
- Resumen legible por maquina (en el repo): `evaluation/summary.json`
- Verificacion de tensores (en el repo): `evaluation/tensor-verification.json`
- SHA-256 del archivo de pesos: `d727a01aa2e27a3b6d70bddd570928dd327403073941f853ab6c7b07cb7c1bb1`
