# Harsha001/Raon-1-nano-ROCmFPX

## Resumen

Raon-1-nano-ROCmFPX es una cuantizacion experimental en formato GGUF de 8 bits del modelo Raon-1-nano desarrollado por KRAFTON AI, un modelo pequeno (3,1B parametros totales) orientado a conversacion, seguimiento de instrucciones y tool calling en coreano e ingles. El autor de la cuantizacion es el usuario de Hugging Face Harsha001, que aplica un formato propietario denominado ROCmFPX (tipos de 8 bits) a un subconjunto de pesos del modelo base.

La relevancia de esta ficha es limitada pero informativa: se trata de una cuantizacion no oficial que requiere una build especifica de llama.cpp (rama `main` de HV3002/ROCmFPX) y que no ha sido probada en hardware AMD, pese a que sus etiquetas apuntan a ROCm, Vulkan y Strix Halo. El propio autor recomienda descargar los GGUF oficiales de KRAFTON si no se usa ROCmFPX, ya que su Q8_0 tiene la misma calidad. Ademas, el repositorio anuncia que los archivos se eliminaran en una o dos semanas, quedando solo el README como documentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza MTP (multi-token prediction) de una capa; detalles completos no disponibles |
| Parametros totales | 3.185.653.961 (3,1B), de los cuales 1,5B corresponden a una tabla de embeddings por capa |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el comando de ejemplo `-c 32768` de la model card) |
| Tipos de cuantizacion | GGUF 8 bits con 23 pesos en tipo ROCmFPX 8-bit (16 capas de attention output y 7 de feed-forward down projection); resto en Q8_0 estandar |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Raon-1-nano-Q8_0-ROCmFPX-mix.gguf`, 3,45 GB) |

## Arquitectura y entrenamiento

El modelo base Raon-1-nano es un transformer de 3,1B parametros con una tabla de embeddings por capa de 1,5B parametros, orientado a conversacion, instrucciones y tool calling. Incluye una cabeza de multi-token prediction (MTP) de una capa, presente en el archivo GGUF pero no probada segun la model card. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion ROCmFPX consiste en comparar cada peso del modelo en Q8_0 estandar con su version ROCmFPX 8-bit y conservar la variante ROCmFPX solo donde el error es menor. En este modelo eso supone 23 pesos de un total no especificado. La evaluacion se realizo con `llama-perplexity --kl-divergence` frente a un GGUF F16 convertido desde los pesos de KRAFTON, usando 40 fragmentos de 512 tokens de Wikipedia en ingles (wikitext-2), con una perplejidad de 19,22 frente a 19,20 del F16.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Seguimiento de instrucciones y respuesta a preguntas factuales (la model card cita aciertos en 17 x 23 = 391, capital de Australia y capital de Corea en coreano).
- Generacion de codigo (se cita una funcion iterativa de Fibonacci en Python correcta).
- Tool calling / function calling, segun la descripcion del modelo base.
- Cabeza de multi-token prediction (MTP) de una capa incluida en el archivo, no probada.
- Capacidades multilingues limitadas a coreano e ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Asistente conversacional en coreano e ingles: el modelo puede gestionar dialogos multi-turno con hasta 32.768 tokens de contexto, adecuado para atencion al cliente o soporte en mercados coreanos donde se necesite un modelo ligero.
- Tool calling en agentes ligeros: su soporte de function calling permite integrarlo en flujos de automatizacion con llamadas a APIs externas, aunque la cuantizacion no ha sido evaluada especificamente en esta tarea.
- Generacion de codigo asistida en entornos con recursos limitados: el archivo de 3,45 GB cabe en GPUs de consumo y puede servir para autocompletado o generacion de funciones sencillas en Python.
- Despliegue en hardware AMD con ROCm o Vulkan: es el caso de uso declarado por las etiquetas (Strix Halo, AMD, Vulkan), siempre que se use la build de ROCmFPX; no obstante, el autor indica que no se ha probado en hardware AMD.
- Prototipado e investigacion de cuantizacion: el repositorio documenta metricas KL y coincidencia de top token frente a F16, util para estudiar el impacto de formatos de 8 bits en modelos pequenos.
- Educacion y demos locales: al ser un modelo de 3,1B con licencia Apache-2.0, se puede ejecutar en portatiles con llama.cpp para demostraciones de conversacion y preguntas factuales.

## Benchmarks y rendimiento

| Archivo | Tamano | KL a F16 | Mismo top token que F16 |
|---|---:|---:|---:|
| Raon-1-nano-Q8_0-ROCmFPX-mix.gguf | 3,45 GB | 0,000341 | 98,90% |
| Stock Q8_0 | 3,45 GB | 0,000344 | 98,95% |
| ROCmFPX 8-bit en todos los pesos principales | 3,42 GB | 0,000363 | 98,84% |
| Stock Q6_K | 2,70 GB | 0,0034 | 96,2% |
| ROCmFPX 6-bit | 2,70 GB | 0,0037 | 95,8% |
| Stock Q4_K_M | 2,13 GB | 0,0197 | 91,7% |
| ROCmFPX 4-bit (FP4) | 2,14 GB | 0,0221 | 91,2% |

Las metricas KL se midieron con `llama-perplexity --kl-divergence` sobre 40 fragmentos de 512 tokens de wikitext-2 en ingles, tras expandir cada archivo a F16. El margen de error indicado es de aproximadamente ±0,000004. No hay benchmarks de tareas (MMLU, HumanEval, GSM8K) publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,5-4 GB para el archivo Q8_0 de 3,45 GB, mas overhead de contexto (32.768 tokens incrementan el consumo de KV cache).
- GPU recomendadas: no especificadas; el autor apunta a hardware AMD con ROCm o Vulkan (etiqueta Strix Halo) pero no ha probado el modelo en esas plataformas.
- GPU de consumo: cabe en GPUs con 6-8 GB de VRAM o mas (por ejemplo, RTX 3060, RTX 4060, RTX 4070, RTX 4090) siempre que se use una build compatible con ROCmFPX.
- Opciones de despliegue: `llama-server` de la rama `main` de HV3002/ROCmFPX; llama.cpp estandar y la rama de KRAFTON no cargan el archivo por los 23 pesos ROCmFPX. Comando de ejemplo: `llama-server -m Raon-1-nano-Q8_0-ROCmFPX-mix.gguf -ngl 99 -c 32768 --jinja`.
- Latencia y throughput: no disponibles; el autor pide a la comunidad que reporte velocidad y calidad en la pestana Community.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Raon-1-nano-ROCmFPX (esta ficha) | 3,1B | 32.768 | Apache-2.0 | GGUF ROCmFPX, requiere build especifica | Cuantizacion no oficial; archivos a eliminar |
| KRAFTON/Raon-1-nano-gguf (Q8_0 oficial) | 3,1B | 32.768 | Apache-2.0 | GGUF estandar | Misma calidad segun el autor; recomendado si no se usa ROCmFPX |
| KRAFTON/Raon-1-nano (pesos originales) | 3,1B | 32.768 | Apache-2.0 | Safetensors (no confirmado en la informacion) | Modelo base sin cuantizar |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion no oficial: el autor declara explicitamente que no es un lanzamiento oficial y que todo el credito del modelo corresponde a KRAFTON AI.
- Requiere una build concreta de llama.cpp (rama `main` de HV3002/ROCmFPX); llama.cpp estandar y la rama de KRAFTON no cargan el archivo.
- No probado en hardware AMD pese a las etiquetas ROCm, Vulkan y Strix Halo.
- Los archivos del repositorio se eliminaran en una o dos semanas segun el aviso del 13 de diciembre de 2026; solo quedara el README.
- La evaluacion KL se hizo solo con texto en ingles (wikitext-2), por lo que no dice nada directo sobre coreano ni sobre tool calling.
- La cabeza MTP incluida en el archivo no ha sido probada.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo de 3,1B, cabe esperar limitaciones propias de su tamano.
- La licencia Apache-2.0 permite uso comercial, pero al ser una cuantizacion derivada conviene verificar el cumplimiento de la licencia del modelo base.
- El contexto maximo de 32.768 tokens se deduce del comando de ejemplo; no se confirma en la model card como limite oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Raon-1-nano-ROCmFPX
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- GGUF oficiales de KRAFTON: https://huggingface.co/KRAFTON/Raon-1-nano-gguf
- Implementacion ROCmFPX: https://github.com/HV3002/ROCmFPX
- Repositorio citado en el aviso (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
