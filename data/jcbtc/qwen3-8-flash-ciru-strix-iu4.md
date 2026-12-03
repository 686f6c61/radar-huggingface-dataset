# jcbtc/Qwen3.8-Flash-CIRU-STRIX-IU4

## Resumen

Qwen3.8-Flash-CIRU-STRIX-IU4 es una distribución cuantizada y empaquetada del modelo multimodal Qwen3.8-Flash-Next de Alibaba Qwen, publicada por el usuario jcbtc. No se trata de un modelo entrenado desde cero, sino de una conversión a formato GGUF con un esquema de cuantización propio ("IU4") y un runtime específico ("CIRU") optimizado para el APU AMD Strix Halo (arquitectura gfx1151, gráficos Radeon 8060S, memoria unificada de 128 GB). El paquete incluye además un modelo borrador para decodificación especulativa por predicción multi-token (MTP), ficheros de embeddings paginados en SSD (`ple/`) y pesos de visión.

El modelo base declara 125.875.774.336 parámetros (unos 125,9 mil millones) según los safetensors del repositorio, y el repo ocupa 210,4 GB. La relevancia de esta ficha es acotada pero clara: demuestra que es posible servir un modelo multimodal de gran tamaño con contexto largo en hardware de consumo profesional (un APU con memoria unificada), a costa de depender de un runtime personalizado y de almacenamiento NVMe rápido para las tablas de embeddings paginadas.

