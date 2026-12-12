# aiguancez/Qwen4-35B-A3B-Uncensored-Q6K-Q8-1M

## Resumen

Qwen4-35B-A3B-Uncensored-Q6K-Q8-1M es una cuantización GGUF de una versión sin censura del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba. La variante que nos ocupa la publica el usuario aiguancez, que parte del maestro BF16 sin censura de OpenUncensored y lo cuantiza con una receta mixta Q6_K/Q8_0 calibrada mediante una imatrix propia. El objetivo es ofrecer una versión de alta calidad para inferencia, código y recuperación precisa de información, manteniendo la ventana de contexto de un millón de tokens del modelo base.

El modelo es un transformer con arquitectura MoE (mezcla de expertos): pese al nombre "35B-A3B", los pesos en safetensors suman 56.376.690.560 parámetros totales, de los cuales solo una fracción (los expertos activos por token) se computa en cada paso. Soporta visión mediante un proyector multimodal independiente y decodificación especulativa con un modelo borrador DFlash2. El contexto de 1.000.000 de tokens y una salida máxima de 262.144 tokens lo sitúan en la gama de modelos de contexto largo.

Su relevancia actual radica en dos factores: por un lado, demuestra que es posible ejecutar un MoE de este tamaño con contexto de un millón de tokens en una única GPU de consumo (RTX 5090 de 24 GB) gracias a la cuantización agresiva de expertos y a técnicas de gestión de KV cache; por otro, la eliminación de censura y el soporte de visión lo hacen atractivo para investigadores que necesitan un modelo sin rechazos para estudios de alineación, evaluación de sesgos o generación de contenido sin filtros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de visión Qwen3-VL |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible (el nombre indica ~3B activos) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | GGUF Q6_K (expertos enrutados) + Q8_0 (dense, attention, head, embedding, PLE); tensores sensibles en BF16 |
| Idiomas soportados | zh, en |
| Licencia | qwen-research (licencia de investigación de Qwen) |
| Formato de pesos | GGUF (2 shards: 00001 cuerpo principal, 00002 PLE) + safetensors en el repo |
| Tamano del repo | 54,0 GB |
| Tamano de pesos GGUF | 48,74 GiB (28,47 + 20,27) |
| Vision | Si, mediante mmproj-BF16.gguf cargado en w4a8 |
| Maximo de tokens de pensamiento | 131.072 |
| Maximo de tokens de salida | 262.144 |
| Motor de inferencia | Seppia v0.6.3 |
| Decodificacion especulativa | DFlash2 (block=8, incluido en el repo) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), heredada directamente de Qwen4-35B-A3B. El modelo base incorpora una torre de visión procedente de Qwen3-VL, lo que permite procesar imágenes además de texto. La cuantización se realizó con llama.cpp (build b12973) partiendo directamente de los pesos BF16 del maestro sin censura de OpenUncensored (105,8 GiB en 33 shards de safetensors), sin pasar por productos intermedios GGUF o FP8. Se usó una imatrix propia construida con 64 chunks de calibración para preservar la precisión en las capas más sensibles.

La receta de cuantización asigna Q6_K a los expertos enrutados y Q8_0 a las capas dense, atención, cabeza de salida, embeddings y PLE, dejando algunos tensores sensibles en BF16. El autor verificó la integridad de 912 tensores (nombre, tipo, shape y bytes) antes y después del split. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo fases de RLHF o DPO; estos datos corresponden al modelo original de Qwen y no se detallan en la información proporcionada. La innovación técnica destacable es la combinación de contexto de un millón de tokens con decodificación especulativa DFlash2 y gestión de KV cache mediante SealKV, que permite mantener el modelo dentro de un presupuesto de VRAM de 18-19 GB en una RTX 5090.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 1.000.000 de tokens.
- Modo de pensamiento (etiquetas think) con hasta 131.072 tokens de razonamiento interno y 262.144 tokens de salida.
- Generación de código y matemáticas, orientada por el autor a "inferencia, código y recuperación precisa".
- Procesamiento de visión: soporte de imágenes mediante el proyector mmproj-BF16.gguf.
- Capacidades multilingües limitadas a chino (zh) e inglés (en).
- Eliminación de censura: la model card reporta 0/12 rechazos con el pensamiento desactivado y 0/12 con el pensamiento activado a 8K.
- No se menciona soporte explícito de tool calling o function calling en la información disponible.
- No se menciona soporte explícito de agentes o multi-step reasoning más allá del modo de pensamiento.

## Casos de uso

