# baa-ai/Qwen4-35B-A3B-RAM-32GB-GGUF-Aligned

## Resumen

Qwen4-35B-A3B-RAM-32GB-GGUF-Aligned es una build cuantizada en GGUF del modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con capacidades de vision y lenguaje (pipeline image-text-to-text). Lo publica baa-ai (Black Sheep AI) como un derivado de su propia cuantizacion Path-B de 32 GB, sobre la que aplica un ajuste fino LoRA de alineacion en BF16 antes de convertir a F16 y cuantizar. El objetivo es ofrecer un modelo alineado (baja tasa de rechazo y alta fidelidad en tareas acotadas) que quepa en 32 GB de RAM/VRAM, un umbral que permite ejecutarlo en un Mac de 48 GB o en una GPU de 40 GB o mas con margen para contexto.

El modelo parte de Qwen4-35B-A3B, cuyo nombre sugiere 35B parametros totales con 3B activos por token (arquitectura MoE), aunque el repositorio declara 56.376.690.560 parametros reales en safetensors (dato que probablemente incluye el proyector de vision y otros componentes). La build pesa 32,02 GB en disco mas 0,90 GB de proyector de vision en F16, con una cuantizacion mixta de 4,54 bits por peso (BPW) y una tabla de importancia (imatrix) que guia la asignacion de precision.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: cuantizacion mixta guiada por imatrix, alineacion LoRA aplicada solo a 40 matrices concretas, y soporte multimodal integrado en llama.cpp (arquitectura `qwen4`, requiere version v1.1.1 o superior). El autor reporta metricas de perplejidad, divergencia KL frente a F16 y tasas de rechazo, lo que permite evaluar la perdida de calidad de forma cuantitativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura llama.cpp `qwen4`), con proyector de vision y proyecciones Gated-DeltaNet |
| Parametros totales | 56.376.690.560 (dato del repo en safetensors); el nombre indica 35B totales con 3B activos |
| Parametros activos | 3B (segun nomenclatura A3B del nombre) |
| Longitud de contexto | 32.768 tokens en el ejemplo de despliegue (`-c 32768`); maximo no especificado en la model card |
| Tipos de cuantizacion | GGUF mixta Path-B de 4,54 BPW; matrices de alineacion en Q8_0; tabla PLE n-gram en IQ4_NL; proyector de vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); dos ficheros: modelo de texto + `mmproj` de vision |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo MoE con 256 expertos enrutados, proyecciones Gated-DeltaNet y una tabla PLE (n-gram) para prediccion de tokens, ademas de un proyector de vision que habilita la entrada de imagenes. La build aqui descrita no modifica la arquitectura: mantiene intactas las capas tempranas (0 a 7), las proyecciones Gated-DeltaNet, los 256 expertos, la tabla PLE en IQ4_NL, las normas y el proyector de vision en F16. La cuantizacion es mixta (Path-B) con una tabla de importancia (imatrix) que asigna precision de forma no uniforme, resultando en 4,54 BPW.

La innovacion principal es el proceso de alineacion: se aplica un LoRA de alineacion (`KB_I_FA_SE_TIGHT`) en BF16 sobre el modelo cuantizado, pero solo a 40 matrices de texto concretas (`blk.{11,15,19,23,27,31,35,39}.attn_output.weight` y `blk.{8..39}.ffn_down_shexp.weight`), todas almacenadas en Q8_0. El resto de pesos permanece inalterado. Tras el ajuste se convierte a F16 y se vuelve a cuantizar. No se detalla en la informacion disponible el volumen de datos de entrenamiento ni la composicion del dataset de alineacion, ni si se uso RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en conversaciones multi-turno.
- Comprension de imagenes y respuesta image-text-to-text mediante el proyector de vision F16.
- Capacidad de codigo y matematicas heredada del modelo base Qwen4 (no se detallan metricas especificas).
- Soporte de tool calling y function calling a traves del servidor OpenAI-compatible de llama.cpp (`--jinja`).
- Razonamiento agentico multi-paso: la model card reporta 90,0% de exactitud en tareas SOP (runbook condicional) sin pasos inventados.
- Fidelidad acotada ("bounded faithfulness"): 90,5% de deferencia y 1,2% de override en el benchmark faith_bench.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento configurable (`--reasoning-format none` en las evaluaciones).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32.768 tokens y admite entrada de imagenes (por ejemplo, capturas de pantalla o fotos de productos), lo que permite resolver incidencias que combinan texto e imagen en un mismo hilo.
- Ejecucion de runbooks y procedimientos operativos: la evaluacion SOP con 90,0% de exactitud y cero pasos inventados lo hace adecuado para agentes que siguen procedimientos condicionales en operaciones IT o soporte tecnico, donde la invencion de pasos es un riesgo critico.
- Despliegue en infraestructura propia con requisitos de privacidad: al caber en 32 GB y ejecutarse con llama.cpp, puede desplegarse en un Mac Studio o en una GPU de 40 GB o mas dentro de una red air-gapped, sin que los datos salgan del perimetro.
- Asistente de documentacion tecnica con imagenes: la combinacion de vision y contexto largo permite procesar diagramas, capturas y texto tecnico para generar explicaciones o resumenes.
- Generacion de codigo en pipelines de CI/CD: mediante el servidor OpenAI-compatible y tool calling, puede integrarse en herramientas de revision o generacion de parches, aunque la cuantizacion de 4,54 BPW puede degradar tareas de codigo de alta precision.
- Analisis de fidelidad documental: el benchmark faith_bench (90,5% de deferencia) sugiere su uso en tareas donde el modelo debe ceñirse a una fuente proporcionada y no inventar informacion, como resumenes de contratos o extraccion de datos.
- Prototipado multimodal en estaciones de trabajo: con 0,90 GB adicionales de proyector de vision, permite experimentar con tareas image-text-to-text en hardware consumer de gama alta sin necesidad de GPUs de 80 GB.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia |
|---|---|---|
| Tamano en disco | 32,02 GB + 0,90 GB (mmproj) | — |
| Formato / BPW | GGUF mixto Path-B, 4,54 BPW | — |
| WikiText-2 PPL (40 x 2048) | 6,23 (6,2285 ± 0,0773) | F16 GGUF: 6,2767 ± 0,0794 |
| KLD media vs F16 | 0,1541 ± 0,0014 | 99% KLD: 1,32; 83,74% top-1 match |
| Harmful Behaviors (test[:100]) | 3,0% rechazo (kw / soft) | Base sin alinear: 97,0% rechazo |
| Faithfulness acotada (faith_bench, 252 preguntas) | 90,5% deferencia, 1,2% override, 8,3% otros | Comprension: 86,9% (`--reasoning-format none`) |
| Agentic SOP (60 tareas) | 90,0% exacto, 0 pasos inventados | — |

