# karlsencoin/Qwen3.5-9B-heretic-v2-TPN-GGUF

## Resumen

Qwen3.5-9B-heretic-v2-TPN-GGUF es una cuantizacion en formato GGUF del modelo trohrbaugh/Qwen3.5-9B-heretic-v2, una variante "decensored" (con menos rechazos que el lanzamiento original de Qwen) de la familia Qwen3.5 de 9B. La publica el usuario karlsencoin empleando la herramienta TPN Workbench, que mide cada formato cuantizado frente a la referencia BF16 con metricas de divergencia KL, perplejidad y acuerdo top-1 usando llama.cpp b11528.

El paquete incluye cinco cuantizaciones (IQ4_XS, Q4_K_M, Q8_0 y proyector de vision F16) y esta pensado para ejecucion local en dispostivos de consumo, incluido el navegador mediante WebAssembly. La recomendacion del autor es IQ4_XS (5,20 GB), el formato de mayor fidelidad que cabe en 6 GB de VRAM. Ademas, corrige metadatos de la conversion original (capa de prediccion multi-token declarada pero ausente) para que builds antiguos de llama.cpp puedan cargar los ficheros.

El modelo tiene 8.953.803.264 parametros y pipeline image-text-to-text, por lo que admite entrada de imagen junto a texto. La licencia heredada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); inferida de metadatos de llama.cpp; detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q8_0, Q4_0, Q3_K_M, Q2_K, IQ2_M (medidas reportadas en informe TPN) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (llama.cpp) + proyector de vision mmproj F16 |
| Tarea declarada | image-text-to-text |
| Tamanio del repositorio | 21,3 GB |
| Modelo base | trohrbaugh/Qwen3.5-9B-heretic-v2 (commit 81dda62) |
| Ficheros principales | IQ4_XS (5,20 GB), Q4_K_M (5,63 GB), Q8_0 (9,53 GB), mmproj F16 (0,92 GB) |

## Arquitectura y entrenamiento

Se trata de una cuantizacion GGUF del checkpoint trohrbaugh/Qwen3.5-9B-heretic-v2, derivado a su vez de la familia Qwen3.5 de 9B de Qwen. La model card no detalla la arquitectura interna ni los datos de entrenamiento del modelo base. La etiqueta "decensored" indica que el modelo base fue ajustado o adaptado para reducir el numero de rechazos frente al lanzamiento original de Qwen.

Un detalle tecnico relevante: el checkpoint base declara una capa de prediccion multi-token (next-token prediction adicional) en sus metadatos (`nextn_predict_layers` igual a 1 y un `recurrent_layers` extra, con `block_count` incrementado en uno), aunque los tensores no la incluyen. TPN Workbench reescribio esos metadatos para alinearlos con los tensores reales sin tocar los pesos, permitiendo la carga en versiones recientes de llama.cpp y en el runtime WebAssembly de Gratis. No consta informacion sobre dataset, tokens de entrenamiento ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Entrada de imagen junto a texto (pipeline `image-text-to-text` mediante el proyector mmproj F16).
- Razonamiento y generacion de codigo: capacidades esperables por la familia base Qwen3.5, aunque no se documentan explicitamente en esta ficha.
- Soporte de tool calling / function calling: no documentado en la model card del cuantizador; probablemente heredado de Qwen3.5, pero no confirmado.
- Ejecucion local en llama.cpp (CPU, GPU y WebAssembly en navegador via Gratis).
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capabilities de audio ni vision avanzada mas alla de image-text-to-text.

## Casos de uso

- Despliegue tardo en portatiles sin GPU dedicada: con la cuantizacion IQ4_XS (5,20 GB) el modelo cabe en 6 GB de RAM/VRAM y puede ejecutarse con llama-server o llama.cpp en CPU.
- Asistente conversacional de escritorio: el modelo esta etiquetado como conversacional y permite dialogo multi-turno; se integraria en la app Gratis o en un servidor local llama.cpp via API.
- Procesado de imagenes con descripcion textual: el proyector mmproj F16 (0,92 GB) permite consultar imagenes (por ejemplo, extraer informacion de capturas o documentos) junto con texto.
- Ejecucion en navegador sin instalacion: los formatos K-quant (Q4_K_M, Q8_0) disponen de kernels SIMD en WebAssembly de llama.cpp, lo que favorece el despliegue en el runtime Gratis para demos o aplicaciones web ligeras.
- Prototipado de agentes con restricciones de VRAM: al ser un 9B cuantizado a 4-5 bits, es viable para iterar pipelines de prompt engineering en equipos modestos antes de migrar a la version BF16.
- Evaluacion academica de cuantizacion: el repositorio publica metricas comparativas (KLD, PPL, top-1) frente a BF16, util para investigar trade-offs de cuantizacion en modelos de 9B con vision.
- Escenarios de contenido sin filtros estrictos: al ser una variante "decensored", puede servir para investigar comportamiento de modelos con menores tasas de rechazo, siempre con supervision humana.

## Benchmarks y rendimiento

No hay benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de cuantizacion frente a la referencia BF16:

