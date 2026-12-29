# 1bit-MONSTER/Qwen3-32B-GGUF

## Resumen

Qwen3-32B-GGUF, publicado por 1bit-MONSTER, es un re-host del fichero GGUF Q4_K_M que Qwen distribuye para su modelo Qwen3-32B (32.762.123.264 parámetros). El autor no cuantiza ni convierte pesos: replica los bytes originales de la revisión 938a7432affaec9157f883a87164e2646ae17555 de Qwen/Qwen3-32B-GGUF y los acompaña de mediciones de rendimiento orientadas a su motor de inferencia sobre AMD Strix Halo.

Su relevancia es práctica: ofrece una ruta lista para llama.cpp/GGUF de un modelo de 32B con licencia Apache 2.0, pero con una advertencia explícita de calidad. El propio autor mide un 89,5 % de coincidencia top-1 y una KLD media de 0,0595 frente al BF16 de Qwen3-32B (16 × 512 de wikitext-2, CPU, 2026-11-29), por debajo de su umbral interno del 95 % para una cuantización anunciada.

El repositorio ocupa 19,8 GB y acumula 1.179 descargas con 0 likes en el momento de la consulta. Es, por tanto, un artefacto de conveniencia para pruebas locales y despliegues con memoria limitada, no la opción recomendada cuando la fidelidad al modelo base es prioritaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero incluido: `Qwen3-32B-Q4_K_M.gguf`) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La ficha del re-host no describe la arquitectura interna ni el proceso de entrenamiento de Qwen3-32B; únicamente identifica el modelo base (Qwen/Qwen3-32B), el fichero GGUF re-publicado y la revisión exacta del repositorio de origen. No se aportan datos sobre número de tokens de entrenamiento, composición del dataset ni etapas de alineación (RLHF, DPO u otras).

La única innovación técnica documentada en este repositorio es de medición, no de modelado: el autor publica métricas de fidelidad de la cuantización (coincidencia top-1 del 89,5 % y KLD media de 0,0595 frente a BF16 sobre 16 × 512 de wikitext-2 en CPU, con fecha 2026-11-29) y fija un umbral de calidad interno del 95 % que este fichero no alcanza. También indica que las cifras de rendimiento publicadas se midieron en septiembre de 2026 con el backend Vulkan de su motor, ya retirado, y que las mediciones en la ruta HRX GPU están pendientes de repetirse.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como `conversational` y `endpoints_compatible`.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse a través de interfaces compatibles con endpoints de inferencia.
- Ejecución local en formato GGUF mediante llama.cpp y el motor 1bit.
- Capacidades específicas del modelo base (razonamiento, código, matemáticas, tool calling, agentes, multilingüismo): no disponibles en la información proporcionada; deben consultarse en la ficha de Qwen/Qwen3-32B.

## Casos de uso

- Inferencia local en hardware con memoria limitada: el fichero Q4_K_M permite cargar un modelo de 32B en equipos donde un BF16 no cabe, a costa de una pérdida de fidelidad medida del 10,5 % en coincidencia top-1.
- Pruebas de integración con llama.cpp: sirve para validar pipelines GGUF (carga, tokenización, generación) antes de pasar a cuantizaciones mayores como Q8_0.
- Evaluación en AMD Strix Halo (Ryzen AI MAX+ 395): el autor documenta la ejecución con el comando `1bit serve -m Qwen3-32B-Q4_K_M.gguf --device hrx` y publica guías específicas para esa plataforma.
- Experimentación con motores alternativos: el repositorio referencia el motor 1bit (Apache-2.0) como vía de despliegue, útil para comparar backends sobre los mismos pesos.
- Chat conversacional de un solo proceso: gracias a la etiqueta `conversational` y al formato GGUF, puede montarse un servidor de chat local sin infraestructura GPU dedicada.
- Reproducibilidad de cuantizaciones: al re-hostear bytes sin modificar, permite contrastar mediciones de KLD y coincidencia top-1 entre revisiones y motores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí constan métricas de fidelidad de cuantización y de velocidad del autor:

| Metrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 vs BF16 | 89,5 % | 16 × 512 wikitext-2, CPU, 2026-11-29 |
| KLD media vs BF16 | 0,0595 | 16 × 512 wikitext-2, CPU, 2026-11-29 |
| Umbral de calidad del autor | 95 % | No alcanzado por este fichero |
| pp512 (prefill) | 235 tok/s | Strix Halo, backend Vulkan, septiembre 2026 (backend retirado) |
| tg128 (generación) | 10,3 tok/s | Strix Halo, backend Vulkan, septiembre 2026 (backend retirado) |

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio pesa 19,8 GB, por lo que la carga del fichero Q4_K_M requiere del orden de 20 GB de memoria disponible (GGUF mapeado en memoria, repartible entre VRAM y RAM del sistema).
- GPU recomendadas: no disponibles en la información proporcionada. El autor documenta ejecución en AMD Strix Halo (Radeon 8060S, Ryzen AI MAX+ 395) y no publica listas de GPU NVIDIA.
- GPU de consumo: no disponible; no se indica compatibilidad con tarjetas concretas.
- Despliegue: llama.cpp (ruta GGUF) y el motor 1bit (`1bit serve ... --device hrx`, Apache-2.0). No se mencionan vLLM, Ollama ni TGI.
- Rendimiento: 235 tok/s de prefill y 10,3 tok/s de generación en Strix Halo con Vulkan (septiembre de 2026). Las cifras en la ruta HRX GPU están pendientes de medición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/Qwen3-32B-GGUF (esta ficha) | 32,76 B | no disponible | Q4_K_M | Apache 2.0 | GGUF, 1.179 descargas |
| Qwen/Qwen3-32B-GGUF | 32,76 B | no disponible | Qwen publica Q4_K_M y otras | Apache 2.0 | Repositorio de origen (revisión 938a7432…) |
| Qwen/Qwen3-32B (BF16) | 32,76 B | no disponible | BF16 original | Apache 2.0 | Modelo base sin cuantizar |

## Limitaciones y advertencias

- Calidad por debajo del umbral del propio autor: 89,5 % de coincidencia top-1 frente a BF16, cuando su criterio exige un 95 %. Para uso con calidad se recomienda un GGUF Q8_0 o superior del mismo modelo.
- Pérdida no lineal: la KLD media de 0,0595 se midió sobre un conjunto reducido (16 × 512 de wikitext-2), por lo que la cifra no garantiza el comportamiento en código, matemáticas o razonamiento.
- Cifras de rendimiento obsoletas: las tasas pp512 y tg128 corresponden al backend Vulkan, ya eliminado del motor; las mediciones en HRX GPU están pendientes de publicarse.
- Sin datos de idiomas: no se especifican los idiomas soportados en la ficha del re-host; hay que remitirse al modelo base.
- Riesgo de alucinación y sesgos: no evaluados; la cuantización a 4 bits puede amplificarlos. No hay informes de sesgo en la información disponible.
- Licencia: Apache 2.0, heredada de Qwen3-32B, permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Sin garantía de servicio: 0 likes y datos de contacto limitados; el mantenimiento depende de un autor individual.
- La referencia a las etiquetas think del modelo base aparece en la model card de origen, no en esta ficha; no se detalla su comportamiento en la cuantización.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3-32B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- GGUF de origen: https://huggingface.co/Qwen/Qwen3-32B-GGUF
- Familia Qwen3 / Qwen3.5 / Qwen3.6 del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
- Motor 1bit (GitHub, Apache-2.0): https://github.com/1bit-MONSTER/engine
- Guía de Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodología de medición: https://1bit.gg/bench.html
- Notas semanales de laboratorio: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
