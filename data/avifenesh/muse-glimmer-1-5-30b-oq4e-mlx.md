# Avifenesh/Muse-Glimmer-1.5-30B-oQ4e-MLX

## Resumen

Muse-Glimmer-1.5-30B-oQ4e-MLX es una cuantizacion de 4 bits en precision mixta del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario Avifenesh para el framework MLX de Apple. El modelo original es un image-text-to-text de 30.000 millones de parametros con torre de vision, y esta version lo comprime a 16,55 GiB en disco manteniendo la torre de vision cuantizada de Meta sin modificaciones.

La relevancia de esta ficha radica en que el autor publica mediciones reproducibles frente al BF16: una divergencia KL de 0,0343 y un 94,09% de coincidencia en el token top-1, frente a 0,0559 y 92,30% del INT4 oficial de Meta al mismo tamano. Es, por tanto, una alternativa de cuantizacion calibrada orientada a ejecucion local en Macs con memoria unificada, con soporte de decodificacion especulativa mediante un drafter DFlash-2 y cache KV de 8 bits.

El contexto maximo no se declara de forma explicita en la model card, aunque las mediciones incluyen sesiones de 988K tokens, lo que indica una ventana de al menos 1M de tokens en la practica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de vision; detalles internos del backbone no disponibles |
| Parametros totales | ~30B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no declarada; se han medido sesiones de hasta 988K tokens |
| Tipos de cuantizacion | 4 bits en precision mixta (oQ4e): base 4 bits con grupo 128, 98 modulos sensibles a 5 bits y 5 modulos a 6 bits con grupo 64; torre de vision INT4 de Meta |
| Idiomas soportados | no disponible (la evaluacion cubre 8 idiomas sin especificarlos) |
| Licencia | Apache 2.0 (licencia y politica de uso de Meta, sin cambios) |
| Formato de pesos | MLX safetensors (libreria `mlx`), 16,55 GiB en disco |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B (revision 4bc2b405) |
| Revision de la torre de vision | meta-models/Muse-Glimmer-1.5-30B-INT4 (revision a40eef96) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Meta que procesa entrada de imagen y texto y genera texto conversacional. Esta publicacion no entrena el modelo: cuantiza los pesos BF16 del language model con el cuantizador calibrado de precision mixta oQ4e de oMLX, que aplica 4 bits con grupo 128 como base y eleva a 5 y 6 bits (grupo 64) los 103 modulos identificados como sensibles. La torre de vision se injerta desde la release INT4 oficial de Meta mediante `myron quant graft-glimmer-vision`, con codigos byte a byte identicos a los de Meta.

La calibracion se documenta en `oq_imatrix_report.json` y el injerto de vision en `myron-graft.json`, con hashes de ficheros. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La innovacion tecnica destacable es la propia cuantizacion calibrada: el autor reporta una KL a BF16 de 0,0343 frente a 0,0559 del INT4 entrenado de Meta, con perplexity de 4,082 frente a 4,137, medido sobre 32.704 posiciones retenidas de prosa, codigo, 8 idiomas y tool calls.

## Capacidades

- Generacion de texto conversacional multi-turno con ventanas de contexto muy largas (medidas hasta 988K tokens).
- Entrada de imagen: la model card indica verificacion sobre tarjetas de layout, lectura de texto, posiciones, colores e imagenes anchas y altas.
- Tool calling y function calling, incluidos en el conjunto de evaluacion de calidad.
- Razonamiento multi-paso y uso como agente conversacional.
- Capacidades multilingues: la evaluacion cubre 8 idiomas, aunque no se listan.
- Decodificacion especulativa mediante el drafter DFlash-2 (`Avifenesh/Muse-Glimmer-1.5-30B-INT4-assistant-MLX-g128`).
- Cache KV cuantizada a 8 bits (formato affine8) con cache SSD persistente de sesiones.
- No verificado: entrada de video.

## Casos de uso

- Asistente local en Mac con 48-64 GB de memoria unificada: el modelo carga en unos 20 GB con el drafter y permite conversaciones privadas sin salida a la nube, con hasta 41,6 tok/s en una sesion.
- Analisis de documentos extensos: con 8-bit KV (6,4 GB por millon de tokens) y cache SSD, un prompt de 988K tokens se procesa una vez (2 h 04 min en frio) y los turnos siguientes responden en 7,4 s.
- Lectura y extraccion de informacion de imagenes: la torre de vision permite procesar capturas, diagramas y tarjetas de layout para extraer texto, posiciones y colores.
- Agentes con tool calling: el modelo esta evaluado en tool calls y puede integrarse en flujos de funcion calling para automatizacion de tareas.
- Generacion y revision de codigo en local: el conjunto de evaluacion incluye codigo, y la cuantizacion preserva el 94,09% de coincidencia top-1 con BF16.
- Servidor multiusuario en una sola maquina: tres sesiones simultaneas alcanzan hasta 32,9 tok/s cada una en prompts cortos y 17-18 tok/s de mediana con un documento de 64K tokens.
- Procesamiento por lotes de prompts largos con cache persistente: sesiones almacenadas en disco que sobreviven a reinicios del servidor (10,8 s de recuperacion con carga de modelo incluida).

## Benchmarks y rendimiento

Calidad frente al BF16 sobre 32.704 posiciones retenidas (prosa, codigo, 8 idiomas, tool calls):

