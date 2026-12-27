# arbicity/Qwen3.8-27B-arbi-4.05bpw

## Resumen

Qwen3.8-27B-arbi-4.05bpw es una version cuantizada en 4,05 bits por peso (bpw) del modelo Qwen3.8-27B, publicada por el usuario arbicity dentro del ecosistema de su propio motor de inferencia, `arbi-serve`. La cuantizacion emplea un esquema **arbi 2D L=16 trellis** con codebook `w20lloyd-tb`, rotacion Walsh-Hadamard en bloques de 128 y asignacion de tasa por capas guiada por la curvatura hessiana, con el objetivo de reducir la huella de memoria sin degradar la fidelidad respecto al profesor en BF16.

El modelo esta pensado para desplegar un LLM de gran contexto en GPU de consumo de 24 GB (RTX 4090, RTX A5000), donde deja mas de 10 GiB libres para cache KV calibrada. Su principal argumento tecnico es la divergencia KL frente al profesor BF16 (`0,02756`), un 16,4% inferior a la de EXL3 a 4,00 bpw (`0,03297`) sobre un conjunto de evaluacion de 1.101 secuencias y 558.201 posiciones de token.

Es relevante porque combina cuantizacion de precision mixta a nivel de grupo con calibracion de KV cache autocontenida en el propio repositorio (`kv_calibration.json`), algo poco habitual en publicaciones de cuantizaciones comunitarias. El repositorio pesa 15,5 GB y los metadatos del Hub reportan 14.978.187.501 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con proyecciones recurrentes GDN; cuantizacion trellis 2D con rotacion Walsh-Hadamard (bloque 128) |
| Parametros totales | 14.978.187.501 (pesos reportados en metadatos del Hub; el nombre del repo indica 27B, dato no coherente con los metadatos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el tag `long-context` esta presente y el motor escala el contexto segun VRAM) |
| Tipos de cuantizacion | arbi 2D trellis L=16, 4,05 bpw efectivos (grupos a 3,5 / 4,0 / 4,5 bpw), LM head a 4,5 bpw, embeddings en 8 bits con escalado por grupo, capas GDN `in_proj_a`/`in_proj_b` en denso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `arbi-serve`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de `Qwen3.8-27B`, no un entrenamiento propio: el autor no aporta datos de preentrenamiento, numero de tokens, composicion del dataset ni fases de RLHF/DPO. Lo que si se documenta es la arquitectura de cuantizacion. En lugar de quants planos por capa o bloques escalares tipo GGUF, `arbi` asigna tasas fraccionarias por grupo de sensibilidad (registradas en `rates.json`) usando curvatura hessiana de segundo orden y busqueda Viterbi exacta con ventana tail-biting de 20 bits.

La distribucion sobre 257 grupos es: 20 grupos a 3,5 bpw (`R7`), 157 a 4,0 bpw (`R8`) y 80 a 4,5 bpw (`R9`). La LM head va a 4,5 bpw (683 MiB) y las embeddings a 8 bits por grupo (1.288 MiB). Las capas de proyeccion recurrente GDN (`in_proj_a`, `in_proj_b`) se mantienen densas para no degradar el estado recurrente. El codebook `w20lloyd-tb` se entrena con Lloyd y la busqueda exacta corre en CUDA, con salida INT8 en una sola MMA para prefill. La rotacion Walsh-Hadamard reduce valores atipicos antes de la cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Soporte de contexto largo declarado mediante el tag `long-context`; el tamano exacto de ventana no esta publicado.
- Razonamiento, codigo y matematicas: capacidades heredadas del modelo base Qwen3.8-27B, no verificadas en la model card con datos propios.
- Tool calling y function calling: no documentado en la model card.
- Uso como agente y razonamiento multi-paso: no documentado en la model card.
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Capacidades especiales: etiquetas think del modelo base no confirmadas; el autor no menciona modo de razonamiento explicito, vision ni audio.
- Interoperabilidad: exposicion de endpoints compatibles con OpenAI (`/v1/chat/completions`, `/v1/responses`) y Anthropic (`/v1/messages`) a traves de `arbi-serve`.

## Casos de uso

- Despliegue en GPU de consumo de 24 GB: el peso ocupa aproximadamente 13,4 GiB (11.738 MiB en capas transformer, 683 MiB de LM head, 1.288 MiB de embeddings), dejando mas de 10 GiB para cache KV, lo que permite servir un modelo de gran contexto en una RTX 4090 o A5000 sin recurrir a cuantizacion de 3 bits.
- Asistentes conversacionales de contexto largo: la cache KV calibrada (`tkv`, cargada desde `kv_calibration.json`) y el margen de VRAM permiten mantener conversaciones de muchos turnos con historial extenso en una sola GPU.
- Sustitucion de EXL3 4,00 bpw en motores compatibles: con una divergencia KL un 16,4% inferior sobre evaluacion de vocabulario completo, el modelo es candidato directo en despliegues que ya usan un motor de cuantizacion de 4 bits y quieren mejorar fidelidad sin cambiar el presupuesto de memoria.
- Servicio de API compatible con OpenAI y Anthropic: `arbi-serve` expone `/v1/chat/completions`, `/v1/responses` y `/v1/messages`, por lo que puede colocarse detras de clientes y frameworks existentes sin adaptadores propios.
- Prototipado rapido sin instalacion: el arranque con `uvx arbi-serve arbicity/Qwen3.8-27B-arbi-4.05bpw` o el contenedor Docker `registry.arbicity.com/arbi-serve` permite levantar el modelo en un solo comando para evaluacion tecnica.
- Servidores multi-cliente con concurrencia ajustada: `arbi-serve` dimensiona contexto y concurrencia a partir de la VRAM disponible, lo que simplifica el ajuste de capacidad en hardware heterogeneo.
- Evaluacion de cuantizaciones y benchmarking de motores: el repositorio incluye calibraciones y tasas por capa que sirven para reproducir la comparativa KL frente a BF16 y EXL3.

