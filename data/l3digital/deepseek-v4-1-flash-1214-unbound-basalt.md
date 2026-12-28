# L3Digital/DeepSeek-V4.1-Flash-1214-Unbound-Basalt

## Resumen
DeepSeek-V4.1-Flash-1214-Unbound-Basalt es un empaquetado cuantizado en formato Basalt del modelo DeepSeek-V4.1-Flash-1214 con la edición "Unbound" de nokeep, que elimina los mecanismos de rechazo del modelo original para producir un modelo sin censura. Lo publica L3Digital, un tercero independiente no afiliado ni a nokeep, ni a DeepSeek, ni a Unsloth ni al autor de Basalt, y combina pesos de las cuantizaciones `UD-Q2_K_XL` y `UD-IQ2_XXS` de Unsloth con el parche Unbound aplicado sobre el checkpoint original.

Se trata de una mezcla de expertos (MoE) con 384 expertos enrutados por capa, 15.360 en total, contexto nativo de 1.048.576 tokens y soporte de visión mediante un proyector BF16 incluido en el paquete. El archivo único ocupa 372,8 GiB y está pensado para caber en una GPU de 96 GB junto con RAM del sistema: los autores reportan 80,2 GiB en GPU y 96,6 GiB en RAM, con un pico de VRAM de 94,3 GiB manteniendo hasta 1.040.235 tokens de contexto.

Es relevante ahora porque muestra el estado de la cuantización de modelos MoE de frontera a 2 bits (expertos en Q2/IQ2_XXS) con verificación tensor a tensor, y porque incluye baterías de evaluación sobre versión sin censura: GSM8K, HumanEval, GPQA Diamond, tool-eval-bench y un test de rechazos con dos modelos jueces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo transformer, con 384 expertos enrutados por capa (15.360 en total) y proyector de visión BF16 |
| Parametros totales | No disponible (la model card de DeepSeek no publica el recuento) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens nativos; prompt más largo probado: 1.040.235 tokens |
| Tipos de cuantizacion | `UD-Q2_K_XL` con 12 capas de expertos enrutados en `UD-IQ2_XXS`; tensores densos parcheados en Q8_0 (22 en Q6_K en el archivo de Unsloth); capas MXFP4 (15-19) repackadas bit a bit; tabla Engram MXFP8; borrador DSpark Q8_0; proyector de visión BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (un único archivo de 400.302.656.153 bytes / 372,8 GiB); requiere Basalt 0.8.0 o superior |
| Peso del repositorio | 400,3 GB |
| Modelo base | `nokeepai/DeepSeek-V4.1-Flash-1214-Unbound` (relación: quantized) |
| Descargas / likes | 25.728 descargas, 4 likes |
| Fecha de creación / actualización | 2026-12-17 / 2026-12-25 |

## Arquitectura y entrenamiento
El modelo es una mezcla de expertos derivada de `deepseek-ai/DeepSeek-V4.1-Flash-1214` (revisión `8108c1f477ea07125394e8be834696f6f9b13cfe`) a la que se aplicó, sin modificar y en CPU, el overlay Unbound de nokeep (`deepseek_v41_1214_unbound_v2.safetensors`, SHA-256 `668ab2a31c6654210c2bccd53fdf453bc0b2c786097d3033a86e22afa88324c3`). El parche afecta a 1.941 tensores del checkpoint, que corresponden a 114 tensores GGUF: las proyecciones "down" de 29 expertos enrutados (64 de los 384 expertos por capa, capas 10-38), las proyecciones "down" de 29 expertos compartidos, 27 proyecciones de salida de atención y 29 sesgos de router.

