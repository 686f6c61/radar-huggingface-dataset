# kindlingai/inkling-2-mini-exlr8-k2-k3-k4

## Resumen

Inkling-2-Mini exlr8 (K2/K3/K4) es una cuantizacion del modelo thinkingmachines/Inkling-2-Mini publicada por kindlingai. Se trata de un modelo MoE con arquitectura de transformer con bucles (looped transformer), 24 capas fisicas expandidas a 48 capas virtuales y 128 expertos enrutados por capa con enrutamiento top-8. El modelo base es multimodal (image-text-to-text) y esta disenado para generacion de texto, razonamiento y codigo.

La publicacion resuelve el problema de desplegar un modelo MoE de gran contexto en hardware de consumo y estaciones compactas: ofrece tres anchos de trellis (K2, K3 y K4) seleccionables en tiempo de carga, junto con un borrador especulativo DFlash de 279 MB, para ejecutarse en una unica GPU Blackwell (RTX 5090 de 32 GB) o en sistemas de memoria unificada GB10 como DGX Spark. El repositorio ocupa 34,4 GB e incluye pesos densos en BF16 sin cuantizar y los expertos enrutados en formato trellis.

La relevancia actual radica en que combina cuantizacion extrema (hasta 2,25 bits por peso en expertos) con decodificacion especulativa y un contexto nativo de 1.048.576 tokens, manteniendo licencia Apache 2.0 y un formato de carga documentado. Los pesos requieren redondeo E4M3 obligatorio en el decodificador, lo que condiciona su integracion en motores de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped MoE transformer (Inkling2LoopForConditionalGeneration), 24 capas fisicas expandidas a 48 virtuales |
| Parametros totales | 1.927.460.352 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nativo |
| Tipos de cuantizacion | Trellis exlr8 v2 en anchos K2 (2,25 bits), K3 (3,00 bits) y K4 (4,00 bits); variantes bit225, bit250, bit300, bit325, k2, k3, k4, qh225; densos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (trellis exlr8 v2, codebook pmcgx) + BF16 para densos, atencion, router y vocabulario |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un MoE con bucles: 24 capas fisicas se despliegan en 48 capas virtuales mediante un esquema prelude (capas 0-5), loop_core (capas 6-17 ejecutadas en 3 pasadas) y coda (capas 18-23). Cada capa contiene 128 expertos enrutados con top-8, tamano oculto de 2304 y tamano intermedio de experto de 1152. La atencion usa 24 cabezas de consulta y 8 de clave/valor con head_dim de 128, ventana deslizante de 1024 tokens en capas locales y atencion completa en las capas globales 5, 11, 17 y 23.

