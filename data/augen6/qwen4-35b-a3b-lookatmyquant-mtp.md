# augen6/Qwen4-35B-A3B-LookAtMyQuant-mtp

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-mtp es un paquete de pesos del cabezal de prediccion multi-token (MTP) nativo del modelo Qwen/Qwen4-35B-A3B, comprimido a 3 bits mediante la tecnica de cuantizacion en trellis de filas rotadas (`rtr3`) del runtime LookAtMyQuant. Lo publica el usuario augen6 en Hugging Face y no es un modelo completo, sino un componente auxiliar de decodificacion especulativa que acelera la inferencia del modelo base cuando se ejecuta con la libreria LookAtMyQuant (version 0.7.0 o superior).

El paquete pesa 373,6 MB, frente a los 1,72 GB del cabezal MTP original en BF16 (4,6 veces menos) y frente a los 490 MB de un cabezal MTP cuantizado a 4 bits en GGUF (24% menos). Segun las mediciones del autor en una NVIDIA H100, mantiene una aceptacion practicamente identica a la version de 16 bits (3,054 tokens por paso de verificacion frente a 3,048) y eleva la velocidad de decodificacion greedy de 63,30 a 84,67 tokens/s a profundidad 3, un factor de 1,34x.

Es relevante porque demuestra que es posible comprimir agresivamente el cabezal MTP de un modelo MoE de 35B parametros totales sin degradar la aceptacion del decodificador especulativo, reduciendo el coste en memoria y en ancho de banda. El modelo base Qwen4-35B-A3B es un MoE de la familia Qwen4; los detalles completos de arquitectura y entrenamiento del modelo base no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal Multi-Token Prediction (MTP) sobre modelo base MoE Qwen4-35B-A3B; cuantizacion en trellis de filas rotadas (`rtr3`) |
| Parametros totales | no disponible (el paquete ocupa 373,6 MB en disco) |
| Parametros activos | no disponible (el modelo base es MoE de 35B totales y ~3B activos, segun la nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (`rtr3`, trellis rotado); el autor compara con 4 bits GGUF `Q4_K` y con BF16 de 16 bits |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | pesos propios del runtime LookAtMyQuant (no safetensors ni GGUF estandar) |

## Arquitectura y entrenamiento

El artefacto es el cabezal MTP nativo de Qwen4-35B-A3B, no un modelo entrenado desde cero. El autor no entrena pesos nuevos: comprime los pesos originales del cabezal MTP mediante una representacion en trellis de filas rotadas a 3 bits (`rtr3`), una variante mas agresiva que la `rtr2` (273 MB) y la `rtr4` (474,3 MB) tambien evaluadas. El cabezal MTP de Qwen4 ejecuta, por cada paso de borrador, una capa de atencion dispersa y una capa MoE de 256 expertos, lo que explica por que supera ampliamente a un borrador Eagle-3 de dos capas densas pese a ser mas pequeno en aceptacion por paso.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es la propia cuantizacion del cabezal especulativo: el autor reporta que la aceptacion a 3 bits iguala a la de 16 bits (84,6% en paso 1, 68,4% en paso 2 y 52,4% en paso 3, frente a 83,4%, 68,3% y 53,1% del BF16). El decodificador especulativo funciona tanto en modo greedy (`--temp 0`) como con muestreo por rechazo sin perdida (Leviathan-Chen) con `temp=1.0, top_p=0.95, top_k=20`.

## Capacidades

- Aceleracion de decodificacion especulativa del modelo base Qwen4-35B-A3B mediante prediccion multi-token.
- Compatibilidad con decodificacion greedy y con muestreo por rechazo sin perdida (lossless).
- Carga automatica en el runtime LookAtMyQuant 0.7.0 o superior para los tiers completos de Qwen4 (`11.8GB`, `14.0GB`, `18.6GB` y sus ediciones `-FullTable`).
- Soporte de activacion manual (`--mtp`) en las divisiones de streaming a disco para moviles (`3.5-17.1GB` y `5.3-17.5GB`).
- Ejecucion en NVIDIA CUDA y en Apple Silicon mediante MLX.
- API de Python (`runtime_cuda`) con `open_model`, `stream_tokens` y `eos_ids` para integracion en pipelines propios.
- No es un modelo generativo autonomo: hereda las capacidades del modelo base Qwen4-35B-A3B, no descritas en la informacion disponible.

## Casos de uso

- Servicio de inferencia de baja latencia en produccion: desplegar Qwen4-35B-A3B con este cabezal MTP reduce el tiempo por token en un 34% en H100 a profundidad 3, lo que mejora el tiempo hasta el primer token completo en asistentes conversacionales.
- Razonamiento matematico interactivo: el autor demuestra el modelo con prompts de aritmetica paso a paso ("What is 17 times 23? Show the steps.") y sistemas de ecuaciones; la aceleracion especulativa es especialmente util en cadenas de razonamiento largas donde cada token cuenta.
- Generacion de codigo en pipelines de CI/CD: con profundidad 3 y aceptacion del 84,6% en el primer paso, acelera la generacion de parches y revisiones de codigo en herramientas de desarrollo integradas.
- Despliegue en estaciones de trabajo con una sola GPU: el conjunto completo cabe en 15,70 GB de VRAM en H100 con el tier de 14,0 GB, lo que permite ejecutar el modelo en GPUs de gama profesional sin cluster.
- Prototipado en Apple Silicon: la ruta MLX permite probar el modelo acelerado en portatiles Mac antes de pasar a produccion en CUDA.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia reproducible para investigadores que comparan trellis de 3 bits frente a GGUF `Q4_K` y BF16 en cabezales especulativos.
- Streaming en dispositivos con memoria limitada: las divisiones moviles con `--mtp` permiten activar la aceleracion manteniendo un pico de RAM estricto.

## Benchmarks y rendimiento

Mediciones del autor en una NVIDIA H100 80 GB con el tier `Qwen4-35B-A3B-LookAtMyQuant-14.0GB` y `lookatmyquant v0.7.0`, sobre seis prompts retenidos (matematicas, iteradores de Python, logica, geometria, revision de codigo y un ledger de atencion comprimida de 3.127 tokens; 256 tokens por prompt, 1.536 tokens por brazo, decodificacion greedy):

| Brazo especulativo | Tamano (MB) | Profundidad | Acept. paso 1 | Acept. paso 2 | Acept. paso 3 | Tokens por verificacion | Velocidad (tok/s) | Aceleracion | VRAM pico (GB) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Objetivo sin MTP | 0,0 | 0 | — | — | — | 1,000 | 63,30 | 1,00x | 14,89 |
| Eagle-3 4 bits antiguo | 51,9 | 1 | 43,0% | — | — | 1,430 | 59,44 | 0,94x | 15,48 |
| Eagle-3 4 bits antiguo | 51,9 | 3 | 37,7% | 16,1% | 4,3% | 1,581 | 43,44 | 0,69x | 15,45 |
| MTP nativo BF16 | 1.717,3 | 3 | 83,4% | 68,3% | 53,1% | 3,048 | 70,64 | 1,12x | 16,98 |
| MTP nativo `rtr2` | 273,0 | 3 | 82,6% | 65,8% | 53,0% | 3,014 | 84,47 | 1,33x | 15,60 |
| MTP nativo `rtr3` (este repo) | 373,6 | 1 | 87,0% | — | — | 1,870 | 86,94 | 1,37x | 15,70 |
| MTP nativo `rtr3` (este repo) | 373,6 | 3 (por defecto) | 84,6% | 68,4% | 52,4% | 3,054 | 84,67 | 1,34x | 15,70 |
| MTP nativo `rtr3` (este repo) | 373,6 | 4 | 83,3% | 67,6% | 53,2% | 3,459 | 73,13 | 1,16x | 15,70 |
| MTP nativo `rtr4` | 474,3 | 3 | 83,6% | 68,4% | 53,0% | 3,050 | 82,53 | 1,30x | 15,80 |

Verificacion adicional en instalacion limpia desde los pesos publicados (3 prompts de razonamiento, tier `14.0GB`):

| Modo de muestreo | Sin MTP (tok/s) | Con MTP `rtr3` (tok/s) | Aceleracion | Acept. paso 1 | Acept. paso 2 | Acept. paso 3 | Tokens por verificacion | VRAM pico (GB) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Greedy (`temp=0`) | 63,88 | 74,66 | 1,17x | 82,1% | 64,1% | 46,2% | 2,923 | 15,64 |
| Thinking por defecto (`temp=1.0, top_p=0.95, top_k=20`) | 63,52 | 69,51 | 1,09x | 80,2% | 61,6% | 47,2% | 2,890 | 15,61 |

No se han publicado resultados de benchmarks de calidad del modelo base (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 15,70 GB de pico en H100 con el tier `14.0GB` del modelo base mas este cabezal MTP; el cabezal solo ocupa 373,6 MB.
- GPU recomendadas: NVIDIA H100 80 GB (medido por el autor); cualquier GPU CUDA con al menos 16 GB de VRAM para el tier `14.0GB`.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (por ejemplo RTX 4080/4090 de 16-24 GB) para los tiers reducidos; los tiers completos de 18,6 GB requieren 24 GB o mas.
- Opciones de despliegue: runtime LookAtMyQuant (`>= 0.7.0`) con backend CUDA (`pip install "lookatmyquant[cuda]"`) o MLX en Apple Silicon; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 84,67 tok/s en greedy a profundidad 3 en H100 (frente a 63,30 sin MTP); 69,51 tok/s con muestreo thinking por defecto (frente a 63,52).
- El cabezal MTP se carga automaticamente en los tiers completos de Qwen4 y requiere `--mtp` explicito en las divisiones moviles.

## Comparativa con modelos similares

| Modelo / artefacto | Tipo | Tamano | Profundidad | Tokens por verificacion | Velocidad en H100 (tok/s) | Licencia |
|---|---|---:|---:|---:|---:|---|
| Este repo (MTP `rtr3`) | Cabezal MTP 3 bits | 373,6 MB | 3 | 3,054 | 84,67 | no disponible |
| MTP nativo BF16 | Cabezal MTP 16 bits | 1.717,3 MB | 3 | 3,048 | 70,64 | no disponible |
| MTP nativo `rtr2` | Cabezal MTP 2 bits | 273,0 MB | 3 | 3,014 | 84,47 | no disponible |
| Eagle-3 4 bits | Borrador denso | 51,9 MB | 3 | 1,581 | 43,44 | no disponible |
| GGUF `Q4_K` MTP | Cabezal MTP 4 bits | 490 MB | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base Qwen4-35B-A3B y el runtime LookAtMyQuant 0.7.0 o superior; no funciona con vLLM, llama.cpp ni Ollama.
- Solo declara soporte de ingles; no se documentan capacidades multilingues.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial; debe verificarse en el repositorio del modelo base Qwen/Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia; no hay validacion independiente de las mediciones del autor.
- Las cifras de rendimiento proceden exclusivamente de una H100 y de seis prompts; el comportamiento en otras GPU o cargas puede diferir.
- La profundidad 4 degrada el rendimiento (73,13 tok/s) frente a la profundidad 3; el autor recomienda 3 como valor por defecto.
- El modo thinking con muestreo por defecto reduce la aceleracion a 1,09x, muy por debajo del 1,34x en greedy.
- Riesgo de alucinacion y sesgos: heredados del modelo base Qwen4-35B-A3B; no se documentan en la informacion disponible.
- El paquete usa un formato de pesos propietario del runtime, no safetensors ni GGUF estandar, lo que limita la portabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/augen6/Qwen4-35B-A3B-LookAtMyQuant-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tier de 14,0 GB usado en las mediciones: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB
- Runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
