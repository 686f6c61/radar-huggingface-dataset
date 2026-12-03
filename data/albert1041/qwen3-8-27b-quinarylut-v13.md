# albert1041/Qwen3.8-27B-QuinaryLUT-v13

## Resumen

Qwen3.8-27B-QuinaryLUT-v13 es una cuantización extrema de Qwen/Qwen3.8-27B, un modelo de lenguaje de 27 mil millones de parámetros orientado a generación de texto y código. Lo publica el desarrollador independiente albert1041 bajo licencia Apache 2.0, y su rasgo definitorio es que comprime el checkpoint original en BF16 (50,96 GiB) hasta 6,12 GiB, una reducción de 8,3 veces, mediante un esquema propio de cuantización a 2,16 bits por peso (BPW) basado en trellis con codebook LUT y kernels CUDA a medida.

El objetivo declarado del autor es ejecutar un modelo insignia de 27B dentro de una GPU de consumo de 8 GB, concretamente una RTX 4060, algo imposible con cuantizaciones convencionales: INT4 (15,1 GiB) e INT3 (11,1 GiB) no caben, e INT2 estándar colapsa la calidad (perplejidad de 664 en WikiText-2). La propuesta técnica combina QTIP-HYB bitshift trellis, transformada de Hadamard por bloques, calibración KL post-entrenamiento y decodificación especulativa nativa (MTP) con CUDA Graphs.

El modelo hereda la arquitectura híbrida de Qwen3.8-27B: 64 capas con 48 de Gated DeltaNet y 16 de atención completa GQA, con ventana de contexto no especificada en la información disponible. Es relevante ahora porque demuestra que la cuantización sub-2-bit con calibración cuidadosa puede preservar capacidades de código y matemáticas (100% en HumanEval ejecutado, 96,7% en GSM8K) en hardware de gama baja, a costa de una degradación medible en perplejidad general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 64 capas (48 Gated DeltaNet + 16 atención completa GQA), con MTP nativo |
| Parametros totales | 27B (modelo base); 24,33B cuantizados (21,91B en QTIP-HYB + 2,42B en PackedINT3) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QuinaryLUT v13: QTIP-HYB Bitshift Trellis a 2,0625 BPW (90,1% de pesos) + PackedINT3 gk=256 a 3,0625 BPW (9,9% de proyecciones críticas); media de 2,16 BPW; cabecera lm_head en Q4 o BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (2 shards, 6,44 GiB total) + quinarylut_manifest.json + tokenizer original; requiere motor CUDA QuinaryLUT |

## Arquitectura y entrenamiento

El checkpoint es una cuantización post-entrenamiento (PTQ) del modelo base Qwen/Qwen3.8-27B, no un modelo entrenado desde cero. La arquitectura subyacente es un transformer híbrido de 64 capas: 48 capas usan Fused Gated DeltaNet (atención lineal con estado recurrente) y 16 capas usan atención completa con GQA y decodificación FlashDecode de copia cero. El modelo base incorpora Multi-Token Prediction (MTP) nativo, que la cuantización explota para decodificación especulativa.

El esquema de cuantización divide los pesos en dos regímenes. El 90,1% (21,91B parámetros) se comprime con QTIP-HYB Bitshift Trellis con parámetros L=12, V=2, k=2, Q=9, generando un codebook de 512 entradas en formato int8x2 en memoria compartida, con escalas fp16 gk=256, más transformada de Hadamard rápida de bloque 256 (FWHT_256) y Lookahead-LDLQ con bw=16. El 9,9% restante (2,42B parámetros), correspondiente a las 16 capas de atención completa, las MLP de las capas L00 y L63 y cuatro proyecciones QKV de borde en DeltaNet, se mantiene en PackedINT3 con granularidad gk=256 para preservar precisión en las partes sensibles. Tras el PTQ se aplicó una calibración de 1,0 época (128 pasos únicos, sin repeticiones) con alineación KL Top-64 contra el profesor BF16, sobre 1.024 secuencias de 512 tokens de WikiText-2 más datos de entrenamiento de MBPP, CodeAlpaca y GSM8K, ajustando únicamente escalas factorizadas continuas y RMSNorms mientras los códigos trellis discretos permanecen congelados.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Generación de código: 30/30 en HumanEval con ejecución real y perplejidad de código de 2,309 en el conjunto de evaluación del autor.
- Razonamiento matemático: 29/30 en GSM8K en modo greedy con límite de 512 tokens y perplejidad de 2,620.
- Decodificación especulativa nativa mediante MTP, con verificación greedy exacta al 100%.
- Inferencia por lotes con CUDA Graphs (B=1, B=5, B=8) en el motor QuinaryLUT.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito en la información disponible.
- No se documenta soporte de visión ni audio.
- Capacidades de agente multi-paso: no documentadas.

