# hletrd/Qwen3-8B-BFP4

## Resumen

Qwen3-8B-BFP4 es una exportación cuantizada en bloque de punto flotante (block floating point) del modelo Qwen3-8B de Alibaba Qwen, empaquetada en formato de tiles para las NPU Tenstorrent Tensix (Blackhole y Wormhole). La publica el usuario hletrd en Hugging Face y sigue el trabajo del proyecto comunitario Xylolabs (`tensix-bfp-gptq`, `tensix-runner`), que adapta modelos de lenguaje a la pila de software `tt-metal`/`ttnn` de Tenstorrent.

El modelo no introduce una arquitectura nueva: hereda íntegramente el transformer denso de Qwen3-8B (8,2 mil millones de parámetros, 36 capas, GQA 32/8, ventana nativa de 32.768 tokens ampliable a 131.072 mediante YaRN) y lo reempaqueta en precisión reducida: las capas MLP en `bfloat4_b`, las de atención en `bfloat8_b` y el resto en `bf16`, con un tamaño de repositorio de 7,164 GB para la variante BFP4.

Su relevancia es de nicho pero clara: permite ejecutar un modelo de razonamiento y código de 8B sobre aceleradores Tenstorrent con una penalización de calidad acotada (KL medio de 0,0342 frente al original) y una eficiencia energética medida de 1,109 J por token en una sola Blackhole p300c. Es un checkpoint orientado a despliegue en hardware Tensix, no a inferencia convencional en GPU.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3-8B), con atención de grupo por consultas (GQA) 32 Q / 8 KV, 36 capas |
| Parametros totales | 8,2 mil millones (6,95 mil millones sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativa; 131.072 tokens con YaRN |
| Tipos de cuantizacion | Block floating point: MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en `bf16`; empaquetado en tiles Tensix (`bfp4-packed`, `bfp8-packed`); desempaquetado a `bf16` para Transformers |
| Idiomas soportados | Más de 100 idiomas y dialectos según la model card del modelo base (la ficha de esta exportación no los enumera) |
| Licencia | Apache 2.0 (hereda la del modelo base; cambios recogidos en `NOTICE`) |
| Formato de pesos | Safetensors empaquetados en tiles Tensix; requisito de `tensix-runner` v0.4.0 o superior |

## Arquitectura y entrenamiento

Sobre la arquitectura: Qwen3-8B es un transformer causal denso con 8,2B de parámetros (6,95B sin contar embeddings), 36 capas y GQA con 32 cabezas de consulta y 8 de clave/valor. La ventana de contexto nativa es de 32.768 tokens y se extiende a 131.072 aplicando escalado YaRN a la codificación posicional, lo que requiere configurar parámetros específicos en el tokenizador y la configuración del modelo.

Sobre el entrenamiento: esta exportación no ha sido reentrenada ni ajustada con RLHF o DPO por parte del autor del repositorio. El autor indica explícitamente que se trata de una cuantización del checkpoint oficial Qwen/Qwen3-8B, cuyo entrenamiento original consistió en pretraining más post-training en la tubería de Qwen y cuyos detalles (número de tokens, composición del corpus) no se reproducen en la ficha publicada. La innovación técnica aquí es el formato: pesos almacenados como tiles de `bfloat4_b` (MLP) y `bfloat8_b` (atención), pensados para ser consumidos por kernels de `ttnn` en NPU Tensix. La pérdida de fidelidad frente al modelo original se cuantifica en la propia tarjeta: KL media de 0,0342 para BFP4 y 0,0010 para BFP8, medida sobre 16.240 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano).

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones en modo directo y en modo de razonamiento extendido, con conmutación entre ambos dentro de un mismo modelo (según la documentación del modelo base).
- Razonamiento lógico complejo, matemáticas y generación de código reforzados cuando se activa el modo de pensamiento (las etiquetas think del modelo base).
- Llamada a herramientas y funciones (tool calling), con integración de herramientas externas tanto en modo de razonamiento como sin él.
- Flujos de agente con razonamiento de varios pasos, planificación y ejecución iterativa.
- Capacidad multilingüe en más de 100 idiomas y dialectos, con buen rendimiento en instrucciones y traducción.
- Escritura creativa, juego de rol, diálogo multiturno y seguimiento fino de instrucciones.
- Alineación con preferencias humanas mejorada respecto a Qwen2.5 en instrucciones generales.
- Inferencia ejecutada sobre NPU Tenstorrent mediante `tensix-runner`, con kernels trazados y paridad greedy 32/32 frente al modelo de referencia en 1 chip, TP2 y BFP8 TP4.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el caso principal del repositorio. Se usa como modelo de chat o generación autocontenido sobre Blackhole p300c o Wormhole, aprovechando la cuantización en bloque para reducir el ancho de banda de memoria y el consumo energético (80,8 W y 1,109 J/token con la variante BFP4 en un solo chip).
- Servicio de preguntas y respuestas con contexto largo: los 32.768 tokens nativos (131.072 con YaRN) permiten alimentar documentos extensos, normativas o bases de código sin fragmentación agresiva, útil para asistentes documentales sobre hardware o documentación técnica.
- Generación y revisión de código en un pipeline de desarrollo: con modo de pensamiento activado y soporte de tool calling, el modelo puede emitir parches, explicar errores y encadenar llamadas a herramientas de análisis estático.
- Agente de automatización de tareas internas: se integra en flujos multi-paso donde el modelo decide qué herramienta invocar (consultas a API, lectura de ficheros, ejecución de scripts) y consolida el resultado en lenguaje natural.
- Asistentes de atención al cliente multilingües: la cobertura de más de 100 idiomas y la solidez en diálogo multiturno permiten atender conversaciones en varios idiomas con un único checkpoint, desplegado en una NPU de bajo consumo.
- Experimentación académica en cuantización de punto flotante en bloque: el checkpoint y su código de empaquetado (`tensix-bfp-gptq`) sirven como referencia reproducible para estudiar el equilibrio entre `bfloat4_b`, `bfloat8_b` y fidelidad medida en KL.
- Inferencia energéticamente restringida en el borde: los datos de consumo (80,8 W en un chip, 147,9 W en TP2) lo hacen candidato para entornos con límite térmico o presupuesto de batería donde no interesa una GPU.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, lote 1, decodificación simple, kernels trazados con `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.864 | 68,86 | 60,61 | 80,8 | 1,109 |
| `bfp4-packed/` | 2 (TP2) | 5.554 | 109,79 | 94,84 | 147,9 | 1,266 |
| `bfp4-packed/` | 4 (TP4) | 7.859 | 86,46 | 93,51 | 207,8 | 2,106 |
| `bfp8-packed/` | 1 | 3.594 | 53,64 | 48,27 | 81,9 | 1,503 |
| `bfp8-packed/` | 2 (TP2) | 4.992 | 84,28 | 75,05 | 147,8 | 1,646 |
| `bfp8-packed/` | 4 (TP4) | 6.974 | 95,41 | 85,83 | 239,1 | 2,343 |

Fidelidad frente al modelo base:

| Variante | Precision | Tamano (GB) | KL media |
|---|---|---:|---:|
| BFP4 (`bfp4-packed/`) | MLP `bfloat4_b`, atencion `bfloat8_b`, resto `bf16` | 7,164 | 0,0342 |
| BFP8 (`bfp8-packed/`) | Atencion y MLP `bfloat8_b`, resto `bf16` | 9,881 | 0,0010 |

La KL se calculó sobre 16.240 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible para esta exportación cuantizada.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, en concreto Blackhole p300c (medido en TT-QuietBox 2) y, por la mención de Tensix en general, también Wormhole; no está pensado para GPU convencional en su formato empaquetado.
- Consumo: 80,8 W en un chip con BFP4, 147,9 W con dos chips en TP2 y 207,8 W con cuatro en TP4 (valores medidos en carga de decodificación).
- RAM/VRAM: el repositorio ocupa 14,5 GB y la carpeta `bfp4-packed/` pesa 7,164 GB; `bfp8-packed/` pesa 9,881 GB. No se dispone de cifras de memoria en dispositivo medidas.
- No cabe en GPU de consumo en formato nativo: el formato requiere el runtime `tensix-runner` y los kernels `tt-metal`/`ttnn`. Para GPU sería necesario desempaquetar a `bf16` con `python -m tensix_bfp.packed unpack` y cargar el resultado en Transformers, lo que implica el coste de memoria del modelo de 8,2B en 16 bits.
- Opciones de despliegue: `tensix-runner` v0.4.0 o superior con `tensix-kernels` v0.4.0; oTensix (nombre corto `qwen3:8b`); Transformers tras el desempaquetado a `bf16`.
- Rendimiento: hasta 109,79 tok/s en decodificación con TP2 en 128 tokens de generación y contexto 0, y 94,84 tok/s con contexto de 4.096; el prefill alcanza 7.859 tok/s con TP4.
- Nota de arranque: la primera ejecución compila kernels y tarda más de lo habitual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / formato | Licencia | Rendimiento relevante | Disponibilidad |
|---|---|---:|---|---|---|---|
| `hletrd/Qwen3-8B-BFP4` (esta ficha) | 8,2B | 32.768 (131.072 con YaRN) | BFP4/BFP8 empaquetado Tensix | Apache 2.0 | KL 0,0342; 109,79 tok/s en TP2 Blackhole | Hugging Face, 0 descargas, 0 likes |
| `Xylolabs/Qwen3-8B-Tenstorrent-Tensix` | 8,2B | 32.768 (131.072 con YaRN) | BFP4 y BFP8 empaquetado Tensix | Apache 2.0 | Mismas tablas de rendimiento que la ficha del autor original | Hugging Face (repositorio de referencia) |
| `Qwen/Qwen3-8B` | 8,2B | 32.768 (131.072 con YaRN) | `bf16` sin cuantizar | Apache 2.0 | Modelo de referencia frente al que se mide la KL | Hugging Face, ampliamente desplegado |

## Limitaciones y advertencias

- La cuantización BFP4 introduce una deriva medible frente al original (KL media 0,0342). Para tareas sensibles a la exactitud (matemáticas finas, código crítico) conviene usar `bfp8-packed/` (KL 0,0010) o el modelo de referencia.
- El checkpoint está empaquetado para Tenstorrent Tensix: fuera de esa pila requiere desempaquetar a `bf16`, con la pérdida de las ventajas de memoria y energía.
- Riesgo de alucinación heredado del modelo base de 8B, relevante en contextos de mucho conocimiento factual y sin acceso a herramientas.
- La model card de esta exportación no enumera idiomas soportados ni sesgos conocidos; la información multilingüe procede del modelo base y no está verificada para la versión cuantizada.
- La medición de KL se limitó a 16.240 posiciones en inglés y coreano: no hay cobertura documentada de castellano ni de otros idiomas.
- Licencia Apache 2.0, permisiva para uso comercial, con la obligación de conservar avisos y reflejar cambios (el autor indica que están en `NOTICE`); conviene revisar también la licencia del modelo base.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent.
- El repositorio no tiene descargas ni likes, y el recuento de parámetros de la ficha de Hugging Face figura como no verificado.
- La primera ejecución compila kernels y alarga la latencia inicial; no usar como benchmark de arranque en frío.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de referencia (mismo paquete): https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix
- Guía de ejecución: https://modelzoo.xylolabs.com/m/qwen3-8b-tenstorrent-tensix/
- Runtime: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramientas de empaquetado BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Código de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación: https://qwen.readthedocs.io/en/latest/
- Referencias citadas en los tags: arXiv:2309.00071 y arXiv:2505.09388
