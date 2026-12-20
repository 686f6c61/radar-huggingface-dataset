# FlopSterStudios/RadiSalt-MMAScout

## Resumen

RadiSalt-MMAScout es una cuantización local del modelo Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token. La publica FlopSterStudios bajo licencia Apache 2.0 y se distribuye en el formato de contenedor propietario RAD2 (magia RAD1, versión de formato 2) del runtime Radiance, no en safetensors ni GGUF estándar. El paquete incluye además el draft DFlash2 necesario para decodificación especulativa.

La relevancia de esta conversión es doble: por un lado, comprime el modelo base a un único fichero de 39,58 GiB (42.503.307.264 bytes) gracias a una receta agresiva de cuantización con expertos en 4 bits y pesos densos en INT8; por otro, está orientada explícitamente a hardware AMD Strix Halo (arquitectura `gfx1151`) mediante el motor HIP RadiSalt-MMAScout. Es, por tanto, un artefacto de nicho para ejecución local en APU de AMD, no un modelo entrenado desde cero ni un checkpoint listo para vLLM o llama.cpp.

El repositorio tiene 80,3 GB de tamaño total, 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 20 de diciembre de 2026. No hay información de pipeline ni de idiomas declarada en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE derivado de Qwen4-35B-A3B (architecture id en cabecera: `qwen4exp`); incluye draft DFlash2 para decodificación especulativa |
| Parametros totales | 35B (según el modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según el modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados: `w4nl` (4 bits), group size 64, FWHT128; pesos densos, GDN y expertos compartidos: INT8, group size 128, FWHT128; embeddings N-gram: FP8; draft DFlash2: 2 bits; KV cache: `k8v4` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RAD2 (contenedor Radiance, magia `RAD1`, versión 2), fichero único `.rad` |

## Arquitectura y entrenamiento

El modelo es una conversión, no un entrenamiento nuevo: se parte de Qwen/Qwen4-35B-A3B en BF16 y se aplica una receta de cuantización local con la herramienta `rad-convert` (registro en cabecera: `rad-convert Dec 19 2026 from D:\LocalLLM\models\qwen4-35b-a3b\bf16-hf`). La arquitectura subyacente es la del modelo base Qwen4-35B-A3B, una mezcla de expertos con 35B parámetros totales y 3B activos; el identificador de arquitectura grabado en el contenedor es `qwen4exp`.

La receta de cuantización es mixta y por capas: los expertos enrutados se guardan en 4 bits (`w4nl`) con grupo de 64 y transformada FWHT128; los pesos densos, las capas GDN y los expertos compartidos usan INT8 con grupo de 128 y FWHT128; los embeddings N-gram se almacenan en FP8; y el draft DFlash2 se cuantiza a 2 bits. La caché KV usa el esquema `k8v4` (claves en 8 bits, valores en 4 bits). La transformada FWHT (Walsh-Hadamard) aplicada antes de cuantizar es una técnica habitual para reducir valores atípicos y mejorar la fidelidad de la cuantización de baja precisión. El paquete incorpora el draft DFlash2, lo que habilita decodificación especulativa para reducir la latencia de generación sobre el modelo principal.

No se proporcionan datos sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO; esa información correspondería a la ficha de Qwen/Qwen4-35B-A3B, no a esta conversión.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades específicas en la model card).
- Decodificación especulativa mediante el draft DFlash2 incluido en el paquete.
- Ejecución local en hardware AMD Strix Halo (`gfx1151`) a través del motor HIP RadiSalt-MMAScout.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Ejecución local en equipos con AMD Strix Halo: el paquete está diseñado para correr en APU `gfx1151` con el motor HIP RadiSalt-MMAScout, de modo que un usuario con ese hardware puede desplegar un MoE de 35B en un fichero de 39,58 GiB sin depender de CUDA ni de GPUs dedicadas.
- Inferencia con latencia reducida mediante decodificación especulativa: al incluir el draft DFlash2 a 2 bits, el modelo puede generar tokens candidatos y verificarlos contra el modelo principal, lo que resulta útil en aplicaciones interactivas donde la latencia por token es crítica.
- Prototipado de pipelines de IA generativa en local: investigadores que quieran evaluar el comportamiento de Qwen4-35B-A3B sin acceso a infraestructura cloud pueden usar esta conversión como checkpoint ligero.
- Pruebas de cuantización y evaluación de calidad: el artefacto sirve para medir el impacto de la receta `w4nl`/INT8/FP8/FWHT128 frente al BF16 original en tareas de razonamiento y generación.
- Integración en entornos con restricciones de memoria: con 39,58 GiB de pesos y KV cache `k8v4`, el modelo cabe en configuraciones de memoria unificada de APUs de gama alta, algo inviable con el BF16 original.
- Experimentación con formatos de contenedor: desarrolladores del ecosistema Radiance pueden usar este repositorio como referencia de un contenedor RAD2 con draft especulativo y cabecera `qwen4exp`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el fichero de pesos ocupa 39,58 GiB (42.503.307.264 bytes); hay que sumar la caché KV `k8v4` y el overhead del runtime, por lo que se requiere memoria unificada o VRAM por encima de 40 GiB en la práctica.
- GPU recomendadas: AMD Strix Halo (`gfx1151`) es el objetivo declarado por el autor; no se mencionan otras GPU compatibles.
- Cabe en consumer GPU: no hay información que confirme compatibilidad con GPUs de consumo NVIDIA (RTX 4090, etc.); el formato RAD2 y el motor HIP son específicos del ecosistema Radiance.
- Opciones de despliegue: motor HIP RadiSalt-MMAScout (Radiance); no se declara soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RadiSalt-MMAScout (esta ficha) | 35B totales / 3B activos | no disponible | RAD2 (`.rad`, 39,58 GiB) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face (modelo base oficial) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa posible con la información disponible es frente al modelo base Qwen/Qwen4-35B-A3B: esta conversión reduce el espacio en disco a 39,58 GiB mediante cuantización mixta y añade el draft DFlash2, a cambio de perder compatibilidad con runtimes estándar y de quedar restringida al motor Radiance sobre AMD Strix Halo.

## Limitaciones y advertencias

- Formato propietario: los pesos están en contenedor RAD2 (`.rad`), no en safetensors ni GGUF; no se pueden cargar directamente en vLLM, llama.cpp, Ollama o TGI.
- Dependencia de hardware y runtime: el autor indica como objetivo AMD Strix Halo (`gfx1151`) con el motor HIP RadiSalt-MMAScout; no hay evidencia de funcionamiento en otras plataformas.
- Cuantización agresiva: los expertos enrutados están en 4 bits (`w4nl`) y el draft en 2 bits, lo que puede degradar la calidad respecto al BF16 original; no se publican evaluaciones que cuantifiquen esa pérdida.
- Sin benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni similares para esta conversión.
- Idiomas y contexto no declarados: la ficha de Hugging Face no especifica idiomas soportados ni longitud de contexto.
- Sesgos y alucinación: no se documentan sesgos conocidos ni tasas de alucinación; al heredar el comportamiento del modelo base, aplican los riesgos habituales de un LLM de este tipo.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del draft DFlash2, ambos declarados Apache 2.0 en la model card.
- Madurez del artefacto: 0 descargas y 0 likes, creado y actualizado el mismo día (20 de diciembre de 2026); es un paquete recién publicado y sin validación comunitaria.
- Trazabilidad: el registro de conversión en cabecera apunta a una ruta local de Windows (`D:\LocalLLM\models\qwen4-35b-a3b\bf16-hf`), lo que indica un proceso de conversión casero no reproducido en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/FlopSterStudios/RadiSalt-MMAScout
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