## Benchmarks y rendimiento

Unica metrica publicada: divergencia KL de vocabulario completo frente al profesor BF16 sobre 1.101 secuencias y 558.201 posiciones de token, con un scorer congelado.

| Cuantizacion / motor | Precision efectiva | KL held-out (↓) | Relativo vs EXL3 4.00 nativo |
|---|---:|---:|---:|
| arbi 4,05 bpw (`w20lloyd-tb`, este repo) | 4,05 bpw | 0,02756 | −16,4% |
| EXL3 4,00 bpw (`SCP_4.00`, `arbi-serve`) | 4,00 bpw | 0,03289 | −0,2% |
| EXL3 4,00 bpw (`SCP_4.00`, `exllamav3 1.7.4`) | 4,00 bpw | 0,03297 | línea base |

Intervalo de confianza al 95% emparejado frente a EXL3 4,00 bpw nativo: −16,27% [−20,57%, −11,90%] global; excluyendo las filas de chat, −4,90% [−10,69%, +1,28%].

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para los pesos: aproximadamente 13,4 GiB en GPU (11.738 MiB capas transformer + 683 MiB LM head + 1.288 MiB embeddings), a 4,05 bpw efectivos.
- GPU recomendadas: RTX 4090 o RTX A5000 de 24 GB segun el propio autor, con mas de 10 GiB libres para cache KV calibrada. Para contextos muy largos o mayor concurrencia, GPU profesionales de 40-80 GB (A100, H100) ofrecen margen adicional.
- Cabe en GPU de consumo: si, en RTX 4090 de 24 GB; el margen dependera de la longitud de contexto efectiva, que no se especifica.
- Opciones de despliegue: `arbi-serve` (CLI via `uvx`, imagen Docker `registry.arbicity.com/arbi-serve`), con endpoints OpenAI y Anthropic. El formato propietario de pesos `arbi-serve` no indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo menciona salida INT8 en una unica MMA para prefill en la busqueda CUDA del codebook.
- Repositorio: 15,5 GB, por lo que conviene disponer de al menos ese espacio en disco ademas de la cache del motor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Motor |
|---|---|---|---|---|---|
| Qwen3.8-27B-arbi-4.05bpw | 14.978.187.501 (metadatos) | no disponible | KL 0,02756 vs BF16 | Apache 2.0 | `arbi-serve` |
| EXL3 4,00 bpw de Qwen3.8-27B | no disponible | no disponible | KL 0,03297 vs BF16 | Apache 2.0 | `exllamav3 1.7.4` / `arbi-serve` |
| Qwen3.8-27B en BF16 | ~27B (segun nombre del repo) | no disponible | referencia (profesor) | Apache 2.0 | vLLM, TGI, transformers |
| Qwen3.8-27B en GGUF Q4_K_M | no disponible | no disponible | no disponible | Apache 2.0 | llama.cpp, Ollama |

No hay datos publicados para modelos comparables mas alla de EXL3 4,00 bpw en la informacion disponible.

## Limitaciones y advertencias

- Fidelidad, no capacidad: el autor solo publica divergencia KL frente al profesor; no hay evaluaciones de MMLU, HumanEval, GSM8K ni de comportamiento en tareas reales, por lo que el rendimiento funcional del modelo cuantizado es una incognita.
- Incoherencia de nomenclatura: el nombre del repositorio indica 27B, pero los metadatos del Hub reportan 14.978.187.501 parametros. Conviene verificar el tamano real antes de planificar el despliegue.
- Dependencia de un motor propio: los pesos en formato `arbi-serve` no son directamente utilizables en vLLM, llama.cpp, Ollama ni TGI; el ecosistema de despliegue queda restringido al runtime del autor.
- Riesgo de alucinacion: no evaluado en la model card; los modelos cuantizados a 4 bits pueden incrementar errores en tareas sensibles a precision numerica.
- Idiomas: no se listan idiomas soportados, por lo que no hay garantia documentada de calidad multilingue.
- Contexto: el tag `long-context` no va acompanado de una cifra de ventana maxima; la longitud efectiva dependera de la cache KV calibrada y de la VRAM.
- Concurrencia: la cache KV calibrada crece con el contexto y la concurrencia; el margen de 10 GiB en 24 GB se reduce rapidamente con sesiones largas simultaneas.
- Adopcion y soporte: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay foros, issues ni historial de mantenimiento asociado al autor.
- Licencia: Apache 2.0 permite uso comercial, pero el codigo cuantizador y su codebook `w20lloyd-tb` conviene revisar los terminos del runtime y las patentes aplicables a tecnicas trellis si se explota comercialmente.
- Excluyendo las filas de chat, la mejora frente a EXL3 4,00 bpw cae a −4,90% con intervalo que incluye el cero (+1,28%), es decir, la ventaja estadisticamente clara se concentra en el comportamiento de chat.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arbicity/Qwen3.8-27B-arbi-4.05bpw
- Repositorio del motor: https://github.com/arbicity/arbi-serve
- Imagen Docker: `registry.arbicity.com/arbi-serve`
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
