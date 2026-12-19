# ArchiveStudio/Muse-Glimmer-1.5-30B-assistant

## Resumen

Muse-Glimmer-1.5-30B-assistant es el repositorio publicado por ArchiveStudio que contiene el drafter DFlash-2 en BF16 para decodificación especulativa del modelo Muse-Glimmer-1.5-30B, desarrollado por Meta Superintelligence Labs. No es un modelo generativo independiente: es un componente auxiliar (aproximadamente 2,8 mil millones de parámetros, 5 capas, cuantización W4A16) que acelera la inferencia del modelo base de 30B sin alterar su salida. El repositorio se publicó el 19 de diciembre de 2026 bajo licencia Apache 2.0 y cuenta con 0 descargas y 0 likes en el momento de la consulta.

El modelo base, Muse-Glimmer-1.5-30B, es un transformer causal denso de unos 29,6B parámetros con un codificador de percepción ViT-G/14 de unos 1,8B parámetros, contexto superior a 1M de tokens y soporte nativo de entradas de texto, imagen y vídeo. Está orientado a flujos agénticos y de programación, con énfasis en despliegue local eficiente mediante destilación con conciencia de cuantización (QAD) y decodificación especulativa.

La relevancia de este repositorio concreto es que permite reducir la latencia de generación del modelo base en hardware de consumo, emparejando el drafter con los esquemas cuantizados NVFP4 e INT4 que Meta publica junto al modelo principal.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter DFlash-2 para decodificación especulativa (5 capas, QAT W4A16) sobre el modelo base Muse-Glimmer-1.5-30B (transformer causal denso con codificador de percepción) |
| Parametros totales | 2.772.159.744 (aproximadamente 2,8B) en el drafter; aproximadamente 29,6B en el modelo base |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | 1M+ tokens en el modelo base; no disponible para el drafter |
| Tipos de cuantizacion | Drafter: W4A16 NVFP4 (bloques 1x16) o W4A16 INT4 (grupo 256) en atención, MLP y proyección de características; sin cuantización de activaciones ni de caché KV. Modelo base: NVFP4 e INT4 (INT4w/INT8a) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio contiene únicamente el drafter DFlash-2, un modelo auxiliar de 5 capas y aproximadamente 2,8B parámetros entrenado con QAT en precisión W4A16. Se emplea en decodificación especulativa: el drafter propone varios tokens candidatos que el modelo base de 30B verifica en paralelo, reduciendo el número de pasos de generación secuencial. En la configuración NVFP4 el drafter usa bloques 1x16 en atención, MLP y proyección de características; en la configuración INT4 usa grupo 256. En ambos casos no se cuantizan activaciones ni caché KV.

El modelo base es un transformer causal denso con 52 capas, dimensión oculta 6656, patrón de atención [Local, Local, Local, Global] repetido, ventana deslizante de 2048, atención con compuertas, 32 cabezas de consulta y 2 de clave-valor (GQA 16:1), dimensión de cabeza 128, FFN SwiGLU con dimensión intermedia 19.968 y RoPE con theta 500.000 solo en capas locales. El codificador de percepción es un ViT-G/14 de 50 capas, anchura 1536 y patch 14. El vocabulario es de 202.048 tokens (200.000 BPE más 2.048 especiales), con hasta 4.096 tokens visuales por imagen y corte de conocimiento el 28 de febrero de 2026. Los datos de entrenamiento son contenido multimodal de fuentes públicas, de terceros y de productos de Meta. No se detalla en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Aceleración de inferencia del modelo base mediante decodificación especulativa con el drafter DFlash-2.
- El modelo base genera texto y razona sobre tareas complejas de programación y flujos agénticos de varios pasos.
- Soporte de tool calling y function calling en el modelo base, con secuencias de llamadas más concisas según la model card.
- Capacidades multimodales de entrada: texto, imagen y vídeo; salida solo de texto.
- Manejo de contexto largo superior a 1M de tokens, reforzado con entrenamiento en contexto extendido.
- Modo de razonamiento más eficiente, con trazas de razonamiento más cortas en el modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Aceleración de servidores de inferencia locales: integrar el drafter junto al modelo base en un motor compatible con decodificación especulativa para reducir la latencia por token en estaciones de trabajo con GPU de consumo.
- Asistentes de programación en el IDE: el modelo base completa tareas de código de varios pasos y el drafter mantiene la interactividad en máquinas locales con cuantización INT4 o NVFP4.
- Agentes autónomos de larga duración: el contexto de más de 1M de tokens permite mantener el estado de tareas de programación o investigación prolongadas sin truncar el historial.
- Atención al cliente multimodal: el modelo base acepta imágenes y vídeo además de texto, útil para diagnosticar incidencias con capturas o grabaciones.
- Procesamiento de documentos extensos: resúmenes y preguntas sobre contratos, informes o bases de código completas aprovechando la ventana de contexto extendida.
- Despliegue en hardware sin aceleración NVFP4: usar la variante INT4 del drafter y del modelo base en GPUs pre-Blackwell, AMD, Intel o CPU con operaciones INT8 nativas.
- Evaluación de pipelines de decodificación especulativa: el repositorio sirve como referencia para medir la tasa de aceptación del drafter y el speedup efectivo frente a la generación autoregresiva estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que la cuantización NVFP4 presenta una pérdida media de precisión del 1,3 % frente al 2,0 % de INT4, sin cifras de benchmarks por tarea.

