# Aarxa/qwen3-0.6b-webgpu

## Resumen

Aarxa/qwen3-0.6b-webgpu es una redistribucion cuantizada del modelo Qwen3-0.6B de Alibaba Qwen, empaquetada especificamente para un motor de inferencia WebGPU escrito desde cero. No se trata de un fine-tuning ni de una variante funcional del modelo original: los pesos conservan el comportamiento de Qwen3-0.6B, pero se han reorganizado en buffers GPU planos y cuantizado a 8 y 4 bits para que el modelo pueda ejecutarse dentro de una pestana de navegador. Lo publica el desarrollador independiente Aarxa junto al repositorio qwen3-webgpu.

La relevancia de esta publicacion es fundamentalmente practica: demuestra que un transformer de 0,6 mil millones de parametros puede servirse en el cliente sin backend, con latencia aceptable y sin depender de una API. El repositorio incluye dos carpetas de pesos (q8 de 633 MB y q4 de 413 MB) mas los ficheros de configuracion y tokenizer originales. La licencia es Apache 2.0, heredada del modelo base.

Conviene subrayar que estos ficheros no son compatibles con transformers, llama.cpp ni vLLM: son buffers binarios con un layout propio descrito en un manifest.json, pensados exclusivamente para los kernels del motor de Aarxa. Quien busque un GGUF o un safetensors convencional de Qwen3-0.6B debe acudir al repositorio original de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B) |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int8 simetrica por grupos de 32 pesos con escala float16; int4 con la misma agrupacion y escalas float16; embeddings compartidos entrada/salida a 8 bits en la variante q4 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | buffers GPU planos (weights.bin + manifest.json), no compatibles con safetensors, GGUF ni transformers |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. Esta publicacion no entrena ni ajusta el modelo: parte de los pesos bf16 originales y aplica una cuantizacion post-entrenamiento mediante el script tools/export_quant.py del repositorio qwen3-webgpu. La cuantizacion es simetrica, en grupos de 32 pesos consecutivos a lo largo de cada fila, con una escala float16 por grupo. Para cada grupo se eligen 17 escalas candidatas (de 0,75 a 1,15 veces la escala que mapea el peso maximo al extremo del rango) y se selecciona la que minimiza el error cuadratico.

El layout es especifico del motor: weights.bin concatena todos los buffers en el orden que declara manifest.json. Cada matriz se divide en dos buffers, uno de enteros (.q, un byte por peso en 8 bits, ocho valores por palabra de 32 bits en 4 bits almacenados como valor + 8) y otro de escalas (.s, float16). Las proyecciones Q, K y V se empaquetan en una sola matriz por capa, igual que gate y up. Los pesos de normalizacion permanecen en bf16. No se documentan en la informacion disponible detalles sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO en Qwen3-0.6B.

## Capacidades

- Generacion de texto autoregresiva, heredada de Qwen3-0.6B.
- Razonamiento basico y respuesta a instrucciones, sujeto a las limitaciones de un modelo de 0,6 mil millones de parametros.
- Ejecucion integra en el navegador mediante WebGPU, sin backend remoto.
- Dos perfiles de calidad: 8 bits (por defecto en la demo) y 4 bits para reducir huella de memoria.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo thinking en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Demos interactivas sin backend: desplegar el modelo en una pagina estatica (como la demo en aarxa.github.io) para que cualquier visitante pruebe generacion de texto sin coste de servidor ni latencia de red.
- Aplicaciones de privacidad estricta: al ejecutarse en el cliente, los prompts nunca salen del navegador, lo que encaja en escenarios con datos sensibles donde no se permite enviar texto a una API.
- Prototipado de motores de inferencia: el repositorio sirve como referencia para quien quiera implementar kernels WebGPU propios, ya que los pesos y el manifest documentan un formato reproducible.
- Educacion y experimentacion: permite estudiar cuantizacion int8/int4 y su impacto en la calidad (97,5 % de coincidencia en el token top con 8 bits frente a 82,4 % con 4 bits) sobre un modelo pequeno.
- Asistentes ligeros en herramientas web: autocompletado, reescritura o clasificacion de texto embebidos en una aplicacion de escritorio o web sin infraestructura.
- Pruebas de concepto offline: el modelo puede cachearse y funcionar sin conexion una vez descargados los pesos, util en entornos con conectividad limitada.

## Benchmarks y rendimiento

La model card solo publica una evaluacion de fidelidad de la cuantizacion frente al modelo original en 16 bits, medida sobre 199 posiciones de cuatro prompts de prueba:

| Formato | Mismo token top | Divergencia KL |
|---|---|---|
| 8 bits | 97,5 % | 0,002 |
| 4 bits | 82,4 % | 0,267 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para esta publicacion.

## Requisitos de hardware

- VRAM estimada: aproximadamente 633 MB para los pesos q8 y 413 MB para q4, mas overhead de buffers intermedios y KV cache.
- Cabe en GPU de consumo: cualquier GPU integrada o dedicada con soporte WebGPU (Chrome/Edge en Windows, macOS, Linux y Android; Safari en versiones recientes).
- GPU dedicadas: no requiere A100 ni H100; el cuello de botella es la implementacion WebGPU del navegador, no la potencia bruta.
- Despliegue: exclusivamente mediante el motor qwen3-webgpu en el navegador. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecucion en navegador |
|---|---|---|---|---|---|
| Aarxa/qwen3-0.6b-webgpu | 0,6 B | no disponible | buffers GPU propios | Apache 2.0 | Si, via WebGPU |
| Qwen/Qwen3-0.6B | 0,6 B | no disponible | safetensors bf16 | Apache 2.0 | No directamente |
| Versiones GGUF de Qwen3-0.6B | 0,6 B | no disponible | GGUF | Apache 2.0 | No (requiere llama.cpp u Ollama) |

La diferencia clave frente al modelo original y sus conversiones GGUF es el formato y el destino de ejecucion: esta publicacion solo es util con el motor WebGPU de Aarxa, mientras que las alternativas estandar cubren backend tradicional.

## Limitaciones y advertencias

- Formato propietario: los pesos no cargan en transformers, llama.cpp, vLLM ni Ollama; solo funcionan con qwen3-webgpu.
- La cuantizacion a 4 bits degrada la calidad de forma notable en un modelo tan pequeno (82,4 % de coincidencia en el token top, KL de 0,267); la propia model card recomienda 8 bits.
- Modelo base de 0,6 B: capacidad de razonamiento y conocimiento limitados, propenso a errores factuales y alucinaciones en tareas complejas.
- Sin datos publicados sobre sesgos, composicion del dataset original ni evaluaciones de seguridad en esta publicacion.
- Idiomas soportados no documentados; el rendimiento fuera del ingles y el chino puede ser irregular.
- Dependencia del soporte WebGPU del navegador y de la GPU del usuario; el rendimiento varia mucho entre dispositivos.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3-0.6B, cuyo LICENSE se incluye en la carpeta Qwen3-0.6B/.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni mantenimiento demostrado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aarxa/qwen3-0.6b-webgpu
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Motor de inferencia: https://github.com/aarxa/qwen3-webgpu
- Demo en navegador: https://aarxa.github.io/qwen3-webgpu/