| Modelo | KL a BF16 | Mismo token top-1 | Perplexity |
|---|---|---|---|
| BF16 | 0 | 100% | 3,999 |
| Meta INT4 tal como se entreno | 0,0559 | 92,30% | 4,137 |
| Este repo (oQ4e) | 0,0343 | 94,09% | 4,082 |

Rendimiento medido en M5 Pro, 64 GB, oMLX 0.8.7 con los cambios abiertos #6641 y #6651, MLX 0.32.5:

| Escenario | Resultado |
|---|---|
| Una sesion, con drafter DFlash-2 y KV 8 bits | hasta 41,6 tok/s |
| Una sesion, solo con #6641, KV nativo | 40,5 tok/s |
| Una sesion, solo con #6641, KV 8 bits | 27,5 tok/s |
| Tres sesiones simultaneas, prompts cortos | hasta 32,9 tok/s cada una (mediana 28) |
| Tres sesiones simultaneas, documento de 64K | hasta 20,3 tok/s (mediana 17-18) |
| oMLX 0.8.7 sin los cambios (tres sesiones) | ~13 y ~12 tok/s |
| Prefill en frio de 988K tokens, KV 8 bits | hasta 133 tok/s, 2 h 04 min, 29 GB de memoria |
| Decode a 988K de profundidad | hasta 15,2 tok/s con #6651, 11,4 sin |
| Tres sesiones de 988K simultaneas | 45 GB de pico, hasta 7,2 tok/s cada una |
| Fix #6641 sobre import INT4 grupo 128 | de 22,6 a 45,1 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: unos 20 GB cargados con el drafter; pesos y KV de tres sesiones de 988K suman 39 GB; pico de 45 GB con los cambios de oMLX y 60 GB sin ellos.
- Cache KV: 6,4 GB por millon de tokens en 8 bits; la cache SSD de una sesion de 988K ocupa 46 GB en disco.
- GPU recomendadas: el autor solo ha medido en Apple Silicon (M5 Pro, 64 GB). No hay datos para A100, H100 ni RTX 4090.
- Encaje en 48 GB: no verificado directamente; el autor estima dos sesiones de 1M tokens o tres de unos 750K, con el limite de memoria GPU elevado (`iogpu.wired_limit_mb`).
- Despliegue: exclusivamente MLX (libreria `mlx`, oMLX 0.8.7 o superior). No hay pesos GGUF ni soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ver tabla de benchmarks; requiere los cambios #6641, #6651 y el cambio de cache corta para alcanzar las cifras maximas. Hay un motor precompilado en el release `glimmer15-recipe-2` (macOS 15+, Python 3.12).
- Ajustes de ejecucion: drafter DFlash-2 como draft model, cuantizacion de draft en carga desactivada, KV affine8 a 8 bits, skip-last desactivado, directorio de cache SSD, temperatura 1.0, top_p 0.95, top_k 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad vs BF16 | Licencia | Formato |
|---|---|---|---|---|---|
| Este repo (oQ4e-MLX) | ~30B | no declarado (medido hasta 988K) | KL 0,0343, top-1 94,09% | Apache 2.0 | MLX safetensors, 16,55 GiB |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | ~30B | no disponible | KL 0,0559, top-1 92,30% | Apache 2.0 | safetensors INT4 |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | ~30B | no disponible | referencia (KL 0, PPL 3,999) | Apache 2.0 | safetensors BF16 |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce deriva frente a BF16: 94,09% de coincidencia top-1, es decir, aproximadamente un 6% de posiciones donde el token mas probable difiere.
- La decodificacion especulativa con el drafter sigue al greedy sin drafter hasta el primer empate entre los dos tokens mas probables; en tres prompts, dos divergen en un empate a menos de dos pasos BF16 de los logits.
- Las cifras de rendimiento dependen de cambios no fusionados en oMLX (#6641, #6651, cache corta); con oMLX 0.8.7 estandar el rendimiento cae a unos 13 y 12 tok/s en tres sesiones.
- No se ha probado en un Mac de 48 GB; las estimaciones de encaje son del autor y no verificadas.
- La entrada de video no esta verificada.
- El chat template inserta la fecha actual al inicio de cada prompt, lo que invalida sesiones almacenadas al cambiar de dia; hay que pasar `current_date` como cadena vacia para evitarlo.
- No se declaran los idiomas soportados ni sesgos conocidos.
- La licencia Apache 2.0 y la politica de uso son las de Meta, sin cambios; deben revisarse `LICENSE` y `USAGE_POLICY.md` antes de uso comercial.
- El recuento de parametros de 30B no esta verificado por el autor del repo.
- El modelo solo es ejecutable en el ecosistema MLX/Apple Silicon; no hay ruta de despliegue en GPU NVIDIA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Avifenesh/Muse-Glimmer-1.5-30B-oQ4e-MLX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Release INT4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Drafter DFlash-2: https://huggingface.co/Avifenesh/Muse-Glimmer-1.5-30B-INT4-assistant-MLX-g128
- Motor precompilado (recipe 2): https://github.com/avifenesh/omlx/releases/tag/glimmer15-recipe-2
- PR oMLX #6641: https://github.com/jundot/omlx/pull/6641
- PR oMLX #6651: https://github.com/jundot/omlx/pull/6651
- Herramienta myron: https://github.com/avifenesh/myron