## Casos de uso

- Asistencia de código en estaciones de trabajo con GPU de 8 GB: el modelo cabe en una RTX 4060 con 7,55 GiB de VRAM activa y ofrece 30/30 en HumanEval ejecutado, lo que permite autocompletado y generación de funciones en local sin depender de la nube.
- Despliegue en el borde o en portátiles con GPU de consumo: al ocupar 6,12 GiB de pesos, se puede servir en entornos con recursos limitados donde un modelo de 27B en BF16 sería inviable.
- Evaluación de técnicas de cuantización sub-2-bit: el repositorio incluye arneses de benchmark reproducibles y comparativas con INT4, INT3, INT2 y versiones previas (v11, v12), útil para investigadores que estudien el compromiso entre compresión y calidad.
- Servicio de inferencia por lotes en GPU de centro de datos: con MTP y CUDA Graphs alcanza 170-176 tok/s en L40S con B=5 y B=8, adecuado para servir múltiples peticiones concurrentes de generación de texto.
- Prototipado de asistentes conversacionales bilingües inglés-chino: el modelo conserva los idiomas del base y puede gestionar diálogos multi-turno, aunque la longitud de contexto no está documentada.
- Investigación sobre decodificación especulativa: el MTP nativo con verificación greedy exacta al 100% sirve como banco de pruebas para estudiar aceleración de inferencia sin pérdida de fidelidad.
- Razonamiento matemático de nivel escolar en local: 29/30 en GSM8K permite resolver problemas aritméticos de varios pasos en hardware de gama baja.

## Benchmarks y rendimiento

Datos publicados por el autor. Todas las perplejidades de WikiText-2 se midieron sobre el mismo split de prueba de 32 x 512, sin etiquetas think y con límite de generación de 512 tokens para HumanEval y GSM8K.

| Modelo / cuantización | Tamano de pesos | VRAM activa (modo 4060) | Cabe en 8 GB | PPL WikiText-2 | PPL codigo (HumanEval) | PPL matematicas (GSM8K) | HumanEval ejecutado | GSM8K |
|---|---|---|---|---|---|---|---|---|
| BF16 nativo | 50,96 GiB | 50,96 GiB | No | 7,024 | - | - | - | - |
| INT4 estandar (g128) | 15,1 GiB | ~15,1 GiB | No | 7,245 | - | - | - | - |
| INT3 estandar (g64) | 11,1 GiB | ~11,1 GiB | No | 8,098 | - | - | - | - |
| QuinaryLUT v13 + KL (cabecera BF16) | 6,12 GiB | 8,6 GiB | - | 8,692 | - | - | - | - |
| QuinaryLUT v13 + KL (cabecera Q4) | 6,12 GiB | 7,55 GiB | Si | 8,763 | 2,309 | 2,620 | 30/30 (100,0%) | 29/30 (96,7%) |
| QuinaryLUT v13 (PTQ 0-train) | 6,12 GiB | 7,55 GiB | Si | 9,495 | - | - | - | - |
| QuinaryLUT v11 (SymINT2 0-train) | 6,32 GiB | 7,22 GiB | Si | 10,888 | - | - | 19/20 (95,0%) | - |
| INT2 estandar (g64) | 7,3 GiB | ~7,3 GiB | Si | 664,487 | - | - | colapsa | colapsa |

Rendimiento de generación extremo a extremo sobre las 64 capas (CUDA Graphs + MTP nativo):

| Hardware | HF Eager B=1 | v13 CUDA Graph B=1 | v13 MTP B=5 | v13 MTP B=8 | Verificacion |
|---|---|---|---|---|---|
| NVIDIA L40S (48 GB) | 10,6 tok/s | 64,9 tok/s (15,08 ms) | 170,4 tok/s | 176,1 tok/s (16,6x HF) | 100% greedy-exact |
| NVIDIA L4 (proxy de RTX 4060) | - | 26,6 tok/s (37,16 ms) | 63,2 tok/s | 56,9 tok/s | 100% exacto (B=8) |

