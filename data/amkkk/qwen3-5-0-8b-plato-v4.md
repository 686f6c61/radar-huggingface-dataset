# amkkk/Qwen3.5-0.8B-Plato-v4

## Resumen

Qwen3.5-0.8B-Plato-v4 es un checkpoint derivado de Qwen/Qwen3.5-0.8B publicado por el usuario amkkk dentro de la coleccion "UnSlopping AI: WSP & Pure Plato's Key Collection". No es un modelo entrenado desde cero, sino una edicion de pesos en espacio de parametros (weight-space programming) aplicada de forma estrictamente sin gradientes sobre el modelo base de Qwen, con el objetivo de eliminar artefactos de estilo "slop" en textos generados (negritas excesivas, formato de documento) y acercar la distribucion de salida a la de referencia humana.

El modelo conserva la arquitectura hibrida 3:1 GatedDeltaNet (gdn_hybrid) del Qwen3.5-0.8B original, con 873.438.784 parametros almacenados segun los metadatos del Hub y un repositorio de 1.8 GB en safetensors. El autor reporta que solo se editaron 16 tensores (53,17 M de coordenadas), saltando `linear_attn` y dejando intactos los embeddings (emb=0.0). El teacher utilizado para calcular las ediciones es amkkk/AMKemma-3.3-Write, a su vez un modelo derivado de google/gemma-4-E2B-it.

La relevancia practica de este checkpoint es acotada: es un experimento de investigacion sobre edicion de pesos sin entrenamiento, no un modelo de proposito general mejorado. Su licencia no esta declarada, tiene cero descargas y cero likes en el momento de la consulta, y su propio autor recomienda evaluarlo con ajustes de decodificacion especificos para evitar bucles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida 3:1 GatedDeltaNet (`gdn_hybrid`), familia Qwen3.5 |
| Parametros totales | 873.438.784 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el ejemplo de uso) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura 3:1 GatedDeltaNet Hybrid del Qwen3.5-0.8B: una mezcla de capas de atencion lineal con compuertas (GatedDeltaNet) y capas de atencion estandar en proporcion 3:1. Sobre esa base se aplico la receta "Pure Plato's Key v4" mediante weight-space programming: ediciones de pesos calculadas en `torch.inference_mode()`, sin llamadas a `.backward()`, sin optimizadores y sin datos de entrenamiento del lado del modelo objetivo. Segun la model card, se editaron 16 tensores que suman 53,17 M de coordenadas, con un prefijo SHA-256 de parche `98cc0298cbe5ef52`, excluyendo las capas `linear_attn`, los embeddings (peso 0.0) y limitando la intervencion al 50% superior de las capas.

El teacher de referencia es amkkk/AMKemma-3.3-Write, un modelo derivado de google/gemma-4-E2B-it mediante el mismo tipo de edicion de pesos. La seleccion de candidatos se describe como "100% detector-blind", es decir, sin usar el detector de estilo como senal de optimizacion. No hay informacion sobre datos de entrenamiento del modelo base, numero de tokens, composicion del dataset ni si se uso RLHF o DPO. No se documenta ninguna innovacion en decodificacion especulativa ni en atencion aparte de la arquitectura heredada.

## Capacidades

- Generacion de texto conversacional y de formato largo, con especial enfasis declarado en escritura ("writing").
- Modo de razonamiento dual: la model card reporta telemetria separada para Thinking-ON (`qwen35_official`) y Thinking-OFF. El modo Thinking-ON usa etiquetas think con un limite de 3.072 tokens.
- Capacidad multimodal heredada del pipeline declarado `image-text-to-text` en los tags del Hub, aunque la model card solo documenta evaluacion de texto.
- Soporte de tool calling / function calling: se evalua con BFCL Macro (61,5 a 62,0 en Thinking-OFF).
- Razonamiento matematico y de sentido comun evaluado via GSM8K, ARC y MMLU.
- Reduccion de artefactos de estilo: el autor reporta que la tasa de negritas y formato tipo documento baja de 1,93 a 0,00 y la metrica EditLens-3B de 56,9% a 4,2%.
- Idiomas: no disponibles.

## Casos de uso

- Generacion de texto largo con estilo sobrio: el checkpoint esta optimizado para eliminar negritas excesivas y estructuras de documento no deseadas (Bold/Doc de 1,93 a 0,00), por lo que encaja en pipelines que producen prosa continua para blogs o documentacion.
- Redaccion asistida en castellano o ingles en entornos de bajo coste: con 0,87 B de parametros, puede ejecutarse en una unica GPU consumer y servir como generador de borradores en una herramienta de escritura.
- Evaluacion comparativa de tecnicas de weight-space programming: el parche tiene SHA-256 documentado y solo 16 tensores editados, lo que permite reproducir la intervencion y medir el efecto aislado de la receta sobre el modelo base.
- Filtrado y reescritura de texto "slop" en un pipeline de limpieza de datos: el autor reporta una subida de GingerNut P(H) de 11,2% a 62,8%, util como componente de un clasificador o reescritor en un flujo de curacion de corpus.
- Prototipado de agentes con tool calling de bajo presupuesto: con BFCL Macro de 62,0 en Thinking-OFF, es viable para pruebas de integracion con herramientas antes de pasar a un modelo mayor.
- Experimentos de razonamiento con Thinking-ON en investigacion academica: el autor reporta MMLU closed-thought de 66,7 a 86,7%, aunque con un 33% de casos que alcanzan el limite de 3.072 tokens, util para estudiar presupuestos de razonamiento.
- Despliegue en dispositivos o entornos con memoria muy limitada: al ser un modelo de 0,87 B en safetensors, puede cuantizarse (aunque el autor no publica variantes cuantizadas) y ejecutarse en CPU o GPU integrada para tareas de generacion corta.

