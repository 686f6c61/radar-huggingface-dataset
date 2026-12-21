# Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-2xRTX-PRO-6000

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2xRTX-PRO-6000 es una cuantización EXL3 de precisión mixta (2,5 bits por peso en las capas MoE enrutadas) del modelo multimodal DeepSeek-V4.1-Flash-1214, publicada por Mia-AiLab. El objetivo es ejecutar un modelo MoE de aproximadamente 91.900 millones de parámetros con hasta 1.048.576 tokens de contexto en una estación de trabajo con 192 GB de VRAM, concretamente dos NVIDIA RTX PRO 6000 Blackwell de 96 GB cada una.

La cuantización emplea ExLlamaV3 (v1.7.1) con un esquema uniforme de 2,5 bpw (`mul1`) sobre las 40 capas MoE enrutadas, sin capas degradadas a 2,0 bpw, y mantiene en BF16 sin cuantizar la torre de visión (0,9 GiB) y el borrador especulativo DSpark MTP (5,1 GiB a 3 bpw). Las tablas Engram en FP8 (unos 189 GiB) se dejan fuera del repositorio y se enlazan desde los shards 47 y 48 del modelo original mediante `mmap` sobre SSD.

Su relevancia radica en que demuestra que un modelo de esta escala y con contexto de un millón de tokens puede servirse en hardware de estación de trabajo, no solo en clústeres, con decodificación especulativa sin pérdida verificada por el modelo objetivo y con un rendimiento medido de 82% de resolución en SWE-bench Verified-100 en 250 turnos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (deepseek_v41) con torre de visión y borrador especulativo MTP (DSpark) |
| Parametros totales | 91.905.110.354 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | EXL3 `mul1` a 2,5 bpw uniforme en las 40 capas MoE enrutadas; capas densas, compartidas, indexadores y cabeza a 5-6 bpw; MTP a 3,0 bpw; torre de visión en BF16 sin cuantizar; tablas Engram externas en FP8 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, librería exllamav3), 41 shards, 172 GiB en disco (repo de 184,0 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) multimodal de DeepSeek con arquitectura `deepseek_v41`, que procesa entradas de imagen y texto (`image-text-to-text`). La cuantización de Mia-AiLab mantiene 40 capas MoE enrutadas a 2,5 bpw con calibración coherente `cal_v3.1` de 4K, mientras que las capas densas, compartidas, indexadores y la cabeza de salida se conservan a 5-6 bpw. La torre de visión (32 bloques más aligner, 0,9 GiB) permanece en BF16 y soporta tensor parallelism.

Un elemento técnico destacable es el uso de solo 4 capas con fuente de KV paginada (`[2, 8, 14, 20]`) más anillos SWA fijos de 0,50 GiB, lo que permite una caché DSA de 1M tokens de solo 3,13 GiB en FP16 o 2,10 GiB en Q8. El borrador especulativo DSpark MTP (3 capas a 3,0 bpw, 5,1 GiB) ofrece drafting verificado por el modelo objetivo sin pérdida, con `supports_tp: false`. Las tablas Engram en FP8 (capas 1 y 14) se mantienen externas en SSD y se acceden por `mmap` mediante `EXL3_ENGRAM_DIR` o enlaces simbólicos a los shards 47 y 48 del modelo original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo de razonamiento extenso (`reasoning_effort="max"` en las evaluaciones publicadas, con `reasoning_content` preservado entre turnos de llamada a herramientas).
- Procesamiento multimodal de imagen y texto (`image-text-to-text`) mediante torre de visión BF16.
- Codificación agéntica de múltiples pasos: resolución autónoma de tareas de software con hasta 126 turnos documentados en la evaluación SWE-bench.
- Soporte de tool calling y function calling, con conservación del contenido de razonamiento a través de turnos de herramientas.
- Contexto largo de hasta 1.048.576 tokens con caché KV paginada y tasa de acierto de caché del 96,45% en la evaluación publicada.
- Decodificación especulativa sin pérdida mediante DSpark MTP (3 capas a 3 bpw).
- Capacidades multilingües limitadas a inglés y chino según los metadatos del modelo.
- Modo de razonamiento con etiquetas think (mencionadas en la evaluación como `reasoning_content`).

## Casos de uso

- Resolución automática de incidencias de software: el modelo puede operar como agente de codificación sobre repositorios reales dentro de contenedores aislados sin red, con una tasa de resolución del 82% en 250 turnos sobre SWE-bench Verified-100, lo que lo hace adecuado para pipelines de reparación de bugs en CI.
- Atención al cliente multilingüe en inglés y chino: la ventana de 1M tokens permite mantener historiales de conversación muy largos y adjuntar documentación completa de producto sin truncamiento.
- Análisis de documentos extensos con imágenes: la combinación de torre de visión y contexto de un millón de tokens permite procesar informes, capturas y tablas en una sola pasada.
- Asistentes de desarrollo integrados en IDE: el soporte de tool calling y la preservación de razonamiento entre turnos facilitan la integración en bucles de edición de código con múltiples llamadas a herramientas.
- Evaluación de agentes en entornos air-gapped: el checkpoint está diseñado para ejecutarse en contenedores con `--network none`, útil en entornos regulados donde no se permite salida a Internet.
- Generación de código en producción con decodificación especulativa: el borrador DSpark MTP reduce la latencia de decodificación manteniendo la salida verificada por el modelo objetivo, adecuado para servicios interactivos con requisitos de latencia.
- Procesamiento de bases de código completas: la caché KV paginada de solo 4 capas y el contexto de 1M permiten indexar repositorios extensos con alta tasa de reutilización de caché (96,45% medida).

## Benchmarks y rendimiento