Es importante subrayar que este paquete **no funciona con llama.cpp estándar ni con proveedores de inferencia alojados**, según advierte el propio autor, y que la licencia es `qwen-community-1.0` (etiquetada como "other" en los metadatos), lo que impone condiciones específicas para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas GDN (recurrentes de estado) y MoE con router F16; incluye torre de visión (pipeline image-text-to-text) |
| Parámetros totales | 125.875.774.336 (~125,9 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 384K tokens (configuración de servicio concurrente C4 384K citada); ventana de servicio medida a 256K con KV en F16 |
| Tipos de cuantización | IU4 (esquema propio del autor); capas densas en Q5_K y Q5_1; router en F16; referencia comparativa W8+BF16 en Apple M5 Ultra |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiqueta `license: other`) |
| Formato de pesos | GGUF (librería llama.cpp), más ficheros auxiliares `ple/` y `vision/` |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura híbrida: capas de atención con estado recurrente (GDN, presentes en 36 capas según las notas del runtime) combinadas con capas de mezcla de expertos (MoE) cuyo router se mantiene en F16. La distribución de jcbtc preserva esa estructura pero la cuantiza con un esquema denominado IU4, que combina capas densas en Q5_K/Q5_1 con expertos comprimidos en un formato propietario que el llama.cpp estándar no puede interpretar. Además, el paquete requiere una tabla de embeddings paginada en SSD (`ple/`, tres ficheros) que el runtime recupera bajo demanda mediante `io_uring`.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni las fases de alineación (RLHF/DPO) del modelo base en la información proporcionada. La innovación técnica documentada pertenece al runtime CIRU, no al entrenamiento: decodificación especulativa con borrador MTP (profundidad 4) más *prompt lookup decoding* (PLD, tamaño 7), kernel W8A8 INT8 con `v_wmma_i32_16x16x16_iu8` para prefill denso en RDNA 3.5, paginador PLE paralelo con dos anillos `io_uring` de profundidad 256 y microbatching de 4096 tokens para solapar la carga de embeddings con el cómputo.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 384K tokens en la configuración de servicio concurrente citada).
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`, validado con una prueba de visión de 6.383 tokens).
- Razonamiento con modo *thinking* activado, evaluado por el autor en tareas de código, matemáticas y llamada a herramientas.
- Generación de código: 10/12 aciertos en la batería interna del autor con *thinking* activo y decodificación especulativa completa.
- Matemáticas: 10/10 en la misma batería interna.
- *Tool calling* / *function calling*: 8/8 en la batería interna del autor.
- Servicio concurrente: 4 ranuras simultáneas sobre contexto de 384K (configuración C4).
- Decodificación especulativa integrada en el runtime (MTP + PLD) para acelerar la generación.

## Casos de uso

- **Servicio local de asistente multimodal en estación de trabajo AMD Strix Halo**: el paquete está diseñado específicamente para `gfx1151` con 128 GB de memoria unificada, de modo que un equipo de sobremesa puede alojar un modelo de ~126 B parámetros con visión y contexto largo sin GPU discreta. El cuello de botella es el ancho de banda de memoria del APU, no la VRAM.
- **Análisis de documentos largos con imágenes intercaladas**: con 384K tokens de contexto y entrada image-text-to-text, se pueden procesar informes, contratos o manuales técnicos que combinen texto extenso y figuras en una sola pasada, evitando pipelines de troceado y recuperación.
- **Generación de código asistida en IDE con *tool calling***: el modelo ha sido validado por el autor en llamada a herramientas (8/8) y código (10/12), por lo que encaja en flujos donde el modelo debe invocar funciones del entorno de desarrollo (ejecutar tests, consultar repositorios) además de escribir código.
- **Razonamiento matemático por pasos con modo *thinking***: útil para tutoría técnica o verificación de cálculos donde se requiere traza intermedia; el autor reporta 10/10 en su batería interna de matemáticas con el runtime v7.0.3.
- **Prototipado de agentes multi-paso en local**: la combinación de contexto largo, tool calling y decodificación especulativa permite mantener bucles de agente con historial extenso sin salir del equipo, útil para investigación sobre planificación y uso de herramientas con datos sensibles que no deben salir de la máquina.
- **Evaluación comparativa de cuantizaciones en hardware AMD**: el repositorio conserva versiones anteriores (v4.4.1 y v5.0) del GGUF junto a la actual, lo que permite reproducir experimentos de perplejidad y throughput entre esquemas de cuantización sobre el mismo hardware.
- **Servicio concurrente de 4 sesiones para equipos pequeños**: la configuración C4 384K con 4 ranuras y un agregado medido de 24,7 tok/s (IU4) permite atender a un grupo reducido de usuarios internos desde una única máquina.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor sobre AMD Radeon 8060S (`gfx1151`, 128 GB UMA, ROCm/TheRock 10.2.0) y una batería interna de calidad, no benchmarks estándar publicados (MMLU, HumanEval, GSM8K no aparecen).

| Métrica | v7.0.1 | v7.0.2 | v7.0.3 |
|---|---:|---:|---:|
| Perplejidad (`llama-perplexity`, 2x4096, `-fa on`) | 1,3321 ± 0,02567 | 1,3321 ± 0,02566 | no disponible (sin cambios de pesos) |
| Prefill `pp4096` (tok/s) | 1.566,75 | 1.995,97 ± 11,26 | no disponible |
| Prefill `pp8192` (tok/s) | 1.595,85 | 1.914,30 ± 6,00 | no disponible |
| Generación `tg128` (tok/s) | 34,12 ± 0,21 | 33,80 ± 0,22 | no disponible |
| `pp5` / `pp8` (tok/s) | 92,86 / 114,6 | 92,80 / 117,10 | no disponible |
| Calidad batería interna (código/mate/herramientas) | no disponible | 17/30 (1/12 código) | 28/30 (10/12 código, 10/10 mate, 8/8 herramientas) |
| Generación especulativa, prompt de código (tok/s) | no disponible | 48,05 | no disponible |
| Generación especulativa, prosa técnica (tok/s) | no disponible | 42 (dato truncado en la fuente) | no disponible |
| Servicio concurrente C4 384K, agregado (tok/s) | no disponible | IU4: 24,7; Orca: 20,1 | no disponible |

Comparación de referencia citada por el autor: el oráculo Apple M5 Ultra con W8+BF16 obtiene 28/30 en la misma batería, igualando al runtime v7.0.3 sobre Strix Halo.

## Requisitos de hardware

- **Memoria**: el repo ocupa 210,4 GB, pero la inferencia se realiza sobre memoria unificada; el autor cita configuraciones medidas con 128 GB UMA. No se especifica el pico de VRAM efectivo por configuración.
- **Hardware objetivo**: APU AMD Strix Halo, `gfx1151` (Radeon 8060S), con ROCm/TheRock 10.2.0 y runtime CIRU PM4 HIP. No hay soporte documentado para otras GPU.
- **Almacenamiento**: obligatorio NVMe rápido para los tres ficheros `ple/`; el autor mide ~1,18M IOPS y una reducción de la recogida en frío de `pp4096` de 329 ms a ~62 ms gracias al paginador `io_uring`.
- **GPU de consumo discreta**: no aplica; el paquete no cabe en GPU de consumo de 24 GB y el runtime no soporta otras arquitecturas.
- **Despliegue**: exclusivamente el runtime CIRU incluido (compilación según `INSTALL.md`, directorio `runtime-v7.0.3`). llama.cpp estándar, vLLM, TGI, Ollama y proveedores alojados **no son compatibles** con el formato compacto de expertos ni con la tabla PLE paginada.
- **Rendimiento medido**: prefill ~1.996 tok/s (`pp4096`), generación ~33,8 tok/s (`tg128`), ~48 tok/s con decodificación especulativa en código, 24,7 tok/s agregados en servicio concurrente de 4 ranuras a 384K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Qwen3.8-Flash-CIRU-STRIX-IU4 (este) | ~125,9 B | 384K (servicio C4) | GGUF IU4 + runtime CIRU, solo AMD Strix Halo | qwen-community-1.0 | Hugging Face, 11.454 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible en la información | no disponible | safetensors / FP8 | qwen-community-1.0 | Hugging Face (modelo oficial) |
| Qwen/Qwen3.8-Flash-Next-FP8 (base cuantizado) | no disponible en la información | no disponible | FP8 | qwen-community-1.0 | Hugging Face |
| Paquete "Orca" del mismo autor (mencionado) | no disponible | 384K (C4) | runtime propio, borrador distinto | no disponible | referenciado en la model card |

No se dispone de datos de benchmarks estándar ni de especificaciones del modelo base más allá de su identificador, por lo que la comparación cuantitativa con alternativas de la misma categoría no está disponible.

## Limitaciones y advertencias

- **Compatibilidad restringida**: no funciona con llama.cpp estándar ni con inferencia alojada; requiere compilar el runtime CIRU y mantener los ficheros `ple/` en almacenamiento local rápido. Cualquier intento de usarlo con herramientas convencionales fallará.
- **Hardware único**: optimizado para `gfx1151` (Strix Halo) con ROCm 10.2.0. No hay soporte declarado para NVIDIA, Apple Silicon u otras GPU AMD.
- **Riesgo de corrección en decodificación especulativa**: las versiones v7.0.1 y v7.0.2 contenían un fallo de rollback de estado recurrente (`n_rs_seq`) que degradaba la calidad de 28/30 a 17/30 (1/12 en código) con *thinking* activo. Es imprescindible usar v7.0.3 o superior; el fallo producía líneas duplicadas o tartamudeo en generación de código.
- **Licencia**: `qwen-community-1.0` impone condiciones específicas para uso comercial que deben revisarse en el fichero `LICENSE` antes de cualquier despliegue productivo; no es una licencia permisiva tipo Apache 2.0.
- **Idiomas**: no se declaran idiomas soportados en los metadatos ni en la model card; no se puede asumir calidad multilingüe sin evaluación propia.
- **Benchmarks no estándar**: las cifras de calidad proceden de una batería interna del autor (30 tareas) y no de MMLU, HumanEval o GSM8K. No son comparables con evaluaciones publicadas de otros modelos.
- **Alucinación y sesgos**: no hay documentación sobre sesgos, filtrado de seguridad ni tasas de alucinación del modelo base en la información disponible.
- **Mantenimiento frágil**: el autor mantiene múltiples versiones de pesos y runtime con nombres versionados; mezclar el GGUF de Flash con el borrador de Orca está explícitamente prohibido y rompe la corrección.
- **Datos truncados en la fuente**: parte de la tabla de rendimiento servido aparece cortada en la model card, por lo que algunas cifras de generación especulativa no son verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcbtc/Qwen3.8-Flash-CIRU-STRIX-IU4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo base cuantizado en FP8: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Instrucciones de compilación del runtime CIRU: `INSTALL.md` dentro del repositorio del modelo
- Licencia: fichero `LICENSE` dentro del repositorio del modelo
