# abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-FLARE

## Resumen

Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-FLARE es una cuantización extrema de 1,90 bits por peso (bpw) del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario abliter8-ai. Se trata de un empaquetado orientado a servidores NVIDIA Hopper y Blackwell que combina el formato propietario FITQ 2.0 (split-trellis convolucional con 16 códigos) con kernels CUDA `u8 x s8` IMMA de la familia HyperFlare `b12x`.

El modelo mantiene una asignación mixta de precisión: las capas de atención del trunk y las capas compartidas quedan en al menos 4,0 bpw, mientras que los expertos del MoE se reparten en cuatro niveles según su sensibilidad, y `lm_head` se mantiene a 6,0 bpw. El repositorio pesa 27,5 GB, de los cuales 25,33 GiB son shards safetensors en disposición EXL3.

La relevancia de esta publicación es que demuestra que un MoE de gran tamaño puede comprimirse por debajo de 2 bpw con pérdida acotada frente a una referencia EXL3 de 1,94 bpw: mejora un 31,9% la divergencia KL mediana (0,025721 frente a 0,037761 nats/token) y un 19,6% la media. No obstante, la validación completa de servicio multi-turno sigue pendiente según la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Mistral 5, según tags); sin detalle de capas en la información disponible |
| Parametros totales | No disponible (el nombre del base sugiere 95B; el recuento de parámetros no está verificado y no se infiere del tamaño de pesos) |
| Parametros activos | No disponible (el nombre del base sugiere A7B, no verificado) |
| Longitud de contexto | No disponible (la model card menciona un helper de draft de 64K en el loader, sin especificación oficial de ventana) |
| Tipos de cuantizacion | FITQ 2.0 1,90 bpw mixto (16 códigos: fq0p5 a fq6 y plain8); escalas por fila rotadas en fp32 (`fitq_srow`); opcionalmente overlay MTP `s125` en BF16 y LoRA de ablación rank-3 en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (disposición EXL3 con tensores `trellis`, `suh`, `svh`, `.fitq`, `.fitq_srow`), más extensión CUDA `b12x_fitq2.so`, parches y overlay safetensors |

## Arquitectura y entrenamiento

El paquete es una cuantización post-entrenamiento, no un modelo entrenado desde cero. El formato FITQ 2.0 usa un split-trellis convolucional con "tail-biting" y una asignación mixta de precisión en cuatro niveles ponderada por sensibilidad de expertos en el MoE. Las escalas por fila se almacenan en `fp32` tras rotación y se refinan mediante un refit de Hessian en FP64 en forma cerrada. Además, se aplican rotaciones Walsh-Hadamard de Sylvester de 128x128 en las proyecciones alineadas a 128.

El paquete incluye una extensión CUDA compilada para SM80+, SM100, SM120a y SM121a que implementa kernels `u8 x s8` IMMA, un decode SWAR de 16 códigos y parches de integración para FlashInfer `b12x` MoE y `hyperflare-recipes`. También aporta un overlay MTP calibrado en BF16 (`mtp-s125-bf16-overlay.safetensors`, 18/18 tensores exactos) y una LoRA de ablación rank-3 en BF16 con su steering edit.

La paridad numérica del motor se verificó con `cosine = 1.0000000` y `rel_l2 = 0.0000538` sobre proyecciones reales del checkpoint. La model card indica explícitamente que los kernels se compilaron con `ptxas` sin spills, pero que la validación completa de servicio multi-turno compatible con OpenAI en hosts Spark/Blackwell está pendiente. No se proporcionan detalles sobre datos de entrenamiento del modelo base original.

## Capacidades

- Generación de texto y razonamiento con presupuesto de "thinking" configurable: la card reporta evaluaciones con 64 tokens de presupuesto de razonamiento sobre Basalt.
- Codificación en Python: 8/10 en la batería `coding_10`, que iguala la línea base EXL3 de 3,16 bpw.
- Llamada estricta a funciones y herramientas: 16/16 nombres correctos y 14/16 argumentos estrictos en `tool_16`.
- Cumplimiento de formatos y restricciones JSON: 5/6 en `ifeval_json_6`.
- Completados limpios y ausencia de degeneración: 10/10 paradas limpias y 0/94 bucles de 8 gramos o cortes en toda la batería.
- Decodificación especulativa con overlay MTP `s125`: profundidad 2 con aceptación del 54,40% (2,088 tokens por ronda).
- MoE con enrutado por expertos, optimizado para offload parcial a CPU en la variante BASALT de la familia.
- Multilingüe: no disponible; no se especifican idiomas.
- Visión y audio: no disponibles; no hay evidencia de modalidades no textuales.
- Abliteración: el paquete incluye una LoRA rank-3 y un steering edit que permiten ajustar el comportamiento de rechazo del modelo base.