Evaluación publicada sobre SWE-bench Verified-100 (subconjunto estratificado determinista de 100 tareas, `seed=42`, servido con TensorFold, TP=2 en 2× RTX PRO 6000 Blackwell, contexto de 1M, DSpark MTP activo, contenedores Docker air-gapped con `--network none`, `mini-swe-agent v2.4.6`, temperatura 1,0, top_p 0,95, `reasoning_effort="max"`, `max_tokens=128.000`, evaluado con `swebench v5.0.2`):

| Límite de turnos | Resueltas | Evaluadas | Tasa de resolución | No resueltas | Parche vacío (>límite) | Errores de evaluación | Fallos de infraestructura |
|---|---:|---:|---:|---:|---:|---:|---:|
| 50 turnos | 70 | 100 | 70,00% | 12 | 18 | 0 | 0 |
| 250 turnos | 82 | 100 | 82,00% | 18 | 0 | 0 | 0 |

Desglose por dificultad:

| Dificultad | Tareas | Resueltas @50 | Tasa @50 | Resueltas @250 | Tasa @250 |
|---|---:|---:|---:|---:|---:|
| `<15 min fix` | 39 | 33 | 84,6% | 35 | 89,7% |
| `15 min - 1 hour` | 52 | 34 | 65,4% | 44 | 84,6% |
| `1-4 hours` | 8 | 3 | 37,5% | 3 | 37,5% |
| `>4 hours` | 1 | 0 | 0,0% | 0 | 0,0% |

Métricas de ejecución: 3.564 llamadas API totales (mediana 31,0; media 35,64; máximo 126); 3.548 de 3.564 turnos de asistente preservaron `reasoning_content`; 179,46M tokens totales (176,59M de prompt con 96,45% de acierto de caché KV; 2,87M de completion, 28,7K de media por tarea, de los cuales 2,15M [74,68%] fueron razonamiento); tiempo mediano por tarea de 341,8 s (media 463,1 s); tiempo total de 14.171 s (3 h 56 min) con 4 workers concurrentes. Integridad: 100/100 trayectorias verificadas con `--network none`, 100/100 enviadas correctamente, 0 errores de formato, 0 truncamientos por longitud y 0 errores de agente, evaluación o infraestructura.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 171,2 GiB de pesos (165,3 GiB de pesos de texto, 0,9 GiB de torre de visión BF16, 5,1 GiB de DSpark MTP) más 3,13 GiB de caché DSA de 1M en FP16 o 2,10 GiB en Q8, y 0,50 GiB de anillos SWA fijos. Total de 172 GiB en disco.
- GPU recomendadas: 2× NVIDIA RTX PRO 6000 Blackwell de 96 GB (95,6 GiB utilizables por GPU) para el diseño objetivo. No cabe en una única GPU consumer.
- No cabe en GPU consumer (RTX 4090, 24 GB; RTX 5090, 32 GB). Requiere al menos 192 GB de VRAM agregada en el perfil diseñado.
- Opciones de despliegue: ExLlamaV3 (v1.7.1), TensorFold con TP=2, `autosplit` por pipeline. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint EXL3.
- Modos de lanzamiento recomendados: pila completa con split por pipeline (`autosplit`) y caché de 1M en FP16; decodificación más rápida con TP=2 y visión sin MTP en VRAM (~166,2 GiB de pesos, 83,1 GiB por GPU, ~17 GiB de margen); TP=2 con DSpark MTP a 3 bpw y caché Q8 (`k8/v8`) con `max_batch_size=4` para mantenerse bajo 95,6 GiB por GPU (el MTP no soporta TP y se reparte 2+1 entre las dos GPUs).
- Latencia y throughput: tiempo mediano por tarea de 341,8 s y media de 463,1 s en la evaluación SWE-bench con 4 workers concurrentes; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-2xRTX-PRO-6000 (este) | 91.905.110.354 | 1.048.576 | SWE-bench Verified-100: 82,00% @250 turnos | MIT | Hugging Face, 522 descargas, 13 likes |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado como base_model) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado en inglés y chino, es previsible un rendimiento inferior en otros idiomas.
- Riesgo de alucinación: no se han publicado tasas de alucinación; en tareas de codificación agéntica, el 18% de tareas no resueltas en 250 turnos sugiere que persisten fallos en tareas complejas.
- Limitaciones de contexto o idioma: solo se declaran inglés y chino; el contexto de 1M requiere configuración de caché KV (FP16 o Q8) y gestión de memoria cuidadosa.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; no obstante, el modelo base y las tablas Engram externas pueden tener condiciones propias que deben verificarse en el repositorio original.
- Dependencia de shards externos: el checkpoint no es autocontenido; requiere los shards 47 y 48 del modelo original (unos 189 GiB en FP8) accesibles en SSD mediante `mmap`. Sin ellos el modelo no funciona.
- Hardware muy específico: diseñado para 192 GB de VRAM (2× RTX PRO 6000 Blackwell); no es desplegable en configuraciones de menor memoria sin recortar contexto o funcionalidades.
- DSpark MTP no soporta tensor parallelism (`supports_tp: false`), lo que obliga a repartir sus 3 bloques entre GPUs y limita el tamaño de batch con caché Q8.
- El rendimiento de SWE-bench se midió en un subconjunto estratificado de 100 tareas, no en el conjunto completo de Verified, por lo que las cifras pueden no ser directamente comparables con evaluaciones completas.
- No se documentan datos de entrenamiento, número de tokens ni proceso de alineación (RLHF/DPO) del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-2xRTX-PRO-6000
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Subconjunto de evaluación SWE-bench Verified-100: `eval/swebench-verified-100/verified-100-stratified-seed42.json` (dentro del repositorio)
