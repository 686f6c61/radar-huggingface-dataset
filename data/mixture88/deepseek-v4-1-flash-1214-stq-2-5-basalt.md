# mixture88/DeepSeek-V4.1-Flash-1214-STQ-2.5-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-STQ-2.5-Basalt es una conversión comunitaria cuantizada del checkpoint DeepSeek-V4.1-Flash-1214, publicada por el usuario mixture88 en Hugging Face. No es un modelo entrenado desde cero, sino una reempaquetadura del modelo original de DeepSeek en el formato Basalt v2 con cuantización STQ 2.5 (PAIR1, 2,5 bits por peso en las matrices enrutadas), pensada para reducir el espacio en disco y facilitar el despliegue en entornos con VRAM y almacenamiento limitados.

El modelo conserva la arquitectura completa del original: un transformer con mezcla de expertos (MoE) de 15.360 expertos enrutados, proyector de visión 1214, drafter DSpark para decodificación especulativa y tablas Engram en MXFP8. El repositorio ocupa 391,8 GB (364,89 GiB) repartidos en 139 piezas que deben ensamblarse en un único archivo `.basalt` antes de la carga. La licencia MIT del modelo base se mantiene.

Su relevancia radica en que permite ejecutar un modelo multimodal de gran escala (image-text-to-text) en hardware de consumo o estaciones de trabajo con múltiples GPU, aunque con las limitaciones propias de una cuantización agresiva a 2,5 bits y de un formato propietario (Basalt) que requiere un runtime específico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con proyector de visión 1214, drafter DSpark y tablas Engram MXFP8 |
| Parámetros totales | No disponible (el repo pesa 391.799.507.984 bytes; el modelo base es DeepSeek-V4.1-Flash-1214) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (la validación usó 4.096 tokens, pero no es el máximo del modelo) |
| Tipos de cuantización | STQ 2.5 (PAIR1 n40, 2,5 bits por peso en matrices enrutadas), Q8_0 en proyecciones, BF16 en router, MXFP8 en Engram |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Basalt v2 (archivo único `.basalt` ensamblado desde 139 piezas), layout por experto v8 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de DeepSeek. La conversión mantiene la profundidad estándar del decoder de DeepSeek, sin adaptador Loop. Incluye 15.360 expertos enrutados, router en BF16, proyecciones en Q8_0, tensores auxiliares en mayor precisión, proyector de visión 1214 embebido, secciones DSpark para decodificación especulativa y tablas Engram en MXFP8 (768.022.850 filas de 264 bytes). Los bancos enrutados ocupan 170.553.507.840 bytes y Engram 202.758.032.400 bytes.

La cuantización STQ 2.5 se aplicó directamente desde los shards originales del checkpoint fijado. Se recogieron estadísticas de activación por experto en los 40 bloques sobre 65.536 tokens de código fuente público, documentación multilingüe de Rust y problemas matemáticos. El router seleccionó 15.332 de los 15.360 expertos al menos una vez; para los 28 restantes se usaron momentos de entrada por capa para gate y up, y un prior isotrópico para down. La codificación emplea transformadas de Hadamard firmadas de 128 elementos, bloques de segundo momento de 128 elementos, feedback de error LDLQ de 16 filas y un trellis de pares conjuntos de 5 bits. Estas técnicas son específicas de esta conversión y no forman parte del entrenamiento original del modelo.

## Capacidades

- Generación de texto y razonamiento conversacional (verificado con cinco pruebas greedy de chat en una RTX PRO 6000 Blackwell Server Edition).
- Capacidad multimodal image-text-to-text gracias al proyector de visión 1214 embebido (aunque no se han validado pruebas de comprensión de imágenes en la documentación disponible).
- Generación de código: las pruebas de validación incluyeron predicciones de salida en Python y JavaScript.
- Razonamiento matemático: el conjunto de calibración incluyó problemas matemáticos.
- Decodificación especulativa mediante el drafter DSpark (deshabilitada en las pruebas de validación).
- Soporte multilingüe: no disponible (los idiomas no están declarados en la model card).
- Tool calling y agentes: no disponible (no se documenta en la información proporcionada).

## Casos de uso