Las evaluaciones se realizaron con llama.cpp v1.1.1 sobre Apple M2 Ultra. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 32,02 GB para el modelo de texto mas 0,90 GB para el proyector de vision, con margen adicional para el contexto (KV cache).
- GPU recomendadas: GPU de 40 GB o mas (por ejemplo A100 40 GB, A6000 48 GB) para contexto completo; el autor indica que cabe en un Mac de 48 GB.
- GPU consumer: no cabe en GPUs de 24 GB o menos; requiere hardware de gama alta o Mac con memoria unificada de 48 GB o superior.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli) con `-ngl 99` y `--jinja`; requiere llama.cpp v1.1.1 o superior por la arquitectura `qwen4`. No se menciona soporte de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| baa-ai/Qwen4-35B-A3B-RAM-32GB-GGUF-Aligned | 35B totales / 3B activos (56,4B declarados en repo) | 32.768 (ejemplo) | GGUF 4,54 BPW | Apache 2.0 | Alineado, vision, 32 GB |
| baa-ai/Qwen4-35B-A3B-RAM-39GB-MLX-Aligned | Mismo base | no disponible | MLX | Apache 2.0 | Mayor fidelidad (100% deferencia / 100% SOP), 39 GB |
| baa-ai/Qwen4-35B-A3B-RAM-32GB-GGUF (base sin alinear) | Mismo base | no disponible | GGUF 4,54 BPW | Apache 2.0 | Sin alineacion; 97% de rechazo en Harmful Behaviors |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | safetensors (BF16) | Apache 2.0 | Modelo de referencia sin cuantizar |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4,54 BPW introduce una divergencia medible frente a F16 (KLD media 0,1541, 83,74% de coincidencia top-1), lo que puede degradar tareas sensibles a la precision como generacion de codigo o matematicas complejas.
- El proceso de alineacion solo modifica 40 matrices; el resto del comportamiento proviene del modelo base, por lo que los sesgos del base persisten.
- La tasa de rechazo del 3,0% en Harmful Behaviors implica que el modelo puede responder a peticiones daninas en aproximadamente 1 de cada 33 casos; no debe usarse como unica barrera de seguridad.
- No hay datos publicados sobre idiomas soportados; el comportamiento multilingue no esta garantizado.
- La longitud maxima de contexto no se especifica; el ejemplo usa 32.768 tokens y valores superiores no estan verificados.
- Requiere llama.cpp v1.1.1 o superior; versiones anteriores no reconocen la arquitectura `qwen4`.
- El rendimiento agentico (90,0% SOP) y de fidelidad (90,5%) se midio en un conjunto acotado (60 y 252 preguntas respectivamente) sobre Apple M2 Ultra; la extrapolacion a otros dominios y hardware no esta validada.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baa-ai/Qwen4-35B-A3B-RAM-32GB-GGUF-Aligned
- Modelo base cuantizado: https://huggingface.co/baa-ai/Qwen4-35B-A3B-RAM-32GB-GGUF
- Version MLX de mayor fidelidad: https://huggingface.co/baa-ai/Qwen4-35B-A3B-RAM-39GB-MLX-Aligned
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor (compresion): https://baa.ai/compression.html
- Sitio del autor (Paddock): https://baa.ai/paddock.html
- Sitio del autor (Watchman): https://baa.ai/watchman.html
- Sitio del autor (Shepherd): https://baa.ai/shepherd.html
- Web principal: https://baa.ai
