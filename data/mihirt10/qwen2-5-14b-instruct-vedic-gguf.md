# Mihirt10/Qwen2.5-14B-Instruct-Vedic-GGUF

## Resumen

Qwen2.5-14B-Instruct-Vedic-GGUF es un conjunto de pesos cuantizados en formato GGUF del modelo Qwen2.5-14B-Instruct (Qwen, 14.770.033.664 parametros) publicados por el usuario Mihirt10. Su particularidad es que las cuantizaciones no siguen el esquema estandar de llama.cpp, sino un esquema propio denominado "Vedic", pensado para el fork vedic-llama.cpp v1.0.0. El objetivo declarado es reducir el peso en disco y en VRAM lo suficiente como para ejecutar un modelo de 14B en GPUs de 8 GB o mantener contextos largos (64k-128k tokens) en maquinas de 24 GB.

El proyecto no es un modelo nuevo: no aporta pesos entrenados distintos, sino una recompresion de los pesos del Qwen2.5-14B-Instruct original mediante cuantizacion asistida por matriz de importancia (imatrix) y un esquema de cuantizacion de KV cache (`kv_nq4_h` en las claves y valores). En la model card se publican mediciones propias de perplejidad en WikiText-2 y velocidad de generacion `tg128`, lo que permite evaluar el compromiso entre tamano y calidad.

Es relevante ahora porque el despliegue local de modelos de 14B con contexto largo sigue siendo el cuello de botella en estaciones de trabajo con 8-16 GB de VRAM; las cifras reportadas (5,02 GiB de pesos, 64k de contexto en 8,38 GiB de RAM con recuperacion exacta en una prueba de passkey de 32k) son un intento de resolver precisamente ese escenario. Conviene tratarlas como mediciones del autor, sin replicacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (hereda la del modelo base Qwen2.5-14B-Instruct); el artefacto solo modifica la cuantizacion |
| Parametros totales | 14.770.033.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 64.000 tokens en las configuraciones documentadas; la model card menciona 64k-128k como rango objetivo, pero solo detalla 32k y 64k |
| Tipos de cuantizacion | Esquema propietario "Vedic" con variantes `vedic-laptop-8gb` (5,02 GiB) y `vedic-laptop-16gb` (5,54 GiB); cuantizacion de KV cache `kv_nq4_h`; uso de imatrix |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 11,8 GB |
| Compatible con | llama-server y vedic-llama.cpp v1.0.0 (`endpoints_compatible`) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-14B-Instruct, un transformer decoder-only de 14.770.033.664 parametros con prompt, de la familia Qwen2.5, ajustado con instrucciones para conversacion. Esta ficha cubre unicamente el artefacto derivado: los pesos originales se han recomprimido mediante cuantizacion ponderada por importancia (imatrix), un metodo que estima el impacto de cada columna de pesos en el error de activacion para asignar mas bits a las partes sensibles de la red. No hay evidencia en la informacion disponible de que se haya realizado un fine-tuning adicional: el tag `quantized` sobre el modelo base apunta a una derivacion puramente de compresion.

La innovacion tecnica declarada es el formato "Vedic" y el soporte correspondiente en vedic-llama.cpp, que anade cuantizacion de la KV cache con el tipo `kv_nq4_h` y flash attention (`-fa on`). Segun la tabla de mediciones, la variante de 5,02 GiB obtiene 27,91 tok/s en `tg128` frente a 20,84 tok/s de un `Q2_K` estandar, es decir, un 33,9 % mas rapida con un peso ligeramente menor, y la de 5,54 GiB alcanza 26,23 tok/s (+25,9 %) con una perplejidad en WikiText-2 de 5,96, mejor que los 6,14 del `Q2_K` de referencia. La perplejidad de la variante de 8 GB es 6,81, frente a 4,11 del `Q4_K_M` estandar (8,37 GiB). No se documentan datos de entrenamiento, composicion de dataset ni uso de RLHF/DPO por parte del autor del artefacto.

## Capacidades

Capacidades heredadas de Qwen2.5-14B-Instruct; la model card no las enumera de forma explicita, por lo que se marcan como derivadas del modelo base y no verificadas en este artefacto:

