# AXERA-TECH/Hy-MT2-1.8B-AX650-llama.cpp

## Resumen

Hy-MT2-1.8B-AX650-llama.cpp es una distribucion preempaquetada del modelo de traduccion automatica Hy-MT2-1.8B, desarrollado originalmente por Tencent (segun la declaracion de copyright incluida en el fichero LICENSE) y adaptado por AXERA-TECH para ejecutarse integramente sobre la NPU de los SoC AX650 y AX650N mediante el backend `ggml-axera` de `llama.cpp`. El paquete incluye los pesos en formato GGUF (cuantizacion Q8_0, 1,78 GiB), binarios ARM64 de `llama.cpp` compilados para la placa (build `28d927588`) y scripts de arranque (`run.sh`, `bench.sh`).

El modelo resuelve la traduccion automatica multilingue (con enfasis en chino-ingles) en entornos de computacion en el borde, sin necesidad de GPU ni de retorno a CPU: toda la inferencia se ejecuta en la NPU del chip. Con 1.791.080.448 parametros y contexto configurable de hasta 8192 tokens, esta pensado para placas empotradas de bajo consumo con 4 GiB de memoria CMM.

Es relevante ahora porque demuestra que un modelo de traduccion de 1.8B puede desplegarse "day-0" sobre NPU con pesos GGUF estandar, alcanzando 758,42 tok/s en prefill (`pp512`) y 9,28 tok/s en decodificacion (`tg128`), con un consumo pico de 2.395,6 MiB de CMM en contexto de 8K, lo que deja margen amplio en placas de 4 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only, inferida del formato GGUF de llama.cpp; detalles internos no disponibles) |
| Parametros totales | 1.791.080.448 (~1,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion `-c 8192` usada en los benchmarks) |
| Tipos de cuantizacion | Q8_0 (unico peso incluido en el repo, 1,78 GiB); otras cuantizaciones GGUF no estan disponibles en este paquete |
| Idiomas soportados | Chino (zh), ingles (en) y multilingue (etiqueta generica `multilingual`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este paquete) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 1,8B parametros, servido a traves de `llama.cpp` con el backend especifico `ggml-axera`, que mapea las operaciones sobre la NPU de los SoC AX650/AX650N. La inferencia es 100 % en NPU, sin fallback a CPU, en una placa con 4 GiB de memoria CMM y 2 GiB de memoria de sistema. El binario usado corresponde al build `28d927588` de `llama.cpp` e incluye `llama-server`, `llama-cli`, `llama-completion`, `llama-mtmd-cli`, `llama-bench` y `llama-perplexity`.

No se dispone en la informacion proporcionada de datos sobre volumen de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones arquitectonicas internas. La model card solo documenta la adaptacion al hardware: ejecucion completa en NPU, compatibilidad con GGUF estandar, soporte de contexto de 8192 tokens, y coherencia de la salida con una referencia CPU en modo greedy (identidad token a token en las pruebas de traduccion chino-ingles). Se menciona `-fa 1` (flash attention) en los parametros de benchmark.

## Capacidades

- Traduccion automatica chino a ingles e ingles a chino, validada en escenarios cotidiano, tecnico y de noticias.
- Traduccion multilingue generica (etiqueta `multilingual`), sin lista concreta de idiomas publicada.
- Generacion de texto conversacional: el paquete expone el modo chat con `run.sh -c` y una API compatible con OpenAI `/v1/chat/completions`.
- Servidor HTTP de produccion via `llama-server`, con puerto configurable (8080 por defecto) y control de `temperature` y `max_tokens`.
- Inferencia de contexto largo: hasta 8192 tokens, con degradacion de velocidad documentada al llenar la ventana.
- Ejecucion completa en NPU sin participacion de la CPU en el calculo (requisito importante en placas empotradas sin GPU).
- Soporte de `llama-perplexity` para evaluacion de calidad en el dispositivo.

## Casos de uso

