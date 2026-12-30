# Beer-Gut-Boomer/Qwen4-35B-A3B-Uncensored-Q4_K-Pascal-GP102-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Q4_K-Pascal-GP102-GGUF es una cuantizacion GGUF en formato Q4_K, publicada por el usuario Beer-Gut-Boomer el 13 de diciembre de 2026, del modelo Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de aproximadamente 35.000 millones de parametros totales y 3.000 millones de parametros activos segun los nombres que maneja su autor. La particularidad de esta variante no es arquitectonica sino de despliegue: el autor ha recuantizado todos los tensores a formatos lineales pensados para las GPU NVIDIA Pascal GP102 (sm_61), es decir, Quadro P6000, Tesla P40 y GTX 1080 Ti, que carecen de nucleos tensor FP16/BF16 y solo aceleran INT8 mediante las instrucciones ``__dp4a``.

El pipeline declarado es image-text-to-text, con un proyector de vision en un fichero auxiliar (mmproj) y un borrador especulativo DFlash2 (K=7) en Q8_0 empaquetado junto a los pesos principales. Ademas, la cuantizacion se presenta como "Uncensored", es decir, con el filtrado de contenido del modelo original presumiblemente reducido o eliminado por el autor, algo relevante para cualquier evaluacion de riesgos.

El modelo es relevante por dos motivos: por un lado, permite ejecutar un MoE de 35B en tarjetas de 11 GB a 48 GB que normalmente quedarian excluidas por falta de formatos nativos; por otro, el repositorio incluye un motor de inferencia multi-GPU especifico (sFNX) en GitHub y una guia de hardware para sm_61. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixto con mezcla de expertos (MoE) y tronco Gated DeltaNet (SSM); segun los nombres de tensores del repositorio (``ssm_*``, ``ffn_{gate,up,down}_exps``, ``shex``) |
| Parametros totales | 35B (segun el nombre del modelo; recuento no verificado por Hugging Face) |
| Parametros activos | 3B (segun el sufijo A3B del nombre; no verificado) |
| Longitud de contexto | 81.920 tokens declarados por el autor, con un presupuesto de razonamiento (think) de 32.768 tokens |
| Tipos de cuantizacion | Q4_K (pesos MoE enrutados y capas lineales), Q8_0 (atencion, SSM, expertos compartidos), F32 (normas, routers, SSM); sin BF16, F16, IQ*, Q3_K ni Q5_K |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (2 shards principales + sidecar DFlash2 Q8_0 + mmproj F16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura hibrida que combina capas de atencion con un tronco Gated DeltaNet (familia SSM) y bloques de mezcla de expertos enrutados en las capas feed-forward, ademas de expertos compartidos. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo fases de RLHF o DPO; esta informacion no figura en la documentacion proporcionada.

Lo que si detalla el autor es el proceso de cuantizacion. Todos los tensores se han convertido en una sola pasada a formatos lineales compatibles con Pascal: 123 tensores MoE enrutados en Q4_K dentro de bloques de 144 bytes alineados con lineas de cache de 128 bytes de GP102, y 431 tensores criticos (atencion, SSM, expertos compartidos) en Q8_0 o F32. La auditoria declarada es de 912 de 912 tensores conformes. Ademas se incluye un borrador especulativo DFlash2 (K=7) en Q8_0 para decodificacion especulativa y un proyector multimodal F16 (mmproj) para vision. El autor clasifica este repositorio en el nivel "Tier-1", es decir, requantizacion pura sin calibracion imatrix en FP64, sin LoRA/DoRA y sin poda de expertos REAP, a diferencia de sus niveles Tier-2 a Tier-4.

## Capacidades

- Generacion de texto conversacional en modo chat.
- Razonamiento matemático y de múltiples pasos, con presupuesto de razonamiento (etiquetas think) de 32.768 tokens.
- Comprensión de imágenes: `pipeline_tag` image-text-to-text con proyecto multimodal separado.
- Llamada a herramientas (tool calling) y uso agéntico, según la guía de harness publicada por el autor.
- Decodificación especulativa mediante borrador DFlash2 (K=7).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente local en estaciones de trabajo con GPU Pascal: el modelo cabe en configuraciones de 2× GTX 1080 Ti (11 GB cada una) o 2× Tesla P40 / Quadro P6000, y sustituye a un modelo de 70B denso con mayor coste de memoria, gracias a sus 3B parámetros activos.
- Atención al cliente multi-turno: con 81.920 tokens de contexto declarados, puede gestionar conversaciones largas con material de referencia adjunto.
- Análisis de imágenes y documentos escaneados: el proyector mmproj permite describir, extraer texto y responder preguntas sobre capturas e imágenes desde un endpoint local.
- Automatización de tareas mediante agentes: su soporte de tool calling y su presupuesto de razonamiento permiten cadenas de pasos con uso de herramientas, documentado en la guía de harness del autor.
- Generación de código asistida: el modelo puede servir como copiloto local en entornos con conectividad limitada, con menor consumo de VRAM que un modelo denso de tamaño equivalente.
- Investigación sobre cuantización y hardware legacy: los repositorios del autor (suite sm_61, motor sFNX) permiten usar este modelo como banco de pruebas para medir el rendimiento de Q4_K con dp4a en GP102.
- Omitir esta opción.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Benchmark | Métrica | Valor | Verificado |
|---|---|---|---|
| AIME 2024 (N=10) | Exactitud | 90 % (9/10) | No |

No se han publicado resultados de benchmarks sobre el modelo base en la información disponible.

Por lo demás, el autor cita una fidelidad cosmética (``cos = 0.999968``) para los kernels ``gu_q4k_launch`` y ``dn_q4k_launch`` y una liberación de unos 15,0 GiB de VRAM respecto a la versión Q8_0; no aporta medidas de ``tokens/s``.

## Requisitos de hardware

- VRAM estimada: unos 40,5 GiB (40,52 GiB) para los dos shards principales, más 0,40 GiB para el borrador DFlash2 y 0,84 GiB para el proyector de visión; el total del repositorio es 44,8 GB.
- GPU recomendadas: GPUs Pascal GP102 (sm_61), Quadro P6000, Tesla P40 y GTX 1080 Ti. En configuraciones de 2× 1080 Ti (11 GB cada una) el autor indica que funciona con contexto de 32K y DFlash2 con 1,8–2,5 GiB libres por tarjeta.
- Ojo: el tamaño del repositorio (44,8 GB) es mayor que la suma de los dos GTX 1080 Ti (22 GB); en ese caso el despliegue depende de la deduplicación/streaming de pesos o de configuración específica del motor sFNX, detalle no explicado en la ficha.
- No soportado: GPUs NVIDIA Ampere/Ada/Hopper no están verificadas para este cuantizador, aunque podrían funcionar con los kernels estándar de llama.cpp con peor rendimiento que un Q4_K genérico; no hay confirmación del autor.
- Opciones de despliegue: motor sFNX multi-GPU del autor (``Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race``). Se requiere driver 580 LTS (o ``nvdriver`` P2P), CUDA 12.6–12.9 (< 13.0) y GGUF v3 estándar. No hay datos confirmados para vLLM, Ollama o TGI, y lo más probable es que no carguen los kernels Pascal específicos.
- Latencia y throughput estimados: no disponibles; el autor solo declara la liberación de VRAM de 15 GiB.

## Comparativa con modelos similares

| Modelo | Parámetros (tot/act) | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Q4_K-Pascal-GP102-GGUF (esta ficha) | 35B / 3B (sin verificar) | 81.920 tk | GGUF Q4_K + Q8_0 + DFlash2 | Apache 2.0 (declarada) | HF, motor sFNX específico |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B (sin verificar) | no disponible | pesos originales (safetensors propietario de Qwen) | Apache 2.0 (declarada) | HF oficial |
| Qwen4-35B-A3B-Uncensored-Q8_0-Pascal-GP102-GGUF (versión del autor) | 35B / 3B (sin verificar) | 81.920 tk | 100 % Q8_0 + F32 | Apache 2.0 | HF, repo del autor |

No hay datos públicos de comparación con alternativas de otros fabricantes (por ejemplo, MoE de 30–40B) en la información disponible.

## Limitaciones y advertencias

- El nombre y la etiqueta "Uncensored" indican que el autor ha reducido o eliminado los mecanismos de rechazo del modelo base; el sistema puede responder a solicitudes sensibles o dañinas y no se documenta el proceso seguido ni el dataset usado para ello.
- El modelo está ajustado específicamente para Pascal GP102; en otras arquitecturas pueden perder rendimiento significativamente en comparación con cuantizaciones Q4_K genéricas.
- El autor declara un proceso de nivel "Tier-1" (sin imatrix FP64 y sin poda, sin verificación de precisión), por lo que la degradación de calidad respecto al modelo original no está medida más allá del cos y del AIME 2024 de 10 muestras, un tamaño demasiado pequeño para ser concluyente.
- El cifrado declarado de arquitectura "híbrida SSM + MoE" procede de los nombres de los tensores, no de una fuente oficial verificable; el modelo base Qwen4-35B-A3B no está documentado públicamente como disponible.
- Licencia Apache 2.0 declarada por el autor, pero la ausencia de documentación de entrenamiento del texto de rúbrica (y de la propia eliminación de censura) implica que el cumplimiento de la licencia debe revisarse hasta el nivel del modelo base.
- No se garantiza la compatibilidad con herramientas estándar de GGUF como llama.cpp, Ollama o vLLM, y el uso en producción con backend distinto al motor sFNX no está verificado.
- No hay información sobre sesgos, alucinaciones ni cobertura lingüística; la ficha indica "no disponible" en esos campos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen4-35B-A3B-Uncensored-Q4_K-Pascal-GP102-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermano Q8_0: https://huggingface.co/Beer-Gut-Boomer/Qwen4-35B-A3B-Uncensored-Q8_0-Pascal-GP102-GGUF
- Motor de inferencia sFNX: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- Guía de harness y visión: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race/blob/main/docs/AGENT_HARNESS_AND_VISION_GUIDE.md
- Guía de arquitectura sm_61: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Colección Tier: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp102-flagship-tier-1148-gb-6b28a1b89c724b64abd44f31
- Colección suite sm_61: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Pipeline FP64: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
