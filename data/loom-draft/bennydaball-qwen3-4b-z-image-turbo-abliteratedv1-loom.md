# loom-draft/BennyDaBall-Qwen3-4b-Z-Image-Turbo-AbliteratedV1-loom

## Resumen

BennyDaBall-Qwen3-4b-Z-Image-Turbo-AbliteratedV1-loom es un paquete de inferencia en formato Loom publicado por el usuario loom-draft, derivado del checkpoint GGUF de terceros BennyDaBall/Qwen3-4b-Z-Image-Turbo-AbliteratedV1. No es un entrenamiento nuevo: se trata de una exportación del GGUF original (cuantización Q4_K_M) a programas `.loom` y una tarjeta `model.json`, generada con la herramienta loom-port sin intervención de un LLM en el proceso. El objetivo es servir ese checkpoint en GPUs AMD mediante el runtime hrx-loom, en particular en el APU Strix Halo de AMD.

El modelo subyacente parte de la familia Qwen3 de 4.000 millones de parámetros y ha sido modificado por el autor original con un ajuste fino orientado a la generación de imágenes (referencia Z-Image-Turbo) y con lo que el nombre denomina "Abliterated", término empleado habitualmente en la comunidad para modelos con mecanismos de rechazo suprimidos. La ficha no documenta el proceso de entrenamiento ni el dataset empleado.

Su relevancia es fundamentalmente de infraestructura: demuestra el funcionamiento de la cadena de herramientas Loom (loom-fetch, loom-serve, Lemonade) sobre un modelo abierto de 4B en hardware AMD, con mediciones de throughput frente a llama.cpp ROCm. El paquete se publica como borrador de runtime, por lo que no es servible con versiones estables de hrx-loom 0.3.0 ni con Lemonade sin compilar el servidor desde el commit concreto de loom-port.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 4B (segun el nombre del modelo; cifra exacta no disponible) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens por peticion (limite de la configuracion servida) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF Q4_K_M empaquetado como programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

El modelo base es un Qwen3 de 4B parámetros, y la variante publicada por BennyDaBall añade dos modificaciones declaradas en el nombre: un ajuste orientado a Z-Image-Turbo (un modelo de generación de imágenes, aunque la model card no aclara la tarea exacta del ajuste) y una operación de "abliteration" destinada a retirar mecanismos de rechazo. No se proporciona información sobre tokens de entrenamiento, composición del dataset, etapas de RLHF o DPO, ni sobre innovaciones técnicas del checkpoint.

El trabajo de este repositorio no altera los pesos: el GGUF BenighDaBall se toma sin modificar y se traduce con loom-port (commit `85a695125d`) a programas `.loom` y una tarjeta `model.json` que definen el preset de ejecución para el runtime hrx-loom sobre ROCm. El paquete fija una longitud de contexto de 40.960 tokens y un máximo de 4.096 tokens de salida por petición, con una única petición concurrente. El generador no usa un LLM en el bucle, según declara el autor.

## Capacidades

- Generación de texto conversacional mediante una API compatible con OpenAI (`/v1/chat/completions` en `http://127.0.0.1:8080`).
- Capacidad de razonamiento y de modo "thinking": no determinada en la model card. El modelo base Qwen3 incorpora etiquetas think, pero no hay evidencia de que estén operativas en este paquete.
- Soporte de tool calling / function calling: no determinado.
- Soporte de agentes y razonamiento multi-paso: no determinado.
- Capacidades multilingües: no disponibles.
- Entrada de imagen: no determinada. Entrada o salida de audio: no determinada.
- Decodificación especulativa: no aplicable (no hay cabecera MTP en el GGUF ni drafter publicado para este modelo).
- Contexto de hasta 40.960 tokens por petición y 4.096 tokens de salida.
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Servicio local de chat en un APU AMD Strix Halo: con el preset incluido y `loom-serve` sobre `amdgpu://`, se expone una API OpenAI-compatible en el puerto 8080 para un asistente de texto sin salida a la nube. Encaja por su cuantización Q4_K_M, que reduce el tamaño del peso y permite ejecución en memoria unificada.
- Evaluación de la cadena de herramientas Loom: el repositorio sirve como banco de pruebas reproducible (mismos prompts, mismo GGUF, comparación frente a llama.cpp ROCm b1417) para medir el estado del backend hrx-loom antes de adoptarlo en producción.
- Procesamiento de documentos largos de hasta 40k tokens: la configuración admite prompts de decenas de miles de tokens; conviene tener en cuenta que el prefill medido a 32k cae a 111 tok/s, por lo que es apto para tareas por lotes más que interactivas.
- Generación de texto en el borde (edge) sin GPU NVIDIA: al correr sobre ROCm/hrx-loom en Strix Halo, permite desplegar un 4B local en equipos AMD sin dependencia de CUDA.
- Integración con Lemonade: el comando `lemonade pull loom-draft/BennyDaBall-Qwen3-4b-Z-Image-Turbo-AbliteratedV1-loom` está documentado para distribuir el modelo como paquete gestionado, si bien Lemonade aún no puede servirlo con la versión estable.
- Reproducción de las mediciones de rendimiento: el paquete referencia el run de DevLab Dispatch y `info.json` con cifras de tokens/s, útiles como línea base para comprobar el impacto de cambios en el runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Sí se incluyen mediciones de throughput en AMD Strix Halo (ejecutores DevLab Dispatch, límite de potencia 85 W) frente a llama.cpp ROCm `llamacpp-rocm/b1417`, con el mismo GGUF:

