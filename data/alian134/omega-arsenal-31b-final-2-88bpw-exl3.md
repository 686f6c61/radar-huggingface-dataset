# Alian134/Omega-Arsenal-31B-Final-2.88bpw-EXL3

## Resumen

Omega-Arsenal-31B-Final-2.88bpw-EXL3 es una cuantizacion EXL3 (ExLlamaV3, con trellis QTIP) del fine-tune ReadyArt/Omega-Arsenal-31B-Final, un modelo de la familia Gemma 4 orientado a roleplay de contexto largo, recuperacion multi-salto y vision. El autor de la cuantizacion es Alian134 y el objetivo declarado es ejecutar el modelo en GPUs consumer de 16 GB de VRAM manteniendo ventanas de contexto de 40k-55k tokens en modo texto y hasta 34k tokens con vision activa.

El modelo base es un transformer hibrido de atencion de Gemma 4: 50 capas de atencion local con ventana deslizante limitada a 1024 tokens y 10 capas de atencion global que concentran toda la informacion de largo alcance. La cuantizacion aplica una receta de sensibilidad por capa con un bloqueo manual de las 10 capas globales a bitrates superiores (3,0-5,0 bpw) para evitar la degradacion de la recuperacion en contexto largo, mientras las capas locales se comprimen de forma mas agresiva.

La relevancia practica esta en la relacion calidad/VRAM: con un promedio de 2,88 bpw y un head de salida a 8 bits, el repositorio ocupa 15,3 GB y ofrece perfiles verificados de cero spillover en 16 GB. El modelo esta etiquetado como no apto para todas las audiencias y sin alineamiento, por lo que su uso en produccion abierta requiere moderacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido de Gemma 4: 50 capas de atencion local con ventana deslizante de 1024 tokens + 10 capas de atencion global |
| Parametros totales | 7.623.913.708 (segun safetensors del repo; la nomenclatura del modelo indica 31B, discrepancia no aclarada en la informacion disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 56.320 tokens en texto (perfil lean); 40.960 tokens en escritorio estandar; 34.816 tokens con vision activa (perfil lean) |
| Tipos de cuantizacion | EXL3 2,88 bpw promedio; head de salida a 8 bits; embeddings BF16 sin perdida; torre de vision a 6,00 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ExLlamaV3 / EXL3) |

## Arquitectura y entrenamiento

El modelo base es un transformer de Gemma 4 con atencion hibrida 5:1: 50 capas usan atencion local con ventana deslizante de 1024 tokens y 10 capas (indices 5, 11, 17, 23, 29, 35, 41, 47, 53 y 59) usan atencion global que cubre todo el contexto. Esta distribucion implica que toda la informacion mas alla de 1k tokens depende de esas 10 capas, lo que hace critica su preservacion durante la cuantizacion. El fine-tune de ReadyArt esta orientado a roleplay, ficcion creativa y conversacion multi-turno, con torre de vision SigLIP integrada en el modelo Gemma 4.

La cuantizacion EXL3 parte de una atribucion de sensibilidad por error real (sc_optimize.py -rr) basada en el trabajo de Dino0040 sobre Gemma 4 31B, con min_k = 2.0 y head_bits = 8. Sobre esa base, el autor aplica manualmente un bloqueo de las 10 capas globales: capas 5 y 11 a 3,0 bpw; 17 y 23 a 3,5 bpw; 29 a 53 a 4,0 bpw; y la capa 59 a 5,0 bpw en q_proj y k_proj y 4,0 bpw en o_proj. La calibracion usa 360 filas de 8.192 tokens (2.949.120 tokens) mezclando roleplay multi-turno, ficcion, fichas de personaje, dialogo y logica. El head de salida se mantiene a 8 bits y los embeddings de entrada en BF16 sin cuantizar. La torre de vision se cuantiza a 6,00 bpw tras comparar VB4, VB6 y VB8 frente al original BF16.

## Capacidades