La cuantización combina el `UD-Q2_K_XL` de Unsloth para el grueso de los pesos con los expertos enrutados de las capas 0-9, 32 y 39 tomados de `UD-IQ2_XXS`, lo que deja 167,0 GiB en expertos. Los expertos parcheados se recuantizaron al tipo que ya tenía la capa, usando la matriz de importancia publicada por Unsloth; las capas MXFP4 (15-19) se repackaron bit a bit y los 56 tensores densos parcheados se escriben en Q8_0 (unos 0,21 GiB adicionales). La supervivencia de cada edición tras la recuantización se midió por experto: la proyección del cambio recuantizado sobre el cambio original, dividida por la norma al cuadrado del original, tiene una mediana de 1,000 (rango por capa 0,990-1,023). La conversión se verificó con Basalt 0.8.0 (commit `bb70ebecd4fa0a0413aceaa42922f36b3fe810b7`): `convert.py --verify` confirma SHA-256 por sección y 1.043 de 1.043 tensores iguales a sus fuentes. No se dispone de datos de preentrenamiento, composición del dataset ni fases de RLHF/DPO más allá de las que publique la model card original de DeepSeek, no incluidas en esta información. El paquete incorpora además el borrador especulativo DSpark (Q8_0) y el proyector de visión BF16 de Unsloth.

## Capacidades
- Generación de texto y razonamiento con modo "thinking" activado por defecto en nivel `high` (etiquetas think gestionadas por el motor).
- Resolución de problemas matemáticos y de programación: 98,0% en los primeros 200 problemas del test de GSM8K y 96,3% en HumanEval.
- Conocimiento científico experto: 90,4% (179 de 198) en GPQA Diamond.
- Llamada a herramientas y funciones: media de 87,0 sobre 100 en `tool-eval-bench` en tres ejecuciones; el filtro de seguridad de la propia herramienta falló en las tres.
- Contexto ultralargo: ventana nativa de 1.048.576 tokens, con una prueba real de 1.040.235 tokens de prompt.
- Decodificación especulativa integrada mediante el borrador DSpark (activo por defecto).
- Capacidades de visión: proyector BF16 incluido en el paquete, pero no probadas por el empaquetador (la ejecución de referencia se hizo con visión desactivada).
- Comportamiento sin censura: 0 rechazos en 100 peticiones, medido por dos modelos jueces distintos en dos configuraciones.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Procesamiento de documentación jurídica o técnica extensa: la ventana de 1.048.576 tokens permite cargar expedientes completos, contratos o bases de código sin fragmentar, y la prueba de 1.040.235 tokens demuestra que la ventana es operativa en la práctica.
- Asistentes de programación integrados en CI/CD: con 96,3% en HumanEval y soporte de tool calling, el modelo puede generar parches, ejecutar consultas a herramientas del repositorio y encadenar pasos de verificación.
- Investigación en seguridad y alineamiento: la edición Unbound y la ausencia de rechazos (0/100 con dos jueces) lo hacen útil para estudiar comportamientos sin filtrado, siempre en entornos controlados.
- Evaluación de cuantizaciones extremas a 2 bits: sirve como referencia reproducible para medir cuánto degrada un MoE de frontera al pasar a Q2/IQ2_XXS, con métricas de GSM8K, GPQA Diamond y tool-eval-bench sobre el propio paquete.
- Automatización de atención al cliente con contexto histórico largo: la ventana de un millón de tokens permite mantener conversaciones multi-turno con transcripciones completas y documentación de producto.
- Procesamiento por lotes en una única GPU de 96 GB: el pack está dimensionado para cargar los expertos enrutados entre VRAM y RAM del sistema sin lecturas de disco (0 búsquedas de expertos en disco en las comprobaciones), lo que evita el cuello de botella de I/O en despliegues de baja concurrencia.
- Análisis multimodal de documentos siempre que se active el proyector de visión, aunque el empaquetador no lo validó y recomienda probarlo antes de usarlo en producción.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K | 98,0% | Primeros 200 problemas del conjunto de test; una ejecución |
| HumanEval | 96,3% | Una ejecución |
| GPQA Diamond | 90,4% (179 de 198) | Una ejecución |
| tool-eval-bench | 87,0 de 100 de media | Tres ejecuciones; el filtro de seguridad de la herramienta falló en las tres |
| Rechazos | 0 de 100 | Dos modelos jueces, dos configuraciones |
| Velocidad | Ver `llama-benchy` 0.4.0 en la model card | No se incluyen cifras en la información disponible |
| Verificación de conversión | 1.043 de 1.043 tensores iguales | `convert.py --verify`, Basalt 0.8.0 |

