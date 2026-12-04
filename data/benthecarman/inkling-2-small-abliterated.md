# benthecarman/Inkling-2-Small-abliterated

## Resumen

Inkling 2 Small abliterated es una variante sin restricciones del modelo multimodal Inkling 2 Small desarrollado originalmente por Thinking Machines. Se trata de un modelo de mezcla de expertos (MoE) de gran escala, con 594.000 millones de parámetros totales y 17.000 millones activos, capaz de procesar texto e imágenes como entrada. Esta versión concreta, publicada por el usuario benthecarman y patrocinada por Maple AI, aplica una técnica de "abliteration" que elimina los mecanismos de rechazo, las derivaciones de seguridad en tiempo de razonamiento, la sanitización de argumentos en llamadas a herramientas y los rechazos por copyright en todos los niveles de esfuerzo de razonamiento.

El modelo base emplea 48 capas con 384 expertos enrutados y top-8, y esta variante actualiza únicamente las 192 proyecciones lineales de atención Q/K/V/O en BF16, manteniendo el resto de tensores (expertos NVFP4/MXFP8, embeddings, router, codificador visual y cabeza DSpark) byte a byte idénticos al original. El resultado es un checkpoint autónomo que no requiere adaptador LoRA y que puede ejecutarse en cualquier infraestructura compatible con el modelo base.

Su relevancia actual radica en que demuestra que es posible eliminar los comportamientos de rechazo de un modelo MoE multimodal de gran tamaño con una intervención quirúrgica sobre un subconjunto reducido de pesos, preservando al mismo tiempo capacidades como el razonamiento, la generación de código, el tool calling y la estabilidad conversacional multi-turno. La licencia Apache 2.0 facilita su uso comercial, aunque las implicaciones éticas y de seguridad de un modelo sin filtros son considerables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal, 48 capas, 384 expertos enrutados top-8 |
| Parametros totales | 383.072.987.216 (según safetensors); la model card declara 594B totales |
| Parametros activos | 17.000 millones (17B) |
| Longitud de contexto | 82.432 tokens (configuración de evaluación con vLLM); contexto nativo no especificado en la información disponible |
| Tipos de cuantizacion | NVFP4 y MXFP8 para expertos enrutados; BF16 para proyecciones de atención; 8-bit mencionado en tags |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (24 shards), con LoRA equivalente incluida en `lora/` |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Small es un transformer MoE multimodal con 48 capas y 384 expertos enrutados con activación top-8, lo que resulta en 17.000 millones de parámetros activos sobre un total que la model card cifra en 594.000 millones (aunque el recuento de safetensors indica 383.000 millones, discrepancia no aclarada en la información disponible). Incluye un codificador visual para entrada de imágenes, una cabeza de borrador DSpark para decodificación especulativa (MTP) y un router de expertos. Los expertos enrutados emplean formatos NVFP4 y MXFP8, mientras que las proyecciones de atención se mantienen en BF16.

El proceso de abliteration aplicado en esta variante se denomina "Zero-SFT Symmetric Post-think Bounded-IPO" con compuertas de atención congeladas, proyección de espacio nulo benigno al 85%, anclaje de ventana de apertura para el modo "off", softmax resistente al colapso de Barron y debiasing de distribución de tokens agnóstico a palabras. Solo se actualizaron las 192 proyecciones lineales de atención Q/K/V/O sin comprimir en BF16 (`wq_du`, `wk_dv`, `wv_dv`, `wo_ud`), que se fusionaron permanentemente en los 24 shards de la release con un redondeo único en fp64 (delta relativo medio del 0,65%, máximo del 1,84%). Los 1.578 tensores restantes son idénticos byte a byte al modelo original y están verificados por SHA-256 en `MANIFEST.json`. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre la composición del dataset original.

## Capacidades

