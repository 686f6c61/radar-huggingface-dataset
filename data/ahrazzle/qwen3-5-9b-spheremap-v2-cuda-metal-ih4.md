# ahrazzle/Qwen3.5-9B-SphereMap-v2-CUDA-Metal-IH4

## Resumen
Qwen3.5-9B-SphereMap-v2-CUDA-Metal-IH4 es una cuantizacion a 4 bits del decodificador de texto Qwen/Qwen3.5-9B publicada por el usuario ahrazzle. El autor aplica un codec trellis con rotacion de Hadamard de 64 elementos (denominado IH-4) sobre 200 matrices de proyeccion y usa kernels Triton fusionados para CUDA. El resultado es un safetensors de 5.784.731.624 bytes que, segun la model card, empaqueta 8.953.803.264 parametros con 5,1685 bits por parametro a nivel de fichero.

La relevancia practica es la eficiencia de despliegue: segun las mediciones del autor en una RTX 3080 Laptop de 8 GiB, la variante cuantizada mantiene el modelo completo residente en VRAM y multiplica por 24,8 el throughput de decodificacion frente a una linea base BF16 que transmite de memoria 23 bloques (20,173 tok/s frente a 0,814 tok/s), reduciendo la energia por token de 41,510 a 3,951 J/tok.