| Metrica | Loom | Diferencia vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 77,7 | +4 % |
| Decode tok/s, contexto 2k | 69,4 | +5 % |
| Decode tok/s, contexto 32k | 27,5 | -5 % |
| Prefill tok/s, documento 1k | 1.573,1 | -29 % |
| Prefill tok/s, documento 2k | 1.189,0 | -45 % |
| Prefill tok/s, documento 8k | 447,0 | -75 % |
| Prefill tok/s, documento 16k | 233,1 | -84 % |
| Prefill tok/s, documento 32k | 111,1 | -89 % |
| 4 streams, decode agregado | no registrado | — |
| Decodificacion especulativa | n/a | n/a |

La medición principal es la mediana de 6 sesiones (mediana de las muestras por sesión). Loom se sirve con espera activa (`completion_spin_ns=4294967295`) y `--pool_backing=fixed`; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de ±3 % se considera empate. El roofline no se calculó. Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM/memoria: no se indica cifra explícita. Un GGUF Q4_K_M de un modelo de 4B ocupa del orden de 2,5 a 3 GB solo en pesos; con contexto de 40.960 tokens la caché KV añade entre 1 y 2 GB según implementación (estimación orientativa, no publicada por el autor).
- GPU medida: AMD Strix Halo (ejecutores DevLab Dispatch `devlab-perf`, p. ej. X2-LA03-S04-D08), Linux, ROCm.
- GPUs recomendadas: AMD Strix Halo con runtime hrx-loom; no se documenta compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí en equipos con memoria unificada suficiente (Strix Halo), según la medición; no hay datos para GPUs de consumo NVIDIA con CUDA.
- Opciones de despliegue: `loom-serve` (paquete `hrx-loom[hf]==0.3.0`, con `loom-fetch`), Lemonade (pull documentado, pero sin soporte de ejecución hasta que salga una release con el commit de loom-port) y llama.cpp ROCm como referencia comparativa. No se documenta vLLM, Ollama ni TGI.
- Latencia/throughput: 77,7 tok/s en decode corto, 69,4 tok/s a contexto 2k y 27,5 tok/s a 32k en Strix Halo a 85 W; prefill de 1.573 tok/s con 1k y 111 tok/s con 32k.
- Es requisito compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` si se usa fuera de Lemonade con las versiones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este paquete (LOOM) | 4B (Qwen3) | 40.960 tokens servidos | MIT | Hugging Face, 161 descargas | Cuantizacion Q4_K_M, solo runtime AMD Loom; sin evidencia de tests de correccion |
| BennyDaBall/Qwen3-4b-Z-Image-Turbo-AbliteratedV1 | 4B (Qwen3) | no disponible | MIT | Hugging Face (modelo base) | GGUF original sin empaquetar; se ejecuta con llama.cpp |
| llama.cpp ROCm b1417 (motor, no modelo) | n/a | no disponible | MIT | Disponible | Referencia de rendimiento: gana en prefill (hasta +89 %) y empata o pierde ligeramente en decode |
| Otros Qwen3-4B oficiales | 4B (3,6-4B segun cifra del fabricante) | no disponible | Apache 2.0 (segun publicacion de Qwen; no verificado en esta ficha) | Hugging Face | No hay datos de calidad de este fine-tune frente a ellos |

## Limitaciones y advertencias

- Draft runtime: el paquete no se puede servir con hrx-loom 0.3.0 ni con Lemonade en su versión publicada; requiere compilar `loom-serve` desde un commit concreto de loom-port.
- Estado de corrección no verificado: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay garantía de que la salida coincida con llama.cpp.
- Fine-tune "abliterated": la supresión de mecanismos de rechazo implica que el modelo puede generar contenido que el modelo base filtraría; se recomienda no exponerlo sin moderación externa.
- El nombre hace referencia a Z-Image-Turbo y el identificador de modelo usado en el ejemplo `curl` es `Tongyi-MAI/Z-Image-Turbo`, lo que sugiere una confusión del autor original del fine-tune entre tareas; no hay documentación que aclare el comportamiento real del ajuste.
- Riesgo de alucinación y sesgos: no documentados específicamente; al ser un derivado de Qwen3 con un ajuste no documentado, los sesgos del base pueden persistir o intensificarse.
- Idiomas y longitud de contexto del modelo base: no disponibles; la única cifra es el límite de 40.960 tokens y 4.096 de salida de la configuración servida.
- Una sola petición concurrente y sin decodificación especulativa: throughput agregado limitado en cargas con múltiples usuarios.
- Prefill degradado con contextos largos (447 tok/s a 8k, 111 tok/s a 32k): la latencia de la primera respuesta puede ser alta en documentos largos.
- Licencia MIT: permite uso comercial, pero al tratarse de un derivado de Qwen3 conviene revisar las condiciones del modelo base original de cara a distribución.
- El tamaño del repositorio en Hugging Face aparece como 0.0 GB, lo que sugiere que los artefactos pueden no estar totalmente subidos o que el metadato no está actualizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/BennyDaBall-Qwen3-4b-Z-Image-Turbo-AbliteratedV1-loom
- Modelo base: https://huggingface.co/BennyDaBall/Qwen3-4b-Z-Image-Turbo-AbliteratedV1
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado (`85a695125d`): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (cliente y gestor de modelos): https://lemonade-server.ai/docs/guide/install/
- Run de mediciones DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/51740773423