## Benchmarks y rendimiento

La model card publica una tabla comparativa Base -> Pure Plato v4 en modo Thinking-OFF:

| Metrica | Base | Plato v4 | Referencia humana |
|---|---|---|---|
| MMLU | 49,9% | 49,9% | no disponible |
| ARC | 67,6% | 67,8% | no disponible |
| GSM8K | 54,0% | 50,7% | no disponible |
| BFCL Macro | 61,5% | 62,0% | no disponible |
| H2 JSD (menor mejor) | 0,088 | 0,065 | 0,0477 |
| Bold / Doc (menor mejor) | 1,93 | 0,00 | no disponible |
| GingerNut P(H) | 11,2% | 62,8% | 87,24% |
| Unseen EditLens-3B (menor mejor) | 56,9% | 4,2% | 5,00% |

Telemetria Thinking-ON reportada en la model card: Bold 8,33 a 0,00; GingerNut 6,0% a 37,3%; EditLens 87,5% a 57,5%; MMLU closed-thought 66,7% a 86,7%, con la advertencia de que el valor bruto refleja casos que alcanzan el limite de 3.072 tokens de etiquetas think.

Las mejoras se concentran en metricas de estilo y naturalidad; en capacidad pura, GSM8K empeora 3,3 puntos y MMLU y ARC quedan practicamente planos. De estas cifras, MMLU, ARC, GSM8K y BFCL son benchmarks publicos; H2 JSD, GingerNut, EditLens y Bold/Doc son metricas propias del autor con definiciones no establecidas externamente.

## Requisitos de hardware

- VRAM estimada: en bfloat16, 873 M de parametros implican unos 1,75 GB solo de pesos, mas cache KV; estimacion practica de 2,5 a 4 GB para contexto moderado.
- Cabe con holgura en GPU consumer: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070, RTX 4090 y tambien en GPUs integradas con memoria compartida para contextos cortos.
- GPU de datacenter (A100, H100) innecesarias salvo para servir muchas instancias en paralelo.
- Despliegue: compatible con `transformers` (ejemplo oficial con `AutoModelForCausalLM` y `torch_dtype=torch.bfloat16`). No se documenta compatibilidad con vLLM, TGI, llama.cpp ni Ollama; al ser arquitectura GatedDeltaNet hibrida, la conversion a GGUF y el soporte en motores de inferencia son inciertos y no disponibles en la informacion.
- Latencia y throughput: no disponibles.
- Decodificacion recomendada por el autor: `presence_penalty=1.5`, `T=1.0`, `top_p=0.95`, `top_k=20`. Advierte que la decodificacion greedy (`pp=0.0`) produce bucles en generacion larga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Plato-v4 (este) | 873,4 M | no disponible | MMLU 49,9%; GSM8K 50,7%; BFCL 62,0% (Thinking-OFF) | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-0.8B (base) | 873,4 M | no disponible | MMLU 49,9%; GSM8K 54,0%; BFCL 61,5% | no disponible | Hugging Face |
| amkkk/AMKemma-3.3-Write (teacher) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| google/gemma-4-E2B-it (origen del teacher) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La unica comparacion con datos completos es frente al modelo base: Plato v4 no mejora capacidad general (pierde 3,3 puntos en GSM8K) y su ventaja se limita a metricas de estilo definidas por el propio autor.

## Limitaciones y advertencias

- Licencia no declarada: sin terminos explicitos de uso comercial, no es recomendable integrarlo en produccion sin consultar al autor.
- El checkpoint es un experimento de edicion de pesos con cero descargas e interacciones; no hay validacion independiente de los benchmarks reportados.
- GSM8K empeora 3,3 puntos frente al base, lo que sugiere un posible deterioro en razonamiento matematico.
- La decodificacion greedy produce bucles en textos largos segun el propio autor; es obligatorio fijar `presence_penalty=1.5` y la configuracion de muestreo indicada.
- En modo Thinking-ON, cerca de un tercio de las evaluaciones de MMLU alcanzan el tope de 3.072 tokens, por lo que el valor alto de MMLU closed-thought no es directamente comparable con evaluaciones estandar.
- Metricas como H2 JSD, GingerNut, EditLens y Bold/Doc tienen definiciones no publicadas; tratalas como senales internas del autor, no como benchmarks establecidos.
- Riesgo de alucinacion: no evaluado; en un modelo de 0,87 B es esperable que sea alto en conocimiento factual.
- Idiomas soportados y longitud de contexto no disponibles en la informacion proporcionada.
- Sesgos conocidos: no documentados.
- La arquitectura hibrida GatedDeltaNet limita el despliegue en motores de inferencia populares (llama.cpp, Ollama, vLLM) cuya compatibilidad no esta verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amkkk/Qwen3.5-0.8B-Plato-v4
- Coleccion UnSlopping AI (WSP y Pure Plato's Key): https://huggingface.co/collections/amkkk/unslopping-ai-wsp-and-pure-platos-key-6b2eab46e7f229f19a120e5c
- Teacher AMKemma-3.3-Write: https://huggingface.co/amkkk/AMKemma-3.3-Write
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo de origen del teacher: https://huggingface.co/google/gemma-4-E2B-it
