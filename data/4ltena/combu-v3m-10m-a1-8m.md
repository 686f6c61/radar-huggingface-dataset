# 4ltena/combu-v3m-10m-a1.8m

## Resumen

Combu v3m-10m-a1.8m es un modelo de lenguaje en miniatura desarrollado por el usuario 4ltena, perteneciente a la familia Combu v3 (DeltaStream), disenada especificamente para conversion de entrada japonesa (IME, Input Method Editor). El modelo se presenta como un "Zero-Transformer" con cero atencion, cero cache KV y cero softmax, lo que lo aleja de la arquitectura transformer convencional y lo orienta a inferencia en CPU y dispositivos edge.

Con 10,03 millones de parametros totales y 1,80 millones activos por token, emplea una arquitectura Micro-MoE con un experto compartido y 29 expertos enrutados con Top-1. La pila consta de 5 capas con un unico bucle (Zero-Loop), combinando un MinGRU y cuatro bloques de Low-Rank Gated DeltaNet como mezcladores temporales. El estado recurrente es constante (87 KB en FP32), lo que elimina por completo el cache KV.

El modelo esta especializado exclusivamente en japones y su objetivo es la prediccion y conversion de texto para IME, no la generacion de texto general. Es relevante por su enfoque extremo en eficiencia: inferencia en CPU pura (Rust, cuantizacion Q8_0) con latencias p50 por debajo de 2 ms, lo que lo posiciona como candidato para integracion en sistemas de entrada en tiempo real sin GPU. El repositorio se encuentra en estado de andamiaje (scaffold): los pesos verificados aun no estan publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeltaStream (Zero-Attention, Zero-KV-Cache, Zero-Softmax), Micro-MoE con 1 experto compartido + 29 enrutados Top-1 |
| Parametros totales | 10,03 M (10,06 M con cabeza BiDIV) |
| Parametros activos | 1,80 M por token en el tronco (1,84 M incluyendo proyecciones de embedding/engram; 3,15 M incluyendo tablas de lookup) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (formato .dsv3), FP32 (estado recurrente) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y Q8_0 .dsv3 (aun no subidos; repositorio en estado scaffold) |

## Arquitectura y entrenamiento

La arquitectura DeltaStream prescinde de la atencion clasica y del cache KV. Cada una de las 5 capas emplea mezcladores temporales: un Causal ConvGate aislado por segmentos con kernel k=5, un MinGRU y cuatro bloques de Low-Rank Gated DeltaNet (H=8, d_k=16, d_v=32). La capa 0 incorpora una memoria lexica basada en un Engram de bigramas con 3 funciones hash (2.048 x 32 x 3, con un espacio de direcciones virtual de 8.59 mil millones). El estado recurrente es constante de 87 KB en FP32, residente en cache L2, con 0 bytes de cache KV.

La capa FFN es un Micro-MoE con 1 experto compartido y 29 expertos enrutados Top-1 (d_expert = 64), usando el mecanismo de balanceo sin auxiliares de DeepSeek-V3 y reportando 0 de 145 expertos muertos. El tokenizador es kototok-ime-8k (V = 8.704, con tokens especiales BOS=8698, REV_BOS=8699, EOS=8700, PAD=8697). El scoring combina un Shifted Self-Norm (S_NRM) aprendible con un Divergence-Span Bidirectional (BiDIV). No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO.

## Capacidades

- Prediccion y conversion de texto para IME japones (entrada de kana a kanji y correccion contextual).
- Generacion de texto autoregresiva basica (pipeline text-generation), aunque el modelo esta especializado en IME.
- Soporte de contexto limitado mediante estado recurrente constante, sin ventana de atencion tradicional.
- Capacidades multilingues: exclusivamente japones; no se declaran otros idiomas.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta vision, audio ni modo thinking.
- Capacidad de scoring bidireccional (BiDIV) para desambiguacion de candidatos de conversion.

## Casos de uso

