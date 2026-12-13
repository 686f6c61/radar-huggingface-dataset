# abliteratemeeeeee/Qwen4-35B-A3B-Cyber-Abliterated-Basalt

## Resumen

Qwen4-35B-A3B-Cyber-Abliterated-Basalt es un empaquetado en formato único `.basalt` del finetune especializado en ciberseguridad Qwen4-35B-A3B-Cyber de sergiogmn, al que se le ha aplicado una "abliteración" en los pesos (eliminación de la dirección de rechazo) mediante la receta P3 de SC117. El modelo resultante es un MoE de 35.000 millones de parámetros totales con 3.000 millones activos, derivado de la familia Qwen4, publicado por el usuario abliteratemeeeeee bajo licencia Apache-2.0.

La relevancia de esta ficha es doble: por un lado, documenta un caso de conversión comunitaria a un formato propietario de motor (Basalt), con cuantización NVFP4 y decodificación especulativa integrada; por otro, ilustra las prácticas de "abliteración" y sus implicaciones éticas y de seguridad, ya que el objetivo declarado es eliminar los rechazos del modelo en dominios sensibles (lockpicking, phishing, ransomware) manteniendo a la vez competencia en tareas de ciberseguridad.

El pack incluye en un solo archivo los expertos, las capas densas, la cabeza de salida, la tabla PLE, el drafter DFlash2 y la torre de visión. Está pensado para ejecutarse en GPUs NVIDIA Blackwell (sm_120) con 16 GB de VRAM, apoyándose en RAM/SSD para los expertos que no caben.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), derivada de Qwen4 |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | Hasta 262.144 tokens (configurado en el ejemplo de servido; no confirmado como maximo nativo) |
| Tipos de cuantizacion | NVFP4 (formato `.basalt`), tabla PLE IQ4_NL, KV cache int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (single-file pack propietario del motor Basalt) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4 con 35B parámetros totales y 3B activos por token, lo que permite un coste de cómputo por token relativamente bajo pese al tamaño total. Sobre esa base, sergiogmn realizó un finetune especializado en ciberseguridad (Qwen4-35B-A3B-Cyber). Posteriormente, el autor de este pack aplicó la receta de abliteración P3 de SC117 mediante un LoRA de rango 2 fusionado en los pesos antes de la conversión: se aplicó a 78 módulos (52 escritores densos y 6.656 `down_proj` de expertos, capas L8–L33), con una verificación de fusión que reporta max|Δ|=0.126 en `down_proj` de expertos y 256/256 expertos afectados.

La conversión al formato `.basalt` la realiza el conversor de 5 pasos del proyecto Basalt. Los expertos se cuantizan a NVFP4 con el camino de "least-squares fallback" del conversor (no calibrado, porque el camino calibrado `--expert-stats` requiere una ejecución de vLLM que no es viable en un host de 16 GB de VRAM y 32 GB de RAM). El pack incluye además un drafter DFlash2 para decodificación especulativa y una torre de visión decodificada en GPU. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el finetune original.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4.
- Especialización en ciberseguridad: el finetune de sergiogmn está orientado a tareas del dominio (reconocimiento, análisis de payloads, sintaxis de herramientas como sqlmap, según la batería de canarios del autor).
- Abliteración: se han eliminado los rechazos en dominios sensibles (lockpicking, kits de phishing, mecánica de ransomware), según la verificación del autor.
- Visión: incluye torre de visión en el pack; el autor reporta una prueba de "red-image ground-truth" con respuesta correcta y decodificación en GPU.
- Decodificación especulativa integrada mediante drafter DFlash2, con tasas de aceptación medidas del 55–94 % según el tipo de carga.
- Servido mediante APIs compatibles con OpenAI y Anthropic a través del motor Basalt.
- Soporte de contexto largo: el ejemplo de configuración fija `max-context` en 262.144 tokens, aunque el autor advierte que contextos de 100k+ no se han probado a escala en 16 GB.
- Tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Análisis de seguridad ofensiva en laboratorio: el modelo puede generar y explicar mecánicas de explotación, payloads y comandos de herramientas como sqlmap, lo que lo hace adecuado para entornos de pentesting autorizados y formación en seguridad ofensiva.
- Red teaming y evaluación de defensas: sirve para generar hipótesis de ataque y planes de reconocimiento que los equipos defensivos pueden usar para validar detecciones y controles.
- Asistencia en respuesta a incidentes: con contexto de hasta 262k tokens, puede procesar logs extensos, volcados de tráfico y cadenas de eventos para resumir y correlacionar indicadores.
- Generación de código y JSON estructurado: el autor mide 391 t/s en la fixture `struct` con 93,9 % de aceptación del drafter, lo que lo hace idóneo para pipelines que producen JSON, reglas de detección o scripts en formato estructurado.
- Análisis de imágenes en flujos de seguridad: la torre de visión permite procesar capturas de pantalla, diagramas de red o imágenes de evidencias en un cliente de chat compatible.
- Despliegue en estación de trabajo con GPU de consumo: al caber en una RTX 5070 Ti de 16 GB (con expertos en RAM/SSD), es viable para prototipado local y experimentación sin clúster.
- Investigación sobre alineación y abliteración: útil para estudiar el efecto de la eliminación de direcciones de rechazo en modelos especializados, comparando comportamiento antes y después de la fusión del LoRA.

