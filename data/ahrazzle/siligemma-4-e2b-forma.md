# ahrazzle/SiliGemma-4-E2B-FormA

## Resumen

SiliGemma-4-E2B-FormA (publicado como Gemma-4-E2B-it-A16-BlockH4-ZeroBackpropES-mlabs) es una adaptacion comprimida y de solo texto del modelo instructivo google/gemma-4-E2B-it, desarrollada por ahrazzle / Moissanite Labs (Foundation-0). El checkpoint aplica cuantizacion de celosia A_16 con codigo Extended Hamming [16, 11, 4] y transformadas Block-Hadamard sobre las 276 capas lineales 2D activas del modelo, y anade una adaptacion ligera mediante estrategias de evolucion sin retropropagacion (zero-backprop ES). El objetivo es reducir el peso en disco y permitir la ejecucion en una unica GPU de consumo de 8 GiB manteniendo las tablas de embeddings por capa (PLE) en memoria de CPU.

La relevancia practica del modelo esta en su perfil de despliegue: con 1.876.819.968 pesos cuantizados y un checkpoint de 6,7 GB, el autor reporta ejecucion en una RTX 3080 Laptop con 5.498,0 MiB de VRAM reservada, gracias a mantener 4,375 GiB de embeddings por capa fijados en RAM de host (0 B de VRAM) y a un hub de KV compartido entre capas superiores. Las torres de vision y audio se omiten, de modo que el modelo es exclusivamente de texto.

La ficha se basa en la model card y en los metadatos del Hub. No hay informacion publicada sobre composicion del dataset de entrenamiento ni sobre resultados de benchmarks estandar comparables (MMLU, HumanEval, GSM8K en formato oficial); los datos disponibles son metricas de NLL y Pass@1 sobre WikiText-2, Countdown y GSM8K out-of-distribution reportadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, base google/gemma-4-E2B-it) con embeddings por capa (PLE), hub de KV compartido y cuantizacion de celosia A_16 Block-H4 |
| Parametros totales | 3.914.129.083 (metadatos del Hub); 1.876.819.968 pesos cuantizados en las 276 lineales 2D activas |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizacion lineal A_16 Block-H4: vectores de 16 elementos en A_16 = 2Z^16 + C_[16,11,4], g=128, k_bits=4, R^2=5213, esfera L2 mas desbordamiento CSR disperso (qov_*); 5,1296 bpw en lineales cuantizadas |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (heredada de google/gemma-4-E2B-it) |
| Formato de pesos | safetensors (contenedor A16-HF-v1, H1_L10_27_Anchor, seed=1753); checkpoint de 6.707.744.322 B |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it y conserva su esqueleto transformer decoder-only, pero introduce varias modificaciones estructurales. Las 276 capas lineales 2D activas se cuantizan a la celosia A_16 = 2Z^16 + C_[16,11,4], con codigo Extended Hamming [16, 11, 4], transformadas Block-Hadamard con g=128 y k_bits=4, mas un mecanismo de desbordamiento CSR disperso para los residuos fuera de la esfera L2. Ademas, se podan 60 tensores KV estructuralmente muertos (20 x (k_proj, v_proj, k_norm), 18.880.512 parametros) en las capas L15..L34.

La matriz embed_tokens_per_layer (262.144 x 8.960 en BF16, 4.375 GiB) se mantiene fijada en RAM de CPU y se transmite a la GPU a razon de 17.920 B por token, de modo que no consume VRAM. Las capas superiores L15..L34 comparten las claves y valores de cinco capas medias (L10..L14), formando un hub de KV de 20 consumidores. Las primeras 10 capas congeladas (L0..L9) se calculan una sola vez y se reutilizan (prefix hoisting), lo que produce una aceleracion de 1,265x a 1,266x con 0,0 de error maximo absoluto en logits. La adaptacion se realiza con estrategias de evolucion sin retropropagacion (zero-backprop ES); no se proporcionan datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset, y no se menciona RLHF ni DPO.

Un detalle critico de funcionamiento es el anclaje explicito del token de inicio: el tokenizer debe anteponer el token bos_token_id = 2, o el modelo pierde contexto de forma severa (la NLL de WikiText-2 pasa de 4,648381 a 11,101388).

## Capacidades

