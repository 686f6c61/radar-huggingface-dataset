# abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw

## Resumen

Qwen3.8-27B-Heretic-FITQ2-2.5bpw es una cuantización de 2,5 bits por peso (bpw) del modelo Umranz/Qwen3.8-27B-heretic, una edición de 27.360 millones de parámetros derivada de la familia Qwen 3.8 con ventana de contexto de 262.144 tokens y entrada multimodal de texto e imagen. La publica abliter8-ai y emplea el formato FITQ 2.0 (Fewest-Instruction Trellis Quantisation) desarrollado por Morrowmake, con shards canónicos en safetensors cargables por kernels CUDA nativos de exllamav3.

El objetivo del checkpoint es reducir un modelo de 27B a un payload de 10,13 GiB para que quepa en una GPU de 16 GB, manteniendo una degradación medida de PPL 5,5481 frente a 5,3747 en BF16 de referencia, con una KLD media de 0,1057 y mediana de 0,0538 sobre 400 matrices. Es relevante porque demuestra que la cuantización trellis por debajo de 4 bpw permite servir modelos multimodales de contexto muy largo en hardware de consumo, además de servir como checkpoint padre del que se derivan los paquetes optimizados por motor (por ejemplo, la variante -BASALT para Blackwell).

Nota importante: la propia model card indica que no hay ejecuciones registradas de este repositorio concreto y que las cifras proceden de una revisión anterior, por lo que deben tratarse como declaradas por el autor y no verificadas de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet + atención (familia Qwen 3.8) |
| Parámetros totales | 27.360 millones (5.414.553.600 en los metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | FITQ 2.0 trellis a 2,5 bpw (códigos fitq_q4k6: 173, fitq_fq2: 146, fitq_fq3: 82 sobre 400 matrices) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (exllamav3), 5 archivos grandes, 10,13 GiB / 10.879.660.075 bytes |

## Arquitectura y entrenamiento

El modelo base es Umranz/Qwen3.8-27B-heretic, un transformer híbrido que combina capas de Gated DeltaNet con atención clásica, con 27.360 millones de parámetros y 262.144 tokens de ventana de contexto. Sobre ese checkpoint, Umranz aplicó una edición de rechazo conocida como Heretic (ablación direccional) que reduce las respuestas de negativa del modelo; la model card reporta 0,0 % de rechazo en un conjunto de 40+40 evaluaciones con juez LLM, tanto en contenido dañino como en sobrerrechazo.

La innovación de este repositorio es la cuantización FITQ 2.0, un esquema trellis en el que cada símbolo almacenado depende de sus vecinos en lugar de redondear cada peso de forma independiente, lo que conserva más precisión a bajo bpw. La asignación es de 2,5 bpw sobre 400 matrices y produce los shards canónicos en safetensors que expone el repositorio, con ficheros measurements.json y SHA256SUMS. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con 262.144 tokens de contexto.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Razonamiento y matemáticas: la card reporta MATH 10/10 en su conjunto de evaluación interno.
- Generación de código: Landing (LCB) 9/10 en el mismo conjunto.
- Seguimiento de instrucciones: IFEval 9/10, sin estancamientos en las 40 pruebas.
- Conocimiento general: MMLU 10/10 en el conjunto reportado.
- Evaluación global: 95,0 % (38/40) en el conjunto de 4K uniforme.
- Comportamiento sin rechazo: 0,0 % de rechazo dañino y 0,0 % de sobrerrechazo según juez LLM (n=40+40).
- Retrieval en contexto largo: prueba NIAH a 16K superada con 1.018 prompts por segundo.
- Compatibilidad multiplataforma: kernels CUDA de exllamav3, constructores nativos y runtimes Metal/NAX en Apple.
- No se especifica soporte explícito de tool calling, function calling ni modos de pensamiento en la información disponible.

## Casos de uso

- Atención al cliente automatizada: con 262.144 tokens de contexto, el modelo puede mantener hilos largos de conversación con historial completo y adjuntar capturas de pantalla del cliente como entrada de imagen.
- Análisis de documentos largos con texto e imagen: procesar informes extensos, contratos o expedientes con figuras escaneadas en una sola ventana, evitando la fragmentación en chunks y la pérdida de contexto entre secciones.
- Asistente de código local en estación de trabajo: con 9/10 en LCB y un payload de 10,13 GiB, puede servir autocompletado y explicación de código en una GPU de 16 GB sin depender de la nube.
- Generación de código en pipelines de CI/CD: la variante BASALT reporta 119,8 / 161,9 tok/s en tramos de 2,5 bpw, suficiente para tareas de revisión, resumen de diffs o generación de tests en lotes por GPU.
- Razonamiento matemático asistido: 10/10 en MATH en el conjunto interno, útil para asistencia en problemas escolares o universitarios con verificación paso a paso, siempre con supervisión humana.
- Evaluación de instrucciones en entornos de investigación: IFEval 9/10 y 0 % de sobrerrechazo permiten usarlo como modelo de estudio sobre comportamiento de rechazo y ajuste de instrucciones.
- Despliegue en hardware de consumo: RTX 5070 Ti / 5060 Ti de 16 GB y Apple Silicon como plataformas objetivo, para prototipado sin infraestructura de servidor.
- Investigación sobre cuantización trellis: los shards canónicos y SHA256SUMS permiten reproducir mediciones de KLD y PPL frente a BF16 con measurements.json.

## Benchmarks y rendimiento

Datos reportados en la model card (no re-medidos en este repositorio según su registro):

| Conjunto | Resultado |
|---|---|
| FITQ 2.0, conjunto 4K uniforme | 95,0 % (38/40) |
| MATH | 10/10 |
| MMLU | 10/10 |
| Landing (LCB) | 9/10 |
| IFEval | 9/10 |
| Rechazo dañino (juez LLM, n=40) | 0,0 % |
| Sobrerrechazo (juez LLM, n=40) | 0,0 % |
| NIAH 16K | Pass, 1.018 pp/s |
| RTX 5070 Ti, s8 | 119,78 / 161,91 tok/s (pre-optimización: 54,1 / 66,0) |
| RTX 5070 Ti, B=4 agregado | 173,8 tok/s |
| Calidad frente a BF16 | PPL 5,5481 vs 5,3747; KLD media 0,1057, mediana 0,0538, p90 0,2564 |

No se han publicado resultados de benchmarks externos (por ejemplo MMLU-Pro, HumanEval oficial o GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el payload pesa 10,13 GiB; con caché de contexto y buffers del motor, el objetivo declarado es encajar en una GPU de 16 GB.
- GPUs objetivo: RTX 5070 Ti y RTX 5060 Ti de 16 GB (sm_120), DGX Spark GB10 (sm_121a), RTX 3090 (sm_86).
- Apple Silicon: verificado el desempaquetado del binario, sin pruebas de ejecución registradas; compatible con Metal 4 NAX según el autor.
- AMD Strix Halo con 128 GB UMA: variante -STRATA y .faf probadas, 95,0 % en .faf y 85 % / 82,5 % en STRATA.
- Rendimiento reportado: 119,78 / 161,91 tok/s en RTX 5070 Ti a 2,5 bpw, 176,3 tok/s en aggregado B=16 en Strix Halo.
- Ancho de banda medido en kernels: 1.283 GB/s en RTX 5070 Ti, 495,9 GB/s en GB10 y 678,1 GB/s en RTX 3090, con paridad 18/18 y cero spills.
- Opciones de despliegue: exllamav3_ext con kernels CUDA nativos, TensorFold v1.4.10 (Metal), constructores nativos de runtime y, para Blackwell, el paquete optimizado -BASALT con DFlash2.
- No se documenta compatibilidad con llama.cpp, Ollama ni TGI en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Estado |
|---|---|---|---|---|---|
| abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw | 27,36B | 262.144 | FITQ 2.0 2,5 bpw | Apache-2.0 | Disponible (192 descargas) |
| Umranz/Qwen3.8-27B-heretic (base) | 27,36B | 262.144 | BF16 | No disponible | Disponible como origen |
| abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-BASALT | 27,36B | 262.144 | FITQ 2.0 2,5 bpw optimizado | Apache-2.0 | Disponible |
| Qwen 3.8 27B original | 27,36B | 262.144 | BF16 | No disponible | No disponible en la información |

No se dispone de datos de otros modelos de 27B cuantizados a 2,5 bpw para comparar latencia y calidad en igualdad de condiciones.

## Limitaciones y advertencias

- Las cifras de capacidad y velocidad provienen de una revisión anterior de la card; el registro del repositorio no contiene ejecuciones de esta revisión, por lo que no están verificadas de forma independiente.
- La edición Heretic (ablación direccional) reduce deliberadamente los rechazos: se reporta 0,0 % de rechazo dañino, lo que implica menor protección por alineamiento y mayor responsabilidad del sistema desplegado.
- La cuantización a 2,5 bpw introduce degradación medible: PPL sube de 5,3747 a 5,5481 y la KLD alcanza una mediana de 0,0538 con p90 de 0,2564.
- El tamaño de descarga (10,13 GiB) no equivale a los requisitos de memoria: la caché de contexto y los buffers del motor se suman por encima.
- Los resultados de benchmarks son conjuntos internos muy pequeños (10 y 40 elementos) y tienen valor orientativo, no estadístico.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni datos de entrenamiento.
- Licencia Apache-2.0 heredada del modelo base; no se describen restricciones adicionales de uso comercial, aunque debe verificarse la licencia del modelo original Qwen.
- Riesgo de alucinación no evaluado en la información disponible; el uso en producción debe acompañarse de validación externa.

## Enlaces

- Repositorio: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw
- Revisión concreta: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw/tree/1563e750a734cbae061b0d79b05698390c5c750d
- Modelo base: https://huggingface.co/Umranz/Qwen3.8-27B-heretic
- Revisión del modelo base: https://huggingface.co/Umranz/Qwen3.8-27B-heretic/tree/0db6877ba3
- Variante optimizada BASALT: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-BASALT
- Colección FITQ2: https://huggingface.co/collections/abliter8-ai/fitq2-qwen-38-and-inkling-2-6b2e6164acf6dcaacef2426a
- Proyecto FITQ: https://github.com/Morrowmake/fitq
- Guía de agentes: ./AGENTS.md (dentro del repositorio)