- Generacion de texto conversacional de un solo turno y multiturno, con formato de chat instruct.
- Generacion de codigo y razonamiento sobre lenguajes de programacion.
- Razonamiento matematico y resolucion de problemas en varios pasos (capacidad del modelo base, no medida en la model card).
- Procesamiento de contextos largos: el autor reporta recuperacion exacta en una prueba de passkey de 32k con la variante de 8 GB y ejecucion con `-c 65536`.
- Compatibilidad con la API HTTP de `llama-server` (`endpoints_compatible`), lo que permite exponer el modelo como endpoint local.
- Capacidades multilingues: no disponibles en la informacion proporcionada para este artefacto; el modelo base Qwen2.5 es multilingue, pero no hay datos verificados aqui.
- Soporte de tool calling, agentes y capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Cuantizacion de KV cache integrada en el runtime (`-ctk kv_nq4_h -ctv kv_nq4_h`) como capacidad operativa diferencial.

## Casos de uso

- Asistentes de codigo en portatiles con 8 GB de VRAM: cargando `vedic-laptop-8gb` con `-ngl 99 -fa on` se dispone de un modelo de 14B a 27,91 tok/s segun el autor, suficiente para autocompletado y revision de parches en local sin GPU de gama alta.
- Analisis de documentos largos en 12-24 GB: con `vedic-laptop-16gb` y `-c 65536` el modelo puede consumir contratos, informes o transcripciones extensas cuyo contexto no cabria en una cuantizacion estandar sin desbordar la VRAM.
- Resumen y extraccion sobre repositorios: concatenando varios ficheros fuente dentro de la ventana de 32k-64k, el modelo puede resumir modulos o localizar definiciones concretas con una sola pasada, evitando un pipeline RAG.
- Servidor local compatible con OpenAI: `llama-server` con `--port 8080` expone un endpoint que clientes que hablan la API de OpenAI pueden consumir, util para prototipado de agentes antes de trasladar la carga a una GPU en la nube.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye dos variantes con perplejidad y velocidad medidas, lo que lo convierte en un material practico para estudiar el compromiso calidad/tamano frente a `Q4_K_M` y `Q2_K` de llama.cpp.
- Despliegue en edge o en estacion de trabajo sin coprocesador: con 8,38 GiB de RAM y contexto de 64k segun la model card, permite ejecutar un 14B en CPUs con suficiente memoria para tareas de generacion por lotes no criticas en latencia.
- Experimentacion en contextos de investigacion sobre cuantizacion: el uso de imatrix y de cuantizacion de KV cache `kv_nq4_h` sirve como caso de estudio reproducible para medir degradacion de perplejidad en contextos largos.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en la model card (WikiText-2 PPL y velocidad `tg128`):

| Variante | Tamano | WikiText-2 PPL | Velocidad `tg128` | Contexto largo |
|---|---|---|---|---|
| `Q4_K_M` estandar (referencia) | 8,37 GiB | 4,11 | 24,39 tok/s | Desborda 8 GB de VRAM; falla a 64k en Mac de 24 GB |
| `Q2_K` estandar (referencia) | 5,37 GiB | 6,14 | 20,84 tok/s | Referencia |
| `vedic-laptop-8gb.gguf` | 5,02 GiB | 6,81 | 27,91 tok/s (+33,9 % frente a `Q2_K`) | 32k en 8 GB de VRAM; 64k en 8,38 GiB de RAM con passkey de 32k exacta |
| `vedic-laptop-16gb.gguf` | 5,54 GiB | 5,96 (mejor que `Q2_K`) | 26,23 tok/s (+25,9 % frente a `Q2_K`) | Preajuste de alta precision para maquinas de 12 a 24 GB |

No se publican resultados de MMLU, HumanEval, GSM8K ni de ninguna otra suite de capacidad en la informacion disponible; las unicas metricas de calidad son las de perplejidad en WikiText-2.

## Requisitos de hardware