- Traduccion de documentos tecnicos en el borde: el modelo puede traducir manuales, fichas de producto o documentacion de firmware en una placa AX650N aislada de la nube, con contexto de hasta 8192 tokens para mantener coherencia terminologica a lo largo de secciones largas.
- Subtitulacion y localizacion en tiempo real: con 758,42 tok/s de prefill y 9,28 tok/s de decodificacion, es viable procesar frases por streaming y generar subtitulos chino-ingles en dispositivos empotrados, como camaras o terminales de interpretacion.
- Atencion al cliente en chip: desplegando el servidor compatible con OpenAI (`run.sh -s 8080`) en la propia placa, se pueden servir conversaciones multi-turno traducidas sin salida a internet, lo que es util en entornos con requisitos de privacidad o conectividad limitada.
- Traduccion en pasarelas y routers industriales: en escenarios de fabrica o planta donde la conectividad a la nube no es fiable, el paquete permite traducir interfaces de operador, alarmas o etiquetas localmente con un consumo de memoria de en torno a 2,4 GiB CMM.
- Preprocesado multilingue en pipelines de datos: usar el modelo como etapa de normalizacion y traduccion de corpus hacia ingles en un nodo de borde, aprovechando la API HTTP y la ejecucion en NPU para no saturar la CPU del sistema.
- Traduccion en dispositivos de consumo con pantalla: pantallas inteligentes o asistentes domesticos equipados con AX650 pueden traducir menus, notificaciones o mensajes entre chino e ingles con ~9 tok/s de generacion, suficiente para respuestas cortas.
- Evaluacion y prototipado de modelos de traduccion en NPU: el repositorio incluye `bench.sh`, `llama-bench` y `llama-perplexity`, por lo que sirve para medir latencia, throughput y calidad en la propia placa antes de integrar el modelo en producto.

## Benchmarks y rendimiento

Datos publicados en la model card para AX650N (4 GiB CMM), modelo `Hy-MT2-1.8B-Q8_0.gguf`, build `28d927588`, un usuario, inferencia 100 % NPU. Parametros de `llama-bench`: `-ngl 99 -fa 1 -b 512 -ub 512 -t 4`.

| Metrica | Resultado |
|---|---|
| `pp512` (prefill) | 758,42 tok/s |
| `pp2048` | 599,48 tok/s |
| `pp4096` | 429,57 tok/s |
| `tg128` (decode) | 9,28 tok/s |
| CMM pico (`-c 8192`, `-np 1`) | 2.395,6 MiB |
| VmRSS / VmHWM del host | 718,1 MiB / 718,1 MiB |

Degradacion de decode con la profundidad de contexto (`tg128`, `-c 8192`):

| Contexto | Decode (tok/s) | Variacion frente a corto contexto |
|---|---:|---:|
| d0 (corto) | 9,24 | 100 % (baseline) |
| d4096 | 6,28 | -32,0 % |
| d7680 | 4,58 | -50,4 % |

No se han publicado resultados de benchmarks de calidad estandar (MMLU, HumanEval, BLEU/COMET para traduccion, etc.) en la informacion disponible. La unica verificacion de calidad reportada es cualitativa: los autores indican que las traducciones chino-ingles en escenarios cotidiano, tecnico y de noticias son correctas y fluidas, y que coinciden token a token con una referencia CPU en modo greedy.

## Requisitos de hardware