- Generacion de texto y dialogo de rol multi-turno con contexto de hasta 56k tokens en los perfiles mas agresivos.
- Recuperacion multi-salto en contexto largo: el autor reporta 7/7 en una auditoria de aguja multi-salto de 57.443 tokens, incluyendo rechazo de senuelos, retencion exacta de erratas y aritmetica decimal multi-paso.
- Inferencia de subtexto social a mas de 50k tokens, segun la misma auditoria.
- Vision: procesamiento de imagenes mediante la torre SigLIP cuantizada a 6,00 bpw, con similitud coseno de 0,996 frente al BF16 original.
- Generacion de ficcion creativa, fichas de personaje y narrativa larga.
- Capacidad de razonamiento logico y matematico basico, incluido en el dataset de calibracion.
- No se menciona soporte de tool calling ni function calling en la informacion disponible.
- No se menciona soporte de agentes o razonamiento multi-paso mas alla de la recuperacion en contexto.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Roleplay y narrativa interactiva de larga duracion: el modelo mantiene coherencia en sesiones de 40k-55k tokens gracias al bloqueo de las capas de atencion global, lo que permite conservar fichas de personaje, historial y reglas del mundo sin truncar.
- Asistencia creativa para escritura de ficcion: con contexto de decenas de miles de tokens puede trabajar sobre manuscritos completos, manteniendo consistencia de personajes y tramas a lo largo de capitulos.
- Analisis de documentos extensos con recuperacion multi-salto: la auditoria de 57k tokens sugiere uso en tareas de seguimiento de cadena de custodia, extraccion de datos exactos y verificacion de detalles en informes largos.
- Procesamiento de imagenes con contexto textual asociado: la torre de vision a 6 bpw permite describir o razonar sobre imagenes dentro de conversaciones largas, util para catalogacion o analisis de material visual con historial.
- Despliegue en estaciones de trabajo consumer: al caber en 16 GB de VRAM con perfiles medidos, es viable en equipos con RTX 4080, 4090 o similares para prototipado local sin GPU de datacenter.
- Experimentacion en investigacion sobre cuantizacion: la receta documentada (bloqueo de capas globales, calibracion especifica, comparativa VB4/VB6/VB8) sirve como referencia reproducible para estudiar el impacto de la cuantizacion en atencion hibrida.
- Generacion de contenido para audiencias adultas en entornos controlados: el modelo esta etiquetado como NSFW y sin alineamiento, por lo que encaja en plataformas cerradas con moderacion y verificacion de edad.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| KLD de 8 filas (8.192 tokens/fila, 65.528 tokens totales) | 0,365981 (fila 1: 0,2586) |
| Auditoria multi-salto de 57.443 tokens (cache_mode 6,4) | 7/7 (100%) |
| Similitud coseno de vision VB6 vs BF16 | 0,996350 |
| RMSE de vision VB6 | 0,121885 |
| SQNR de vision VB6 | 21,34 dB |
| Similitud coseno de vision VB4 | 0,952367 |
| Similitud coseno de vision VB8 | 0,999677 |
| Prefill medido (55k, 6,4, perfil lean) | ~420-465 tok/s |
| Generacion medida (55k, 6,4, perfil lean) | ~16,5 tok/s |
| VRAM dedicada maxima (55k, perfil lean) | 15,2-15,3 GB, 0 MB spillover |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 15,2-15,3 GB en el perfil lean a 55k tokens de contexto en texto; en escritorio Windows estandar con aceleracion hardware del navegador se recomienda limitar a 40.960 tokens para evitar spillover.
- Con vision activa: 34.816 tokens en perfil lean y 20.480 tokens en escritorio estandar, con vision_offload desactivado (la torre ocupa unos 490 MB).
- GPUs objetivo: 16 GB de VRAM, como RTX 4080, RTX 4090, RTX 4060 Ti 16 GB, RTX 3080 Ti 16 GB o A4000. No se documentan requisitos para A100 o H100, aunque el modelo cabe holgadamente en ellas.
- Cabe en GPU consumer de 16 GB con los perfiles verificados; en GPUs de 12 GB o menos no hay datos de viabilidad.
- Despliegue: tabbyAPI con ExLlamaV3 como backend principal; el formato EXL3 no es compatible con llama.cpp, Ollama ni vLLM de forma nativa.
- Ajustes recomendados: chunk_size entre 1536 y 2048 en Windows (WDDM), cache_mode 6,4 en lugar de 4,4 para reducir picos de VRAM, y vision_offload en false.
- Throughput medido: ~420-465 tok/s de prefill y ~16,5 tok/s de generacion a 55k tokens en perfil lean.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Omega-Arsenal-31B-Final 2.88bpw EXL3 | 7,6B (segun safetensors; 31B nominal) | Hasta 56k texto / 34k vision | EXL3 2,88 bpw | Apache 2.0 | Orientado a roleplay, NSFW, sin alinear |
| ReadyArt/Omega-Arsenal-31B-Final | 31B nominal | No disponible | BF16 original | No disponible | Modelo base sin cuantizar; requiere mas VRAM |
| Dino0040/gemma-4-31b-it-exl3-optimized | 31B nominal | No disponible | EXL3 optimizado | No disponible | Version alineada (it) de Gemma 4; sirve como referencia de sensibilidad |

No se dispone de datos de benchmarks comparativos directos con otras cuantizaciones del mismo modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta etiquetado como NSFW y "unaligned": no tiene alineamiento de seguridad, por lo que puede generar contenido inapropiado sin moderacion externa.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion a 2,88 bpw puede incrementarlo en tareas de precision.
- La discrepancia entre el nombre (31B) y el recuento real de parametros en safetensors (7,6B) no se aclara en la informacion disponible; conviene verificar antes de dimensionar infraestructura.
- El KLD de 0,366 indica una divergencia no trivial respecto al modelo original, aunque el autor la considera aceptable para el uso previsto.
- El contexto maximo depende del sistema operativo y de las aplicaciones en segundo plano; en Windows con aceleracion hardware se reduce a 40k tokens.
- La licencia Apache 2.0 permite uso comercial, pero el contenido NSFW y sin alinear puede incumplir politicas de plataformas y legislacion sobre contenido para adultos.
- No hay datos sobre sesgos, idiomas soportados ni rendimiento en tareas estandar, lo que limita la evaluacion objetiva.
- El formato EXL3 solo es compatible con ExLlamaV3/tabbyAPI; no se puede desplegar en llama.cpp, Ollama o vLLM sin reconvertir.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Alian134/Omega-Arsenal-31B-Final-2.88bpw-EXL3
- Modelo base: https://huggingface.co/ReadyArt/Omega-Arsenal-31B-Final
- ExLlamaV3 (turboderp): https://github.com/turboderp-org/exllamav3
- Atribucion de sensibilidad (Dino0040): https://huggingface.co/Dino0040/gemma-4-31b-it-exl3-optimized
