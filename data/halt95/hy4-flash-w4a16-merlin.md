# halt95/Hy4-flash-W4A16-Merlin

## Resumen
Hy4-flash-W4A16-Merlin es una cuantización W4A16 del modelo Tencent/Hy4-flash, un transformer de mezcla de expertos (MoE) con 220B parámetros que admite texto y, de forma opcional, imágenes. La publicación corresponde al usuario halt95 y está pensada para ejecutarse con el motor Merlin 3.0.3.3 en cuatro GPUs RTX 3090 de 24 GB, manteniendo la ventana de contexto completa de 262.144 tokens. El checkpoint ocupa aproximadamente 142 GiB y reduce los expertos enrutados a INT4 mediante cuantización simétrica g128 sin calibración.

La propuesta responde a un problema práctico: servir un MoE de 220B con contexto largo en hardware Ampere de consumo agregado, en lugar de requerir aceleradores de centro de datos. Para ello combina cuantización W4A16, caché KV FP8 (`fp8_ds_mla`), tablas Engram en RAM de host y decodificación especulativa mediante el borrador DFly2. El repositorio declara estado de pruebas y está etiquetado como `image-text-to-text`, con soporte conversacional en inglés y chino.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (latent MoE) con módulo Engram y decodificación especulativa DFly2 |
| Parametros totales | 220B (según la model card del autor) |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | W4A16: expertos enrutados INT4 g128 simétrico RTN; proyecciones de atención y `linear_gate` en FP8 block-128; tablas Engram en FP8; KV cache FP8 (`fp8_ds_mla`) |
| Idiomas soportados | Inglés y chino |
| Licencia | Tencent Hy License 1.0 (campo `license: other`, `license_name: tencent-hy-license`) |
| Formato de pesos | Safetensors con `compressed-tensors`, orientado a vLLM/Merlin |

## Arquitectura y entrenamiento
El modelo base es Tencent/Hy4-flash, descrito como un MoE de 220B con 512 expertos enrutados por capa en las capas 1 a 41. Esta versión cuantizada conserva en BF16 las capas y módulos sensibles (capa 0, routers, expertos compartidos, proyecciones latentes, indexadores, normas, embedding, `lm_head` y codificador de visión), mientras que los expertos enrutados pasan a INT4 g128 simétrico obtenido por redondeo al más cercano sin calibración. Las proyecciones de atención `q_b_proj`, `o_proj` y `linear_gate` mantienen los bytes FP8 block-128 de la variante oficial de Tencent.

Incluye tablas Engram de 4.660 millones de filas de 96 dimensiones en FP8, con una escala por fila, que se fijan en RAM de host durante el servicio. El borrador DFly2 de cinco capas usa INT4 g128 en proyecciones de atención y MLP, y BF16 en `q_a`, `kv_a`, `kv_b`, cabeza de confianza y normas. La model card no proporciona detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto y conversaciones multi-turno con contexto de hasta 262.144 tokens.
- Procesamiento de imágenes como entrada, desactivado por defecto y activable con `--vision` o `VISION=1` en Merlin 3.0.3.3 o superior.
- Razonamiento en modo thinking con nivel de esfuerzo alto, que es la configuración servida por defecto.
- Soporte de decodificación especulativa mediante el borrador DFly2 incluido en el checkpoint.
- Uso bilingüe en inglés y chino; la model card advierte que la ausencia de `min_p` 0.1 puede mezclar palabras chinas sueltas en texto inglés.
- No se documentan en la información disponible capacidades específicas de tool calling, agentes o ejecución de código.

## Casos de uso
- Análisis de documentos largos: el contexto de 262.144 tokens permite procesar informes, libros técnicos o expedientes completos sin fragmentación agresiva, aunque el coste en VRAM exige planificar la profundidad de lotes.
- Atención al cliente multi-turno en inglés y chino: el modelo admite conversaciones largas y el despliegue con Merlin expone una API compatible con OpenAI en `127.0.0.1:8000`.
- Descripción y consulta de imágenes: con `--vision` activado, puede generar texto a partir de imágenes, útil en clasificación documental o asistencia visual interna.
- Asistente de código o redacción técnica sobre repositorios extensos: el contexto amplio permite cargar archivos de referencia, aunque no se ha verificado soporte de tool calling.
- Evaluación de modelos cuantizados en entornos con presupuesto de GPU: el checkpoint sirve como caso de estudio para medir calidad y latencia W4A16 frente a FP8 o BF16 en cuatro RTX 3090.
- Procesamiento por lotes de conversaciones de hasta 16K tokens: la model card reporta 254 tok/s sumados con ocho peticiones concurrentes en cuatro RTX 3090.
- Investigación en decodificación especulativa: el borrador DFly2 permite estudiar el impacto de la especulación en un MoE cuantizado a INT4.

