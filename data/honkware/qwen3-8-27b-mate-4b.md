# Honkware/Qwen3.8-27B-MATE-4b

## Resumen

Qwen3.8-27B-MATE-4b es una cuantizacion de 4 bits del modelo Qwen/Qwen3.8-27B, un transformer hibrido de 26,9 mil millones de parametros desarrollado por Alibaba Qwen. La version MATE la publica Honkware, que aplica su propio esquema de cuantizacion propietario denominado MATE (CPTC-TQIR con trellis de 4 bits) para reducir el peso del checkpoint de los aproximadamente 54 GB en BF16 a 16,50 GB, manteniendo una perplexity muy cercana a la del modelo original.

La arquitectura del modelo base combina 48 capas Gated DeltaNet (GDN), un mecanismo de estado recurrente de tamano constante, con 16 capas de atencion completa. Esta mezcla hibrida permite un escalado de contexto eficiente: las capas GDN no almacenan KV cache clasica, de modo que solo las 16 capas de atencion contribuyen al coste de memoria del contexto. La cuantizacion MATE anade ademas una compresion R4KV de 4 bits sobre esa KV cache, reduciendo el consumo a 32K de contexto de 2,00 GB a 0,56 GB.

El modelo es relevante porque permite ejecutar un modelo de casi 27B parametros con contexto de 32K en GPUs de consumo de 24-32 GB (RTX 5090, RTX 4090 con la variante 3b, L4) y en GPUs profesionales. La licencia Apache 2.0 y el soporte de los idiomas ingles y chino lo hacen apto para despliegue comercial, aunque el ecosistema de herramientas (libreria `mate`, runtime C++ `mate-serve`) es menos maduro que el de llama.cpp o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 48 capas Gated DeltaNet (GDN) + 16 capas de atencion completa |
| Parametros totales | 26,9 mil millones (hibrido) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K recomendado (se mencionan 128K+ de margen en la variante 3b) |
| Tipos de cuantizacion | 4-bit CPTC-TQIR trellis (4,00 bpw); variantes 3-bit (3,00 bpw) y 2-bit (2,00 bpw) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MATE (checkpoint propio de la libreria `mate`); no se indica GGUF ni safetensors |
| Tamano del checkpoint | 16,50 GB (4-bit) |
| Precisión selectiva | `lm_head`, embeddings y normas en BF16/FP16; proyecciones lineales en 4 bits |
| KV cache | R4KV de 4 bits en las 16 capas de atencion; estado GDN de tamano constante en las 48 capas recurrentes |
| VRAM minima (32K contexto) | 24-32 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura hibrida que intercala 48 capas Gated DeltaNet con 16 capas de atencion completa. Las capas GDN son un mecanismo de espacio de estado con compuerta que mantiene un estado recurrente de tamano fijo, lo que elimina la necesidad de una KV cache que crezca con la longitud del contexto en esas capas. Solo las 16 capas de atencion completa requieren KV cache, que en esta cuantizacion se comprime a 4 bits mediante R4KV. El resultado es un coste de memoria de contexto muy inferior al de un transformer denso equivalente.

La cuantizacion MATE aplica varias tecnicas sobre las proyecciones lineales: transformada 2D-FWHT con bloque B=64, cuantizacion trellis CPTC-TQIR con profundidad 10, GPTAQ asimetrico secuencial con LDLQ, refinamiento JARQ, plegado Hadamard por cabeza V-O (R2), suavizado AWQ en las MLP y destilacion de escala por KL pura. Segun la model card, el resultado es una perplexity en wikitext-2 de 6,714 frente a 6,763 del modelo BF16 de referencia (una mejora de 0,049), con una divergencia KL de 0,0245 y una coincidencia top-1 del 94,25%. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO).

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Modo de razonamiento con etiquetas think, con parametros de muestreo recomendados especificos (temperatura 0,6, top-p 0,95, top-k 20).
- Modo sin razonamiento (`/no_think`) para chat general, codigo y llamadas a herramientas.
- Soporte de tool calling / function calling: el runtime `mate serve` parsea de forma nativa las etiquetas think y tool_call.
- Razonamiento multi-paso y uso en agentes, derivado del modelo base Qwen3.8.
- Generacion de codigo, incluido codigo de sistemas (el ejemplo de la model card pide un ring buffer lock-free en C++20).
- Contexto largo de hasta 32K tokens con coste de memoria reducido gracias a la arquitectura hibrida y a R4KV.
- Decodificacion especulativa con rollback O(1) mediante ReplaySSM tape folding (`gdn_treewy_commit`).

## Casos de uso

