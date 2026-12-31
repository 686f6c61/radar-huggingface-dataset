# Grand011/Kitten-V2-24M-Base

## Resumen

Kitten-V2-24M-Base es un modelo de lenguaje de tipo transformer con bucle ("looped transformer") de 23,43 millones de parámetros, entrenado desde cero por el autor Grand011 sobre 1,55 mil millones de tokens y sin modelo maestro externo. Resuelve el problema de conseguir una profundidad efectiva mayor sin aumentar el número de parámetros: dos capas de preludio, cuatro capas compartidas que se ejecutan entre 1 y 4 veces y dos capas de coda dan una profundidad efectiva de entre 8 y 20 capas.

La versión V2 añade adaptadores LoRA por bucle (rango 24, dropout de bucle 0,15) dentro del bloque recurrente compartido y una convolución causal depthwise ShortConv(k=3) sobre las proyecciones K y V. Con ello reduce la perplejidad en FineWeb-Edu de 38,43 (Kitten-V1.5-22.5M) a 29,41 usando un 32 % menos de tokens (1,55B frente a 2,27B), y alcanza 0,9969 de BPB medio en cuatro dominios.

Es relevante ahora como banco de pruebas reproducible de profundidad elástica, LoRA por bucle y decodificación especulativa automática (el propio modelo genera los borradores con k=1 y los verifica con k=4, con 1,52x de aceleración y 72,0 % de aceptación, bit-exact). Su ventana de contexto es de 512 tokens y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con bucle compartido (looped transformer): 2 capas de preludio, 4 capas core compartidas repetidas k veces (k en 1..4), 2 capas de coda; GQA con puerta (6 cabezas query / 2 KV), QK-Norm, SwiGLU (FF=1280), RoPE theta=50000, LoRA por bucle (rango 24) y ShortConv(k=3) en K y V |
| Parametros totales | 23.429.248 (23,43M) |
| Parametros activos | No aplica (no es MoE); profundidad efectiva variable de 8 a 20 capas segun k |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (el autor publica pesos en fp32 en el ejemplo de uso; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con codigo personalizado (custom_code, requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con un bloque recurrente compartido. El modelo tiene D=384, 6 cabezas de consulta y 2 de clave/valor con GQA con puerta, QK-Norm, SwiGLU con FF=1280, RoPE con theta=50000 y vocabulario BPE de 16.384 tokens con pesos atados (tied embeddings). Dos capas de preludio preceden a cuatro capas core que se aplican k veces (k de 1 a 4), seguidas de dos capas de coda, lo que permite ajustar la profundidad efectiva entre 8 y 20 capas en inferencia sin cambiar los pesos. La innovación de la V2 son los adaptadores LoRA por bucle (rango 24 aplicados a `wo` y `w_dn`, con dropout de bucle 0,15) y la ShortConv causal k=3 sobre K y V, que aportan memoria local y especialización por pasada.

El entrenamiento se hizo desde cero sobre 1,55B de tokens de FineWeb-Edu, Cosmopedia-v2, FineMath-4+ y CodeParrot, combinando tres objetivos: entropía cruzada de siguiente token, JEPA de latente futuro y destilación de profundidad propia (self-depth KD, de k=4 hacia k=1 y k=2). No se menciona uso de RLHF o DPO en la información disponible. El resultado es un modelo de profundidad elástica que permite trayectorias de decodificación especulativa propias: borradores a k=1 verificados a k=4, con 1,52x de aceleración y 72,0 % de tasa de aceptación, además de ser bit-exact.

## Capacidades

- Generación de texto autoregresiva en inglés, con longitud de contexto limitada a 512 tokens.
- Profundidad de cómputo configurable en inferencia (parámetro `k_loops` de 1 a 4), lo que permite intercambiar calidad por latencia.
- Decodificación especulativa automática integrada (borrador k=1, verificación k=4), documentada como bit-exact.
- Modelado de texto general y de dominio específico: el autor reporta BPB en FineWeb-Edu, FineMath, Python (CodeParrot) y SimpleWiki.
- Comprensión básica de tareas de sentido común y elección múltiple a nivel cero-shot (ARC-Easy, ARC-Challenge, PIQA, HellaSwag, WinoGrande).
- No dispone de tool calling, function calling ni modo de razonamiento o etiquetas think documentados.
- No dispone de capacidades de visión, audio ni agentes multi-paso documentadas.

## Casos de uso

- Investigación en arquitecturas recurrentes y de profundidad elástica: el modelo sirve como referencia reproducible para estudiar el efecto de k (1, 2, 4) sobre perplejidad y BPB, con tablas публикadas por profundidad.
- Evaluación de LoRA por bucle: al aplicar adaptadores de rango 24 a `wo` y `w_dn`, permite medir cuánto gana una capa compartida cuando cada pasada se especializa frente a un bloque puramente compartido.
- Pruebas de decodificación especulativa automática: el modo k=1 -> k=4 con 1,52x de aceleración y 72 % de aceptación sirve para validar implementaciones propias de verificación especulativa bit-exact.
- Prototipado de completado de texto corto en inglés: con 512 tokens de contexto y 23,43M de parámetros es adecuado para tareas de autocompletado de párrafos o plantillas cortas en un entorno de desarrollo local.
- Aprendizaje y docencia sobre transformers personalizados: el modelo usa `trust_remote_code=True` con una definición de arquitectura propia (GQA con puerta, QK-Norm, SwiGLU, RoPE, LoRA por bucle, ShortConv) que puede inspeccionarse como ejemplo didáctico.
- Banco de pruebas de cuantización y despliegue en CPU: por su tamaño, cabe en una sola CPU o GPU de gama baja y permite medir latencia y consumo sin infraestructura de servidor.
- Generación de código de bajo nivel de dominio (Python): el autor reporta 0,573 de BPB en Python, lo que lo hace utilizable como línea base en estudios de modelado de código pequeño.

## Benchmarks y rendimiento

Evaluación cero-shot con 500 ejemplos por tarea para Kitten-V2 y tablas públicas de lm-evaluation-harness para los modelos externos:

| Modelo | Parametros | Tokens | ARC-Easy | PIQA | HellaSwag | WinoGrande | Media |
|---|---:|---:|---:|---:|---:|---:|---:|
| Kitten-V2-24M-Base (k=4) | 23,4M | 1,55B | 36,6 % | 58,6 % | 39,4 % | 50,4 % | 46,25 % |
| Pythia-70M | 70M | 300B | 37,4 % | 59,8 % | 27,3 % | 51,9 % | 44,10 % |
| Pythia-160M | 162M | 300B | 43,2 % | 62,1 % | 30,2 % | 52,6 % | 47,03 % |
| GPT-2 Small | 124M | 40B | 43,8 % | 62,9 % | 31,1 % | 51,6 % | 47,35 % |
| SmolLM2-135M | 135M | 2,0T | 64,3 % | 68,3 % | 43,2 % | 53,4 % | 57,30 % |

Comparativa entre versiones de la familia Kitten:

| Metrica | Kitten-V1-12M | Kitten-V1.5-22.5M | Kitten-V2-24M |
|---|---:|---:|---:|
| Parametros | 11,84M | 22,52M | 23,43M |
| Contexto | 256 | 512 | 512 |
| Tokens | 260M | 2,27B | 1,55B |
| Perplejidad FineWeb-Edu (k=4) | 55,68 | 38,43 | 29,41 |
| BPB medio 4 dominios (k=4) | 1,3964 | 1,1340 | 0,9969 |
| BPB Python (k=4) | 0,858 | 0,692 | 0,573 |
| Media 5 benchmarks (k=4) | 38,16 % (n=500) | 40,80 % (n=200) | 41,40 % (n=500) |
| Decodificacion especulativa (k=1 -> 4, bit-exact) | 1,60x | 1,50x | 1,52x (72,0 % aceptacion) |

Rendimiento por profundidad (Base EMA):

| Profundidad | Capas efectivas | Perplejidad FineWeb-Edu (BPB) | BPB FineMath | BPB Python | BPB SimpleWiki | BPB medio |
|---|---:|---:|---:|---:|---:|---:|
| k=1 | 8L | 30,55 (1,229) | 1,218 | 0,580 | 1,122 | 1,0090 |
| k=2 | 12L | 29,69 (1,219) | 1,206 | 0,573 | 1,112 | 0,9992 |
| k=4 | 20L | 29,41 (1,215) | 1,202 | 0,573 | 1,109 | 0,9969 |

Desglose de 5 benchmarks (n=500):

| Profundidad | ARC-Easy | ARC-Challenge | PIQA | HellaSwag | WinoGrande | Media |
|---|---:|---:|---:|---:|---:|---:|
| k=1 (8L) | 36,4 % | 22,2 % | 58,8 % | 39,8 % | 51,2 % | 41,68 % |
| k=4 (20L) | 36,6 % | 22,0 % | 58,6 % | 39,4 % | 50,4 % | 41,40 % |

## Requisitos de hardware

- Con 23,43M de parámetros, los pesos en fp32 ocupan aproximadamente 94 MB; en fp16/bf16, unos 47 MB. No se han publicado resultados de cuantizaciones int8 o GGUF para este modelo.
- Cabe en cualquier GPU consumer, incluida una iGPU o una CPU moderna, sin acercarse a los límites de VRAM de una RTX 4090 o de tarjetas de gama de entrada como una GTX 1650.
- Para inferencia en servidor no necesita A100, H100 ni GPUs de centro de datos; su uso está pensado para entornos de desarrollo, pruebas yexperimentos.
- Opciones de despliegue documentadas: `transformers` con `trust_remote_code=True` (ejemplo del autor con `AutoModelForCausalLM` y `AutoTokenizer` en fp32). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, aunque el formato de pesos safetensors podría convertirse a llama.cpp si se dispone de conversor para esta arquitectura personalizada.
- Latencia y throughput: no se han publicado datos absolutos de tokens por segundo ni latencia. El único dato relativo es la aceleración de 1,52x de la decodificación especulativa automática bit-exact (k=1 como borrador, k=4 como verificador) con 72,0 % de aceptación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens de entrenamiento | Media 5 benchmarks | Licencia | Formatos |
|---|---:|---:|---:|---:|---|---|
| Kitten-V2-24M-Base | 23,4M | 512 | 1,55B | 46,25 % (4 benchmarks) | Apache 2.0 | safetensors + custom_code |
| Pythia-70M | 70M | 2048 | 300B | 44,10 % | Apache 2.0 | safetensors |
| Pythia-160M | 162M | 2048 | 300B | 47,03 % | Apache 2.0 | safetensors |
| GPT-2 Small | 124M | 1024 | 40B | 47,35 % | MIT (modelo) | safetensors / pytorch |
| SmolLM2-135M | 135M | 2048 | 2,0T | 57,30 % | Apache 2.0 | safetensors |

Kitten-V2-24M-Base iguala o supera a Pythia-70M con un tercio de parámetros y supera en HellaSwag a Pythia-160M y GPT-2 Small, pero queda muy por detrás de SmolLM2-135M, entrenado con tres órdenes de magnitud más de tokens. Sus ventajas diferenciales son la profundidad elástica (k ajustable sin retrenar), el contexto de 512 tokens (inferior a los 1024-2048 de Pythia y SmolLM2) y la capacidad de decodificación especulativa integrada, que los modelos comparables no incorporan de serie.

## Limitaciones y advertencias

- Memoria factual muy limitada: con 23,43M de parámetros y 512 tokens de contexto el modelo no puede retener conocimiento factual extenso, según indica el propio autor.
- solo inglés: la model card restringe el modelo a `en`; el rendimiento en castellano u otros idiomas no está documentado y no debería asumirse.
- Contexto corto (512 tokens): inadecuado para documentos largos, conversaciones extensas o recuperación aumentada sin fragmentación previa.
- Riesgo elevado de alucinación en hechos, nombres, fechas y cifras por su escala y por su entrenamiento centrado en FineWeb-Edu y cosmopedia; conviene verificar cualquier salida factual.
- Requiere `trust_remote_code=True`: ejecuta código de arquitectura personalizada del autor, lo que implica revisión de seguridad del repositorio antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial sin atribución adicional obligatoria más allá de la licencia, pero el modelo de instrucciones (`Kitten-V2-24M-Instruct`) y la demo tienen sus propios términos que deben consultarse.
- Es un modelo experimental: la model card lo describe explícitamente como un modelo pequeño y experimental para probar profundidad con bucle, LoRA por bucle y decodificación especulativa automática, no como un modelo de producción.
- No soporta tool calling, function calling, agentes ni multimodalidad; no se documentan cuantizaciones oficiales que reduzcan el uso de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grand011/Kitten-V2-24M-Base
- Version instruct: https://huggingface.co/Grand011/Kitten-V2-24M-Instruct
- Demo en Spaces: https://huggingface.co/spaces/Grand011/Kitten-V2-24M-Demo
- Kitten-V1.5-22.5M-Base: https://huggingface.co/Grand011/Kitten-V1.5-22.5M-Base
- Kitten-V1-12M-Base: https://huggingface.co/Grand011/Kitten-V1-12M-Base