La cuantizacion exlr8 v2 almacena los expertos enrutados de las 24 capas fisicas en tres anchos trellis simultaneos dentro del codebook pmcgx, con escalas refinadas por KL de logits de extremo a extremo sin bytes adicionales. El decodificador debe redondear cada valor producido por el codebook a FP8 E4M3 (redondeo al par mas cercano con saturacion) antes de aplicar los vectores laterales, ya que el codificador busco unicamente sobre valores redondeados a E4M3. Se incluye un borrador especulativo DFlash de 279 MB que el motor descubre automaticamente. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto nativo de 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Razonamiento y matematicas, con evaluaciones reportadas en tareas de codigo y ciencia de nivel de posgrado (GPQA).
- Generacion de codigo, con rendimiento medido de 133,5 tok/s en DGX Spark y 354,4 tok/s en RTX 5090 para la variante bit225.
- Modo thinking (etiquetas think) con metricas especificas de rendimiento Thinking-ON.
- Decodificacion especulativa integrada mediante el borrador DFlash, con paridad greedy exacta 8/8 frente a ejecucion sin borrador.
- Seleccion de ancho de cuantizacion en tiempo de carga mediante el flag --variant.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en estacion compacta DGX Spark: la variante bit325 ofrece una reserva de KV de 1,18 millones de tokens (144K x 8 flujos concurrentes) en un unico sistema GB10, adecuada para servir varias conversaciones largas en un equipo de sobremesa.
- Inferencia en GPU de consumo RTX 5090: la variante bit325 permite una reserva de 262K tokens (64K x 4 flujos) o 303K en un solo flujo, lo que habilita asistentes con contexto largo en hardware de 32 GB.
- Generacion de codigo de alto rendimiento: la variante bit225 alcanza 354,4 tok/s en RTX 5090 y 133,5 tok/s en DGX Spark, apropiada para autocompletado y pipelines de generacion en produccion donde prima la latencia.
- Analisis de documentos cientificos de posgrado: la variante k4 reduce la KL un 27,4% frente a NVFP4 oficial y se recomienda para tareas de ciencia de nivel de posgrado como GPQA.
- Procesamiento de imagenes con contexto textual extenso: el pipeline image-text-to-text permite tareas de descripcion, extraccion de informacion y dialogo sobre imagenes dentro de ventanas de contexto muy amplias.
- Evaluacion comparativa de cuantizaciones: la presencia de tres anchos en el mismo repositorio permite medir el impacto de la precision en calidad y velocidad sobre el mismo modelo base sin cambiar de checkpoint.
- Servicio de inferencia con decodificacion especulativa: el borrador DFlash integrado y la paridad greedy exacta facilitan acelerar la generacion en produccion sin alterar las salidas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Evaluacion global k4 (1.362 tareas) | 93,54% (empate estadistico con W4A4 oficial, McNemar p=0,6655) |
| Reduccion de KL de k4 frente a NVFP4 oficial | -27,4% |
| KL medio de bit225 | 0,041282 (-21,3% frente a k2) |
| KL medio de qh225 | 0,031172 (Top-1 93,65%, PPL 5,3853) |
| KL medio de bit250 | 0,030018 |
| Rendimiento bit225 en DGX Spark | 133,5 tok/s Code; 228,2 tok/s C=6 |
| Rendimiento bit225 en RTX 5090 | 354,4 tok/s Code; 768,3 tok/s C=4; 528,1 tok/s C=6 Thinking-ON |
| Paridad DFlash | 8/8 greedy exacta frente a --mtp 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun variante: bit225 con 13,37 GB de imagen de dispositivo; bit325 con 16,43 GB; k4 con 18,72 GB; qh225 con 13,4 GB; bit250 con 14,13 GB.
- GPU recomendadas: NVIDIA GB10 (DGX Spark, ASUS GX10) y NVIDIA RTX 5090 de 32 GB; tensor-parallel soportado con TP=1 en el motor gr8.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB con cualquiera de las variantes publicadas.
- Opciones de despliegue: motor kindlingai/gr8 (exlr8 nativo CUDA, commit 6b874803 o posterior, PR #615) y tesserax para la variante qh225; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: bit225 alcanza 133,5 tok/s Code y 228,2 tok/s C=6 en DGX Spark, y 354,4 tok/s Code, 768,3 tok/s C=4 y 528,1 tok/s C=6 Thinking-ON en RTX 5090.
- Reserva de KV: 1,18M tokens en DGX Spark (8 flujos) y 262K tokens en RTX 5090 (4 flujos) o 303K en un flujo con bit325.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kindlingai/inkling-2-mini-exlr8-k2-k3-k4 | 1.927.460.352 | 1.048.576 | Trellis exlr8 K2/K3/K4 (2,25-4 bits) | Apache 2.0 | Hugging Face, motor gr8 |
| thinkingmachines/Inkling-2-Mini | no disponible | 1.048.576 | BF16 (modelo base) | no disponible | Hugging Face |
| kindlingai/glm-5.3-exlr8-k2-k3-k4 | no disponible | no disponible | Trellis exlr8 K2/K3/K4 | no disponible | Hugging Face |
| kindlingai/Qwen3.8-Flash-Next-exlr8 | no disponible | no disponible | Trellis exlr8 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Los pesos no son utilizables sin redondeo E4M3: un decodificador EXL3 estandar o cualquier decodificador que omita el redondeo leera pesos mediblemente peores de los mismos bytes.
- La cuantizacion a 2,25 bits (bit225) reduce la calidad frente a k4; la propia model card recomienda k4 para maxima calidad y ciencia de posgrado.
- El soporte de motores esta limitado al ecosistema kindlingai (gr8 y tesserax); no hay confirmacion de compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- No se dispone de informacion sobre sesgos conocidos ni sobre el riesgo de alucinacion especifico del modelo base.
- No se dispone de informacion sobre los idiomas soportados, lo que impide garantizar calidad multilingue.
- El rendimiento medido depende del hardware objetivo (GB10 y RTX 5090); no se han publicado cifras para otras GPU.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base thinkingmachines/Inkling-2-Mini no se detallan en la informacion disponible.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan una validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kindlingai/inkling-2-mini-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Especificacion del formato exlr8: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Motor gr8: https://github.com/kindlingai/gr8
- Recipe DGX Spark: https://github.com/kindlingai/recipes/tree/main/inkling-2-mini/dgx-spark/1x/exlr8-gr8
- Repositorio independiente DGX Spark: https://github.com/kindlingai/inkling-2-mini-exlr8-1x-spark
- Recipe RTX 5090: https://github.com/kindlingai/recipes/tree/main/inkling-2-mini/rtx-5090/1x/exlr8-gr8
- Repositorio independiente RTX 5090: https://github.com/kindlingai/inkling-2-mini-exlr8-rtx5090
- Cuantizacion hermana glm-5.3-exlr8: https://huggingface.co/kindlingai/glm-5.3-exlr8-k2-k3-k4
- Cuantizacion hermana Qwen3.8-Flash-Next-exlr8: https://huggingface.co/kindlingai/Qwen3.8-Flash-Next-exlr8