- VRAM/NPU: el modelo no usa GPU; requiere NPU de un SoC AX650 o AX650N. Consumo pico medido en CMM: 2.395,6 MiB con contexto de 8192 tokens y una sola peticion concurrente (`-np 1`).
- Placa recomendada: AX650 / AX650N con 4 GiB de memoria CMM o superior (margen de 1.423,8 MiB sobre el pico medido). Es viable en placas con 2 GiB de memoria de sistema del host.
- ALMACENAMIENTO: pesos (1,78 GiB) mas binarios; el repositorio ocupa 2,0 GB. Se recomiendan al menos 2,5 GiB libres.
- No cabe en GPU de consumo en este formato de despliegue: los binarios son ARM64 para la NPU de AX650; el GGUF Q8_0 podria ejecutarse via `llama.cpp` en CPU/GPU x86 o ARM generica, pero esa ruta no esta documentada en la model card.
- Opciones de despliegue: `llama-server` (API compatible con OpenAI en el puerto 8080), `llama-cli`, `llama-completion`, `llama-mtmd-cli`, `llama-bench` y `llama-perplexity`, todos en `bin/` compilados para ARM64 (build `28d927588`). Scripts `run.sh` y `bench.sh`. No se documenta soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: `pp512` 758,42 tok/s; `pp2048` 599,48 tok/s; `pp4096` 429,57 tok/s; `tg128` 9,28 tok/s en corto contexto, degradando a 6,28 tok/s en profundidad 4096 y 4,58 tok/s en 7680.
- Dependencias de sistema: solo librerias estandar de la placa (`/soc/lib`); los scripts configuran `LD_LIBRARY_PATH` automaticamente y deben lanzarse con `sh`.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables (por ejemplo, otros GGUF de traduccion de ~1,8B como NLLB-200 destilado, M2M-100 o modelos Qwen 1.8B ajustados a traduccion) que permitan una tabla cuantitativa honesta.

| Criterio | Hy-MT2-1.8B (AX650) | Alternativas de traduccion ~1-2B | Alternativas generalistas ~1.5-2B |
|---|---|---|---|
| Parametros | 1,79B | no disponible | no disponible |
| Contexto | 8192 tokens | no disponible | no disponible |
| Licencia | Apache-2.0 | no disponible | no disponible |
| Ejecucion en NPU AX650 | Si (100 % NPU, sin fallback CPU) | no disponible | no disponible |
| Benchmarks de calidad | No publicados | no disponible | no disponible |

La comparativa cuantitativa debe considerarse "no disponible" a partir de la informacion consultada. El diferencial verificable de este paquete frente a un despliegue generico es la ruta de ejecucion completa en NPU sobre AX650 con un GGUF estandar, cosa que no se documenta en las alternativas revisadas.

## Limitaciones y advertencias

- Cobertura de idiomas: la model card solo valida traduccion chino-ingles y chino-ingles inverso; la etiqueta `multilingual` no viene acompanada de lista de idiomas ni de evaluacion, por lo que no hay garantia de calidad fuera de ese par.
- Calidad sin metricas: no hay BLEU, COMET, chrF ni evaluacion humana cuantitativa publicada. Las afirmaciones de calidad son cualitativas y provienen del propio autor.
- Degradacion con contexto largo: la velocidad de decode cae un 32 % a 4096 tokens de profundidad y un 50,4 % cerca de 8192. En produccion conviene fragmentar documentos largos.
- Riesgo de alucinacion y deriva: como cualquier modelo generativo, puede introducir contenido no presente en el original o inventar terminologia tecnica, especialmente en dominios especializados no cubiertos en las pruebas reportadas. Debe validarse por muestreo en produccion.
- Concurrencia: los benchmarks se hicieron con `-np 1`. No hay mediciones de throughput con multiples peticiones simultaneas sobre la NPU.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el fichero LICENSE incluye declaracion de copyright de Tencent; conviene revisar el texto completo antes de redistribuir. Los binarios de `llama.cpp` incorporados en `bin/` siguen la licencia de `llama.cpp` (MIT), no documentada explicitamente en la model card.
- Dependencia de hardware propietario: los binarios son especificos de AX650/AX650N (ARM64 con `ggml-axera`); no son portables a otras NPU ni a x86. El build `28d927588` fija la version de `llama.cpp` usada.
- Gestion de recursos: la model card advierte de que la parada debe hacerse con `SIGINT` (`Ctrl+C`) para liberar correctamente recursos de NPU y memoria CMM; una terminacion abrupta puede dejar recursos ocupados.
- Sesgos: no hay informacion sobre sesgos linguisticos, de genero o culturales en la documentacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/Hy-MT2-1.8B-AX650-llama.cpp
- Repositorio llama.cpp: no disponible como enlace en la informacion proporcionada (el paquete referencia el build `28d927588`)
- Modelo base Hy-MT2-1.8B: no disponible como enlace en la informacion proporcionada
- Paper: no disponible
- Blog o demo: no disponible