Es un lanzamiento de perfil bajo (9 descargas, 0 likes, sin paper ni repositorio adicional enlazado en la informacion disponible) orientado a ingenieros que necesiten ejecutar un modelo de alrededor de 9B en GPU de consumo con restricciones de memoria o de energetica por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (config de texto de Qwen/Qwen3.5-9B), cuantizacion post-entrenamiento SphereMap IH-4 con rotacion de Hadamard H64 |
| Parametros totales | 8.953.803.264 (solo texto); el Hub reporta 5.637.485.056 parametros en los pesos empaquetados |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IH-4 (codec trellis tipo TFP6, beam 8, atributos FP16 de RMS) a 4,25 bpw en 200 proyecciones; W8 simetrico a 8,25 bpw en embedding y lm_head (no atados); 225 tensores en precision original; media de fichero 5,1685 bpw |
| Idiomas soportados | en (segun metadatos del repositorio y model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (5.784.731.624 bytes; payload de tensores 5.784.633.856 bytes; 829 tensores: 604 cuantizados en 202 modulos empaquetados y 225 en precision de origen) |

## Arquitectura y entrenamiento
El modelo base es Qwen/Qwen3.5-9B, del que esta publicacion toma la configuracion de texto y descarta explicitamente los tensores de vision y de prediccion multi-token. La cuantizacion se aplica a 32 capas del transformer: 200 matrices de proyeccion se codifican a 4,25 bits por peso en grupos de 64 elementos, cada grupo rotado con una matriz de Hadamard de 64 elementos antes de aplicar el codec trellis IH-4 (representado con planos uint8 grueso y fino y un FP16 de RMS de grupo). El embedding y la cabeza de lenguaje, no atados entre si, se cuantizan de forma simetrica a 8 bits (8,25 bpw). Los 225 tensores restantes permanecen en la precision de origen.

No se declara entrenamiento adicional ni ajuste fino: el proceso es de compresion post-entrenamiento. La innovacion tecnica es el planificador de cuantizacion (los tags indican triton, cuda, hadamard) y los kernels Triton fusionados para describir y computar con el codec. Segun la model card, la rotacion H64 mejora la fidelidad sobre una LUT de 4 bits sin rotar: SQNR medio de 22,3555 dB frente a 19,7753 dB en las 32 matrices down_proj, aunque el autor advierte que el cambio combina codec y rotacion y que la ganancia esta confundida entre ambos factores. Frente a su publicacion anterior (ahrazzle/Qwen3.5-9B-E8Y-PCWSC-4.5bpw-mlabs), el SQNR medio de proyecciones sube 1,9801 dB y el tamano de fichero baja un 27,45 % (7,973.535.744 a 5.784.731.624 bytes). Se declara tambien una prueba de paridad bajo decodificacion voraz con cinco prompts: cuatro coinciden token a token con la linea base BF16.

## Capacidades
- Generacion de texto autoregresiva y conversacional (pipeline text-generation, tag conversational en el Hub), heredada del modelo base Qwen/Qwen3.5-9B.
- Decodificacion voraz verificada con 128 pasos consecutivos y 0 logits NaN o Inf en las pruebas del autor.
- Razonamiento y resolucion de problemas algebraicos simples (se documenta un prompt de algebra de primer grado para la prueba de paridad).
- Ejecucion completa residente en GPU de 8 GiB mediante kernels Triton CUDA fusionados, con descompresion independiente en FP32 disponible para verificacion.
- Capacidades de vision y de prediccion multi-token excluidas en este paquete (no presentes en los pesos).
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades multimodales: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los metadatos limitan el idioma a ingles.

## Casos de uso
- Inferencia en portatiles con GPU de 8 GiB: con 6.205 MiB de pico de VRAM en la RTX 3080 Laptop del autor y el modelo completo residente, permite ejecutar un decodificador de 8,95B en equipos donde BF16 queda en el limite de eviction; la linea base transmitida aun iba a 0,814 tok/s, frente a 20,173 tok/s de IH-4.
- Prototipado offline con presupuesto energetico: 3,951 J/tok frente a 41,510 J/tok en el experimento publicado (0,140 Wh por ejecucion de 128 tokens) reduce el consumo de bateria de sesiones largas de generacion en un factor aproximado de 10,5.
- Investigacion en metodos de cuantizacion: el autor publica SHA-256 del safetensors, del script qwen35_spheremap.py, metricas de SQNR, divergencia KL (0,066375 nats) y acuerdo top-1 (86,97 %, 227 de 261 tokens), lo que sirve como punto de referencia reproducible para evaluar codecs trellis con rotacion.
- Evaluacion de fidelidad de cuantizacion en aplicaciones de algebra y razonamiento: las pruebas de paridad token a token permiten medir el impacto de errores de redondeo en casos de margen de logit estrecho (el autor documenta un fallo en un prompt de algebra).
- Despliegue de punto final de servicio en memoria limitada: al empaquetar proyecciones a 4,25 bpw y reducir el fichero a 5,78 GB, encaja en instancias GPU pequeñas donde no cabe una version BF16 de 17-18 GB.
- Linea base para comparativas de codecs: la model card aporta cifras de SQNR (19,7753 dB LUT4 frente a 22,3555 dB IH-4 en down_proj) que sirven para reproducir la comparativa de estrategias de cuantizacion en un mismo modelo base.

## Benchmarks y rendimiento

| Metrica | BF16 transmitido (23 bloques) | IH-4 residente | Ratio |
|---|---|---|---|
| Throughput (tok/s) | 0,814 | 20,173 | 24,8x |
| Pico de VRAM en placa (MiB) | 6.761 | 6.205 | 0,92x |
| Pico asignado (MiB) | 6.162 | 5.604 | 0,91x |
| Energia por token (J/tok) | 41,510 | 3,951 | 10,5x |
| Potencia media (W, NVML 100 Hz) | 33,77 | 79,71 | 2,36x |
| Perplejidad de chat (261 objetivos desplazados) | 10,5080 | 10,1881 | 0,97x |

Acuerdo top-1 entre brazos: 86,97 % (227 de 261 tokens); divergencia KL de BF16 a IH-4: 0,066375 nats. Ambos brazos con 0 NaN/Inf en logits y 0 secuencias con triple repeticion.

| Hardware | Carga | Potencia media (W) | Energia/token (J/tok) | Eficiencia (tok/J) | Energia de la ejecucion (Wh) | Temperatura pico (C) |
|---|---|---|---|---|---|---|
| RTX 3080 Laptop 8 GiB | BF16 128 tokens voraces | 33,77 | 41,510 | 0,024 | 1,476 | 65 |
| RTX 3080 Laptop 8 GiB | IH-4 128 tokens voraces | 79,71 | 3,951 | 0,253 | 0,140 | 76 |

| Metrica | IH-4 (esta version) | E8Y-PCWSC (anterior) | Delta |
|---|---|---|---|
| Tamano de fichero (bytes) | 5.784.731.624 | 7.973.535.744 | -2.188.804.120 (-27,45 %) |
| bpw de fichero | 5,1685 | 7,1242 | -1,9556 |
| bpw de proyecciones | 4,25 | 4,5025 | -0,2525 |
| SQNR medio de proyecciones (dB) | 22,3463 | 20,3662 | +1,9801 |
| SQNR medio de down_proj (dB) | 22,3555 | 19,9257 | +2,4299 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La version anterior del autor publico cifras en H200 (11,19 tok/s fusionado, 8,112 GiB de pico, PPL WT2 8,6010, PPL C4 13,4363), que el propio autor afirma no son directamente comparables.

## Requisitos de hardware
- VRAM estimada para inferencia: 5.604 MiB asignados y 6.205 MiB de pico en placa medidos en RTX 3080 Laptop 8 GiB con el modelo entero residente.
- GPU probada: NVIDIA RTX 3080 Laptop 8 GiB. El paquete declara kernels Triton para CUDA; el nombre incluye Metal, aunque no se aportan mediciones en Apple Silicon.
- GPU recomendadas: por tamano de pesos (5,78 GB), cualquier GPU con 8 GB de VRAM o mas deberia poder mantener el modelo residente; no se publican mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, con 8 GB como referencia medida.
- Opciones de despliegue: carga mediante safetensors con el script qwen35_spheremap.py y kernels Triton CUDA fused; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 20,173 tok/s en decodificacion voraz en RTX 3080 Laptop 8 GiB; no se informa de latencia de prefill ni de cifras en datacenter.
- Notas de energial: telemetria provisional y no controlada (estado declarado UNCONTROLLED_LAPTOP_NOT_CLAIMED), sensible a estado termico, temperatura ambiente y curva de ventilador.

## Comparativa con modelos similares

| Modelo | Parametros (texto) | Formato/bpw | Contexto | Licencia | Metricas clave |
|---|---|---|---|---|---|
| Qwen3.5-9B-SphereMap-v2-CUDA-Metal-IH4 | 8.953.803.264 | safetensors, 4,25 bpw en 200 proyecciones, 5,1685 bpw de fichero | no disponible | apache-2.0 | 20,173 tok/s y 6.205 MiB pico en RTX 3080 Laptop 8 GiB |
| ahrazzle/Qwen3.5-9B-E8Y-PCWSC-4.5bpw-mlabs | 8.953.803.264 (mismo base) | safetensors, 4,5025 bpw en proyecciones, 7,1242 bpw de fichero | no disponible | apache-2.0 | 11,19 tok/s y 8,112 GiB pico en H200 (no comparable) |
| Qwen/Qwen3.5-9B (base) | 8.953.803.264 | BF16 (mismo esquema de texto) | no disponible | apache-2.0 | Referencia de paridad; en el experimento transmitido a 0,814 tok/s en RTX 3080 Laptop |
| Otros modelos de ~9B en 4 bits | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Riesgo de error aritmetico por ruido de cuantizacion: el prompt "Solve 3x + 7 = 28 for x." devuelve 9 en lugar de 7 (correcto); el margen de logit es de -2,875 frente a +1,75 en BF16, y el fallo se reproduce con desempaquetado FP32 independiente y prefill token a token, por lo que es error de cuantizacion, no de kernel.
- Telemetria de energia declarada como provisional y no controlada (UNCONTROLLED_LAPTOP_NOT_CLAIMED); las cifras son de un portatil concreto y no constituyen una medicion de eficiencia en datacenter.
- Las mediciones de throughput son de una unica GPU (RTX 3080 Laptop 8 GiB) y una unica carga (128 pasos voraces); no hay extrapolacion a otros hardwares ni a generacion muestreada.
- El paquete excluye los tensores de vision y de prediccion multi-token: no sirve para tareas multimodales ni de decodificacion especulativa con cabezas MTP.
- Los metadatos declaran solo ingles como idioma; no hay evidencia de capacidades multilingues ni de un contexto concreto.
- El autor advierte que la ganancia SQNR de la rotacion H64 frente a LUT4 sin rotar no es atribuible en aislamiento (cambian codec y rotacion a la vez).
- No se documenta soporte para vLLM, llama.cpp, Ollama o TGI; integrar el codec requiere el script y los kernels del autor, lo que limita el despliegue en infraestructura estandar.
- La licencia apache-2.0 cubre el paquete publicado, pero el autor no documenta auditorias sobre sesgos del modelo base; el sesgo heredado de Qwen/Qwen3.5-9B no es evaluable con los datos disponibles.
- Repositorio con 9 descargas y 0 likes y sin paper ni issue tracker propio: el soporte y la validacion independiente son limitados.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ahrazzle/Qwen3.5-9B-SphereMap-v2-CUDA-Metal-IH4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Publicacion anterior del autor (referenciada en la model card): https://huggingface.co/ahrazzle/Qwen3.5-9B-E8Y-PCWSC-4.5bpw-mlabs
- SHA-256 de model.safetensors: 765fd241eac57cc950d6f2f145f63680252de85b74ec2256526f6990eca4af7d
- SHA-256 de qwen35_spheremap.py: a8aae023286b58d44ed7e01a116df20e8bacf8b29050b93d27d3b62d00270216