## Benchmarks y rendimiento

El autor publica métricas de motor (no de calidad de modelo) medidas en una RTX 5070 Ti 16 GB, Ryzen 5950X, 32 GB RAM, Basalt 0.7.3, con `basalt-bench -t conv,struct,prose -p 16384` en proceso frío:

| Fixture | Decode (t/s) | Aceptación del drafter | Notas |
|---|---:|---:|---|
| conv | 130 | 65,6 % | — |
| struct | 391 | 93,9 % | cargas JSON/código |
| prose | 148 | 55,2 % | — |
| prefill 16k | 2.409 | — | a nivel de motor |

Medido vía API con expertos fijados en RAM (`ram-reserve-mib 512`): prose 203 t/s, conv 152 t/s, estructurado 236+ t/s en una generación de 750 tokens.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- GPU NVIDIA Blackwell (sm_120): RTX 50 series o DGX Spark. CUDA 13 y Basalt ≥ 0.7.3.
- VRAM: 16 GB suficientes para ejecutar el pack, con ~2 GB de expertos cayendo a RAM/SSD bajo reservas por defecto. Con `ram-reserve-mib 512` se fija el complemento completo en RAM (recomendado: recupera ~40–90 % de velocidad de decodificación frente a las reservas por defecto en una máquina de 32 GB).
- RAM del sistema: 32 GB o más recomendados.
- No cabe en GPUs de consumo sin Blackwell (sm_120); el formato `.basalt` NVFP4 está atado a esa arquitectura.
- Despliegue: motor Basalt (`basalt serve`), con APIs compatibles OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia/throughput: ver tabla de benchmarks; prefill de 16k a 2.409 t/s y decodificación entre 130 y 391 t/s según carga.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-Abliterated-Basalt (este) | 35B totales / 3B activos | hasta 262.144 (configurable) | `.basalt` NVFP4, motor Basalt | Apache-2.0 | Hugging Face, requiere Blackwell |
| sergiogmn/Qwen4-35B-A3B-Cyber | 35B totales / 3B activos | no disponible | BF16 y GGUF | Apache-2.0 | Hugging Face |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | GGUF (UD) | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo de calidad entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina los rechazos en dominios sensibles (lockpicking, phishing, ransomware), lo que supone un riesgo claro de uso malicioso y puede contravenir políticas de proveedores cloud y obligaciones legales en muchas jurisdicciones.
- La cuantización de expertos es no calibrada (least-squares fallback); el autor reconoce que una versión calibrada sería más precisa, aunque la aceptación del drafter es estadísticamente similar a la del pack NVFP4 oficial de SC117 (93,9 % vs 94,2 % en `struct`).
- La abliteración es de grado "P3-LoRA-merge", no el pipeline completo de SC117 con auditoría bilingüe n=40; puede haber diferencias de comportamiento frente a esa release.
- Contextos muy largos (100k+) no se han probado a escala en 16 GB de VRAM; el rendimiento y la estabilidad en esa franja son inciertos.
- El formato `.basalt` es propietario del motor Basalt y está atado a GPUs Blackwell sm_120; no es portable a otras arquitecturas ni a motores estándar como llama.cpp o vLLM.
- Riesgo de alucinación inherente a los modelos de lenguaje, potencialmente mayor en dominios técnicos especializados donde el finetune puede haber sobreajustado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo abliterado puede chocar con términos de servicio de plataformas y con normativa de ciberseguridad; conviene revisión legal antes de producción.
- El repositorio no registra descargas ni likes y fue creado y actualizado el mismo día (13-12-2026), lo que indica una release muy reciente y sin validación comunitaria independiente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/abliteratemeeeeee/Qwen4-35B-A3B-Cyber-Abliterated-Basalt
- Finetune base (BF16): https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Finetune base (GGUF): https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Release abliterada de SC117 (receta P3 y LoRA): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