- Asistencia de programación en local: el modelo puede generar y completar código en Python y JavaScript, integrándose en editores o pipelines de CI/CD siempre que se disponga del runtime Basalt y de al menos dos GPU con suficiente VRAM y memoria de host.
- Despliegue de un LLM multimodal de gran escala en estaciones de trabajo: gracias a la cuantización a 2,5 bits en los expertos enrutados, el modelo cabe en configuraciones multi-GPU de consumo o profesional (por ejemplo, dos RTX PRO 6000 o GPUs con 48 GB cada una), algo inviable con el checkpoint original en BF16.
- Investigación sobre cuantización extrema: el formato STQ 2.5 y el layout Basalt v2 sirven como caso de estudio para evaluar la degradación de calidad a 2,5 bits por peso en modelos MoE de gran tamaño.
- Experimentación con decodificación especulativa: el drafter DSpark incluido permite probar técnicas de aceleración de inferencia en entornos de investigación.
- Servicio de chat con contexto moderado: la validación con 4.096 tokens y KV en FP8 demuestra que el modelo puede atender conversaciones multi-turno en un servidor con almacenamiento rápido (NVMe) y dos adaptadores de almacenamiento que sirven los bancos de expertos en streaming.
- Evaluación de formatos de pesos alternativos: útil para equipos que comparan Basalt frente a GGUF, safetensors o formatos propietarios en términos de espacio, velocidad de carga y fidelidad numérica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica de validación es la similitud coseno media en la capa 0: 0,99146 para la salida enrutada y 0,99891 para el FFN completo (incluyendo el experto compartido), medida sobre 64 posiciones retenidas de cuatro documentos con 384 rutas a través de 183 expertos distintos. Estas cifras cubren una sola capa y no establecen equivalencia de extremo a extremo ni rendimiento en benchmarks de código.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El modelo completo ocupa 364,89 GiB en disco; con cuantización STQ 2.5 en los expertos enrutados y Engram en MXFP8, se requiere una configuración multi-GPU con al menos dos aceleradores de gran capacidad (la validación usó dos GPU con `--gpu-mode peer`).
- GPU recomendadas: RTX PRO 6000 Blackwell Server Edition (validada), A100/H100 (compatibles con el runtime Basalt, aunque no validadas en la documentación), RTX 4090 (no validada; la model card indica explícitamente que no se midió velocidad en RTX 4090).
- Cabe en consumer GPU: no de forma individual; requiere al menos dos GPU y memoria de host para el streaming de expertos.
- Opciones de despliegue: runtime Basalt (build con soporte DeepSeek STQ v8), comando `bin/basalt serve DeepSeek-V4.1-Flash-1214-STQ-2.5-Basalt.basalt --gpu 0,1 --gpu-mode peer`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: al menos 392 GB libres en un sistema de archivos con soporte de archivos grandes y enlaces duros; el ensamblado local requiere espacio adicional para el archivo de salida.
- Latencia y throughput: no disponibles. La validación usó KV en FP8, contexto de 4.096 tokens y decodificación especulativa deshabilitada, pero no se publicaron cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-STQ-2.5-Basalt (este) | No disponible (repo 364,89 GiB) | No disponible | MIT | Basalt v2, STQ 2.5 | Hugging Face, runtime Basalt |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (original) | No disponible | No disponible | MIT | Safetensors (shards) | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de la misma categoría (modelos MoE multimodales de gran escala cuantizados a 2,5 bits). La única comparación directa posible es con el checkpoint original de DeepSeek-V4.1-Flash-1214, del que este modelo es una conversión cuantizada.

## Limitaciones y advertencias

- La cuantización a 2,5 bits por peso en las matrices enrutadas introduce pérdida de precisión; la similitud coseno de 0,99146 en la capa 0 no garantiza equivalencia de extremo a extremo con el modelo original.
- La validación cubre solo generación de texto básica con cinco pruebas greedy; no se han medido precisión en contexto largo, comprensión de imágenes, rendimiento de DSpark ni velocidad en RTX 4090.
- El formato Basalt v2 es propietario y requiere un runtime específico (Basalt con soporte DeepSeek STQ v8); no es compatible con ecosistemas estándar como vLLM, llama.cpp u Ollama.
- El ensamblado del modelo requiere 392 GB de espacio libre, Python 3.10+ y un sistema de archivos con soporte de archivos grandes y enlaces duros; las piezas individuales no se pueden cargar por separado.
- Los idiomas soportados no están declarados, por lo que no se puede garantizar cobertura multilingüe.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explícito.
- Riesgo de alucinación: no evaluado en la documentación disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- La licencia MIT del modelo base se mantiene, pero el uso comercial está condicionado por la disponibilidad y estabilidad del runtime Basalt, que es un proyecto comunitario.
- El repositorio tiene 0 descargas y 3 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-STQ-2.5-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checkpoint fijado del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Documentación de Basalt-Ada para DeepSeek STQ: https://github.com/KurrynDev13/Basalt-Ada/blob/b9ea827aa27ef32e034833e67e9360d228631195/docs/models/deepseek41.md#community-stq-packs
- Repositorio Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada/tree/b9ea827aa27ef32e034833e67e9360d228631195
- Repositorio Sushi: https://github.com/beamivalice/sushi/tree/d5e876edcb1538a347041b1b7cc28a0e6e8f0af6
- Referencia pública PAIR1: https://github.com/sanasol/home-llm/tree/018d6389f17e90cdf0ec752fefae5a4a472588c4/recipes/deepseek-orca