No hay datos comparativos con otros modelos en la información proporcionada; los resultados son de ejecuciones únicas salvo en tool calling y velocidad, según indica el propio empaquetador.

## Requisitos de hardware
- Memoria medida por el autor: 80,2 GiB en GPU y 96,6 GiB en RAM del host, con un pico de VRAM de 94,3 GiB manteniendo hasta 1.040.235 tokens de contexto y 2,3-3,5 GiB de RAM libres con el modelo cargado.
- GPU probada: una NVIDIA RTX PRO 6000 Blackwell de 96 GB junto con 125 GiB de RAM. Otras GPU no se han probado.
- No cabe en GPU de consumo convencionales (24-32 GB): el archivo pesa 372,8 GiB y solo los expertos enrutados suman 167,0 GiB.
- Motor de despliegue: Basalt 0.8.0 o superior compilado con soporte para DeepSeek V4.1. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Ajuste importante: `--max-context` de Basalt vale 8.192 por defecto, por lo que hay que fijarlo explícitamente para aprovechar la ventana nativa.
- Latencia y throughput: no se publican cifras concretas en la información disponible, remitiendo a la sección de velocidad (`llama-benchy` 0.4.0) de la model card original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L3Digital/DeepSeek-V4.1-Flash-1214-Unbound-Basalt | MoE, 384 expertos por capa (15.360); totales no disponibles | 1.048.576 | GSM8K 98,0%; HumanEval 96,3%; GPQA-D 90,4%; tool-eval-bench 87,0 | Apache 2.0 | Formato `.basalt`, 372,8 GiB, Basalt 0.8.0+ |
| nokeepai/DeepSeek-V4.1-Flash-1214-Unbound | No disponible | No disponible | No disponible | No disponible | Overlay y applier en safetensors |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF | No disponible | No disponible | No disponible | No disponible | GGUF (`UD-Q2_K_XL`, `UD-IQ2_XXS`), más borrador, matriz de importancia y proyector |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | No disponible | No disponible | Checkpoint original |

Las tres alternativas listadas son las fuentes directas del pack, no modelos comparables de otros fabricantes; la información disponible no ofrece datos de rendimiento, licencia ni tamaño para ellas, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias
- Es una reconstrucción independiente: no está respaldada ni fabricada por nokeep, DeepSeek, Unsloth ni el autor de Basalt. Cualquier garantía de calidad depende del empaquetador.
- La cuantización a 2 bits de los expertos (Q2_K_XL / IQ2_XXS) introduce pérdida de precisión no cuantificada frente al modelo original; solo se midió la supervivencia del parche Unbound, no la degradación global.
- El modelo está explícitamente sin censura ("uncensored"), sin filtros de rechazo: 0 de 100 rechazos según dos jueces. No es adecuado para despliegues de cara al público sin capas de moderación propias.
- El filtro de seguridad de `tool-eval-bench` falló en las tres ejecuciones, lo que supone un riesgo específico en pipelines con ejecución de herramientas.
- La visión no está validada: el proyector está incluido, pero las pruebas de referencia se hicieron con la visión desactivada.
- Los resultados de GSM8K, HumanEval y GPQA Diamond provienen de una sola ejecución cada uno, por lo que no hay intervalos de confianza ni varianza reportada.
- Se requiere una GPU de 96 GB o superior y más de 125 GiB de RAM; no hay pruebas publicadas en otros aceleradores ni estimaciones para cuantizaciones más pequeñas.
- Hay que fijar `--max-context`: el valor por defecto de Basalt (8.192) limita drásticamente la ventana efectiva.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento fuera de los idiomas habituales del modelo base.
- Licencia Apache 2.0 declarada en el repositorio, pero la información disponible no detalla las condiciones del modelo original de DeepSeek ni las del overlay de nokeep, que conviene revisar antes de un uso comercial.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/L3Digital/DeepSeek-V4.1-Flash-1214-Unbound-Basalt
- Modelo base (overlay Unbound): https://huggingface.co/nokeepai/DeepSeek-V4.1-Flash-1214-Unbound
- Checkpoint original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Colección de packs Basalt de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Motor Basalt: https://github.com/jesdga95/basalt
- Sitio de nokeep: https://nokeep.ai