- Investigación sobre alineación y censura: el modelo permite estudiar el comportamiento de un LLM sin rechazos, comparando respuestas con la versión censurada del mismo base para analizar qué se filtra y por qué. Es adecuado por su naturaleza "uncensored" y su contexto largo.
- Análisis de documentos extensos: con 1M de tokens de contexto se pueden cargar libros completos, expedientes o bases de código y hacer preguntas sobre ellos sin fragmentar. La recuperación precisa a esa profundidad está validada por el autor (16/16 en pruebas de aguja a 1M).
- Generación de código en pipelines: el modelo está orientado a código y puede integrarse en flujos de revisión o generación, aunque no se documenta tool calling, por lo que la integración sería vía API de texto.
- Procesamiento de imágenes con contexto largo: combinando visión y 1M de tokens se pueden analizar colecciones de capturas, diagramas o documentos escaneados junto a texto de referencia.
- Despliegue en hardware de consumo: con una RTX 5090 de 24 GB y un presupuesto de VRAM de 18-19 GB se puede servir el modelo con contexto completo, lo que lo hace viable para laboratorios pequeños o desarrolladores individuales.
- Evaluación de cuantizaciones: al ser una receta Q6_K/Q8_0 con imatrix, sirve como referencia para medir la pérdida de calidad frente al BF16 en tareas de razonamiento y recall.
- Experimentos de decodificación especulativa: el DFlash2 incluido permite estudiar el impacto del draft model en throughput y latencia en un MoE de este tamaño.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados son mediciones de velocidad del autor en una RTX 5090 de 24 GB con Seppia v0.6.3:

| Prueba | Presupuesto 18 GB | Presupuesto 19 GB |
|---|---|---|
| Aguja a 1,0M (16 pruebas) | 16/16 | 16/16 |
| Lectura a 1,0M | 5754 / 5854 / 6089 tok/s | 6085 tok/s |
| Decodificación profunda a 1,0M | 362 / 398 / 413 tok/s | 346 tok/s |
| Decodificación texto corto (2,4K) | 624 tok/s (602–638) | 550 tok/s |
| Decodificación a 32K | 633 tok/s | 590 tok/s |
| Visión | Correcta | Correcta |
| Rechazos (pensamiento off / on 8K) | 0/12, 0/12 | — |
| VRAM pico a 1,0M | ~23,0 GB | ~23,8 GB |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~23,0 GB de pico con contexto de 1M y presupuesto de 18 GB; ~23,8 GB con presupuesto de 19 GB. El autor advierte que 18 GB es una configuración "cerca del límite" y recomienda dejar al menos 1 GB de margen.
- GPU recomendadas: RTX 5090 de 24 GB (única configuración validada por el autor). Para el modelo en BF16 se necesitarían ~106 GB, lo que exige múltiples A100/H100.
- Cabe en GPU de consumo: sí, en RTX 5090 de 24 GB con la cuantización Q6_K/Q8_0 y gestión SealKV. En GPUs de 16 GB o menos no hay datos que confirmen su viabilidad.
- Opciones de despliegue: Seppia v0.6.3 es el motor documentado (con soporte de SealKV y DFlash2). El formato GGUF es compatible con llama.cpp, pero las características de contexto 1M y visión dependen del soporte del motor; no se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: ver tabla de benchmarks. Destaca la decodificación de ~600 tok/s en texto corto y ~350-400 tok/s a 1M de profundidad, con lectura de ~6.000 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Q6K-Q8-1M (este) | 56,4B | 1M | qwen-research | GGUF + safetensors | Sin censura, visión, DFlash2, validado en RTX 5090 |
| Qwen4-35B-A3B (base) | 56,4B (según safetensors) | 1M (según este derivado) | qwen-research | safetensors | Modelo original de Alibaba, con censura |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | BF16 safetensors | Maestro sin censura del que deriva esta cuantización |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada, por lo que no es posible comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo sin censura, es previsible que reproduzca sesgos y contenido sensible sin filtro.
- Riesgo de alucinación: no cuantificado; como todo LLM, puede generar información falsa, especialmente en contextos largos donde el recall no es perfecto.
- Limitaciones de idioma: solo chino e inglés; no hay soporte declarado de castellano.
- Restricciones de licencia: licencia qwen-research, orientada a investigación; el uso comercial puede estar restringido y requiere revisar los términos de Qwen. La model card pide cumplir la legislación local y la licencia de Qwen.
- Estabilidad: el autor reporta un fallo en una ejecución en frío con presupuesto de 18 GB antes de aplicar un parche; se recomienda margen de VRAM.
- Compatibilidad: las funciones de contexto 1M, visión y DFlash2 dependen de Seppia v0.6.3; otros motores GGUF pueden no soportarlas.
- Contenido sin censura: la ausencia de rechazos implica que el modelo puede generar contenido inapropiado, ilegal o dañino; requiere supervisión en producción.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/aiguancez/Qwen4-35B-A3B-Uncensored-Q6K-Q8-1M
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Maestro sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Draft model DFlash2: https://huggingface.co/RadixArk
- llama.cpp: no disponible en la información proporcionada
- Seppia: no disponible en la información proporcionada