## Requisitos de hardware

- VRAM del drafter: aproximadamente 2,8B parámetros en W4A16 ocupan del orden de 1,5-2 GB de pesos; el repositorio completo pesa 5,5 GB en safetensors BF16.
- VRAM del modelo base cuantizado: unos 29,6B parámetros en INT4 o NVFP4 requieren del orden de 15-18 GB de pesos, más caché KV y activaciones; no se dispone de cifras oficiales exactas.
- GPU recomendadas: NVIDIA Blackwell para NVFP4 nativo; GPUs NVIDIA pre-Blackwell, AMD, Intel y Apple M5+ con aceleradores neuronales para la variante INT4.
- Cabe en GPU de consumo: sí, el modelo base cuantizado y el drafter son compatibles con GPUs de 24 GB o superiores en configuraciones INT4/NVFP4; no hay datos oficiales de requisitos mínimos.
- Opciones de despliegue: motor muse-inference de Meta (PyTorch, ExecuTorch y Helion) con servidor HTTP local, soporte de tool calling y multi-sesión; también formatos GGUF (Q4_1/Q8_0 en el codificador de percepción) para runtimes compatibles. No se confirma soporte nativo en vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles; la model card afirma aceleración en hardware de consumo compatible, sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant (drafter DFlash-2) | ~2,8B (drafter) | No disponible | Texto (auxiliar) | Apache 2.0 | Hugging Face, 0 descargas |
| Muse-Glimmer-1.5-30B (modelo base) | ~29,6B | 1M+ | Texto, imagen, vídeo | Apache 2.0 | Hugging Face, colección oficial |
| Otros drafters de decodificación especulativa | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparado con otros drafters o modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo autónomo: requiere el modelo base Muse-Glimmer-1.5-30B para funcionar; usarlo solo no produce generación de texto.
- El soporte nativo en motores de inferencia upstream es temporalmente inexistente según la propia model card; hay que seguir la guía de inicio del modelo base.
- La cuantización introduce pérdida de precisión: 1,3 % media en NVFP4 y 2,0 % en INT4 según el autor.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; el modelo base se entrenó con datos de productos de Meta y de terceros, con los sesgos habituales de ese origen.
- Idiomas soportados no especificados; no se puede garantizar calidad multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado; es un artefacto recién publicado y sin validación comunitaria.
- La fecha de corte de conocimiento del modelo base es el 28 de febrero de 2026; no conoce eventos posteriores.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ArchiveStudio/Muse-Glimmer-1.5-30B-assistant
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guía de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Paper de cuantización de caché KV NVFP4: https://arxiv.org/abs/2609.19969
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Blog de NVIDIA sobre QAD: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