- Asistencia de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD o en asistentes de IDE para generar y revisar codigo (C++20, Python, etc.), con tool calling para consultar APIs o ejecutar comandos, y con contexto de 32K para manejar repositorios de tamano medio.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con 32K de contexto y un coste de memoria de KV de solo 0,56 GB a esa longitud, lo que permite desplegarlo en una unica GPU de 24-32 GB y atender varias sesiones con batching.
- Agentes autonomos multi-paso: el soporte nativo de tool calling y el modo de razonamiento con etiquetas think permiten construir agentes que planifican, invocan herramientas y corrigen errores en varios pasos.
- Procesamiento de documentos largos en chino e ingles: resumen, extraccion de entidades y respuesta a preguntas sobre contratos, informes o articulos de hasta 32K tokens, con la ventaja de que las capas GDN no incrementan la KV cache.
- Despliegue en estaciones de trabajo con GPU de consumo: la variante 4b cabe en una RTX 5090 o PRO 6000 (24-32 GB) y la variante 3b en una RTX 4090 o L4 (16-24 GB), lo que permite prototipado local sin depender de la nube.
- Servicio de inferencia self-hosted: el runtime `mate-serve` expone endpoints compatibles con OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`), lo que facilita sustituir APIs comerciales en aplicaciones existentes sin cambiar el codigo cliente.
- Generacion de codigo en entornos con requisitos de privacidad: al ser Apache 2.0 y ejecutarse en local, es apto para equipos que no pueden enviar codigo propietario a servicios externos.

## Benchmarks y rendimiento

La model card solo publica metricas de calidad de cuantizacion sobre wikitext-2-raw-v1:test (seq_len 2048, referencia BF16 con PPL 6,763). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Variante | bpw | Tamano | WT-2 PPL | KLD | Top-1 |
|---|---|---|---|---|---|
| 4b (este repo) | 4,00 | 16,50 GB | 6,714 (-0,049) | 0,0245 | 94,25% |
| 3b | 3,00 | 13,67 GB | 6,922 (+0,160) | 0,0662 | 90,03% |
| 2b | 2,00 | 10,84 GB | 7,923 (+1,161) | 0,2392 | 81,29% |

## Requisitos de hardware

- VRAM estimada: 17,10 GB para pesos (16,54 GB) mas KV R4KV a 32K (0,56 GB); la model card recomienda 24-32 GB de VRAM para contexto de 32K, dejando margen para activaciones y batching.
- GPUs recomendadas: NVIDIA Blackwell (sm_120a, p. ej. RTX 5090, PRO 6000), Ada/Hopper (sm_89/sm_90, p. ej. RTX 4090, L40S, H100) y Ampere (sm_80/sm_86, p. ej. A100, RTX 3090) con soporte CUDA nativo de los kernels `trellis_gemv_v3`, `r4kv` y `gdn`.
- GPU de consumo: si, la variante 4b cabe en una RTX 5090 (32 GB); la variante 3b esta pensada para RTX 4090 y L4 (16-24 GB); la variante 2b para GPUs de 12-16 GB.
- CPU: soporte x86-64 y ARM64 con AVX-512 VNNI, AVX2 y NEON mediante operadores Mojo 1.2 / MAX 26.7 (`libmate.so`), sin dependencia de `libmax.so` en tiempo de ejecucion.
- Opciones de despliegue: libreria `mate` (Python, `mate run`, `HybridFastDecodeRunner`), servidor C++20 `mate-serve` con endpoints compatibles con OpenAI y Anthropic, y batching con `--max-batch 64 --max-kv-pages 1024`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-MATE-4b | 26,9B hibrido (48 GDN + 16 atencion) | 32K | 4-bit CPTC-TQIR (16,50 GB) | Apache 2.0 | Hugging Face, runtime `mate` |
| Qwen/Qwen3.8-27B (base) | 26,9B hibrido | 32K+ | BF16 (~54 GB) | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-MATE-3b | 26,9B hibrido | 128K+ de margen | 3-bit (13,67 GB) | Apache 2.0 | Hugging Face, runtime `mate` |
| Qwen3.8-27B-MATE-2b | 26,9B hibrido | 12-16 GB de VRAM | 2-bit (10,84 GB) | Apache 2.0 | Hugging Face, runtime `mate` |

No se dispone de datos de benchmarks comparativos con otras familias de modelos (Llama, Mistral, Gemma) en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Alucinacion: no se publican evaluaciones de veracidad ni de tasa de alucinacion; como todo modelo generativo, requiere validacion en produccion.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad en la model card.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B y las dependencias de la libreria `mate`.
- Ecosistema: el formato MATE y el runtime `mate-serve` son propietarios de Honkware; no hay soporte declarado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y el soporte comunitario (0 likes y 416 descargas en el momento de la ficha).
- Modo de razonamiento: la model card advierte de que el muestreo greedy (temperatura 0,0) en modo thinking provoca bucles de repeticion; es obligatorio usar temperatura 0,6 y top-p 0,95.
- Precisión: la cuantizacion a 4 bits introduce una divergencia KL de 0,0245 y una coincidencia top-1 del 94,25%; en tareas sensibles a la precision (matematicas, codigo critico) conviene validar frente al modelo BF16.
- Contexto: el limite de 32K recomendado es inferior al de otras alternativas de la misma categoria; no se documenta el comportamiento mas alla de esa longitud.
- Fecha de publicacion: el repositorio esta fechado en noviembre-diciembre de 2026, lo que dificulta contrastar su madurez con el resto del ecosistema.

## Enlaces

- Hugging Face: https://huggingface.co/Honkware/Qwen3.8-27B-MATE-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de la libreria MATE: https://github.com/Honkware/mate-llm
- Coleccion de cuantizaciones MATE: https://huggingface.co/collections/Honkware/mate-6b0e3271d4aca4338ff84c57
- Variante 3b: https://huggingface.co/Honkware/Qwen3.8-27B-MATE-3b
- Variante 2b: https://huggingface.co/Honkware/Qwen3.8-27B-MATE-2b