- VRAM/RAM: la variante de 8 GB ocupa 5,02 GiB en disco y, con `-c 65536` y KV cache `kv_nq4_h`, el autor reporta ejecucion completa en 8,38 GiB de RAM; con 32k cabria en una GPU de 8 GB.
- La variante de 16 GB (5,54 GiB) esta pensada para maquinas de 12 a 24 GB, donde se puede descargar por completo en GPU con `-ngl 99`.
- GPU recomendadas: el autor no publica una lista de modelos de GPU. Cabria en GPUs consumer de 8 GB (en la variante `8gb`, con contexto reducido) y en cualquier GPU de 16-24 GB para la variante `16gb`. Datos concretos para A100, H100 o RTX 4090 no disponibles.
- Cabe en GPU consumer: si, en las condiciones indicadas por el autor para la variante de 8 GB; no hay mediciones independientes.
- Opciones de despliegue: llama-server del fork vedic-llama.cpp v1.0.0 con flags `-ngl 99 -fa on -ctk kv_nq4_h -ctv kv_nq4_h -c 65536`. Otros runtimes (Ollama, vLLM, TGI) no estan documentados y el esquema de cuantizacion propietario puede no ser reconocido por llama.cpp estandar.
- Latencia y throughput: 27,91 tok/s (`tg128`) para la variante de 8 GB y 26,23 tok/s para la de 16 GB, segun mediciones del autor; no se especifica el hardware utilizado en esas mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion / tamano | Contexto | PPL WikiText-2 | Licencia |
|---|---|---|---|---|---|
| Qwen2.5-14B-Instruct-Vedic (8gb) | 14,77B | Vedic, 5,02 GiB | 32k en 8 GB VRAM; 64k en 8,38 GiB RAM | 6,81 | Apache-2.0 |
| Qwen2.5-14B-Instruct-Vedic (16gb) | 14,77B | Vedic, 5,54 GiB | Hasta 64k segun autor | 5,96 | Apache-2.0 |
| Qwen2.5-14B-Instruct `Q4_K_M` | 14,77B | llama.cpp estandar, 8,37 GiB | Limitado por memoria (desborda 8 GB VRAM) | 4,11 | Apache-2.0 |
| Qwen2.5-14B-Instruct `Q2_K` | 14,77B | llama.cpp estandar, 5,37 GiB | Limitado por memoria | 6,14 | Apache-2.0 |

Alternativas de otros fabricantes de tamano similar (Llama 3.1 8B o Mistral 7B en cuantizacion GGUF) no se comparan aqui porque no hay datos de benchmarks en la informacion proporcionada; las unicas cifras disponibles son las del autor para cuantizaciones del mismo Qwen2.5-14B-Instruct.

## Limitaciones y advertencias

- Repositorio recien creado (27 de diciembre de 2026) con 0 descargas y 0 likes: no hay validacion de la comunidad ni replicacion de las mediciones del autor.
- El esquema de cuantizacion "Vedic" y los tipos `kv_nq4_h` son propietarios del fork vedic-llama.cpp; no se garantiza compatibilidad con llama.cpp mainline, Ollama, vLLM ni TGI, lo que limita su portabilidad en produccion.
- La perplejidad publicada de la variante de 8 GB (6,81) es un 65,7 % superior a la de `Q4_K_M` (4,11), lo que anticipa una degradacion apreciable de calidad en tareas sensibles, especialmente con contextos muy largos.
- La ganancia de velocidad frente a `Q2_K` (+33,9 %) no se acompanha de datos sobre el hardware de prueba, por lo que puede no reproducirse en otras GPUs.
- La afirmacion de "contexto 64k-128k" no esta respaldada con mediciones para 128k; solo el passkey de 32k y la ejecucion con `-c 65536` aparecen documentados.
- Riesgo de alucinacion heredado del modelo base: no hay evaluacion de veracidad ni de sesgos en la informacion disponible.
- Idioma: no se documenta el rendimiento en castellano; el modelo base Qwen2.5 es multilingue pero esta cuantizacion agresiva puede degradar idiomas menos representados en el dataset original.
- Licencia Apache-2.0 permite uso comercial segun los terminos del modelo base, pero el autor no ha publicado una evaluacion legal del artefacto derivado ni terminos adicionales.
- Dependencia de una sola capa de mantenimiento: el codigo del runtime reside en un repositorio personal (`mihirtailoraipm-ux`) con version v1.0.0, sin garantias de soporte continuo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mihirt10/Qwen2.5-14B-Instruct-Vedic-GGUF
- Runtime vedic-llama.cpp v1.0.0: https://github.com/mihirtailoraipm-ux/vedic-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