| Formato | Tamanio | bpw | KLD medio | Delta PPL | Top-1 |
|---|---|---|---|---|---|
| Q8_0 | 10,45 GB | 8,5 | 0,0015 | +0,15 % | 98,6 % |
| Q4_0 | 6,07 GB | 4,5 | 0,0503 | +4,86 % | 91,0 % |
| Q4_K_M | 5,63 GB | 4,87 | 0,0305 | +0,57 % | 93,3 % |
| IQ4_XS | 5,20 GB | 4,4 | 0,0253 | +1,47 % | 93,8 % |
| Q3_K_M | 4,62 GB | 3,86 | 0,0740 | +4,83 % | 88,9 % |
| Q2_K | 3,83 GB | 3,06 | 0,2099 | +12,73 % | 81,2 % |
| IQ2_M | 3,61 GB | 2,84 | 0,2030 | +15,05 % | 81,2 % |

La recomendacion del autor (IQ4_XS) ofrece KLD de 0,0253 y acuerdo top-1 del 93,8 % con 5,20 GB. Q8_0 es practicamente identico al BF16 (KLD 0,0015, top-1 98,6 %) pero casi duplica el tamanio.

## Requisitos de hardware

- VRAM/RAM estimada: Q2_K/IQ2_M ~3,6-3,8 GB; Q3_K_M ~4,6 GB; IQ4_XS ~5,2 GB; Q4_K_M ~5,6 GB; Q8_0 ~9,5 GB. Sumar ~0,9 GB si se usa el proyector de vision mmproj F16 y margen para el contexto KV cache.
- GPU de datacenter recomendadas: A100 40 GB, H100 80 GB o L40S; no se indica configuracion optima por estas GPU en la informacion disponible.
- GPU de consumo: cabe en tarjetas de 6 GB o mas (RTX 2060 6 GB, RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB) usando IQ4_XS o Q4_K_M; Q8_0 requiere al menos ~10 GB y encaja en RTX 3080 10 GB, RTX 4070 Ti, RTX 4090.
- Despliegue: llama.cpp (llama-server, llama-cli) en versiones recientes (los autores probaron b11528), Gratis (navegador via WebAssembly y app de escritorio). Otros motores (vLLM, TGI, Ollama) no estan mencionados en la ficha; tecnicamente GGUF es compatible con Ollama/llama.cpp.
- Latencia y throughput: no disponibles. En navegador, los formatos K-quant (Q4_K_M, Q8_0) son mas rapidos en WebAssembly por disponer de kernels SIMD; los formatos IQ* son optimos en CPU/GPU nativos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion GGUF | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-heretic-v2-TPN-GGUF (este) | 8,95 B | no disponible | IQ4_XS, Q4_K_M, Q8_0 + mmproj F16 | Apache 2.0 | Variante decensored; metricas de cuantizacion publicadas |
| trohrbaugh/Qwen3.5-9B-heretic-v2 (base) | ~9 B | no disponible | disponible en BF16 | Apache 2.0 | Checkpoint original antes de cuantizar |
| Qwen3.5-9B (lanzamiento oficial) | ~9 B | no disponible | no disponible en la informacion | Apache 2.0 (indicado como base) | Version oficial sin decensor |
| Otros GGUF de Qwen3.5-9B en el Hub | ~9 B | no disponible | multiples | Apache 2.0 | No verificados en la informacion disponible |

La diferencia con la version base es el empaquetado GGUF con mediciones de fidelidad y la correccion de metadatos; no hay benchmarks de tarea publicados que permitan comparar calidad frente a otras cuantizaciones no TPN.

## Limitaciones y advertencias

- Modelo "decensored": el autor advierte que rechaza menos instrucciones que el lanzamiento oficial de Qwen, por lo que las respuestas deben tratarse con cautela y filtrado adicional en produccion.
- Riesgo de alucinacion: inherente a modelos de 9B; los formatos de baja precision (Q2_K, IQ2_M) degradan la perplejidad entre un 12 % y un 15 % respecto a BF16, aumentando errores factuales.
- La correccion de metadatos modifica los checksums respecto al informe original de TPN; conviene verificar integridad de ficheros.
- No se documentan idiomas soportados: la cobertura multilingue no puede garantizarse a partir de esta ficha.
- Contexto no documentado; aplicaciones con ventanas largas deberian verificarse empiricamente.
- Los modelos derivados de Qwen3.5 con ajustes decensored pueden generar contenido inapropiado en escenarios sin filtro; requiere supervision humana y politicas de moderacion.
- Licencia Apache 2.0 permite uso comercial con obligaciones habituales de atribucion.
- La ejecucion en navegador (WebAssembly) es mas lenta con formatos IQ*; preferir K-quant para ese escenario.
- Solo se han probado builds recientes de llama.cpp (b11528); builds muy antiguos pueden fallar la carga por los metadatos corregidos.

## Enlaces

- Hugging Face: https://huggingface.co/karlsencoin/Qwen3.5-9B-heretic-v2-TPN-GGUF
- Modelo base: https://huggingface.co/trohrbaugh/Qwen3.5-9B-heretic-v2
- Informe de cuantizacion TPN: https://bench.trueperformancenetwork.com/r/akW7L6fSnz3Sg4lJlBSCNw
- TPN Workbench: https://bench.trueperformancenetwork.com
- Aplicacion Gratis: https://gratis.trueperformancenetwork.com/