Notas adicionales del autor: el pico de v12 SymINT2 con MTP en L40S alcanza 189,3 tok/s con 100% de exactitud; el kernel QTIP-HYB int8x2 __dp4a alcanza 472 GB/s, el 97,8% del roofline del L40S en GateUp.

## Requisitos de hardware

- VRAM estimada: 7,55 GiB en modo 4060 con cabecera Q4; 8,6 GiB con cabecera BF16. Los pesos ocupan 6,12 GiB.
- GPU recomendadas: NVIDIA L40S (48 GB) para máximo throughput (hasta 176,1 tok/s con B=8); NVIDIA L4 como equivalente funcional a RTX 4060 (hasta 63,2 tok/s con B=5).
- GPU de consumo: sí cabe en 8 GB, específicamente RTX 4060 según el autor. No se documenta compatibilidad con otras GPU de consumo ni con AMD.
- Despliegue: exclusivamente mediante el motor CUDA QuinaryLUT (github.com/AlbertCodex/quinarylut), instalable con pip install -e . No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato trellis con codebook LUT requiere kernels propios.
- Latencia: 15,08 ms por token en L40S con CUDA Graph B=1 (64,9 tok/s); 37,16 ms por token en L4 (26,6 tok/s).
- Throughput: 170,4 tok/s (B=5) y 176,1 tok/s (B=8) en L40S; 63,2 tok/s (B=5) y 56,9 tok/s (B=8) en L4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-QuinaryLUT-v13 | 27B (24,33B cuantizados) | No disponible | 8,763 | Apache 2.0 | Hugging Face, requiere motor CUDA propio |
| Qwen3.8-27B INT4 (g128) | 27B | No disponible | 7,245 | Apache 2.0 (base) | Cabe en 15,1 GiB, no en 8 GB |
| Qwen3.8-27B INT3 (g64) | 27B | No disponible | 8,098 | Apache 2.0 (base) | Cabe en 11,1 GiB, no en 8 GB |
| QuinaryLUT v11 (SymINT2) | 27B | No disponible | 10,888 | Apache 2.0 | Versión previa del mismo autor, 6,32 GiB |

La comparativa se limita a variantes del mismo modelo base porque la información disponible no incluye datos de modelos de otros fabricantes con los que contrastar. Frente a INT3 estándar, QuinaryLUT v13 sacrifica 0,67 puntos de perplejidad (8,763 frente a 8,098) a cambio de reducir el tamaño de 11,1 a 6,12 GiB y hacer posible la inferencia en 8 GB.

## Limitaciones y advertencias

- Degradación de perplejidad general: 8,763 frente a 7,024 en BF16 nativo, una pérdida de aproximadamente el 25% en WikiText-2. El modelo es utilizable pero no equivalente al original en calidad de texto general.
- El esquema de cuantización es propietario y requiere el motor CUDA QuinaryLUT; no es compatible con ecosistemas estándar como llama.cpp, vLLM u Ollama, lo que limita la portabilidad y añade dependencia de un repositorio de un solo desarrollador.
- Idiomas: solo inglés y chino documentados. El rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Longitud de contexto no documentada; no se puede garantizar el comportamiento en conversaciones largas o documentos extensos.
- Riesgo de alucinación inherente a los modelos de lenguaje, potencialmente amplificado por la cuantización agresiva a 2,16 BPW.
- Los benchmarks de HumanEval y GSM8K (30/30 y 29/30) se midieron con solo 30 ejemplos, una muestra pequeña con alta varianza; no deben interpretarse como rendimiento robusto en producción.
- El autor advierte que la calibración se realizó sobre WikiText-2, MBPP, CodeAlpaca y GSM8K, por lo que los benchmarks de código y matemáticas pueden estar parcialmente contaminados por solapamiento con los datos de calibración.
- Sesgos conocidos del modelo base no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre la calidad y seguridad del modelo cuantizado recae en el usuario.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de la comunidad sobre los resultados publicados.
- El checkpoint se creó el 3 de diciembre de 2026 según los metadatos, fecha posterior a la del conocimiento de referencia; verificar la integridad y procedencia de los archivos antes de usarlos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/albert1041/Qwen3.8-27B-QuinaryLUT-v13
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor de cuantización e inferencia QuinaryLUT: https://github.com/AlbertCodex/quinarylut
- Proyecto inspirador (entrolut): https://github.com/Sceeps/entrolut
