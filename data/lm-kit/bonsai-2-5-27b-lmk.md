# lm-kit/bonsai-2.5-27b-lmk

## Resumen

Ternary Bonsai 2.5 27B es un modelo multimodal de tipo imagen-texto-a-texto derivado de Qwen3.8-27B por Prism ML y empaquetado por lm-kit para su runtime LM-Kit. Su rasgo distintivo es el uso de pesos ternarios cuantizados (Q2_0) junto con una cabeza de prediccion multi-token (MTP) entrenada y un proyector de vision en BF16, lo que reduce el archivo completo a 8,24 GiB pese a contar con 27 000 millones de parametros nominales.

La distribucion de lm-kit incluye un archivo .lmk (8 843 325 815 bytes) con pesos, cabeza MTP y proyector de vision en una sola descarga, y archivos GGUF independientes que son copias byte a byte del lanzamiento de Prism ML. El modelo cubre chat multilingue, generacion de codigo, llamadas a herramientas y lectura de imagenes, con una longitud de contexto entrenada de 262 144 tokens.

Es relevante ahora porque demuestra que un modelo de 27B con vision y ventana de 256K puede ejecutarse en hardware de consumo o servidores modestos gracias a la representacion ternaria, siempre que el runtime aplique las transformadas de Hadamard registradas en los metadatos del GGUF. Se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos ternarios, cabeza MTP (multi-token prediction) y proyector de vision BF16; derivado de Qwen3.8-27B |
| Parametros totales | 27B nominales (recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262 144 tokens (limite entrenado) |
| Tipos de cuantizacion | Q2_0 (ternaria empaquetada) y PTQ1_0 (ternaria empaquetada alternativa) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .lmk (archivo LM-Kit), GGUF (texto + MTP), GGUF (mmproj BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B y aplica una cuantizacion ternaria entrenada, no solo post-entrenamiento, acompanada de una cabeza de prediccion multi-token (MTP) que puede acelerar la decodificacion al proponer varios tokens por paso. La distribucion incluye ademas un proyector multimodal en BF16 (`Ternary-Bonsai-2.5-27B-mmproj-BF16.gguf`) que convierte el pipeline en imagen-texto-a-texto. Los pesos GGUF exigen que el runtime aplique las transformadas de Hadamard registradas en los metadatos; los runtimes antiguos cargan los pesos pero producen salidas invalidas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La model card menciona niveles de razonamiento configurables en LM-Kit (`None`, `Medium` y `High`, correspondiente al modo `xhigh` del publicador; `Low` no esta soportado), lo que sugiere entrenamiento con modos de razonamiento, aunque no se detalla el proceso.

## Capacidades

- Generacion de texto y chat multilingue (idiomas concretos no disponibles).
- Generacion de codigo.
- Llamadas a herramientas (tool calling), indicado en los tags y en la descripcion.
- Razonamiento configurable por niveles (`None`, `Medium`, `High`).
- Comprension de imagenes: transcripcion y lectura de contenido visual con prompts adjuntos.
- Decodificacion con cabeza MTP para prediccion multi-token.
- Ventana de contexto de hasta 262 144 tokens.
- Uso de etiquetas think en modos de razonamiento; la respuesta final se lee en `TextGenerationResult.Content`.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con `contextSize` ajustable y hasta 262 144 tokens de contexto entrenado, adecuado para historiales largos e integracion con APIs mediante tool calling.
- Generacion de codigo asistida en IDE: el modelo puede emitir codigo y llamar a herramientas; su representacion ternaria permite ejecutarlo en estaciones de trabajo con GPU de consumo.
- Procesamiento de documentos con imagenes: transcripcion de capturas, formularios o paginas escaneadas pasando un `Attachment` al prompt en LM-Kit .NET.
- Integracion .NET empresarial: mediante LM-Kit.NET se carga con `LM.LoadFromModelID("bonsai2.5:27b")` y se integra en aplicaciones C# sin servidor externo.
- Descarga unica para texto y vision: el archivo .lmk de 8,24 GiB incluye pesos, MTP y proyector, simplificando despliegues offline o en entornos con conectividad limitada.
- Despliegue en CPU con PTQ1_0: la variante `Ternary-Bonsai-2.5-27B-PTQ1_0-mtp.gguf` esta pensada para runtimes con kernels PTQ1_0 y fue probada en CPU con LM-Kit.
- Procesamiento de contexto largo: resumen y analisis de documentos extensos aprovechando los 262 144 tokens, empezando con contextos pequenos e incrementando segun memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Archivo del modelo: 8,24 GiB (Q2_0 + MTP + proyector BF16); el tamano del repo en Hugging Face es de 23,9 GB.
- La memoria de trabajo para contexto, imagenes y peticiones concurrentes no esta incluida en el tamano del archivo.
- No se dispone de estimaciones de VRAM ni de GPU recomendadas publicadas por el autor.
- No se indica compatibilidad con GPU de consumo concretas; la model card solo menciona LM-Kit CUDA para Q2_0 y CPU para PTQ1_0.
- Opciones de despliegue documentadas: LM-Kit.NET (`LM.LoadFromModelID`) y LM-Kit One (`lmkit pull bonsai2.5:27b`).
- No se documenta soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B (lm-kit) | 27B nominales | 262 144 | Si (imagen-texto) | Apache 2.0 | Cuantizacion ternaria Q2_0/PTQ1_0, cabeza MTP |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF | 27B nominales | 262 144 | Si | Apache 2.0 | Lanzamiento original; lm-kit copia los GGUF sin recuantizar |
| Qwen3.8-27B | 27B | no disponible | no disponible | no disponible | Modelo base declarado por el autor |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Los runtimes que no apliquen las transformadas de Hadamard registradas en los metadatos del GGUF pueden producir salidas invalidas aunque carguen los pesos.
- Los pesos son ternarios (Q2_0 / PTQ1_0); no se deben usar runtimes con kernels incompatibles.
- El recuento de 27B parametros es nominal y no esta verificado; no debe usarse para inferir el tamano real de los pesos ni la VRAM.
- El archivo de 8,24 GiB excluye memoria de trabajo; el contexto de 262 144 tokens, las imagenes y las peticiones concurrentes consumen memoria adicional.
- El nivel de razonamiento `Low` no esta soportado; `ReasoningLevel.None` esta recomendado para respuestas directas y `Medium`/`High` para razonamiento segun Prism ML.
- No hay informacion sobre idiomas soportados, sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial; se recomienda consultar NOTICE.txt para atribuciones.
- El repo muestra 0 descargas y 0 likes en el momento de la consulta, lo que indica baja adopcion publica verificada.

## Enlaces

- Hugging Face: https://huggingface.co/lm-kit/bonsai-2.5-27b-lmk
- Modelo base (GGUF de Prism ML): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Notas de runtime del publicador: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF#quickstart
- Modelo origen declarado (Qwen3.8-27B): https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del lanzamiento base (arbol de archivos): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF/tree/28a7093cc25bc151cc2b284c5570f12ce343fdcf
