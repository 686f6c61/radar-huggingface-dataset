# litert-community/d1-Omni-2B-LiteRT

## Resumen

d1-Omni-2B-LiteRT es la conversion a LiteRT de LiquidAI/d1-Omni-2B, un modelo de decision multimodal (texto, imagen y audio) desarrollado por Liquid AI sobre la base de LFM3-Omni-2B. A diferencia de un modelo generativo al uso, no produce tokens: recibe un estado (cadena, JSON o solo medios), imagenes, clips de audio y una o varias preguntas con nombre, y devuelve respuestas tipadas con sus probabilidades en un unico forward pass (si/no, eleccion entre opciones, nivel ordenado, texto, numero, fecha, estimacion con intervalo y cajas delimitadoras).

El repositorio lo mantiene litert-community y esta orientado a inferencia en dispositivo: incluye grafos TFLite para secuencias de hasta 128, 256, 512, 1.024, 2.048, 4.096 y 6.144 tokens, un grafo por lotes de ocho secuencias de 128 tokens, un fichero con los ocho grafos como firmas sobre una sola copia de pesos, torres de imagen y audio, tokenizer, tabla de embeddings y un host en Python sin dependencias de PyTorch.

Su relevancia actual es practica: la conversion se hizo con litert-torch 0.10.0 para la CompiledModel API de ai-edge-litert 2.3.0, y el autor reporta 89,0 ms (mediana) por pregunta sobre un clip de audio de 10 segundos y 40,9 ms sobre el ticket de soporte de la model card original, en un Apple M4 Max con Metal y precision float32. Comunica 3.324 descargas y el repo ocupa 42,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de decision multimodal derivado de LiquidAI/LFM3-Omni-2B (torre de vision, torre de audio, proyector y grafo de decision transformer con atencion enmascarada por tablas de visibilidad) |
| Parametros totales | 2B (segun el nombre del modelo y el modelo base d1-Omni-2B; el repo empaqueta ~2,93 GB por grafo de decision en fp16) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 6.144 tokens de entrada (grafos L128, L256, L512, L1024, L2048, L4096 y L6144); lotes de 8 secuencias de hasta 128 tokens |
| Tipos de cuantizacion | float32 (host y comprobaciones), fp16 en capas fully-connected (sufijo `fp16fc` de los ficheros); pesos estaticos int8 (`qb1024` hace referencia a bloques de consulta de 1.024 en atencion, no a cuantizacion); cuantizacion completa int8 no disponible |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | lfm1.0 (etiqueta `license: other`, con `LICENSE` en el repo) |
| Formato de pesos | LiteRT / TFLite (`.tflite`), mas tokenizer, tabla de embeddings y scripts de conversion |

Ficheros principales incluidos en el repositorio:

| Fichero | Tamano (bytes) | Funcion |
|---|---:|---|
| `d1-omni-2b_decide_L128_fp16fc.tflite` | 2.934.923.056 | Grafo de decision hasta 128 tokens |
| `d1-omni-2b_decide_L256_fp16fc.tflite` | 2.935.382.112 | Hasta 256 tokens |
| `d1-omni-2b_decide_L512_fp16fc.tflite` | 2.938.800.160 | Hasta 512 tokens |
| `d1-omni-2b_decide_L1024_fp16fc.tflite` | 2.940.897.312 | Hasta 1.024 tokens |
| `d1-omni-2b_decide_L2048_fp16fc.tflite` | 2.945.091.616 | Hasta 2.048 tokens |
| `d1-omni-2b_decide_L6144_qb1024_fp16fc.tflite` | 2.961.934.864 | Hasta 6.144 tokens, atencion en bloques de consulta de 1.024 |
| `d1-omni-2b_decide_b8_L128_fp16fc.tflite` | 2.934.942.096 | Ocho secuencias de hasta 128 tokens en una llamada |
| `d1-omni-2b_decide_multi8_fp16fc.tflite` | 2.998.830.272 | Los ocho grafos como firmas de un solo fichero sobre una copia de pesos |
| `d1-omni-2b_tower_G24x24_fp16fc.tflite` | 377.915.232 | Torre de imagen y proyector para lienzo 24x24 |

Se incluyen ademas siete ficheros de torre de imagen (uno por forma de lienzo) y cuatro ficheros de audio para clips de hasta 504, 1.000, 2.000 y 3.000 tramas de caracteristicas.

## Arquitectura y entrenamiento

El modelo sigue un esquema de "decision" sin generacion autoregresiva de tokens. Las medianas (imagen y audio) se codifican en embeddings mediante torres especificas y un proyector; el grafo de decision recibe los embeddings de la secuencia junto con dos tablas pequenas que definen que posiciones atienden a cuales, aplica un transformer con atencion enmascarada y devuelve los estados ocultos tras la normalizacion final. Sobre esos estados se leen las cabezas de respuesta: `noul` (si/no), `choice` (una o varias opciones con nombre), `score` (nivel ordenado), `text`, `number` y `date` con su span, `number` con `range` para estimaciones e intervalos (p10, p90), y `box`/`boxes` para objetos e instancias en imagen. Las peticiones y respuestas siguen la interfaz `system_one()` y `system_one_batch()` del codigo del proveedor (Liquid AI, en el repositorio original del modelo base).