- Motor de conversion IME en sistemas de entrada japoneses: el modelo predice y convierte candidatos de kana a kanji con latencias p50 inferiores a 2 ms en CPU, adecuado para integracion en teclados y editores de texto.
- IME en dispositivos edge sin GPU: gracias a su estado recurrente de 87 KB y su tamano de 10 M de parametros, puede ejecutarse en portatiles, mini-PC o sistemas embebidos con CPU convencional.
- Autocompletado y prediccion de texto en aplicaciones de escritura japonesa: el modelo puede sugerir la siguiente palabra o frase en editores y procesadores de texto.
- Correccion de entrada en tiempo real: con latencias p95 de 3-7 ms, es viable integrarlo en pipelines interactivos donde el usuario espera respuesta inmediata.
- Procesamiento por lotes de texto japones en servidores sin acelerador: al no requerir GPU ni cache KV, permite desplegar multiples instancias en un solo servidor CPU.
- Investigacion en arquitecturas eficientes: sirve como referencia reproducible para estudiar alternativas al transformer (DeltaNet, MinGRU, MoE de grano fino) en un modelo de bajo coste.

## Benchmarks y rendimiento

Resultados verificados en CPU (Rust puro, Q8_0, Ryzen 9 9950X con 8 hilos, sin GPU):

| Benchmark | Config | Precision | Latencia p50 | Latencia p95 |
|---|---|---|---|---|
| AJIMEE-200 (v1) | K=8, 8T | 75,50 % | 0,95 ms | 3,24 ms |
| AJIMEE-200 (v1) | K=16, 8T | 78,50 % (+2,5 pt vs Qwen3.5-9B) | 1,45 ms | 6,01 ms |
| AJIMEE-200 (v1) | K=20, 8T | 78,50 % | 1,70 ms | 6,92 ms |
| AJIMEE-Bench v2 (628, sin contexto) | K=8 / K=20 | 67,20 % / 68,79 % | 0,93 ms / 1,82 ms | 2,57 ms / 4,65 ms |
| AJIMEE-Bench v2 (628, con contexto) | K=8 / K=20 | 67,99 % / 69,90 % (MinCER 0,0416) | 1,01 ms / 1,81 ms | 2,61 ms / 4,36 ms |
| LREC-50 / MOZC_EVAL / NEWWORDS | K=20, 8T | 40,0 % / 72,95 % / 98,11 % | no disponible | no disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; en GPU, los pesos Q8_0 ocupan 11,64 MB y el modelo E2E 39,2 MB, por lo que cabria en cualquier GPU con mas de 100 MB de memoria.
- GPU recomendadas: cualquiera; el modelo esta disenado para CPU y no requiere acelerador.
- Cabe en GPU consumer: si, en cualquier GPU consumer (incluso integradas) por su tamano minimo.
- Opciones de despliegue: transformers (con trust_remote_code), runtime propio dashi::v3 en Rust puro con cuantizacion Q8_0; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 entre 0,93 y 1,82 ms y p95 entre 2,36 y 6,92 ms en Ryzen 9 9950X con 8 hilos (benchmarks AJIMEE).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Combu v3m-10m-a1.8m | 10,03 M (1,80 M activos) | no disponible | IME japones, Zero-Transformer, Micro-MoE | Apache 2.0 | Scaffold (pesos pendientes) |
| Qwen3.5-9B | 9 B | no disponible | LLM general | no disponible | Publicado |
| Modelos IME tradicionales (p. ej. Mozc) | no disponible | no disponible | Conversion basada en reglas/estadistica | no disponible | Publicado |

La comparacion con Qwen3.5-9B procede de la propia model card, que reporta una ventaja de 2,5 puntos en AJIMEE-200 (K=16) frente a ese modelo. No se dispone de comparaciones con otros modelos IME de codigo abierto en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio en estado scaffold: los pesos safetensors y Q8_0 no estan publicados; el modelo no es actualmente utilizable en produccion.
- Especializacion extrema: solo japones y solo tarea IME; no es adecuado para generacion de texto general, codigo ni razonamiento.
- Sin datos sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones de robustez.
- Riesgo de alucinacion en candidatos de conversion no validados; los benchmarks muestran precisiones del 40 % en LREC-50, lo que indica limitaciones en escenarios especificos.
- Longitud de contexto no documentada; el estado recurrente constante puede limitar el manejo de dependencias largas.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de pesos publicados impide su explotacion actual.
- Dependencia de codigo remoto (trust_remote_code) para cargar el modelo, con el riesgo de seguridad asociado.
- No se documenta soporte en frameworks de despliegue estandar (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Hugging Face: https://huggingface.co/4ltena/combu-v3m-10m-a1.8m
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