- Generacion de texto conversacional en ingles, con pipeline text-generation y soporte de plantilla de chat de la familia Gemma.
- Razonamiento y resolucion de problemas de varios pasos: el autor reporta resultados en Countdown (11,72% Pass@1) y GSM8K out-of-distribution (43,75% Pass@1).
- Generacion de codigo y matematicas: no hay evaluaciones especificas publicadas para este checkpoint.
- Capacidades de vision y audio: no disponibles; las torres correspondientes se omiten y el modelo es solo de texto.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el comportamiento de chat se hereda del modelo base.
- Capacidades multilingues: limitadas al ingles segun el campo language del Hub.
- Modo thinking y etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en portatil con GPU de 8 GiB: el checkpoint esta disenado para ejecutarse en una RTX 3080 Laptop con 5.498,0 MiB de VRAM reservada, manteniendo los embeddings por capa en RAM de host; es adecuado para prototipado local y demos sin acceso a GPU de datacenter.
- Chat conversacional en ingles de baja latencia: el prefix hoisting de L0..L9 y el hub de KV compartido reducen el coste por token en peticiones con prefijos repetidos, lo que encaja en asistentes conversacionales con system prompt estable.
- Razonamiento aritmetico y tareas tipo Countdown: el modelo obtiene 11,72% Pass@1 en Countdown, por lo que puede usarse en entornos educativos o de evaluacion de razonamiento donde se acepta una tasa de acierto moderada.
- Evaluacion de tecnicas de cuantizacion: al publicar metricas de NLL antes y despues de la adaptacion (WikiText-2 de 5,116801 a 4,945025), sirve como referencia para investigadores que comparan cuantizacion de celosia y ES sin retropropagacion.
- Generacion de texto en pipelines de transformers: se carga con from_pretrained en transformers >= 5.0 y torch >= 2.3, por lo que se integra en flujos existentes de Hugging Face sin motores propietarios.
- Investigacion sobre eficiencia de memoria: el mecanismo de embeddings fijados en CPU (0 B de VRAM, 17.920 B/token) es un caso de estudio replicable para reducir huella de VRAM en modelos con tablas de embedding grandes.
- Fine-tuning ligero o adaptacion con ES: el enfoque zero-backprop ES permite explorar ajustes sin memoria de gradientes, util en entornos con VRAM limitada.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia (base A_16 congelado) |
|---|---|---|
| WikiText-2 NLL | 4,945025 | 5,116801 |
| Countdown NLL | 1,240732 | 1,397878 |
| Countdown Pass@1 | 11,72% | 10,94% |
| GSM8K out-of-distribution NLL | 1,681543 | No disponible |
| GSM8K out-of-distribution Pass@1 | 43,75% | No disponible |
| WT2_test[0] NLL con bos=2 | 4,648381 | 11,101388 (sin bos) |
| Countdown_test[:16] NLL con bos=2 | 1,325589 | 2,376752 (sin bos) |
| Aceleracion por prefix hoisting | 1,265x - 1,266x | No disponible |
| Error maximo absoluto en logits (hoisting) | 0,0 | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K en formato oficial) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 5.498,0 MiB de pico reservado en el entorno de referencia (RTX 3080 Laptop), con 0 B de VRAM para los embeddings por capa, que residen en RAM de host.
- Memoria de host adicional: 4.375 GiB para la tabla embed_tokens_per_layer en BF16.
- GPU recomendadas: el autor valida en una RTX 3080 Laptop (sm_86); existe un hermano nativo CUDA para sm_86. No hay datos publicados para A100, H100 ni otras GPU de datacenter.
- Cabe en GPU de consumo: si, en una GPU de 8 GiB con al menos 4,4 GiB de RAM libre en el sistema.
- Opciones de despliegue: transformers >= 5.0 con torch >= 2.3 mediante from_pretrained y el cargador incluido (Form A); el tag endpoints_compatible indica compatibilidad con endpoints. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta una aceleracion relativa de 1,265x a 1,266x por prefix hoisting.
- Requisitos de version: torch >= 2.3 y transformers >= 5.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliGemma-4-E2B-FormA | 3.914.129.083 totales; 1.876.819.968 cuantizados | No disponible | WT2 NLL 4,945025; GSM8K OOD Pass@1 43,75% | Apache 2.0 | Hugging Face, transformers |
| google/gemma-4-E2B-it (base) | No disponible | No disponible | Referencia del autor: WT2 NLL 5,116801; Countdown Pass@1 10,94% | Apache 2.0 | Hugging Face |
| Gemma-4-E2B-it-A16-BlockH4-CUDA-sm86-Native-mlabs (Form B) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face, kernels CUDA sm_86 |

No se dispone de datos de benchmarks ni de contexto para comparar con otras familias de modelos del mismo tamano.

## Limitaciones y advertencias

- Solo texto: las torres de vision y audio se omiten, por lo que no admite entradas de imagen ni audio pese a la etiqueta image-text-to-text del Hub.
- Solo ingles: el campo language declara unicamente en; el rendimiento en otros idiomas no esta evaluado.
- Anclaje obligatorio del token BOS: si no se antepone bos_token_id = 2, la NLL de WikiText-2 empeora de 4,648381 a 11,101388; cualquier integracion debe garantizar este comportamiento del tokenizer.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion.
- Licencia: Apache 2.0 heredada de google/gemma-4-E2B-it; el uso comercial esta permitido segun esa licencia, pero conviene revisar los terminos del modelo base.
- Dependencias de version estrictas: requiere transformers >= 5.0 y torch >= 2.3, lo que puede excluir entornos con versiones anteriores.
- Cargador personalizado: el checkpoint usa un contenedor A16-HF-v1 con cargador incluido; no es un safetensors estandar y puede no funcionar en herramientas que no ejecuten el codigo del repositorio.
- Variantes agresivas descartadas: el autor indica que las variantes mas agresivas de cuantizacion fueron falsadas en sus propias pruebas de aceptacion, por lo que se publica la variante conservadora.
- Rendimiento modesto en razonamiento: 11,72% Pass@1 en Countdown y 43,75% Pass@1 en GSM8K OOD no son suficientes para tareas de razonamiento critico sin verificacion.
- Sesgos: no se documentan analisis de sesgos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SiliGemma-4-E2B-FormA
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia del modelo base: https://huggingface.co/google/gemma-4-E2B-it/blob/main/LICENSE
- Repositorio GitHub (motores Form A y Form B): https://github.com/Moissanite-Labs/gemma
- Coleccion del autor: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Hermano nativo CUDA sm_86 (Form B): https://huggingface.co/ahrazzle/Gemma-4-E2B-it-A16-BlockH4-CUDA-sm86-Native-mlabs
- Perfil del autor: https://huggingface.co/ahrazzle