## Casos de uso

- Servicio de asistencia técnica con alto rendimiento: el formato de 1,90 bpw reduce el peso de los shards a 25,33 GiB, lo que permite alojar el MoE en un único acelerador Hopper o Blackwell con tráfico de memoria muy reducido; la evaluación de 48 preguntas por tres semillas alcanzó 137/144 (95,1%), adecuado para dominios con preguntas repetitivas y control de respuestas.
- Pipelines de generación de código con validación de esquema: el modelo logra 14/16 argumentos estrictos en tool calling, por lo que puede integrarse en un sistema de funciones con validación de JSON Schema en el servidor antes de ejecutar acciones.
- Copiloto de extracción estructurada: el cumplimiento de restricciones de formato (5/6 en `ifeval_json_6`) lo hace apto para tareas de extracción con esquemas estrictos, donde la salida se valida y se reintenta en caso de error.
- Investigación sobre cuantización extrema: el paquete incluye `qualification.json`, `SHA256SUMS`, la LoRA de ablación y el loader de referencia, por lo que sirve como banco de pruebas reproducible para estudiar el compromiso entre bpw y divergencia KL en MoE.
- Decodificación especulativa de borde a centro de datos: el overlay MTP `s125` con 54,40% de aceptación a profundidad 2 permite alojar el draft en el mismo nodo y acelerar la generación en negro sobre blanco si el motor implementa el bucle de draft y verificación.
- Experimentación con variantes por hardware: la familia incluye versiones para GPU NVIDIA (FLARE), CPU offload (BASALT), AMD Radeon (STRATA), AMD Strix Halo (CRUCIBLE) y ARM Snapdragon GGUF, por lo que un mismo checkpoint sirve para comparar rendimiento entre plataformas sin cambiar el modelo base.
- Evaluación de ablación de seguridad: la LoRA rank-3 con `worst_mean_abs_err = 2.10e-06` permite construir variantes con distinto nivel de rechazo a partir del mismo checkpoint, útil en estudios de robustez de filtros.

## Benchmarks y rendimiento

Los resultados publicados comparan esta cuantización de 1,90 bpw FITQ 2.0 con un control EXL3 de 1,94 bpw sobre una traza de respuesta retenida con teacher-forcing. La referencia MXFP4/BF16 tiene PPL = 1,54897 y un suelo de redondeo BF16 de KLD mediana = 0,00017.

| Metrica | 1,90 bpw FITQ 2.0 | Control 1,94 EXL3 | Notas |
|---|---:|---:|---|
| Perplexity con teacher-forcing | 1,76736 | 1,83986 | Menor es mejor |
| KLD mediana (nats/tok) | 0,025721 | 0,037761 | Fidelidad típica |
| KLD media (nats/tok) | 0,133071 | 0,165492 | Sensibilidad de cola |
| Aceptación MTP `s125` profundidad 2 | 54,40% (2,088 tok/ronda) | no disponible | 18/18 tensores BF16 exactos |
| Error de LoRA de ablación rank-3 | 2,10e-06 (media abs. peor caso) | umbral < 8,0e-04 | 72 proyecciones, 144 tensores BF16 |
| Paridad numérica del motor | cosine 1,0000000, rel_l2 0,0000538 | umbral >= 0,9998 / < 0,003 | Verificado sobre proyecciones reales |

Batería de capacidad estándar (94 prompts, presupuesto de 64 tokens de razonamiento en Basalt):

| Prueba | Resultado |
|---|---|
| Codificación Python (`coding_10`) | 8/10 |
| Llamada a funciones estricta (`tool_16`) | 16/16 nombres, 14/16 argumentos |
| JSON y formato (`ifeval_json_6`) | 5/6 |
| Completados limpios (`hermes_eng_10`) | 10/10 sin degeneración; 0/94 bucles de 8 gramos |
| Evaluación emparejada 48 preguntas x 3 semillas | 137/144 (95,1%), empatado con EXL3 de 3,16 bpw |