En cuanto a entrenamiento, la informacion disponible no detalla el numero de tokens, la composicion del dataset ni si se empleo RLHF o DPO. Si se documentan las optimizaciones de despliegue: grafos separados por longitud maxima para evitar computo innecesario, atencion en bloques de consulta de 1.024 en los grafos de 4.096 y 6.144 tokens (reduce el pico de memoria de atencion), un grafo por lotes de ocho secuencias y un fichero `multi8` que carga los ocho grafos compartiendo una sola copia de los pesos. Cuatro grafos de decision estan compilados ahead-of-time para la NPU del Qualcomm SM8850 (chip del Galaxy S26).

## Capacidades

- Respuestas tipadas con probabilidades: si/no (`noul`), eleccion entre opciones (`choice`), nivel ordenado (`score`), texto, numero y fecha con span, estimaciones numericas con intervalo (mediana, p10, p90).
- Deteccion y localizacion de objetos en imagen mediante `box` y `boxes`.
- Comprension de audio: los ejemplos de la model card original incluyen contar beeps sobre ruido y detectar si hay voz en una grabacion, con 113 tokens de entrada y cero tokens de salida.
- Multimodalidad conjunta: estado textual o JSON, imagenes y audio en la misma peticion.
- Multiples preguntas con nombre en un unico forward pass, sin generar tokens, lo que elimina la variabilidad de la decodificacion.
- Procesamiento por lotes: hasta ocho secuencias de 128 tokens en una llamada (`b8_L128`).
- Ejecucion en dispositivo: CPU, GPU Metal, GPU de movil (Pixel 11 Pro a float32) y NPU (Qualcomm SM8850).
- Host en Python para escritorio sin PyTorch, que reutiliza sin cambios `api.py`, `prompt.py` y el resto de ficheros de `provider/`.
- Seguimiento de instrucciones por pregunta mediante el campo `instructions` de cada pregunta.

## Casos de uso

- Clasificacion de tickets de soporte con salida calibrada: el modelo recibe el ticket como estado y preguntas tipadas (`noul`, `choice`, `score`) para categoria, urgencia y si requiere escalado, devolviendo probabilidades utilizables como umbral de enrutado. La model card reporta 40,9 ms por pregunta en ese escenario en M4 Max con Metal.
- Verificacion de contratos y formularios: extraccion de `date`, `number` y `text` con span sobre documentos escaneados, util para cotejar campos frente a una base de datos sin pipeline OCR + LLM generativo.
- Auditoria de audio en movil: deteccion de voz, conteo de eventos o clasificacion de clips mediante `number` con rango y `noul`, ejecutable en NPU del Galaxy S26 (67,0 ms por llamada de grafo en una pregunta).
- Inspeccion visual en linea de produccion: `box`/`boxes` para localizar instancias en una imagen, con torre de imagen para lienzo 24x24 y latencias de decenas de milisegundos.
- Extraccion estructurada sobre JSON: el estado admite cualquier valor JSON, de modo que se pueden hacer decenas de preguntas tipadas sobre un mismo registro en `system_one_batch`, por ejemplo para validar campos de un pedido antes de facturar.
- Filtrado previo en pipelines de agentes: usar el modelo como capa de decision barata (tool routing, comprobacion de guardarrailes, si/no con probabilidad) antes de invocar un LLM generativo mas costoso.
- Clasificacion de grabaciones de llamadas en dispositivos sin nube: transcripcion no disponible, pero si atributos como presencia de hablante, numero de eventos o nivel de satisfaccion en escala (`score`), con cuatro grafos de audio para clips de hasta 504, 1.000, 2.000 y 3.000 tramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni equivalentes). Los unicos datos cuantitativos son de fidelidad y latencia frente al codigo de referencia del proveedor en float32 sobre CPU:

| Prueba | Referencia (proveedor, float32 CPU) | Repo (CPU) | Repo (Metal, float32) |
|---|---:|---:|---:|
| `beeps` estimacion (mediana) | 3,0 | 3,0 | 3,0 |
| `beeps` intervalo (p10, p90) | 3,0 / 4,0 | 3,0 / 4,0 | 3,0 / 4,0 |
| `speech` P(si) | 0,06638 | 0,06638 | 0,06638 |

| Metrica | Valor |
|---|---|
| Pregunta sobre clip de audio de 10 s (Apple M4 Max, Metal, float32) | 89,0 ms de mediana |
| Pregunta sobre ticket de soporte de la model card original | 40,9 ms |
| Diferencia maxima de probabilidad frente a la referencia (texto e imagen) | 1,32e-5 |
| Diferencia maxima de probabilidad frente a la referencia (audio) | 0,000198 |
| Diferencia maxima en el ejemplo de los beeps | 8,6e-7 en P(si) |
| Pruebas superadas | 523 peticiones de texto e imagen y 67 de audio |
| Latencia en NPU Qualcomm SM8850 (Galaxy S26) | 67,0 ms por llamada de grafo y pregunta |
| Tokens en el ejemplo de los beeps | 113 de entrada, 0 de salida |