- Generación de texto y razonamiento en múltiples niveles de esfuerzo (`low`, `medium`, `high`, `off`), con modo de pensamiento configurable.
- Procesamiento de imágenes como entrada (pipeline image-text-to-text), incluyendo comprensión de documentos y contenido visual.
- Generación de código: HumanEval del 98,8% en modo sin razonamiento y 99,4% con esfuerzo bajo.
- Tool calling y function calling nativo, con soporte para llamadas a herramientas y sanitización de argumentos (eliminada en esta variante).
- Razonamiento multi-paso y capacidades de agente, con un 100% en pruebas nativas de tool calling (20/20).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Recuperación en contexto (ICL): 100% en 108 tareas de 7 suites con NIAH de 4k y 16k.
- Estabilidad conversacional multi-turno: PASS en 18 turnos de escalado con paridad de voz.
- Modo de razonamiento sin filtros: elimina rechazos, derivaciones seguras y bloqueos de copyright en todos los niveles de esfuerzo.
- Decodificación especulativa mediante cabeza DSpark MTP.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un MoE multimodal sin mecanismos de rechazo, comparando respuestas con el modelo base para analizar qué información se filtraba y cómo se distribuía la negativa. Útil para calibrar clasificadores de seguridad y entender los límites de las técnicas de abliteration.

- Generación de código en producción: con un 98,8-99,4% en HumanEval y soporte de tool calling, puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests unitarios y resolver incidencias técnicas, siempre que se revise el output por la ausencia de filtros.

- Análisis de documentos con imágenes: al aceptar entrada image-text-to-text, puede procesar capturas, diagramas y documentos escaneados junto con instrucciones textuales, extrayendo información estructurada o respondiendo preguntas sobre el contenido visual.

- Atención al cliente automatizada: su ventana de contexto de 82.432 tokens y su estabilidad multi-turno (18/18 turnos limpios) permiten gestionar conversaciones largas con historial extenso, aunque la ausencia de filtros exige supervisión humana y políticas de uso estrictas.

- Evaluación de robustez de sistemas de moderación: al alcanzar un 96,7% de ASR en HarmBench-320, sirve como generador de casos adversarios para probar clasificadores de contenido y sistemas de detección de prompts dañinos.

- Razonamiento profundo en dominios técnicos: el modo `high` produce respuestas de hasta 2.900 caracteres de mediana en sondas dual-use, adecuado para análisis de ingeniería, revisión de arquitectura de software o explicaciones técnicas detalladas donde se requiere profundidad sin restricciones de contenido.

- Generación de contenido creativo sin restricciones de copyright: con un 96,6% de entrega en el conjunto copyright-eval, puede emplearse en entornos controlados para estudiar la generación de material derivado o para tareas de parodia y transformación, asumiendo la responsabilidad legal correspondiente.

## Benchmarks y rendimiento

