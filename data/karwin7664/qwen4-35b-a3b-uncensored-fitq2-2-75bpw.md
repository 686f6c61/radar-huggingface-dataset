# karwin7664/Qwen4-35B-A3B-Uncensored-FITQ2-2.75bpw

## Resumen

Qwen4-35B-A3B-Uncensored-FITQ2-2.75bpw es un checkpoint cuantizado del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, un fine-tune sin censura de la familia Qwen4-35B-A3B con arquitectura MoE (mixture of experts) y modalidad image-text-to-text. Lo publica el usuario karwin7664 el 27 de diciembre de 2026 y utiliza el método de cuantización en trellis FITQ 2.0 (v2.0.1) del proyecto Morrowmake/fitq, con un bitrate efectivo de 2,75 bpw.

El principal atractivo del checkpoint es el ahorro de memoria: los pesos de texto en GPU ocupan 11,84 GiB (12,71 GB) y el total de pesos en GPU asciende a 12,77 GiB (13,71 GB), incluyendo 0,32 GiB de visión en fq6 y 0,61 GiB de MTP en fq6. Esto permite ejecutar un modelo MoE de 35B en bruto (24.603.952.776 parámetros según los metadatos del Hub) en una GPU de 16 GB de VRAM, siempre que se acompañe de 48-64 GB o más de RAM de host para alojar la tabla Engram exacta de 38,15 GiB.

