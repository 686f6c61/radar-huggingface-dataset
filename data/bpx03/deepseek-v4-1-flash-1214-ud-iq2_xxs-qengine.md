# bpx03/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-QEngine

## Resumen

DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-QEngine es un paquete de cuantización GGUF empaquetado por el usuario bpx03 para su propio motor de inferencia, QEngine, a partir del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 de DeepSeek. No es un modelo entrenado desde cero, sino una redistribución optimizada del checkpoint original: el autor ha reempaquetado los expertos enrutados cuantizados por Unsloth (formato UD-IQ2_XXS), ha reconstruido las tablas n-gram Engram a partir de los pesos originales y ha añadido un drafter DSpark extraído de los tensores `mtp.*` del checkpoint.

El conjunto ocupa 343,7 GB repartidos en siete ficheros GGUF más un directorio `dspark/`, y está diseñado para ejecutarse en tres GPUs NVIDIA de 24 GB (RTX 3090/3090 Ti o RTX 4090) apoyadas en unos 170 GB de RAM de host y 343,7 GB de disco NVMe. Es relevante porque demuestra una estrategia de despliegue de un MoE de ~756.800 millones de parámetros en hardware de consumo/entusiasta mediante cuantización mixta agresiva (2,31 bits por peso de media en los expertos) y offloading parcial a CPU, aunque con la contrapartida de requerir un motor específico (QEngine 2.5.0 o superior) y ser incompatible con llama.cpp.

Los metadatos del Hub indican 2.251 descargas y 2 likes, licencia MIT y fecha de creación en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, con tablas n-gram Engram y drafter DSpark |
| Parametros totales | 756.793.624.288 (~756,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor menciona pruebas con prompts de hasta 100K tokens) |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, Q2_K, IQ3_XXS (expertos enrutados, 2,31 bits/peso de media); Q8_0 (resto de pesos); Q6_K (tablas Engram); MXFP4 (expertos del drafter); F32/BF16 (normas, router y tensores pequeños) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF en 7 ficheros (split), más directorio `dspark/` |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de DeepSeek con, según los metadatos del Hub, 756.793.624.288 parámetros totales. El paquete de bpx03 no reentrena nada: redistribuye el checkpoint original en tres bloques diferenciados. Los expertos enrutados (156,9 GB de los 165,3 GB del primer bloque) provienen sin modificar byte a byte de la cuantización UD-IQ2_XXS de Unsloth, con una media de 2,31 bits por peso; el resto de pesos, tokenizador y metadatos ocupan 9,2 GB en Q8_0 con normas, router y tensores pequeños en F32/BF16, reconstruidos por el autor a partir de los pesos originales de DeepSeek; y las tablas n-gram Engram ocupan 161,3 GB en Q6_K, una por fichero, también reconstruidas por el autor. Adicionalmente se incluye un drafter DSpark de 8,0 GB extraído de los tensores `mtp.*` del checkpoint original, con expertos en MXFP4 (valores originales), densos en Q8_0 y el resto en BF16/F32, lo que sugiere decodificación especulativa o multi-token prediction.

La innovación técnica principal del paquete es el formato de conjunto GGUF propio de QEngine: los ficheros de Unsloth se renombran y se modifica su cabecera (`split.count` pasa de 6 a 7, y los tensores no-expertos reciben el prefijo `x`) para que el motor pueda resolver cada tensor una sola vez en el conjunto. El script `gguf_set.py` permite restaurar los ficheros originales verificando sus SHA-256, o ensamblar el conjunto reutilizando ficheros de Unsloth ya descargados (178,4 GB en lugar de 343,7 GB). No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO, ya que corresponden al modelo base y no se detallan en la información proporcionada.

## Capacidades