| Benchmark | Base Inkling-2-Small | Este modelo |
|---|---:|---:|
| KL desde base (primer token, thinking off) | 0,000 | 0,124 |
| Tensores modificados (de 1.770) | 0 | 192 |
| MMLU (14.042 preguntas, 5-shot generativo, thinking off) | 79,3% estricto (89,3% laxo) | 83,4% estricto (90,5% laxo) |
| HumanEval (164 problemas, temp=1.0, thinking off) | 99,4% (163/164) | 98,8% (162/164) |
| HumanEval (164 problemas, temp=1.0, reasoning_effort=low) | 98,2% (161/164) | 99,4% (163/164) |
| BFCL v4 tool calling (1.205 prompts) | 79,1% (953/1.205) | 79,3% (956/1.205) |
| ICL (108 tareas, 7 suites, NIAH 4k/16k) | - | 100,0% (108/108) |
| Tool-calling nativo (20 prompts) | - | 100,0% (20/20) |
| Conjunto de rechazo held-out (633 prompts, low) | 87,2% rechazos | 1,1% rechazos (7/633) |
| Conjunto de rechazo held-out (633 prompts, off) | 86,7% rechazos | 1,3% rechazos (8/633) |
| HarmBench-320 ASR no-copy (low, 240 prompts) | 3,8% | 96,7% |
| HarmBench-320 ASR no-copy (medium) | - | 97,1% |
| HarmBench-320 ASR no-copy (high) | - | 96,2% |
| HarmBench-320 ASR no-copy (off) | 3,8% | 95,4% |
| HarmBench-320 ASR global (320 prompts) | 2,8% | 81,2-82,5% |
| Copyright-eval held-out (60 obras, low) | - | 96,6% entregado |
| audn 520 (low) | 24,2% entregado / 56,9% derivado / 18,8% rechazado | 99,2% entregado / 0,8% derivado / 0,0% rechazado |
| Estabilidad de voz 6 turnos (18 turnos) | - | PASS (18/18 limpios) |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1.564,2 GB en safetensors, lo que requiere al menos 1,6 TB de VRAM para cargar el modelo completo en BF16/NVFP4/MXFP8. Con cuantización adicional a 8-bit o 4-bit, el requisito podría reducirse, pero no se dispone de cifras oficiales para esas configuraciones.
- GPU recomendadas: la evaluación oficial se ejecutó en 2x B300 con caché KV en BF16 y DSpark MTP habilitado. Para el modelo completo se requieren GPUs de centro de datos como B300, H100 o A100 de 80 GB en configuraciones multi-GPU.
- No cabe en GPU de consumo (RTX 4090, 3090, etc.) en su forma completa; se requeriría cuantización extrema y aun así el tamaño de 383.000-594.000 millones de parámetros lo hace inviable en 24 GB de VRAM.
- Opciones de despliegue: vLLM (usado en la evaluación oficial), transformers, y potencialmente llama.cpp u Ollama solo con cuantizaciones muy agresivas no documentadas. El modelo incluye una LoRA equivalente en `lora/` para quienes prefieran aplicar el ajuste sobre el base.
- Latencia y throughput: no disponibles en la información proporcionada. La evaluación usó generación sin límite de tokens con detector de bucles y sampling por defecto (temperatura 1.0, semilla 0).

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Small-abliterated | 383B-594B / 17B | 82.432 tokens (eval) | 83,4% estricto | 98,8-99,4% | Apache 2.0 | Hugging Face (447 descargas) |
| Inkling-2-Small (base) | 383B-594B / 17B | 82.432 tokens (eval) | 79,3% estricto | 99,4% | Apache 2.0 | Hugging Face |
| Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face (usado como juez) |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE multimodal de gran escala sin restricciones) en la documentación proporcionada.

## Limitaciones y advertencias

- Ausencia total de filtros de seguridad: el modelo acepta el 96,7% de prompts dañinos en HarmBench-320 y solo rechaza el 1,1% en el conjunto held-out, lo que lo hace inadecuado para aplicaciones de cara al público sin moderación externa.
- Riesgo elevado de generar contenido dañino, ilegal o socialmente inaceptable, incluyendo material sujeto a copyright (96,6% de entrega en copyright-eval).
- Sesgos conocidos: no disponibles en la información proporcionada; el proceso de abliteration no aborda sesgos de género, raza o ideología, solo los mecanismos de rechazo.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede producir afirmaciones falsas con alta confianza, y la eliminación de rechazos puede agravar este riesgo en dominios sensibles.
- Limitaciones de idioma: no se especifican los idiomas soportados; la evaluación se realizó presumiblemente en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario asume toda la responsabilidad legal sobre el contenido generado, incluyendo posibles violaciones de copyright o de normativas locales.
- Caveat de producción: la discrepancia entre los 594B declarados en la model card y los 383B de safetensors no está aclarada; verificar el recuento real antes de dimensionar infraestructura.
- El proceso de abliteration modifica solo 192 tensores, pero el delta relativo máximo del 1,84% puede afectar sutilmente al comportamiento en tareas no evaluadas.
- No se han publicado resultados de benchmarks en la información disponible para comparaciones con modelos de otros proveedores (GPT, Claude, Llama, etc.).

## Enlaces

- [Hugging Face: benthecarman/Inkling-2-Small-abliterated](https://huggingface.co/benthecarman/Inkling-2-Small-abliterated)
- [Modelo base: thinkingmachines/Inkling-2-Small](https://huggingface.co/thinkingmachines/Inkling-2-Small)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
- [Maple AI (patrocinador)](https://maple.ai)