La relevancia de esta publicación radica en la combinación de una cuantización de muy baja precisión (2,75 bpw) con mecanismos de recuperación de escalas (+0 B healed) y una tabla Engram sin pérdida en host, lo que reduce el impacto habitual de las cuantizaciones agresivas. El autor reporta 0,05324 KL media (0,05084 KL macro por dominio) y un 93,25 % de acuerdo top-1 y un 99,62 % de acuerdo top-5 frente al modelo BF16 original en 94.347 tokens evaluados.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia Qwen4, tag `qwen4_moe`); incluye torre de visión y módulo MTP |
| Parámetros totales | 24.603.952.776 (según metadatos del Hub); la denominación comercial del modelo es 35B-A3B |
| Parámetros activos | No disponible (el nombre indica ~3B activos, pero no se detalla en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FITQ 2.0 en trellis, 2,75 bpw efectivos; subtipos fq6 para visión y MTP; tabla Engram en BF16 sin pérdida en host |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (FITQ 2.0, 17 shards) |

Datos adicionales del repositorio: tamaño total del repo 54,7 GB; tamaño en disco señalado por el autor 50,94 GiB; descargas 943 y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo base es OpenUncensored/Qwen4-35B-A3B-Uncensored, un fine-tune sin censura de la familia Qwen4-35B-A3B. La arquitectura es de tipo MoE con etiqueta `qwen4_moe`, y la model card menciona explícitamente tres componentes diferenciados en el cuantizado: pesos de texto (11,84 GiB en GPU), torre de visión (0,32 GiB en fq6) y un módulo MTP (0,61 GiB en fq6). También se referencia una tabla Engram de 38,15 GiB en BF16 que se carga en la RAM del host mediante la opción `--table exact`.

La cuantización se realzó con Morrowmake/fitq v2.0.1, que implementa FITQ 2.0 (Container v2), un cuantizador trellis de 15 códigos con redondeo en trellis bilateral `H_out` y verificación del escalado por filas con `--heal` (+0 B). Según el autor, el proceso de recuperación de escalas posterior a la cuantización redujo la KL de validación un 5,78 % (de 0,07598 a 0,07158 en el paso 60 con alpha=1,0). La evaluación se hizo con `fitq eval` frente al BF16 original sobre 94.347 tokens, obteniendo 0,05324 de KL media, 0,05084 de KL macro por dominio, 93,25 % de coincidencia top-1 y 99,62 % top-5.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el fine-tune sin censura empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de gran tamaño.
- Procesamiento de imágenes y texto (pipeline `image-text-to-text`), con torre de visión cuantizada en fq6.
- Generación de código y matemáticas presumible, aunque no documentada de forma explícita en la información disponible.
- Fine-tune sin censura: el autor lo etiqueta como `uncensored`, lo que implica menos rechazos en contenidos sensibles, sin detalles de metodología.
- Soporte de decodificación especulativa mediante el módulo MTP incluido en el paquete (0,61 GiB en fq6).
- Tool calling, function calling, modo agente y razonamiento multi-paso: no disponible en la documentación.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local de un MoE de gran tamaño en GPU de 16 GB: el checkpoint permite cargar los 12,77 GiB de pesos en GPU y delegar la tabla Engram de 38,15 GiB a la RAM del host, de modo que un equipo con RTX 4080/4090 o RTX 5080 y 64 GB de RAM puede servir el modelo.
- Generación y análisis de imágenes con texto: la modalidad image-text-to-text permite describir imágenes, responder preguntas visuales o extraer información de capturas y documentos escaneados, con la torre de visión cuantizada en fq6 dentro de los 0,32 GiB.
- Prototipado de asistentes conversacionales sin filtros comerciales: el fine-tune `uncensored` resulta adecuado para investigación en seguridad, red teaming y evaluación de comportamientos, donde se necesita medir respuestas sin rechazos del modelo.
- Experimentación con cuantizaciones FITQ 2.0: el checkpoint sirve como referencia reproducible del método (con métricas de KL y acuerdos top-1/top-5) para validar la herramienta fitq y comparar contra el BF16 original.
- Servido en entornos con requisitos de latencia mediante decodificación especulativa: el módulo MTP incluido permite acelerar la generación en motores compatibles con CUDAXceed, lo que reduce el tiempo por token en aplicaciones interactivas.
- Evaluación de modelos sin censura en pipelines de seguridad: investigadores pueden medir la tasa de respuestas problemáticas frente a un modelo base con la misma arquitectura, comparando el BF16 original con la versión 2,75 bpw para cuantificar el impacto de la cuantización en el comportamiento.
- Despliegue con requisitos de huella reducida en disco: el checkpoint ocupa 50,94 GiB en disco, frente a los ~70 GB del BF16, lo que facilita su distribución a equipos con almacenamiento limitado.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente al modelo BF16 original, pero no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Métrica | Valor |
|---|---|
| KL media de validación | 0,05324 |
| KL macro por dominio | 0,05084 |
| Acuerdo top-1 | 93,25 % |
| Acuerdo top-5 | 99,62 % |
| Tokens evaluados | 94.347 |
| Reducción de KL con `--heal` | 5,78 % (0,07598 a 0,07158 en paso 60, alpha=1,0) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para pesos: 12,77 GiB (13,71 GB) totales en GPU, desglosados en 11,84 GiB de texto, 0,32 GiB de visión en fq6 y 0,61 GiB de MTP en fq6.
- RAM del host: entre 48 y 64 GB recomendados por el autor para la tabla Engram exacta de 38,15 GiB cargada con `--table exact`.
- Almacenamiento: 50,94 GiB en disco (repo de 54,7 GB).
- GPU compatibles: el motor CUDAXceed declara soporte para NVIDIA de `sm_61` a `sm_121a`; las versiones específicas por arquitectura son VoltaXceed (V100, Titan V), TuringXceed (T4, 2080 Ti, Quadro RTX 6000/8000), AmpereXceed (A100, RTX 30), AdaXceed (RTX 40, L40S, RTX 6000 Ada), HopperXceed (H100, H200, GH200) y BlackwellXceed (B200, B300, RTX 50, RTX PRO 6000).
- Cabe en GPU de consumo con 16 GB de VRAM (RTX 4080/4080 Super/4090/5080), siempre con 48-64 GB de RAM.
- Opciones de despliegue: el runtime principal es CUDAXceed v1.1.0 y sus forks por arquitectura; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-FITQ2-2.75bpw (este) | 24,6B totales (MoE) | No disponible | FITQ 2.0, 17 shards, 2,75 bpw | Apache-2.0 | Hugging Face, runtime CUDAXceed |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | No disponible | No disponible | BF16 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (base original) | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye datos detallados de modelos comparables más allá del propio modelo base y del BF16 del que deriva el cuantizado.

## Limitaciones y advertencias

- El modelo es un fine-tune sin censura: puede producir contenido sensible o inapropiado sin rechazar, lo que exige controles de filtrado en producción.
- La cuantización a 2,75 bpw introduce una pérdida medible frente al BF16 (93,25 % de coincidencia top-1, 6,75 % de divergencia); tareas sensibles a la precisión fina pueden verse afectadas.
- La tabla Engram exacta requiere 38,15 GiB de RAM del host: sin al menos 48-64 GB, no es posible cargarla y el modelo pierde capacidad.
- El runtime FITQ 2.0 es específico de CUDAXceed v1.1 y sus forks; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- La licencia Apache-2.0 permite uso comercial, pero el fine-tune sin censura no incluye análisis de sesgos ni garantías de seguridad.
- No se documentan idiomas soportados, longitud de contexto, ni benchmarks de tareas (MMLU, HumanEval, GSM8K), por lo que no se puede evaluar el rendimiento en esas dimensiones.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran tamaño, no mitigado explícitamente por el autor.
- El repositorio tiene 0 likes y 943 descargas, y fue creado el 27 de diciembre de 2026: es un checkpoint muy reciente con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-Uncensored-FITQ2-2.75bpw
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Cuantizador FITQ: https://github.com/Morrowmake/fitq
- Motor CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- X del proyecto: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
