# 1bit-MONSTER/Qwen2.5-14B-Instruct-GGUF

## Resumen

Repositorio espejo en formato GGUF del modelo Qwen2.5-14B-Instruct, publicado por el usuario 1bit-MONSTER. No se trata de una cuantizacion propia: el autor rehospeda sin modificar los bytes del artefacto Q4_K_M oficial de Qwen (tres shards, revision b466e1f8), empaquetado y medido para su motor de inferencia 1bit sobre GPU AMD Strix Halo (Ryzen AI MAX+ 395, Radeon 8060S). El modelo base es un transformer decoder-only de 14.770.033.664 parametros (~14,8 mil millones) instruido por Qwen, la division de IA de Alibaba, con licencia Apache 2.0.

Su relevancia para desarrolladores es doble: por un lado, ofrece un punto de entrada a 4 bits del Qwen2.5-14B-Instruct que ocupa 9,0 GB en el repositorio y cabe en equipos de consumo con 12-16 GB de VRAM o memoria unificada; por otro, es un ejemplo poco habitual de transparencia en cuantizaciones, ya que la model card publica metricas de fidelidad medida (87,7 % de coincidencia top-1 y KLD media de 0,1416 frente al FP16) y advierte explicitamente de que ese Q4_K_M queda por debajo del umbral de calidad del 95 % que se exige a una cuantizacion "anunciada".

El contexto de uso es la inferencia local en Linux sobre Strix Halo mediante llama.cpp y el motor 1bit, con rendimiento medido en septiembre de 2026 (692 tok/s de prefill en pp512 y 20,3 tok/s de generacion en tg128 con backend Vulkan, ya retirado). Para usos de produccion con requisitos de calidad alta, la propia ficha recomienda un Q8_0 o superior del mismo modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-14B-Instruct); ficha derivada en formato GGUF |
| Parametros totales | 14.770.033.664 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (3 shards); el repositorio solo distribuye este nivel |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF en 3 ficheros: qwen2.5-14b-instruct-q4_k_m-0000{1,2,3}-of-00003.gguf |

## Arquitectura y entrenamiento

El artefacto distribuido es una conversión a GGUF en cuantizacion Q4_K_M del checkpoint Qwen2.5-14B-Instruct, realizada por Qwen y rehospedada aquí sin modificaciones (revision de referencia b466e1f8c07172155743e8e1307507d8a4f91fbd). El autor declara de forma explicita que no ha cuantizado, convertido ni reescrito el modelo: su aportacion consiste en fijar una revision concreta, publicar metricas de fidelidad frente al FP16 oficial y medir el rendimiento en un hardware determinado.

La ficha no documenta la arquitectura interna del transformer, el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO). Si se detallan, en cambio, las metricas de calidad de la cuantizacion: sobre 8 muestras de 512 tokens de wikitext-2 evaluadas en CPU el 16 de diciembre de 2026 con `llama-perplexity --kl-divergence` (fork 345dbad3c), el Q4_K_M alcanza un 87,7 % de coincidencia top-1 con el FP16 de referencia (sha256 18ccd38045864271...) y una KLD media de 0,1416. El umbral de calidad del autor es del 95 %, de modo que el artefacto se etiqueta como "por debajo de nuestra barra de calidad". Como innovaciones relevantes hay que anotar el flujo de integracion con el motor 1bit (ruta llama.cpp sobre lo que el autor llama "HRX GPU"), el enrutado automatico de shards por parte de llama.cpp al apuntar al primero de ellos y el soporte de `endpoints_compatible` declarado en los tags del Hub.

## Capacidades

- Generacion de texto conversacional en formato chat/instruct, segun la naturaleza instruct del modelo base.
- Razonamiento, matematicas y generacion de codigo heredados del Qwen2.5-14B-Instruct (no cuantificados en la ficha del espejo).
- Compatibilidad con endpoints (tag `endpoints_compatible` del Hub).
- Ejecucion multi-shard transparente: llama.cpp localiza los shards restantes a partir del primero.
- Ejecucion en el motor 1bit mediante `1bit serve -m <shard> --device hrx`.
- Capacidades de tool calling, agentes, vision, audio o modo think: no disponibles en la informacion proporcionada para este repositorio.

## Casos de uso

- Inferencia local en Ryzen AI MAX+ 395 (Strix Halo): el repositorio esta empaquetado y medido para ese chip, con 692 tok/s de prefill y 20,3 tok/s de generacion en el backend Vulkan retirado; encaja en Linux con memoria unificada.
- Prototipado conversacional en una estacion de trabajo con 12-16 GB de VRAM: los 9,0 GB del Q4_K_M permiten cargar los tres shards y mantener un chat instruct sin depender de la nube.
- Evaluacion de la perdida de calidad de una cuantizacion 4 bits: las metricas de coincidencia top-1 (87,7 %) y KLD media (0,1416) dan una referencia reproducible para comparar contra otros archivos GGUF del mismo modelo antes de elegir uno en produccion.
- Validacion de pipelines de integracion con llama.cpp: al publicarse una revision fijada (b466e1f8), el repositorio sirve para congelar versiones en entornos de investigacion y reproducir experimentos entre maquinas.
- Docencia y laboratorios de cuantizacion: el contraste entre un umbral de calidad declarado (95 %) y un resultado medido (87,7 %) permite explicar el compromiso tamano-fidelidad con datos verificables.
- Pruebas de rendimiento de nuevos backends: la combinacion de shards fijos, hashes de referencia y mediciones anteriores facilita comparar rutas de ejecucion (Vulkan frente a HRX) sobre el mismo artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos numeros proporcionados son metricas de fidelidad de cuantizacion y de velocidad de inferencia:

| Metrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 frente a FP16 | 87,7 % | 8 x 512 wikitext-2, CPU, 2026-12-16 |
| KLD media frente a FP16 | 0,1416 | Mismo conjunto y herramienta (`llama-perplexity --kl-divergence`) |
| Prefill (pp512) | 692 tok/s | Strix Halo, backend Vulkan (retirado), 2026-09 |
| Generacion (tg128) | 20,3 tok/s | Strix Halo, backend Vulkan (retirado), 2026-09 |

## Requisitos de hardware

- VRAM/memoria estimada: 9,0 GB de pesos en repositorio (Q4_K_M, 3 shards); el total en ejecucion es algo mayor por la cache KV y el contexto, cuya longitud no se indica.
- GPU probada por el autor: AMD Radeon 8060S integrada en Ryzen AI MAX+ 395 (Strix Halo), memoria unificada, Linux.
- GPU consumer: el tamano de pesos (9,0 GB) es compatible con tarjetas de 12 GB o mas (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y con equipos Apple Silicon de memoria unificada >= 16 GB; no hay mediciones publicadas en esas plataformas.
- Opciones de despliegue: llama.cpp y el motor 1bit (`1bit serve -m qwen2.5-14b-instruct-q4_k_m-00001-of-00003.gguf --device hrx`), con backbone compatible con endpoints. No se documenta vLLM, TGI, Ollama ni latencias sobre esos motores.
- Latencia y throughput: 20,3 tok/s de generacion y 692 tok/s de prefill en Strix Halo con Vulkan (numeros de 2026-09); las mediciones en HRX estan pendientes de repetir segun la ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Peso Q4 disponible | Rendimiento medido en esta ficha |
|---|---|---|---|---|---|
| 1bit-MONSTER/Qwen2.5-14B-Instruct-GGUF (Q4_K_M) | 14.770.033.664 | No disponible | Apache 2.0 | 9,0 GB (3 shards) | 87,7 % top-1 y 20,3 tok/s en Strix Halo |
| Qwen/Qwen2.5-14B-Instruct-GGUF (FP16, 8 partes) | ~14,8 mil millones | No disponible | Apache 2.0 | No disponible | Referencia de calidad (100 % por definicion) |
| Qwen/Qwen2.5-14B-Instruct (pesos originales) | 14.770.033.664 | No disponible | Apache 2.0 | No disponible | No disponible |
| Alternativa Q8_0 del mismo modelo (recomendada por el autor) | ~14,8 mil millones | No disponible | Apache 2.0 | No disponible | No disponible |

No se aportan datos de modelos concurrentes de otros fabricantes (por ejemplo, Llama 3.1 de 8B/70B o Mistral de 12B) en la informacion disponible.

## Limitaciones y advertencias

- El propio autor califica el Q4_K_M como "por debajo de la barra de calidad": 87,7 % de coincidencia top-1 frente al umbral interno del 95 %. Para usos sensibles recomienda un Q8_0 o superior.
- Las mediciones de rendimiento (692 tok/s pp512, 20,3 tok/s tg128) proceden de un backend Vulkan que ya ha sido retirado del motor; los numeros actuales en HRX no se han publicado.
- El repositorio es un espejo de bytes ajenos desde la revision b466e1f8: la calidad del artefacto depende integramente de Qwen y de que la revision se mantenga disponible.
- No se documentan longitudes de contexto, idiomas soportados ni resultados de benchmarks en la informacion proporcionada, lo que impide validar capacidades multilingues o de contexto largo desde esta ficha.
- Licencia Apache 2.0: permite uso comercial y redistribucion con atribucion, pero el autor no ofrece garantias ni soporte y la responsabilidad sobre sesgos, alucinaciones o inexactitudes recae en el checkpoint base de Qwen.
- Riesgo de alucinacion y sesgos del modelo base: habitual en modelos conversacionales de 14B; no se han publicado evaluaciones de seguridad o de sesgo en este repositorio.
- El repositorio tiene traccion minima (491 descargas, 0 likes a fecha de la ultima actualizacion), por lo que no debe tratarse como un artefacto auditado comunitariamente.
- El uso de la CLI `1bit serve` requiere instalar el motor 1bit (Apache 2.0) y, para la ruta HRX, hardware Strix Halo; en otras GPU habra que recurrir a llama.cpp estandar con los mismos shards.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-14B-Instruct-GGUF
- Modelo base (pesos originales): https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- GGUF oficial de Qwen (origen de los bytes rehospedados): https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-GGUF
- Motor 1bit en GitHub (Apache 2.0): https://github.com/1bit-MONSTER/engine
- Guia de Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Notas semanales de laboratorio en Hugging Face Spaces: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Familias de modelos del autor: https://huggingface.co/1bit-MONSTER#families