No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 27,5 GB y los shards safetensors suman 25,33 GiB; suponiendo almacenamiento sin overrides de formato en memoria, el checkpoint completo necesita aproximadamente 26 a 27 GiB de VRAM, más espacio para buffers de activaciones y KV cache, que depende de la ventana configurada. Cifra no confirmada por el autor.
- GPU objetivo: la variante FLARE apunta a NVIDIA Hopper y Blackwell (menciona SM100 y B200 en la verificación de kernels); compila para SM80+, SM100, SM120a y SM121a.
- En GPU de consumo: no hay datos del autor sobre RTX 4090 ni tarjetas consumer; por tamaño de checkpoint, una GPU de 24 GB no alojaría los shards completos sin offload.
- Opciones de despliegue: incluye loader de referencia `b12x/mistral5_fitq2_loader.py`, parche de FlashInfer para MoE `b12x` y parche de `hyperflare-recipes`; la familia incluye variantes BASALT (offload de MoE a CPU), STRATA (AMD Radeon), CRUCIBLE (AMD Strix Halo `gfx1151`) y GGUF para Snapdragon, por lo que vLLM o llama.cpp genéricos no están confirmados.
- Latencia y throughput: no disponibles; la card solo reporta aceptación de decodificación especulativa (54,40% a profundidad 2) y ausencia de spills en `ptxas`, sin cifras de throughput.
- El formato requiere kernels propietarios: no funciona sobre motores que no implementen FITQ 2.0 y `fitq_srow`.

## Comparativa con modelos similares

| Modelo | Bits por peso | MoE | Aceptación MTP | Uso previsto | Licencia |
|---|---|---|---|---|---|
| Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-FLARE | 1,90 | Sí (base A7B) | 54,40% (d2) | NVIDIA Hopper/Blackwell CUDA | No disponible |
| Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-FLARE | 3,15 | Sí (base A7B) | No disponible | NVIDIA Hopper/Blackwell CUDA | No disponible |
| Control EXL3 1,94 bpw | 1,94 | Sí (base A7B) | No disponible | CUDA/PyTorch de referencia | No disponible |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | MXFP4/BF16 | Sí (A7B) | No disponible | Modelo base de referencia | No disponible |

La ventaja de FLARE de 1,90 bpw frente al control EXL3 de 1,94 bpw se manifiesta en KLD: 32,0% menor mediana y 19,6% menor media. Sin embargo, la puntuación emparejada de 48 preguntas x 3 semillas empata con EXL3 de 3,16 bpw en 137/144, lo que sugiere que la ganancia de compresión no se traduce necesariamente en mejora de capacidades.

## Limitaciones y advertencias

- La validación end-to-end de servicio multi-turno compatible con OpenAI en hosts Spark/Blackwell está pendiente; solo se ha verificado la paridad de kernels y proyecciones reales.
- El formato FITQ 2.0 es propietario y depende de las extensiones `b12x` incluida; no hay soporte genérico en vLLM, llama.cpp ni Ollama para este formato.
- Licencia no disponible; no se puede confirmar si permite uso comercial ni si hereda las restricciones del base.
- La cuantización a 1,90 bpw introduce pérdida medible: la KLD mediana frente a la referencia MXFP4/BF16 es de 0,025721 nats/token, frente al suelo de redondeo BF16 de 0,00017 (unas 150 veces mayor).
- No se especifican idiomas soportados; el comportamiento multilingüe no está verificado.
- El archivo de shards se describe en disposición EXL3 con tensores `suh` y `svh`; cualquier carga fuera del loader de referencia requiere compatible con estos tensores.
- El recuento de parámetros del nombre (`95B-A7B`) no está verificado; el tamaño real del checkpoint debe obtenerse del índice safetensors directamente.
- El benchmarking publicado se realizó sobre una única traza de respuesta retenida con teacher-forcing y una batería de 94 prompts en Basalt; no sustituye a evaluaciones públicas amplias.
- Riesgo de alucinación y sesgos: no hay datos públicos específicos para este checkpoint cuantizado; la abliteración rank-3 cambia el comportamiento de rechazo del modelo base, por lo que las políticas de seguridad resultantes difieren del original.
- El helper de draft de 64K mencionado en la card no implica una ventana de contexto verificada de 64.000 tokens.
- El enrutado de expertos con offload a CPU (variante BASALT) puede alterar el throughput respecto a la ejecución íntegramente en GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-FLARE
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante 3,15 bpw FLARE: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-FLARE
- Variante 1,9 bpw BASALT: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-BASALT
- Variante 1,9 bpw STRATA: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-STRATA
- Variante 1,9 bpw CRUCIBLE: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-CRUCIBLE
- Variante Snapdragon GGUF: enlace no disponible (la card lo referenciado de forma incompleta)
- Paridad numérica y métricas: `qualification.json` y `SHA256SUMS` en el repositorio