## Benchmarks y rendimiento
La model card incluye una tabla de rendimiento de inferencia medida con Merlin 3.0.2.3 el 27 de noviembre de 2026, con thinking activado y esfuerzo alto:

| GPUs | Decode, un flujo (4K / 262K) | 8 peticiones simultáneas | Prefill (prompt de 100K) | Contexto máximo |
|---|---|---|---|---|
| 4× RTX 3090 (24 GB) | 112 / 109 tok/s | 254 tok/s | 1.749 tok/s | 262K |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM: el checkpoint ocupa unos 142 GiB en disco y está dimensionado para cuatro RTX 3090 de 24 GB, con una piscina KV de 609.398 tokens en FP8. La model card indica que caben dos sesiones completas de 262K o cuatro de 131K.
- RAM de host: 140 GiB disponibles antes del arranque, de los cuales unos 60 GiB se fijan para las tablas Engram.
- Disco: aproximadamente 142 GiB más el motor y las cachés.
- GPU recomendadas: la única configuración documentada es 4× RTX 3090 (Ampere, sm86). La model card remite a una matriz de hardware externa para otras tarjetas.
- No cabe en una sola GPU de consumo según los datos publicados.
- Despliegue: Merlin 3.0.3.3 mediante `./setup.sh --model hy4flash`, con servidor compatible con OpenAI. El repositorio usa `library_name: vllm`, pero no se documenta un arranque directo con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 112 tok/s en un flujo a 4K, 109 tok/s a 262K, 254 tok/s agregados con ocho peticiones y 1.749 tok/s de prefill con un prompt de 100K, todo en 4× RTX 3090.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-W4A16-Merlin | 220B MoE | 262.144 | W4A16 con expertos INT4 | Tencent Hy License 1.0 | Hugging Face, motor Merlin |
| tencent/Hy4-flash | 220B MoE | 262.144 | BF16 (modelo base) | Tencent Hy License 1.0 | Hugging Face |
| tencent/Hy4-flash-FP8 | 220B MoE | 262.144 | FP8 | Tencent Hy License 1.0 | Hugging Face |

No se dispone de datos comparativos de calidad ni de otros modelos similares en la información proporcionada.

## Limitaciones y advertencias
- Estado de pruebas: la model card indica "In testing"; no es una versión declarada estable para producción.
- Licencia Tencent Hy License 1.0: es necesario revisar el archivo LICENSE antes de cualquier uso comercial, ya que el campo `license` es `other`.
- Riesgo de alucinación no cuantificado: no se publican evaluaciones de calidad del checkpoint cuantizado frente al modelo base.
- El proceso de cuantización INT4 sin calibración (RTN) puede degradar tareas sensibles a precisión; no hay benchmarks que lo verifiquen.
- Requisito de muestreo: sin `min_p` 0.1 aparecen palabras chinas sueltas en texto inglés según el autor.
- Idiomas limitados a inglés y chino; no se declara soporte para castellano.
- La visión está desactivada por defecto y requiere Merlin 3.0.3.3 o superior.
- Consumo de recursos elevado: 140 GiB de RAM de host y cuatro GPUs de 24 GB como mínimo documentado.
- No se documentan capacidades de tool calling ni de agentes, por lo que no deben asumirse.

## Enlaces
- [Hugging Face: halt95/Hy4-flash-W4A16-Merlin](https://huggingface.co/halt95/Hy4-flash-W4A16-Merlin)
- [Modelo base: tencent/Hy4-flash](https://huggingface.co/tencent/Hy4-flash)
- [Variante FP8: tencent/Hy4-flash-FP8](https://huggingface.co/tencent/Hy4-flash-FP8)
- [Motor Merlin](https://github.com/halt95/merlin-engine)
- [Bench card de Merlin](https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.3/benchmarks/2026-11-27/Hy4-Flash-BENCH-CARD.md)
- [Changelog de Merlin](https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.3/docs/CHANGELOG.md)
- [Matriz de hardware de Merlin](https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.3/docs/merlin/hardware-matrix.md)
- [Licencia Tencent Hy License 1.0](https://huggingface.co/halt95/Hy4-flash-W4A16-Merlin/blob/main/LICENSE)