## Requisitos de hardware

- Cada grafo de decision en fp16fc ocupa entre 2,93 GB y 2,96 GB, de modo que la inferencia exige al menos ~3 GB solo para el grafo, mas la torre de imagen (~378 MB para lienzo 24x24) o la de audio y los embeddings; el repositorio completo suma 42,7 GB por incluir todas las variantes.
- El fichero `multi8` carga los ocho grafos sobre una sola copia de pesos (~3,0 GB), lo que permite alternar longitudes de secuencia sin duplicar memoria.
- GPUs de escritorio verificadas: Apple M4 Max con Metal a float32 (CPU y GPU). No se reportan pruebas en A100, H100 ni RTX 4090.
- Moviles verificados: NPU del Qualcomm SM8850 (Galaxy S26) con grafo compilado ahead-of-time; GPU del Pixel 11 Pro a float32 con LiteRT 2.2.0.
- Encaje en GPU consumer: por debajo de 3 GB de pesos mas activaciones, es plausible en tarjetas de 8 GB de VRAM, aunque el autor no publica mediciones en esas plataformas.
- Despliegue: LiteRT (ai-edge-litert 2.3.0 para la CompiledModel API) en escritorio y Android, con host Python sin PyTorch; no se incluye soporte de vLLM, llama.cpp, Ollama ni TGI, ya que el formato es TFLite y no un LLM generativo.
- Latencia observada: 40,9-89,0 ms por pregunta en M4 Max; 67,0 ms en NPU de Galaxy S26. Throughput agregado no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|---|
| d1-Omni-2B-LiteRT | ~2B | Hasta 6.144 tokens de entrada | TFLite/LiteRT (`.tflite`) | lfm1.0 | 40,9-89,0 ms por pregunta en M4 Max; 67,0 ms en NPU SM8850; sin benchmarks publicos | Hugging Face, 3.324 descargas |
| LiquidAI/d1-Omni-2B | 2B | no disponible | PyTorch (referencia del proveedor) | lfm1.0 | sin benchmarks en la informacion disponible | Hugging Face |
| LiquidAI/LFM3-Omni-2B | 2B | no disponible | PyTorch | no disponible | sin benchmarks en la informacion disponible | Hugging Face |
| Proveedor de imagen generico tipo VLM 2B (p. ej. Gemma-2-2B-family) | no disponible para esta comparacion | no disponible | safetensors, GGUF | no disponible | sin datos verificados en esta ficha | no disponible |

No hay en la informacion proporcionada cifras de benchmarks que permitan una comparacion de calidad con alternativas; la unica diferencia cuantificada es de formato y latencia en dispositivo.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni respuestas conversacionales; solo respuestas tipadas predefinidas en la peticion. No sirve para chat, redaccion ni generacion de codigo.
- Ausencia de benchmarks publicos de calidad; la unica validacion reportada es de equivalencia numerica frente al codigo de referencia del proveedor en float32.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue sin verificacion con muestras propias.
- Riesgo de alucinacion presente en `text`, `number` y `date` extraidos del estado; las probabilidades devueltas deben tratarse como calibradas frente a la referencia, no frente a la verdad del terreno.
- Las respuestas con empate cercano entre opciones pueden diferir de la referencia: la propia documentacion excluye los "near tie" de las comprobaciones de coincidencia.
- Las precisiones medidas se restringen a float32 (imprescindible para las cotas de 1,32e-5 y 0,000198); en fp16fc no se publican cotas de error.
- Licencia lfm1.0: es una licencia propia del fabricante (etiqueta `license: other`), con posibles condiciones de uso comercial que deben revisarse en el fichero `LICENSE` antes de produccion.
- Compilacion NPU limitada a un chip concreto (Qualcomm SM8850) para cuatro grafos; en el resto de aceleradores hay que usar rutas CPU/GPU y compilar.
- El repositorio pesa 42,7 GB: es necesario descargar solo los ficheros de longitud y modalidad necesarios.
- El host Python es para escritorio y no es una API de servidor; para movil, la documentacion describe escribir las entradas en un Mac y ejecutar los grafos en Android.
- Hay que esperar cambios de interfaz si se actualiza litert-torch o ai-edge-litert respecto a las versiones validadas (0.10.0 y 2.3.0).

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/d1-Omni-2B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/d1-Omni-2B
- Modelo fundacional de la familia: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Blog del fabricante: https://www.liquid.ai/blog/open-d1
- Licencia incluida en el repositorio: `LICENSE` (lfm1.0), referenciado en la model card como license_link
- Scripts de conversion, tokenizer, tabla de embeddings y fixtures de prueba: incluidos en el propio repositorio de Hugging Face