- Generación de texto conversacional (la etiqueta `conversational` y el pipeline `text-generation` están presentes en los metadatos).
- Razonamiento y contexto largo: el autor reporta pruebas con prompts de hasta 100K tokens.
- Decodificación especulativa mediante el drafter DSpark incluido en el paquete.
- Capacidades multilingües: no disponible (los idiomas no están listados).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.
- Visión, audio u otras modalidades: no disponible.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` aparece en los metadatos del Hub.

## Casos de uso

- Inferencia local de un MoE de gran escala en hardware de consumo: el paquete permite ejecutar un modelo de ~756,8 B parámetros en tres RTX 3090/4090 de 24 GB más ~170 GB de RAM de host, con los expertos más usados residentes en VRAM y el resto en CPU, lo que resulta adecuado para laboratorios o desarrolladores que quieran experimentar con modelos frontera sin acceso a clústeres de A100/H100.
- Evaluación de cuantizaciones extremas: al combinar IQ1_S hasta IQ3_XXS con 2,31 bits/peso de media en los expertos, el conjunto sirve para estudiar la degradación de calidad frente al checkpoint original, usando el arnés de cuantización del autor como referencia.
- Procesamiento de documentos largos: con prompts de hasta 100K tokens verificados por el autor, el modelo es utilizable para resumen y análisis de documentos extensos, siempre que se acepte la latencia derivada del offloading a CPU.
- Investigación en decodificación especulativa: el drafter DSpark incluido permite medir ganancias de throughput en QEngine y comparar estrategias de multi-token prediction sobre un MoE grande.
- Desarrollo y pruebas de motores de inferencia: el formato de conjunto GGUF con cabeceras adaptadas y el script `gguf_set.py` (verificación SHA-256, ensamblado, restauración) son un caso de prueba realista para validar cargadores GGUF personalizados.
- Reproducibilidad de cuantizaciones: el autor documenta que los datos de tensor de Unsloth son idénticos byte a byte y que la restauración de los cuatro ficheros coincide con los SHA-256 publicados por Unsloth (4 de 4), lo que permite auditar pipelines de cuantización.
- Experimentación con tablas n-gram Engram: al mantener las tablas en disco NVMe y leerlas durante el uso, el paquete es adecuado para investigar mecanismos de memoria n-gram con almacenamiento externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona que la calidad se midió en su propio arnés de cuantización (una implementación fp32 del modelo), pero el texto proporcionado está truncado y no incluye cifras.

## Requisitos de hardware

- VRAM: tres GPUs NVIDIA de 24 GB cada una (RTX 3090, 3090 Ti o RTX 4090; probado en 3090). Dos tarjetas no son suficientes. Una cuarta tarjeta se ignora salvo que se configure `DSV4_NC=4`; el modo de cuatro tarjetas es opt-in, no se ha probado en cuatro GPUs reales y puede ser más lento que tres. Las RTX 5000 no están soportadas.
- Gestión de VRAM: el motor llena la VRAM libre con los expertos que espera usar más y se adapta en ejecución (en la máquina del autor, 5.354 de 15.360 expertos, 53 GB). El P2P entre GPUs es recomendado, no obligatorio.
- RAM de host: unos 170 GB libres; durante la carga y respuestas a prompts de hasta 100K tokens, `MemAvailable` cayó unos 165 GB.
- Disco: 343,7 GB en NVMe; las tablas Engram permanecen en disco y se leen durante el uso. Si ya se dispone de los ficheros de Unsloth, basta con 178,4 GB adicionales.
- CPU: Linux obligatorio; los expertos no residentes en VRAM se ejecutan en CPU. Se recomienda AMD Zen 4/Zen 5 o Intel Sapphire Rapids o posterior (AVX-512 con VNNI, VBMI, BITALG y BF16); AVX2 es el mínimo.
- Software: QEngine 2.5.0 o superior (2.4.0 y anteriores no pueden cargarlo). No es compatible con llama.cpp ni programas similares; para ellos el autor remite a `unsloth/DeepSeek-V4.1-Flash-1214-GGUF`.
- Despliegue: servidor propio de QEngine (`server/run.sh 8080 --model ...`) y descarga mediante `hf download`. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| bpx03/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-QEngine | ~756,8 B (MoE) | no disponible (probado hasta 100K) | GGUF QEngine, 7 ficheros + drafter DSpark | MIT | Solo QEngine 2.5.0+; 3×24 GB + ~170 GB RAM |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF (UD-IQ2_XXS) | ~756,8 B (MoE) | no disponible | GGUF estándar, 6 ficheros | no disponible en la información | Base de los expertos de este paquete; compatible con llama.cpp según el autor |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | ~756,8 B (MoE) | no disponible | Pesos originales (safetensors presumiblemente) | no disponible en la información | Modelo base original de DeepSeek |

No se dispone de datos de benchmarks ni de contexto para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Compatibilidad restringida: requiere QEngine 2.5.0 o superior; no está pensado para llama.cpp ni programas similares, ya que las cabeceras y el diseño de las tablas n-gram son propios de QEngine.
- Hardware exigente pese a la cuantización: tres GPUs de 24 GB, ~170 GB de RAM de host y 343,7 GB de disco NVMe; no cabe en una GPU de consumo individual.
- Cuantización muy agresiva: 2,31 bits por peso de media en los expertos enrutados (IQ1_S a IQ3_XXS), lo que implica una degradación de calidad no cuantificada en la información disponible.
- Soporte de GPU limitado: RTX 5000 no soportado; el modo de cuatro tarjetas no se ha probado en hardware real y puede ser más lento.
- Dependencia de CPU: los expertos no residentes en VRAM se ejecutan en CPU, por lo que el rendimiento depende fuertemente del conjunto de instrucciones (AVX-512 recomendado, AVX2 mínimo) y de la latencia de memoria.
- Sistema operativo: solo Linux.
- Riesgo de alucinación y sesgos: no disponible; no se documentan evaluaciones de sesgo ni de fiabilidad.
- Idiomas soportados: no disponibles en los metadatos.
- Licencia MIT en este paquete de cuantización; las condiciones del modelo base de DeepSeek no se detallan en la información proporcionada y conviene verificarlas antes de uso comercial.
- El texto de la model card proporcionado está truncado en la sección de calidad, por lo que no se pueden citar métricas del arnés de cuantización del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bpx03/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-QEngine
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantización GGUF de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Revisión concreta de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF/tree/d84dcdef7b153330554f89c54070152486b12b8f/UD-IQ2_XXS
- Motor QEngine: https://github.com/bpx03/QEngine
- Documentación de QEngine para DeepSeek-V4.1-Flash: https://github.com/bpx03/QEngine/blob/main/docs/models/deepseek-v4.1-flash.md
- Sección sobre cuatro tarjetas: https://github.com/bpx03/QEngine/blob/main/docs/models/deepseek-v4.1-flash.md#four-cards
